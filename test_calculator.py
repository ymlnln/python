import unittest
from calculator import add, is_positive, sqrt, NegativeNumberError

# 测试类
class TestCalculator(unittest.TestCase):

    # 测试1：assertEqual 测试add函数，3条用例
    def test_add(self):
        self.assertEqual(add(1, 2), 3)      # 普通加法
        self.assertEqual(add(-1, 1), 0)     # 负数加法
        self.assertEqual(add(0, 5), 5)      # 零加法

    # 测试2：assertTrue测试is_positive
    def test_is_positive(self):
        self.assertTrue(is_positive(5))     # 正数返回True
        self.assertFalse(is_positive(-3))   # 负数返回False
        self.assertFalse(is_positive(0))    # 0返回False

    # 测试3：assertAlmostEqual 测试sqrt
    def test_sqrt(self):
        self.assertAlmostEqual(sqrt(4), 2.0)
        self.assertAlmostEqual(sqrt(2), 1.414, places=3)

    # 测试4：assertRaises 测试负数抛异常
    def test_sqrt_negative(self):
        with self.assertRaises(NegativeNumberError):
            sqrt(-1)

if __name__ == '__main__':
    unittest.main()