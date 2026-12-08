from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "audit_edit_map.py"
SPEC = importlib.util.spec_from_file_location("audit_edit_map", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def base_row(**overrides: str) -> dict[str, str]:
    row = {
        "scene": "demo",
        "start": "0.00",
        "end": "3.00",
        "coverage": "official-demo",
        "presenter_mode": "hidden",
        "pip_anchor": "",
        "pip_x": "",
        "pip_y": "",
        "pip_motion": "na",
        "protected_regions": "primary UI center; captions bottom",
        "transition_note": "cut after result settles",
        "source_key": "official-demo.mp4",
        "source_in": "1.00",
        "source_out": "4.00",
        "action_complete": "yes",
        "reuse_reason": "",
        "overlay_end": "2.94",
    }
    row.update(overrides)
    return row


class EditMapAuditTests(unittest.TestCase):
    def test_accepts_complete_unique_evidence_sequence(self) -> None:
        rows = [
            base_row(),
            base_row(
                scene="next",
                start="3.00",
                end="6.00",
                source_key="second-demo.mp4",
                source_in="0.00",
                source_out="3.00",
                overlay_end="5.94",
            ),
        ]
        errors, warnings = MODULE.audit_rows(rows)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_rejects_evidence_cut_before_action_finishes(self) -> None:
        errors, _ = MODULE.audit_rows([base_row(action_complete="no")])
        self.assertTrue(any("action" in issue.lower() for issue in errors))

    def test_rejects_duplicate_source_range_without_reason(self) -> None:
        rows = [
            base_row(),
            base_row(scene="repeat", start="3.00", end="6.00", overlay_end="5.94"),
        ]
        errors, _ = MODULE.audit_rows(rows)
        self.assertTrue(any("source range" in issue.lower() for issue in errors))

    def test_rejects_frozen_portrait_used_as_speaking_pip(self) -> None:
        row = base_row(
            presenter_mode="pip",
            pip_anchor="top-left",
            pip_x="58",
            pip_y="56",
            pip_motion="frozen",
        )
        errors, _ = MODULE.audit_rows([row])
        self.assertTrue(any("frozen" in issue.lower() for issue in errors))

    def test_rejects_overlay_that_survives_to_media_boundary(self) -> None:
        errors, _ = MODULE.audit_rows([base_row(overlay_end="3.00")])
        self.assertTrue(any("overlay" in issue.lower() for issue in errors))


if __name__ == "__main__":
    unittest.main()
