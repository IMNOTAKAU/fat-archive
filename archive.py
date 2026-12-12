"""Offline first, curated experiment index. Run python archive.py --help."""

import argparse
import hashlib
import json
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
DB = ROOT / "build" / "archive.sqlite"
OUTCOMES = ("supported", "contradicted", "inconclusive", "model")
COHORTS = {"pmc9834050": "allen-viana", "pmc12221235": "allen-dixon"}


def require(test, message):
    if not test:
        raise ValueError(message)


def read(name, root=DATA):
    return json.loads((root / (name + ".json")).read_bytes())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(report):
    return json.dumps(
        report, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode()


def diagnostic(name, item):
    """Classify what the test establishes. Never infer a biological mechanism."""
    if name.startswith("grandmother-"):
        return (
            "insufficient-history",
            "Only four pairs had complete grandmother tracks. Neither fold supports this fit.",
        )
    if name == "plasma-membrane":
        return (
            "missing-measurement",
            "The source table has no structure volumes for this marker.",
        )
    if "all_of" in item["rule"]:
        return (
            "composite",
            "A conjunction of other checks. Inspect its dependencies before counting evidence.",
        )
    if item["verdict"] == "inconclusive":
        return "uncertainty", "The interval includes zero. The sign remains unresolved."
    if item["verdict"] == "contradicted":
        return (
            "rule-missed",
            "The stated comparison failed in this sample. The cause is undetermined.",
        )
    return (
        "rule-met",
        "This is a decision on pinned measurements, not an independent replication.",
    )


def collect(root=DATA):
    papers = read("papers", root)
    experiments = read("experiments", root)
    links = read("connections", root)
    questions = read("questions", root)
    atlas = read("atlas", root)
    contexts = read("contexts", root)
    rows = {}
    anchors = set()

    def add(row):
        key = row["id"]
        require(key not in rows, f"duplicate ID {key}")
        require(row["outcome"] in OUTCOMES, key)
        require(all(str(v).strip() for v in row.values()), f"blank field in {key}")
        rows[key] = row

    for item in experiments:
        key = item["paper"]
        paper = papers[key]
        anchor = (key, item["locator"], item["question"])
        require(anchor not in anchors, f"duplicate observation {anchor}")
        anchors.add(anchor)
        require(re.fullmatch("[a-f0-9]{64}", item["anchor_sha256"]), item["id"])
        kind = "model" if item["outcome"] == "model" else "reported"
        add(
            {
                "id": item["id"],
                "year": paper["year"],
                "kind": kind,
                "source": key,
                "cohort": COHORTS.get(key, key),
                "topic": item["topic"],
                "context": item["context"],
                "question": item["question"],
                "result": item["result"],
                "outcome": item["outcome"],
                "diagnostic": item["diagnostic"],
                "caution": item["limit"],
                "locator": paper["author"] + " · " + item["locator"],
                "url": f"https://pmc.ncbi.nlm.nih.gov/articles/{key.upper()}/#{item['figure']}",
                "digest": item["anchor_sha256"],
            }
        )

    for key in atlas["ids"]:
        obj = read(key, root)
        r, report = obj["record"], obj["report"]
        context = contexts[key]
        require(
            key == r["id"] and sha(canonical(report)) == r["report_sha256"],
            f"changed Atlas report {key}",
        )
        require(r["focus"] in report["results"], "missing primary claim")
        for name, item in report["results"].items():
            ident = key + "/" + name
            rule = item["rule"]
            require(rule["id"] == name, ident)
            for parent in rule.get("all_of", []):
                links.append(
                    {
                        "from": ident,
                        "to": key + "/" + parent,
                        "relation": "requires",
                        "reason": "Logical dependency in the pinned report.",
                    }
                )
            diag, note = diagnostic(name, item)
            if "all_of" in rule:
                detail = "All of " + ", ".join(rule["all_of"])
            elif "share_above_pct" in rule:
                m = item["metrics"]
                detail = f"{m['count']} of {m['total']}, compared with {m['percent']}%"
            else:
                detail = json.dumps(item["metrics"])
                detail = (
                    "Interval "
                    if "interval_above_zero" in rule
                    else "Left and right operands "
                ) + detail
            topic = context["topic"]
            if key == "FAT-000004" and name.split("-")[0] in (
                "grandmother",
                "memory",
                "confidence",
                "place",
                "combined",
            ):
                topic = "family"
            add(
                {
                    "id": ident,
                    "year": 2026,
                    "kind": "composite" if "all_of" in rule else "checked",
                    "source": key,
                    "cohort": context["cohort"],
                    "topic": topic,
                    "context": context["context"],
                    "question": item["statement"],
                    "result": detail,
                    "outcome": item["verdict"],
                    "diagnostic": diag,
                    "caution": note + " " + context["limit"],
                    "locator": r["study"] + " @ " + r["revision"][:10],
                    "url": f"https://imnotakau.github.io/fat-atlas/?id={key}&claim={name}",
                    "digest": r["report_sha256"],
                }
            )

    identities = set()
    for link in links:
        a, b, t = link["from"], link["to"], link["relation"]
        require(a in rows and b in rows and a != b, f"dangling link {link}")
        require(
            (a, b, t) not in identities and link["reason"].strip(), f"bad link {link}"
        )
        identities.add((a, b, t))
        if t == "same-data":
            require(rows[a]["cohort"] == rows[b]["cohort"], "unmatched cohorts")
    require(len({q["id"] for q in questions}) == len(questions), "duplicate proposal")
    for q in questions:
        require(
            q["status"] in ("ready", "needs data")
            and q["evidence"]
            and set(q["evidence"]) <= rows.keys(),
            q["id"],
        )
        require(
            all(
                q[k].strip()
                for k in ("why", "test", "decision", "requires", "question")
            ),
            q["id"],
        )
    for case in read("completed", root):
        require(
            case["outcome"] in rows and set(case["evidence"]) <= rows.keys(),
            "unlinked outcome",
        )
        require(
            case["id"] not in {q["id"] for q in questions},
            "completed test queued again",
        )
    return rows, links, questions


def fingerprint():
    return sha(
        b"".join(f.name.encode() + f.read_bytes() for f in sorted(DATA.glob("*.json")))
        + Path(__file__).read_bytes()
    )


def build(path=DB):
    rows, links, questions = collect()
    path.parent.mkdir(exist_ok=True, parents=True)
    tmp = path.with_suffix(".tmp")
    tmp.unlink(missing_ok=True)
    db = sqlite3.connect(tmp)
    try:
        db.executescript("""
            PRAGMA foreign_keys=ON;
            CREATE TABLE stamp(value TEXT);
            CREATE TABLE records(id TEXT PRIMARY KEY, year INTEGER, kind TEXT, source TEXT, cohort TEXT,
                topic TEXT, context TEXT, question TEXT, result TEXT, outcome TEXT, diagnostic TEXT, caution TEXT,
                locator TEXT, url TEXT, digest TEXT);
            CREATE TABLE links(origin TEXT REFERENCES records(id),target TEXT REFERENCES records(id),relation TEXT,reason TEXT,
                PRIMARY KEY(origin,target,relation));
            CREATE INDEX links_by_target ON links(target);
            CREATE TABLE proposals(id TEXT PRIMARY KEY, payload TEXT);
            CREATE VIRTUAL TABLE search USING fts5(id,body,tokenize='unicode61');
        """)
        db.execute("INSERT INTO stamp VALUES(?)", (fingerprint(),))
        columns = tuple(rows[next(iter(rows))])
        db.executemany(
            "INSERT INTO records("
            + ",".join(columns)
            + ") VALUES("
            + ",".join(":" + k for k in columns)
            + ")",
            rows.values(),
        )
        db.executemany(
            "INSERT INTO search VALUES(?,?)",
            [(k, " ".join(map(str, r.values()))) for k, r in rows.items()],
        )
        db.executemany(
            "INSERT INTO links VALUES(?,?,?,?)",
            [(e["from"], e["to"], e["relation"], e["reason"]) for e in links],
        )
        db.executemany(
            "INSERT INTO proposals VALUES(?,?)",
            [(q["id"], json.dumps(q, ensure_ascii=False)) for q in questions],
        )
        db.commit()
    finally:
        db.close()
    tmp.replace(path)


def connect(path=DB):
    if path.exists():
        db = sqlite3.connect(path)
        if db.execute("SELECT value FROM stamp").fetchone() == (fingerprint(),):
            db.row_factory = sqlite3.Row
            return db
        db.close()
    build(path)
    return connect(path)


def search(db, phrase="", through=9999, **filters):
    sql = "SELECT r.* FROM records r "
    params = [through]
    cond = ["year<=?"]
    if phrase:
        tokens = re.findall(r"\w+", phrase)
        require(tokens, "type at least one search word")
        sql += "JOIN search s ON s.id=r.id "
        cond.append("search MATCH ?")
        params.append(" AND ".join('"' + x + '"*' for x in tokens))
    for k, v in filters.items():
        require(
            k in ("kind", "outcome", "diagnostic", "topic", "cohort"), "unknown filter"
        )
        if v:
            cond.append("r." + k + "=?")
            params.append(v)
    return [
        dict(r)
        for r in db.execute(
            sql + " WHERE " + " AND ".join(cond) + " ORDER BY year,r.id", params
        )
    ]


def trace(db, key, through=9999):
    row = db.execute(
        "SELECT * FROM records WHERE id=? AND year<=?", (key, through)
    ).fetchone()
    require(row is not None, f"No record available for {key} at that cutoff")
    edges = db.execute(
        """SELECT l.* FROM links l JOIN records a ON l.origin=a.id JOIN records b ON l.target=b.id
        WHERE (origin=? OR target=?) AND max(a.year,b.year)<=? ORDER BY relation,origin,target""",
        (key, key, through),
    )
    return {"test": dict(row), "connections": [dict(e) for e in edges]}


def proposal_list(db, ready=False):
    # Editorial order within availability groups. Correlated checks do not buy rank.
    result = []
    for record in db.execute("SELECT payload FROM proposals ORDER BY rowid"):
        q = json.loads(record[0])
        if ready and q["status"] != "ready":
            continue
        q["evidence"] = [
            dict(
                db.execute(
                    "SELECT id,cohort,question,outcome,url FROM records WHERE id=?",
                    (i,),
                ).fetchone()
            )
            for i in q["evidence"]
        ]
        result.append(q)
    return sorted(result, key=lambda q: q["status"] != "ready")


def render_catalog(db):
    rows = search(db)
    lines = [
        "# Nuclear size, growth and cell-cycle timing",
        "",
        "This collection separates published observations, reasoning from models and Fat decisions. Several checks can reuse one experiment. Open the linked evidence before interpreting a verdict.",
        "",
        "[Next tests](#next-tests) · [Connections](#connections) · [Source papers](#source-papers) · [Fat checks](#fat-checks)",
        "",
        "[Completed tests](#completed-tests)",
        "",
        "## Next tests",
        "",
        "These are proposals. Ready means the named measurements are available. Order within each group is editorial. No proposal counts as a result.",
        "",
    ]

    def ref(key):
        return f"[{key}](#{key.replace('/', '-')})"

    for q in proposal_list(db):
        lines.extend(
            [
                f"### {q['question']}",
                "",
                f"**{q['status'].capitalize()}** · {q['why']}",
                "",
                q["test"],
                "",
                q["decision"],
                "",
                "**Inputs** · " + q["requires"],
                "",
                " · ".join(ref(r["id"]) for r in q["evidence"]),
                "",
            ]
        )
    lines.extend(["## Completed tests", ""])
    for done in read("completed"):
        report = read(done["outcome"].split("/")[0])
        lines.extend(
            [
                f"### {done['question']}",
                "",
                done["why"],
                "",
                report["record"]["summary"],
                "",
                " · ".join(
                    [
                        *(ref(k) for k in done["evidence"]),
                        f"[Locked plan]({done['plan']})",
                        ref(done["outcome"]),
                    ]
                ),
                "",
            ]
        )
    lines.extend(["## Connections", ""])
    for link in read("connections"):
        lines.extend([f"- {ref(link['from'])} → {ref(link['to'])} · {link['reason']}"])
    lines.extend(["", "## Source papers", ""])
    for key, p in read("papers").items():
        lines.extend(
            [
                f"### {p['author']} ({p['year']})",
                "",
                f"[{p['title']}](https://doi.org/{p['doi']})",
                "",
            ]
        )
        for r in rows:
            if r["source"] == key:
                lines.extend(
                    [
                        f'<a id="{r["id"]}"></a>',
                        "",
                        f"**{r['question']}**",
                        "",
                        f"{r['result']} {r['caution']}",
                        "",
                        f"[{r['locator']}]({r['url']}) · {r['context']} · {r['kind']} · {r['outcome']}",
                        "",
                    ]
                )
    lines.extend(
        [
            "## Fat checks",
            "",
            "Each claim links to its rule and measurements. A composite counts as a logical check, never another observation. A contradicted claim missed its stated rule. Inconclusive includes missing measurements and intervals spanning zero.",
            "",
        ]
    )
    for key, ctx in read("contexts").items():
        r = read(key)["record"]
        lines.extend(
            [
                f"### {key} · {r['title']}",
                "",
                r["summary"],
                "",
                ctx["limit"],
                "",
                f"[Study and replay](https://github.com/{r['repo']}/tree/{r['revision']}/{r['study'][:-4]}) · [Archived report](data/{key}.json)",
                "",
            ]
        )
        for t in rows:
            if t["source"] == key:
                lines.append(
                    f'- <a id="{t["id"].replace("/", "-")}"></a>[{t["outcome"]}]({t["url"]}) · {t["question"]} ({t["diagnostic"]})'
                )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def backtest():
    """Reveal a prior, committed comparison, without treating it as a blind new test."""
    r = read("FAT-000005")["report"]
    data = r["studies"]["transfer"]
    checks = {
        "transfer-error": data["zero"] > data["model"],
        "transfer-order": 2 * data["all_pairs"]["correct"]
        > data["all_pairs"]["decisive"],
        "transfer-wide": 2 * data["wide"]["correct"] > data["wide"]["decisive"],
    }
    for key, holds in checks.items():
        require(
            r["results"][key]["verdict"] == ("supported" if holds else "contradicted"),
            "historical decision mismatch",
        )
    return {
        "plan": "https://github.com/IMNOTAKAU/fat-labs/blob/3a3c83f0927c858e2270112459f60789b109514f/studies/transfer/plan.md",
        "known_before": "The sister fit gave 6.2 minutes per percentage point. The paper had already analyzed the large colony.",
        "question": "Does the fixed rule beat predicting a tie on pairs matched by formation frame in the third colony?",
        "baseline_error_min": data["zero"],
        "fixed_error_min": data["model"],
        "decisions": checks,
        "limit": "Retrospective replay of a locked comparison within one study. Unknown kinship. No independent replication.",
    }


def export(db, path, parquet=False):
    path.mkdir(exist_ok=True, parents=True)
    for table in ("records", "links", "proposals"):
        values = [dict(r) for r in db.execute(f"SELECT * FROM {table} ORDER BY rowid")]
        with (path / (table + ".jsonl")).open(
            "w", encoding="utf8", newline="\n"
        ) as dest:
            for item in values:
                dest.write(json.dumps(item, ensure_ascii=False) + "\n")
        if parquet:
            import pyarrow as pa
            import pyarrow.parquet as pq

            pq.write_table(
                pa.Table.from_pylist(values),
                path / (table + ".parquet"),
                compression="zstd",
            )


def show_test(t):
    print(f"{t['id']} · {t['year']} · {t['kind']} · {t['outcome']} · {t['diagnostic']}")
    print(t["question"])
    print(t["context"])
    print(t["result"])
    print(t["caution"])
    print(t["locator"], t["url"], "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    for action in ("build", "check", "catalog", "backtest"):
        sub.add_parser(action)
    find = sub.add_parser("search")
    find.add_argument("phrase", nargs="?", default="")
    for field in ("outcome", "topic", "kind", "diagnostic", "cohort"):
        find.add_argument("--" + field)
    detail = sub.add_parser("trace")
    detail.add_argument("key")
    todo = sub.add_parser("next")
    todo.add_argument("--ready", action="store_true")
    for p in (find, detail, todo):
        p.add_argument("--json", action="store_true")
    for p in (find, detail):
        p.add_argument(
            "--through",
            type=int,
            default=9999,
            help="Include publication years up to this year",
        )
    dump = sub.add_parser("export")
    dump.add_argument("--parquet", action="store_true")
    args = parser.parse_args()
    if args.cmd in ("build", "check"):
        build()
    db = connect()
    if args.cmd in ("build", "check", "catalog"):
        if args.cmd == "catalog":
            (ROOT / "CATALOG.md").write_text(
                render_catalog(db), encoding="utf8", newline="\n"
            )
        if args.cmd == "check":
            require(
                (ROOT / "CATALOG.md").read_text(encoding="utf8") == render_catalog(db),
                "stale catalog",
            )
            backtest()
        print(dict(db.execute("SELECT kind,count(*) FROM records GROUP BY kind")))
        print("Database", DB)
    elif args.cmd == "export":
        export(db, ROOT / "build" / "export", args.parquet)
    elif args.cmd == "backtest":
        print(json.dumps(backtest(), indent=2))
    elif args.cmd == "search":
        results = search(
            db,
            args.phrase,
            args.through,
            **{
                k: getattr(args, k)
                for k in ("outcome", "topic", "kind", "diagnostic", "cohort")
            },
        )
        if args.json:
            print(json.dumps(results, ensure_ascii=False))
        else:
            for row in results:
                show_test(row)
            print(len(results), "matches")
    elif args.cmd == "trace":
        output = trace(db, args.key, args.through)
        if args.json:
            print(json.dumps(output, ensure_ascii=False))
        else:
            show_test(output["test"])
            for item in output["connections"]:
                print(item["origin"], item["relation"], item["target"])
                print(item["reason"])
    elif args.cmd == "next":
        results = proposal_list(db, args.ready)
        if args.json:
            print(json.dumps(results, ensure_ascii=False))
        else:
            for q in results:
                print(q["id"], "·", q["status"], "·", q["question"])
                for k in ("why", "test", "decision", "requires"):
                    print(q[k])
                for ev in q["evidence"]:
                    print(" ", ev["id"], ev["outcome"], ev["url"])
                print()
    db.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except (ValueError, OSError, KeyError, sqlite3.Error) as exc:
        sys.exit(str(exc))
