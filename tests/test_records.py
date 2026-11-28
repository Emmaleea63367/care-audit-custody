"""核对各资料源约定的基础引用和编码。"""
import hashlib
import json
import unittest

from peer import ROOT, load_fixture


class SourceContractTest(unittest.TestCase):
    def setUp(self):
        self.events = load_fixture(ROOT / "data" / "exchange.json")["events"]

    def stream(self, name):
        return [record["body"] for record in self.events if record["stream"] == name]

    def test_segment_envelopes(self):
        segments = self.stream("segments")
        keyed = {r["digest"]: r for r in segments}
        for row in segments:
            self.assertEqual(hashlib.sha256(bytes.fromhex(row["raw_hex"])).hexdigest(), row["digest"])
            if row["previous"] is not None:
                prev = keyed[row["previous"]]
                self.assertEqual((prev["host"],prev["boot"],prev["end"]+1),
                                 (row["host"],row["boot"],row["begin"]))
        self.assertTrue(all(w["head"] in keyed for w in self.stream("witness")))
