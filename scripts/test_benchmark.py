import json
import tempfile
import unittest
from pathlib import Path
from benchmark import RUBRIC, cases, context_cases, fails, score


class BenchmarkTest(unittest.TestCase):
    def test_dataset_partitions(self):
        data = cases()
        self.assertEqual(len(data), 560)
        self.assertEqual({k for k,v in data.items() if v["split"] == "lintas"},
                         {k for k in data if k.startswith("lintas-")})
        self.assertEqual(sum(v["split"] == "test" for v in data.values()), 60)
        self.assertEqual(sum(v["split"] == "dev" for v in data.values()), 180)
        for case in data.values():
            self.assertTrue(case["goal"].strip() and case["prompt"].strip())

    def test_context_pairs(self):
        data = cases()
        groups = "x fb th layar nada ubah dialog arti bahasa ulas balas kata ramai slop instruksi".split()
        for group in groups:
            keys = [k for k in data if k.startswith(f"konteks-{group}-") and k.endswith("-a")]
            self.assertEqual(len(keys), 10, group)
            for key in keys:
                a, b = data[key], data[key[:-1] + "b"]
                self.assertEqual((a["split"], b["split"]), ("konteks", "konteks"))
                for field in ("prompt", "goal"):
                    self.assertNotEqual(a[field].strip(), b[field].strip())
                for case in (a, b):
                    self.assertNotIn("{}", case["prompt"])
                    self.assertEqual(case["prompt"].count("`") % 2, 0)

    def test_invalid_context(self):
        valid = "x-uji|Balas {}|a|satu|b|dua"
        for bad in [valid, valid.replace("{}", ""), valid.replace("|b|", "|a|"),
                    valid.replace("dua", "satu"), valid[:-3], "x-uji|{}"]:
            with self.assertRaisesRegex(ValueError, "konteks.txt:2"):
                list(context_cases([valid, bad]))

    def test_limits(self):
        c = cases()["ng-002-chat"]
        self.assertFalse(fails(c, "Sip bro"))
        self.assertTrue(fails(c, ""))
        self.assertTrue(fails(c, "Sip bro. Ada lagi yang bisa gw bantu?"))

    def test_exact_lengths(self):
        data = cases()
        for key, count in (("panjang-a", 12), ("panjang-b", 20), ("artikel-a", 100), ("artikel-b", 300)):
            case = data["konteks-instruksi-" + key]
            self.assertIn(f"tepat {count} kata", case["prompt"])
            for n in (count - 1, count, count + 1):
                self.assertEqual(bool(fails(case, "kata\n" * n)), n != count)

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
