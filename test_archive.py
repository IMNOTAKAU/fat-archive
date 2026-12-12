import json
import shutil
import tempfile
import unittest
from pathlib import Path

import archive
import sources


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name)
        self.db = archive.connect(self.tmp / "index.sqlite")
        self.addCleanup(self.db.close)

    def test_search_and_cutoff(self):
        rows = archive.search(self.db, "nuclear", through=2024)
        self.assertTrue(rows)
        self.assertTrue(all(r["year"] <= 2024 for r in rows))
        with self.assertRaises(ValueError):
            archive.trace(self.db, "dixon-time", 2024)
        a = archive.trace(self.db, "cooper-averages", 2024)
        self.assertFalse(a["connections"])
        self.assertTrue(archive.trace(self.db, "cooper-averages")["connections"])

    def test_units_are_distinct(self):
        hits = archive.search(self.db, cohort="allen-dixon")
        self.assertEqual(
            {r["source"] for r in hits}, {"pmc12221235", "FAT-000004", "FAT-000005"}
        )
        self.assertEqual(len(archive.search(self.db, kind="reported")), 13)
        self.assertEqual(len(archive.search(self.db, kind="model")), 2)
        self.assertEqual(len(archive.search(self.db, kind="checked")), 56)
        self.assertEqual(len(archive.search(self.db, kind="composite")), 13)

    def test_why_unresolved(self):
        for key, reason in [
            ("FAT-000004/grandmother-both", "insufficient-history"),
            ("FAT-000006/plasma-membrane", "missing-measurement"),
            ("FAT-000007/median-1h", "uncertainty"),
            ("pennacchio-clock", "measurement-resolution"),
        ]:
            test = archive.trace(self.db, key)["test"]
            self.assertEqual(test["diagnostic"], reason)
            self.assertEqual(test["outcome"], "inconclusive")
        details = archive.trace(self.db, "FAT-000009/proxy-both")
        self.assertEqual(
            sum(e["relation"] == "requires" for e in details["connections"]), 2
        )
        self.assertEqual(
            sum(e["relation"] == "same-data" for e in details["connections"]), 2
        )

    def test_proposals_have_evidence(self):
        ready = archive.proposal_list(self.db, True)
        self.assertTrue(ready)
        self.assertTrue(all(q["status"] == "ready" and q["evidence"] for q in ready))
        self.assertNotIn("geometry", {q["id"] for q in archive.proposal_list(self.db)})
        self.assertTrue(all(archive.backtest()["decisions"].values()))

    def test_refuses_changed_report_and_missing_link(self):
        root = self.tmp / "data"
        shutil.copytree(archive.DATA, root)
        p = root / "FAT-000009.json"
        s = p.read_text(encoding="utf8")
        p.write_text(s.replace('"supported"', '"contradicted"'), encoding="utf8")
        with self.assertRaisesRegex(ValueError, "changed Atlas"):
            archive.collect(root)
        p.write_text(s, encoding="utf8")
        links = archive.read("connections", root)
        links[0]["to"] = "nowhere"
        (root / "connections.json").write_text(json.dumps(links), encoding="utf8")
        with self.assertRaisesRegex(ValueError, "dangling"):
            archive.collect(root)

    def test_discovery_is_not_evidence(self):
        payload = {
            "resultList": {
                "result": [
                    {"pmid": "30115907"},
                    {"doi": "10.fake/2", "title": "Correction withdrawn"},
                    {"doi": "10.FAKE/2", "title": "Duplicate"},
                ]
            }
        }
        hits = list(sources.candidates(payload))
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["status"], "check notice")
        self.assertFalse(archive.search(self.db, "withdrawn"))

    def test_cached_source_drift_rejected(self):
        with self.assertRaisesRegex(ValueError, "changed source"):
            sources.verify_paper(
                "pmc524481", archive.read("papers")["pmc524481"], b"new version", []
            )

    def test_manifest_and_export(self):
        archive.export(self.db, self.tmp)
        records = [
            json.loads(s)
            for s in (self.tmp / "records.jsonl")
            .read_text(encoding="utf8")
            .splitlines()
        ]
        self.assertEqual({x["id"] for x in records}, set(archive.collect()[0]))
        self.assertEqual(
            archive.render_catalog(self.db),
            (archive.ROOT / "CATALOG.md").read_text(encoding="utf8"),
        )
