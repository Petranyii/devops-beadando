import unittest
from app import calculate

class CalculationTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(calculate('10000','20'), {'total':'8000.00','saving':'2000.00'})
    def test_zero_discount(self):
        self.assertEqual(calculate('5000','0')['total'],'5000.00')
    def test_full_discount(self):
        self.assertEqual(calculate('5000','100')['total'],'0.00')
    def test_rounding(self):
        self.assertEqual(calculate('99.99','10')['saving'],'10.00')
    def test_invalid(self):
        for p,d in [('100','101'),('-1','20'),('abc','10'),('100','-1'),('NaN','10'),('100','Infinity')]:
            with self.subTest(p=p,d=d), self.assertRaises(ValueError):
                calculate(p,d)
