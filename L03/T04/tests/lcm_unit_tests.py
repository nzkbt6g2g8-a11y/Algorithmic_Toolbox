import unittest
from itertools import product
from L03.T04.lcm import lcm, lcm_naive


class TestLCM(unittest.TestCase):
    def test_small(self):
        for (a, b) in product(range(1, 15), repeat=2):
            self.assertEqual(lcm(a, b), lcm_naive(a, b))

    def test_large(self):
        # TODO: replace None with the correct value
        for (a, b, m) in [(28851538, 1183019, 1933053046), (226553150, 66110460, 1497753296094900)]:
            self.assertEqual(lcm(a, b), m)


if __name__ == '__main__':
    unittest.main()
