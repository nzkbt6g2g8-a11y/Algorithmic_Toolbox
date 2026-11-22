import unittest
from L04.T02.car_fueling import compute_min_number_of_refills


class CarFueling(unittest.TestCase):
    # TODO: replace None with the correct value
    def test(self):
        for (d, m, stops, answer) in [
            (950, 400, [200, 375, 550, 750], 2),
            (10, 3, [1, 2, 5, 9], -1),
            (200, 250, [100, 150], 0),
            (300, 250, [100, 200], 1)
        ]:
            self.assertEqual(compute_min_number_of_refills(d, m, stops), answer)


if __name__ == '__main__':
    unittest.main()
