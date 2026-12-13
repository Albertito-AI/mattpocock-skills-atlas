import unittest

from domain import analyse, EXAMPLE


class InvocationTests(unittest.TestCase):
    def test_human_only_cannot_be_called(self):
        self.assertEqual(analyse(EXAMPLE)["issues"],
                         [{"skill_number": 1, "call_number": 1, "reason": "human_only"}])

    def test_mixed_flags_and_missing_records(self):
        result = analyse({"skills": [
            {"name": "a", "allow_implicit_invocation": False, "calls": []},
            {"name": "b", "calls": ["a", "c"]},
        ]})
        self.assertEqual(result["modes"]["a"], "inconsistent_flags")
        self.assertEqual(result["issues"][-1]["reason"], "outside_inventory")

    def test_cycle_and_ambiguous_names(self):
        a = {"name": "a", "calls": ["b"]}
        b = {"name": "b", "calls": ["a"]}
        self.assertEqual(set(analyse({"skills": [a, b]})["one_possible_cycle"]), {"a", "b"})
        result = analyse({"skills": [a, b, b]})
        self.assertEqual(result["modes"]["b"], "ambiguous_name")
        self.assertFalse(result["one_possible_cycle"])

    def test_human_can_call_model(self):
        human = {**EXAMPLE["skills"][1], "calls": ["check"]}
        self.assertFalse(analyse({"skills": [human, {"name": "check", "calls": []}]})["issues"])
