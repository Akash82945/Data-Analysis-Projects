"""Regression checks for the committed practice dataset and dashboard files."""
import sys
from pathlib import Path
import tempfile
import unittest

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from dashboard import load_data, compute_metrics, render_dashboards


class DashboardTest(unittest.TestCase):
    def test_baseline_metrics(self):
        m = compute_metrics(load_data())
        self.assertEqual(m["orders"], 50)
        self.assertEqual(m["priced"], 45)
        self.assertEqual(m["customers"], 10)
        self.assertEqual(m["units"], 128)
        self.assertAlmostEqual(m["revenue"], 591156.20, places=2)
        self.assertAlmostEqual(m["aov"], 591156.20 / 45, places=2)
        self.assertAlmostEqual(m["category"].sum(), m["revenue"], places=2)
        self.assertAlmostEqual(m["monthly"].sum(), m["revenue"], places=2)
        self.assertAlmostEqual(m["locations"].sum(), m["revenue"], places=2)
        self.assertEqual(m["payment"].sum(), m["orders"])
        self.assertEqual(m["quantity"].sum(), m["units"])

    def test_dashboard_exports(self):
        with tempfile.TemporaryDirectory() as folder:
            render_dashboards(output_dir=folder)
            for filename in ("DashBoard.png", "DashBoard_Charts.png"):
                with Image.open(Path(folder) / filename) as img:
                    self.assertEqual(img.format, "PNG")
                    self.assertEqual(img.size, (1920, 1140))
                    img.verify()


if __name__ == "__main__":
    unittest.main()
