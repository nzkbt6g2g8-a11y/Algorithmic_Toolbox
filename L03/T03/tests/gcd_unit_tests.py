import unittest
from L03.T03.gcd import gcd, gcd_naive


class TestGCD(unittest.TestCase):
    # TODO: replace None with the correct value
    def test_small(self):
        for (a, b) in [(1, 1), (2, 6), (3, 9)]:
            self.assertEqual(gcd(a, b), gcd_naive(a, b))

    # TODO: replace None with the correct value
    def test_large(self):
        for (a, b, d) in [(28851538, 1183019, 17657), (0, 5, 5)]:
            self.assertEqual(gcd(a, b), d)


if __name__ == '__main__':
    unittest.main()
