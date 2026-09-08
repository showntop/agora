import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from cohunt.card import build_card, render_card
from cohunt.cli import MISSING_SAMPLES, main
from cohunt.loader import load_idea, load_samples


class CohuntTests(unittest.TestCase):
    def test_empty_samples_exits_1(self) -> None:
        with tempfile.TemporaryDirectory() as empty:
            code = main(["cohunt.py", str(ROOT / "idea.md"), empty])
        self.assertEqual(code, 1)

    def test_empty_samples_message(self) -> None:
        with tempfile.TemporaryDirectory() as empty:
            from io import StringIO
            import contextlib

            buf = StringIO()
            with contextlib.redirect_stdout(buf):
                main(["cohunt.py", str(ROOT / "idea.md"), empty])
        self.assertEqual(buf.getvalue().strip(), MISSING_SAMPLES)

    def test_s3_goes_to_unknown_not_fact(self) -> None:
        samples = load_samples(ROOT / "samples")
        card = build_card(load_idea(ROOT / "idea.md"), samples)
        unknown_ids = {s.id for s in card.unknowns}
        fact_ids = {s.id for s in card.facts}
        self.assertIn("S3", unknown_ids)
        self.assertNotIn("S3", fact_ids)

    def test_card_keeps_source_ids(self) -> None:
        samples = load_samples(ROOT / "samples")
        text = render_card(build_card(load_idea(ROOT / "idea.md"), samples))
        self.assertIn("[S1]", text)
        self.assertIn("[S2]", text)
        self.assertIn("[S3]", text)
        self.assertIn("不宣布值得做", text)


if __name__ == "__main__":
    unittest.main()
