from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]
SKILL_AND_REFERENCES = [ROOT / "SKILL.md", *sorted((ROOT / "references").glob("*.md"))]


class SkillContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.text = "\n".join(
            path.read_text(encoding="utf-8") for path in SKILL_AND_REFERENCES
        ).lower()

    def test_real_rework_failures_remain_addressed(self) -> None:
        required_behaviors = {
            "real UI/demo replaces fabricated substitute UI": (
                "fabricated substitute ui",
                "real interface",
            ),
            "action finishes before cut": ("cut mid-action", "action completion"),
            "unrelated source reuse is blocked": ("unrelated claim", "source reuse"),
            "single continuous narration master": (
                "continuous master narration",
                "single narration master",
            ),
            "event-driven SFX cannot mask speech": ("event-driven sfx", "mask speech"),
            "layout changes when reframing destroys legibility": (
                "change the canvas",
                "reframing destroys legibility",
            ),
            "overlays clear before media boundaries": (
                "0.04 seconds before",
                "overlay boundary",
            ),
            "preview approval precedes final render": (
                "preview approval",
                "before final render",
            ),
            "silent/audio-only/normal reviews": (
                "audio-only pass",
                "silent picture pass",
            ),
            "speaking PIP cannot be frozen": ("frozen portrait", "speaking-motion"),
        }
        missing = [
            name
            for name, alternatives in required_behaviors.items()
            if not any(phrase in self.text for phrase in alternatives)
        ]
        self.assertEqual(missing, [])

    def test_relative_markdown_links_resolve(self) -> None:
        missing: list[str] = []
        for path in SKILL_AND_REFERENCES:
            source = path.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", source):
                clean = target.split("#", 1)[0]
                if not clean or "://" in clean:
                    continue
                if not (path.parent / clean).resolve().exists():
                    missing.append(f"{path.name}: {target}")
        self.assertEqual(missing, [])

    def test_heavy_references_have_contents(self) -> None:
        missing_contents = []
        for path in (ROOT / "references").glob("*.md"):
            text = path.read_text(encoding="utf-8")
            if len(text.splitlines()) > 100 and "## Contents" not in text:
                missing_contents.append(path.name)
        self.assertEqual(missing_contents, [])

    def test_main_skill_stays_progressive(self) -> None:
        line_count = len((ROOT / "SKILL.md").read_text(encoding="utf-8").splitlines())
        self.assertLess(line_count, 500)


if __name__ == "__main__":
    unittest.main()
