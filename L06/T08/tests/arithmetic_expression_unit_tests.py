import unittest
from L06.T08.arithmetic_expression import find_maximum_value


class ArithmeticExpression(unittest.TestCase):
    # TODO: replace None with the correct value
    def test(self):
        for s, answer in (
            ("5", 5),
            ("2+3", 5),
            ("2-3", -1),
            ("5-8+7*4-8+9", 200),
            ("1+2+3+4+5", 15)
        ):
            self.assertEqual(find_maximum_value(s), answer)


if __name__ == '__main__':
    unittest.main()
