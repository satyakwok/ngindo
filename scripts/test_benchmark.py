import json
import tempfile
import unittest
from pathlib import Path
from benchmark import RUBRIC, cases, fails, score


class BenchmarkTest(unittest.TestCase):
    def test_dataset_partitions(self):
        data = cases()
        self.assertEqual(len(data), 260)
        self.assertEqual({k for k,v in data.items() if v["split"] == "lintas"},
                         {k for k in data if k.startswith("lintas-")})
        self.assertEqual(sum(v["split"] == "test" for v in data.values()), 60)
        self.assertEqual(sum(v["split"] == "dev" for v in data.values()), 180)
        for case in data.values():
            self.assertTrue(case["goal"].strip() and case["prompt"].strip())

    def test_limits(self):
        c = cases()["ng-002-chat"]
        self.assertFalse(fails(c, "Sip bro"))
        self.assertTrue(fails(c, ""))
        self.assertTrue(fails(c, "Sip bro. Ada lagi yang bisa gw bantu?"))

    def test_all_literals(self):
        for case in cases().values():
            for literal in case["literals"]:
                self.assertIn("missing " + literal, fails(case, "Hilang"))
                self.assertNotIn("missing " + literal, fails(case, case["prompt"]))

    def test_numeric(self):
        c = dict(literals=["20"], goal="")
        for output in ("200", "120", "20,5", "1.20", "20MB"):
            self.assertTrue(fails(c, output))
        self.assertFalse(fails(c, "Paling banyak 20."))

    def test_results(self):
        key = "ng-002-chat"
        selected = {key: cases()[key]}
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "results"
            p.write_text("")
            self.assertEqual(score(p, selected), 1)
            row = dict(id=key, output="Sip", ratings=dict.fromkeys(RUBRIC, 5), critical=True)
            p.write_text(json.dumps(row))
            self.assertEqual(score(p, selected), 1)
            row["critical"] = False
            p.write_text(json.dumps(row))
            self.assertEqual(score(p, selected), 0)
            p.write_text((json.dumps(row)+"\n")*2)
            with self.assertRaises(ValueError):
                score(p, selected)


if __name__ == "__main__":
    unittest.main()
