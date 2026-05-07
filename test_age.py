import unittest
from age_check import check_age

class TestAge(unittest.TestCase):
    def test_under_18(self):
        self.assertEqual(check_age(17), "未成年")

    def test_18(self):
        self.assertEqual(check_age(18), "成年")

    def test_between_18_60(self):
        self.assertEqual(check_age(30), "成年")

    def test_60(self):
        self.assertEqual(check_age(60), "成年")

    def test_over_60(self):
        self.assertEqual(check_age(61), "老年")

if __name__ == '__main__':
    unittest.main()