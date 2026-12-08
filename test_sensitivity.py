import unittest
from decimal import Decimal as D
from sensitivity import Inputs

def model(**changes):
    return Inputs(**dict(dict(revenue=D(60),baseline_cost=D(22),return_cost=D(7),
        target_cpa=D(27),reserve=D(5),orders=100),**changes))
class TestSensitivity(unittest.TestCase):
    def test_synthetic(self):
        self.assertEqual(model().row(20)["Break-even CPA"],D("24.60"))
        self.assertEqual(model().row(20)["Projected contribution"],D("-240.00"))
    def test_threshold(self):
        self.assertEqual(model().boundary(), D(6)/D(67))
        self.assertTrue(model().row(8)["Meets reserve"])
        self.assertFalse(model().row(9)["Meets reserve"])
    def test_zero_returns(self):
        self.assertEqual(model().row(0)["CPA ceiling with reserve"], D(33))
    def test_full_returns(self):
        self.assertEqual(model().row(100)["Break-even CPA"],D(-29))
    def test_unviable_plan(self):
        self.assertIsNone(model(target_cpa=D(34)).boundary())
    def test_exact_threshold(self):
        self.assertEqual(model(target_cpa=D(33)).boundary(),D(0))
        self.assertTrue(model(target_cpa=D(33)).row(0)["Meets reserve"])
    def test_invalid(self):
        with self.assertRaises(ValueError): model(revenue=D(0))
        with self.assertRaises(ValueError): model(return_cost=D("NaN"))
        with self.assertRaises(ValueError): model().row(101)
        with self.assertRaises(ValueError): model(orders=0)
if __name__ == '__main__':
    unittest.main()
