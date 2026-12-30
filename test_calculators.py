import unittest
from parking_calculator import calculate_parking
from space_calculator import calculate_space

class CalculatorTests(unittest.TestCase):
    def test_parking_double_row(self):
        self.assertEqual(calculate_parking(25,16)['spaces'],20)
    def test_parking_single_row(self):
        self.assertEqual(calculate_parking(25,11)['spaces'],10)
    def test_parking_small_site(self):
        self.assertEqual(calculate_parking(25,5)['spaces'],0)
    def test_invalid_parking(self):
        with self.assertRaises(ValueError):
            calculate_parking(-1,16)
    def test_space(self):
        result=calculate_space(20,15,2,25)
        self.assertEqual(result['Estimated capacity'],112)
        self.assertEqual(result['Usable area (m2)'],225)
    def test_invalid_space(self):
        with self.assertRaises(ValueError):
            calculate_space(20,15,0,25)

if __name__ == '__main__':
    unittest.main()
