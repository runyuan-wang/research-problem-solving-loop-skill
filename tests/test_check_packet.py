from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("check_packet", ROOT / "scripts" / "check_packet.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def filled_packet() -> str:
    blocks = []
    for heading in MODULE.REQUIRED_HEADINGS:
        blocks.extend([heading, "", f"已完成：{heading} 的可核验内容。", ""])
    return "\n".join(blocks)


class CheckPacketTests(unittest.TestCase):
    def validate_text(self, text: str):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "packet.md"
            path.write_text(text, encoding="utf-8")
            return MODULE.validate(path)

    def test_filled_packet_passes(self):
        result = self.validate_text(filled_packet())
        self.assertTrue(result["ok"], result)

    def test_missing_heading_fails(self):
        text = filled_packet().replace("## Objective\n", "", 1)
        result = self.validate_text(text)
        self.assertFalse(result["ok"])
        self.assertIn("## Objective", result["missing"])

    def test_unresolved_marker_fails(self):
        text = filled_packet().replace("已完成：## Baseline 的可核验内容。", "待填写：基线。")
        result = self.validate_text(text)
        self.assertFalse(result["ok"])
        self.assertIn("## Baseline", result["unresolved"])


if __name__ == "__main__":
    unittest.main()
