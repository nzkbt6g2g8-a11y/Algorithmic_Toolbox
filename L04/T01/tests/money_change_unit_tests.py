import unittest
from L04.T01.money_change import money_change


class TestSumOfTwoDigits(unittest.TestCase):
    # TODO: replace None with the correct value
    def test(self):
        for (money, number_of_coins) in [(1, 1), (2, 2), (28, 6), (0, 0)]:
            self.assertEqual(money_change(money), number_of_coins)


if __name__ == '__main__':
    unittest.main()
