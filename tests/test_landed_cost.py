import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from landed_cost import calculate_landed_cost  # noqa: E402


class TestLandedCost(unittest.TestCase):
    def test_cif_duty_vat_and_per_unit(self):
        res = calculate_landed_cost(
            fob=10000.0,
            units=500,
            freight=1200.0,
            insurance=100.0,
            duty_pct=5.0,
            vat_pct=20.0,
            broker=400.0,
        )
        # CIF = 11300; Duty = 565; VAT = (11300 + 565) * 0.20 = 2373
        # Total = 11300 + 565 + 2373 + 400 = 14638; Per unit = 29.276
        self.assertAlmostEqual(res["cif"], 11300.0, places=2)
        self.assertAlmostEqual(res["duty"], 565.0, places=2)
        self.assertAlmostEqual(res["vat"], 2373.0, places=2)
        self.assertAlmostEqual(res["total_landed"], 14638.0, places=2)
        self.assertAlmostEqual(res["per_unit"], 29.276, places=4)
        self.assertIsNone(res["gross_margin_pct"])

    def test_air_chargeable_weight_volumetric_vs_actual(self):
        vol_heavy = calculate_landed_cost(fob=5000, units=100, cbm=6.4, weight_kg=890)
        # 6.4 * 167 = 1068.8 > 890
        self.assertAlmostEqual(vol_heavy["volumetric_kg"], 1068.8, places=2)
        self.assertAlmostEqual(vol_heavy["chargeable_kg"], 1068.8, places=2)

        actual_heavy = calculate_landed_cost(fob=5000, units=100, cbm=2.0, weight_kg=500)
        # 2.0 * 167 = 334 < 500
        self.assertAlmostEqual(actual_heavy["chargeable_kg"], 500.0, places=2)

    def test_gross_margin_calculation(self):
        res = calculate_landed_cost(
            fob=18500,
            units=1000,
            freight=1450,
            insurance=120,
            duty_pct=6.5,
            vat_pct=0.0,
            broker=380,
            sell_price=49.0,
        )
        # CIF = 20070; Duty = 1304.55; Total = 21754.55; Per unit = 21.75455
        self.assertAlmostEqual(res["total_landed"], 21754.55, places=2)
        self.assertAlmostEqual(res["per_unit"], 21.75455, places=4)
        expected_margin = ((49.0 - 21.75455) / 49.0) * 100.0
        self.assertAlmostEqual(res["gross_margin_pct"], expected_margin, places=3)

    def test_zero_units_guard(self):
        res = calculate_landed_cost(fob=1000.0, units=0)
        self.assertAlmostEqual(res["per_unit"], 1000.0, places=2)

    def test_cli_readme_example(self):
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "landed_cost.py"),
                "--fob",
                "18500",
                "--units",
                "1000",
                "--freight",
                "1450",
                "--insurance",
                "120",
                "--duty-pct",
                "6.5",
                "--vat-pct",
                "0",
                "--broker",
                "380",
                "--cbm",
                "6.4",
                "--weight-kg",
                "890",
                "--sell-price",
                "49.00",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("CIF Value:          $20,070.00", proc.stdout)
        self.assertIn("Total Landed Cost:  $21,754.55", proc.stdout)
        self.assertIn("Air Chargeable Wt:  1,068.8 kg", proc.stdout)
        self.assertIn("Gross Margin @ $49.00: 55.6%", proc.stdout)


if __name__ == "__main__":
    unittest.main()
