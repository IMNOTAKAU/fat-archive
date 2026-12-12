"""Fetch source material into an ignored cache. Never promote search results automatically."""

import json
import os
import re
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from archive import ROOT, read, require, sha

CACHE = ROOT / "cache"
API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
QUERY = 'TITLE_ABS:("nuclear volume" OR "nuclear size") AND TITLE_ABS:("cell cycle" OR "interphase" OR "sister cells") AND OPEN_ACCESS:Y'


def download(url):
    request = Request(
        url,
        headers={
            "User-Agent": "FatArchive/0.1 (https://github.com/IMNOTAKAU/fat-archive)"
        },
    )
    for attempt in range(3):
        try:
            with urlopen(request, timeout=60) as response:
                raw = response.read(32 * 1024 * 1024 + 1)
            require(len(raw) <= 32 * 1024 * 1024, "input exceeds 32 MiB")
            return raw
        except OSError:
            if attempt == 2:
                raise
            time.sleep(1 + attempt)


def store(raw):
    path = CACHE / sha(raw)
    path.parent.mkdir(exist_ok=True, parents=True)
    if not path.exists():
        temp = path.with_suffix(f".{os.getpid()}.part")
        temp.write_bytes(raw)
        temp.replace(path)
    require(sha(path.read_bytes()) == path.name, "changed cached object")
    return path


def text(node):
    return " ".join("".join(node.itertext()).split())


def verify_paper(key, paper, raw, records):
    require(sha(raw) == paper["sha256"], "changed source bytes for " + key)
    xml = ET.fromstring(raw)
    require(
        xml.findtext('.//article-id[@pub-id-type="doi"]') == paper["doi"],
        "DOI mismatch",
    )
    require(
        xml.findtext('.//article-id[@pub-id-type="pmcid"]') == key.upper(),
        "PMC identifier mismatch",
    )
    require(
        text(xml.find("./front/article-meta/title-group/article-title"))
        == paper["title"],
        "title mismatch",
    )
    for row in records:
        if row["paper"] != key:
            continue
        fig = xml.find(".//fig[@id='" + row["figure"] + "']/caption")
        require(fig is not None, "missing figure " + row["id"])
        excerpt = text(fig)
        if row["paragraph"] is not None:
            excerpt += "\n" + text(xml.findall(".//body//sec/p")[row["paragraph"]])
        require(
            sha(excerpt.encode()) == row["anchor_sha256"], "changed anchor " + row["id"]
        )


def verify(offline=False):
    experiments = read("experiments")
    papers = read("papers")

    def check(key):
        item = papers[key]
        raw = (
            (CACHE / item["sha256"]).read_bytes() if offline else download(item["url"])
        )
        verify_paper(key, item, raw, experiments)
        store(raw)
        return key

    with ThreadPoolExecutor(4) as pool:
        for key in pool.map(check, papers):
            print("Verified", key, flush=True)
    if not offline:
        audit_atlas()


def audit_atlas():
    atlas = read("atlas")
    root = (
        "https://raw.githubusercontent.com/IMNOTAKAU/fat-atlas/"
        + atlas["revision"]
        + "/"
    )

    def compare(pair):
        key, part = pair
        path = "records/" if part == "record" else "docs/files/"
        raw = download(root + path + key + ".json")
        require(read(key)[part] == json.loads(raw), "upstream differs for " + key)
        store(raw)
        print("Verified", key, part, flush=True)

    with ThreadPoolExecutor(5) as pool:
        list(
            pool.map(
                compare, [(k, p) for k in atlas["ids"] for p in ["record", "report"]]
            )
        )


def candidates(payload):
    seen = set()
    papers = read("papers")
    for p in papers.values():
        seen.update([p["doi"].lower(), p["pmid"]])
    seen.update(k.upper() for k in papers)
    for obj in payload["resultList"]["result"]:
        keys = {str(obj[k]) for k in ["pmcid", "pmid"] if obj.get(k)}
        if obj.get("doi"):
            keys.add(obj["doi"].lower())
        if not keys or seen.intersection(keys):
            continue
        seen.update(keys)
        types = obj.get("pubTypeList", {}).get("pubType", [])
        flagged = bool(
            re.search(
                "retract|corrigendum|erratum|withdraw",
                str(types) + obj.get("title", ""),
                re.IGNORECASE,
            )
        )
        yield {
            "title": obj.get("title"),
            "year": obj.get("pubYear"),
            "doi": obj.get("doi"),
            "pmcid": obj.get("pmcid"),
            "pmid": obj.get("pmid"),
            "types": types,
            "status": "check notice" if flagged else "unreviewed",
        }


def discover(limit, query=QUERY):
    require(1 <= limit <= 100, "page size must be between 1 and 100")
    params = urlencode(
        {"query": query, "resultType": "core", "format": "json", "pageSize": limit}
    )
    raw = download(API + "?" + params)
    payload = json.loads(raw)
    digest = store(raw).name
    result = {
        "query": query,
        "response_sha256": digest,
        "total_hits": payload["hitCount"],
        "page_size": limit,
        "candidates": list(candidates(payload)),
    }
    path = ROOT / "build" / "inbox.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf8"
    )
    print(
        len(result["candidates"]),
        "new candidates on this page of",
        result["total_hits"],
        "hits",
    )
    print(path)


def inspect_source(pmc, paragraph=None):
    """Produce review material only. A panel is not automatically a test."""
    require(
        re.fullmatch(r"PMC[0-9]+", pmc or ""), "Provide --pmc PMC followed by digits"
    )
    known = read("papers").get(pmc.lower())
    url = (
        known["url"]
        if known
        else f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML"
    )
    raw = download(url)
    digest = store(raw).name
    xml = ET.fromstring(raw)
    require(
        xml.findtext('.//article-id[@pub-id-type="pmcid"]') in [pmc, pmc[3:]],
        "PMC mismatch",
    )
    paras = [text(node) for node in xml.findall(".//body//sec/p")]
    if paragraph is not None:
        require(0 <= paragraph < len(paras), "Invalid paragraph number")
    anchors = []
    for fig in xml.findall(".//fig"):
        cap = fig.find("caption")
        if cap is None or not fig.get("id"):
            continue
        evidence = text(cap)
        if paragraph is not None:
            evidence += "\n" + paras[paragraph]
        anchors.append(
            {
                "figure": fig.get("id"),
                "paragraph": paragraph,
                "caption": text(cap),
                "anchor_sha256": sha(evidence.encode()),
            }
        )
    result = {
        "status": "unreviewed",
        "url": url,
        "sha256": digest,
        "figures": anchors,
        "paragraphs": paras,
    }
    path = ROOT / "build" / (pmc + ".json")
    path.parent.mkdir(exist_ok=True)
    path.write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf8"
    )
    print(len(anchors), "figures for review", path)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["verify", "cached", "discover", "inspect"])
    parser.add_argument("--pmc")
    parser.add_argument("--paragraph", type=int)
    parser.add_argument("--limit", type=int, default=25)
    parser.add_argument("--query", default=QUERY)
    args = parser.parse_args()
    if args.command == "discover":
        discover(args.limit, args.query)
    elif args.command == "inspect":
        inspect_source(args.pmc, args.paragraph)
    else:
        verify(args.command == "cached")
