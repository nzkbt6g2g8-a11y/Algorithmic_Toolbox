import unittest
from L06.T06.maximum_gold import maximum_gold


class MaximumGold(unittest.TestCase):
    # TODO: replace None with the correct value
    def test(self):
        for capacity, weights, answer in (
            (10, (1, 4, 8), 9),
            (20, (5, 7, 12, 18), 19),
            (10, (3, 5, 3, 3, 5), 10),
            (15, [1, 2, 3, 4, 5], 15)
        ):
            self.assertEqual(maximum_gold(capacity, weights), answer)


if __name__ == '__main__':
    unittest.main()
