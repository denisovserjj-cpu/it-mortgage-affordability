import unittest

from scripts.analysis import financing


class MortgageTest(unittest.TestCase):
    def test_cap_requires_extra_cash(self):
        result = financing(15_000_000, 6, 9_000_000)
        self.assertEqual(result["deposit"], 6_000_000)
        self.assertEqual(result["loan"], 9_000_000)
        self.assertAlmostEqual(result["payment"], 64_478.80, delta=0.05)
        self.assertAlmostEqual(result["income"], 214_929.35, delta=0.1)

    def test_market_uses_scenario_deposit(self):
        result = financing(10_000_000, 0, None)
        self.assertEqual(result["deposit"], 2_000_000)
        self.assertAlmostEqual(result["payment"], 8_000_000 / 240)
