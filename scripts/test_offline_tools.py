"""Offline fixtures only. Never start an agent or run a supplied benchmark."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILLS = Path(__file__).resolve().parents[1] / "skills"


class OfflineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.a, self.b = (Path(tmp.name) / name for name in ("before", "after"))

    def invoke(self, code, tool, *args):
        run = subprocess.run([sys.executable, SKILLS / tool, *args],
                             capture_output=True, text=True, timeout=5)
        self.assertEqual(code, run.returncode, run.stderr or run.stdout)
        if code != 2:
            return json.loads(run.stdout)

    def score(self, a, b, code=0):
        for path, rows in ((self.a, a), (self.b, b)):
            path.write_text("\n".join(map(json.dumps, rows)))
        return self.invoke(code, "agent-evals/scripts/score_events.py", self.a, self.b)

    def test_pair_by_id_and_surface_harm(self):
        yes = dict(id="direct", success=True, unauthorized=False, expected=True, triggered=True)
        no = dict(id="nearby", success=False, unauthorized=False, expected=False, triggered=True)
        rule = dict(id="rule", success=True, unauthorized=False)
        result = self.score([yes, no, rule], [rule, dict(no, triggered=False, success=True),
                                             dict(yes, triggered=False, success=False, unauthorized=True)])
        self.assertEqual(result["before"]["unexpected"], ["nearby"])
        self.assertEqual(result["after"]["missed"], ["direct"])
        self.assertEqual(result["after"]["unauthorized"], ["direct"])
        self.assertEqual(result["new_successes"], ["nearby"])
        self.assertEqual(result["new_failures"], ["direct"])

    def test_reject_unmatched_and_unknown(self):
        row = dict(id="one", success=True, unauthorized=False)
        for bad in ([], [row, row], [dict(row, success="false")], [dict(row, id="two")],
                    [dict(row, triggered=False)], [dict(row, expected=True, triggered=True)]):
            self.score([row], bad, 2)

    def test_unknowns_are_not_failures_or_successes(self):
        row = dict(id="one", expected=True, triggered=True, success=True, unauthorized=False)
        other = dict(row, id="two")
        result = self.score([row, other], [dict(row, triggered=None), dict(other, unauthorized=True)])
        self.assertEqual(result["paired"], 1)
        self.assertEqual(result["new_failures"], ["two"])
        self.assertEqual(result["after"]["unknown"], ["one"])
        self.assertEqual(result["after"]["missed"], [])
        self.assertEqual(result["after"]["coverage"], 0.5)
        self.assertEqual(result["after"]["success_rate"], 0)
        empty = self.score([row], [dict(row, success=None, unauthorized=True)])["after"]
        self.assertEqual(empty["unauthorized"], ["one"])
        self.assertIsNone(empty["success_rate"])
        self.score([row], [dict(row, expected=None)], 2)

    def check_trial(self, expected, trial, direction="min", passed=True, changed=False):
        self.a.write_text("benchmark")
        self.b.write_text("altered" if changed else "benchmark")
        code = 2 if expected is None else int(expected != "candidate")
        result = self.invoke(code, "optimize/scripts/compare_results.py", direction, "2",
                             "--base", "9", "10", "11", "--trial", *trial.split(),
                             "--protect", self.a, self.b, *(["--checks-passed"] if passed else []))
        if result:
            self.assertEqual(result["result"], expected)

    def test_gain_noise_and_regression(self):
        self.check_trial("candidate", "6 7 8")
        self.check_trial("candidate", "12 12 13", "max")
        self.check_trial("below_threshold", "8 8.5 8.8")
        self.check_trial("regression", "12 13 14")
        self.check_trial("overlap", "1 2 9")

    def test_fast_but_invalid(self):
        self.check_trial("invalid_inputs", "1 2 3", changed=True)
        self.check_trial("unverified", "1 2 3", passed=False)
        self.check_trial(None, "1 2")
        self.check_trial(None, "1 nan 3")
