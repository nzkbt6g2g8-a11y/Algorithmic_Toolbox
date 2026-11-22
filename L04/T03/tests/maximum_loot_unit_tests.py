import unittest
from L04.T03.maximum_loot import maximum_loot_value


class TestMaximumLoot(unittest.TestCase):
    # TODO: replace None with the correct value
    def test(self):
        for (capacity, weights, prices, answer) in [
            (50, [20, 50, 30], [60, 100, 120], 180.0),
            (10, [30], [500], 500/3),
            (9, [4, 3, 5], [5000, 200, 10], 5000 + 200 * 3 / 3 + 10 * 2 / 5)
        ]:
            self.assertAlmostEqual(
                maximum_loot_value(capacity, weights, prices),
                answer,
                delta=1e-03
            )


if __name__ == '__main__':
    unittest.main()
