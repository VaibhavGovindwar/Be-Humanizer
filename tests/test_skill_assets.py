import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "be-humanizer" / "SKILL.md"
REFERENCE = ROOT / "skills" / "be-humanizer" / "references" / "wikipedia_patterns.md"
CASES = ROOT / "tests" / "cases.json"


class SkillAssetTests(unittest.TestCase):
    def test_skill_exists_and_has_frontmatter(self):
        self.assertTrue(SKILL.is_file(), "SKILL.md is missing")
        content = SKILL.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"), "YAML frontmatter must start the file")
        self.assertIn("\nname: be-humanizer\n", content)
        self.assertRegex(content, r"(?m)^description: .+")
        self.assertIn("## Invocation", content)

    def test_referenced_pattern_catalog_exists(self):
        self.assertTrue(REFERENCE.is_file(), "Pattern reference is missing")
        content = REFERENCE.read_text(encoding="utf-8")
        self.assertIn("Caveat", content)
        self.assertIn("not a ban on words", content)

    def test_behavioral_cases_are_balanced_and_well_formed(self):
        cases = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases), 8)
        ids = [case["id"] for case in cases]
        self.assertEqual(len(ids), len(set(ids)), "Case IDs must be unique")
        groups = {case["group"] for case in cases}
        self.assertIn("ai_pattern_cluster", groups)
        self.assertIn("natural_control", groups)
        for case in cases:
            for field in ("id", "group", "input", "expected_behavior", "rationale"):
                self.assertTrue(case.get(field), f"{case.get('id')} missing {field}")
            self.assertGreater(len(case["input"]), 20)

    def test_skill_warns_against_detector_guarantees(self):
        content = SKILL.read_text(encoding="utf-8").lower()
        self.assertTrue(
            "detector" in content and ("guarantee" in content or "evade" in content),
            "Skill should avoid promising detector outcomes",
        )


if __name__ == "__main__":
    unittest.main()
