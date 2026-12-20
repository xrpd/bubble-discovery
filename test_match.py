import json
from pathlib import Path
import tempfile
import unittest
from match import compare, date, read

HERE = Path(__file__).parent / "examples"
DAY = date("2026-12-20")


class Trials(unittest.TestCase):
    def setUp(self):
        self.a, self.b, self.c = [read(HERE / (name + ".json"))
                                  for name in ("search", "voting", "theory")]

    def test_direction_and_topic_decoy(self):
        found = compare([self.c, self.b, self.a], DAY)
        self.assertEqual([r[:3] for r in found], [("search", "voting", "finite-search")])

    def test_expiry_and_opt_out(self):
        for change in ({"expires": "2026-12-20"}, {"listing": "off"}):
            self.assertEqual(compare([self.a, dict(self.b, **change)], DAY), [])
            self.assertEqual(compare([dict(self.a, **change), self.b], DAY), [])

    def test_direct(self):
        self.b["listing"] = "direct"
        self.assertEqual(len(compare([self.a, self.b], DAY, public_only=False)), 1)
        self.assertEqual(compare([self.a, self.b], DAY), [])
        self.assertEqual(compare([self.a, self.b], DAY, public_only=True), [])

    def test_no_self_match_or_collisions(self):
        self.a["offers"] = self.b["offers"]
        self.assertFalse(compare([self.a], DAY))
        with self.assertRaises(ValueError):
            compare([self.a, self.a], DAY)

    def test_known_miss(self):
        self.b["offers"][0]["tag"] = "enumeration"
        self.assertFalse(compare([self.a, self.b], DAY))

    def test_known_false_positive(self):
        self.b["offers"][0]["text"] = "I can only enumerate unlabelled trees."
        self.assertEqual(len(compare([self.a, self.b], DAY)), 1)

    def test_bad_files(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "card.json"
            raw = json.dumps(self.a)
            for bad in [raw + " "*8193, '{"id":"other",' + raw[1:], "[]",
                        json.dumps(dict(self.a, version=True)),
                        json.dumps(dict(self.a, listing="unknown")),
                        json.dumps(dict(self.a, command="extra field")),
                        json.dumps(dict(self.a, expires="2026-02-30")),
                        json.dumps(dict(self.a, contact="two\nlines")),
                        json.dumps(dict(self.a, asks=[{}]))]:
                f.write_text(bad, encoding="utf-8")
                with self.assertRaises(ValueError):
                    read(f)

    def test_public_template_inactive(self):
        template = read(HERE.parent / "research.example.json")
        self.assertEqual(template["listing"], "off")
        self.assertFalse(compare([self.a, template], DAY, public_only=False))

    def test_order_and_duplicate_statements(self):
        baseline = compare([self.a, self.b], DAY)
        self.a["asks"] *= 2
        self.b["offers"] *= 2
        self.assertEqual(compare([self.b, self.a], DAY), baseline)

    def test_expired_id_collision_is_harmless(self):
        past = dict(self.b, expires="2026-12-19")
        self.assertEqual(compare([self.a, self.b, past], DAY), compare([self.a, self.b], DAY))

    def test_byte_limit_and_strict_fields(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "research.json"
            raw = json.dumps(self.a).encode()
            f.write_bytes(raw.ljust(8192))
            self.assertEqual(read(f), self.a)
            for data in [raw.ljust(8193), b"\\xff", raw.replace(b'"tag":', b'"tag":"x","tag":'),
                         json.dumps(dict(self.a, name=" ")).encode(),
                         json.dumps(dict(self.a, contact="a"*241)).encode(),
                         json.dumps(dict(self.a, id="bad-id\\n")).encode(),
                         json.dumps(dict(self.a, asks=[], offers=[])).encode(),
                         json.dumps(dict(self.a, offers=self.a["offers"]*4)).encode()]:
                f.write_bytes(data)
                with self.assertRaises(ValueError):
                    read(f)

    def test_command_line_consent(self):
        import subprocess
        import sys
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "direct.json"
            f.write_text(json.dumps(dict(self.b, listing="direct")), encoding="utf-8")
            cmd = [sys.executable, "-B", str(HERE.parent / "match.py"),
                   DAY.isoformat(), str(HERE / "search.json"), str(f)]
            self.assertNotIn("voting", subprocess.check_output(cmd, text=True))
            self.assertIn("voting", subprocess.check_output(cmd + ["--include-direct"], text=True))
