import unittest
from L05.T05.organizing_lottery import points_cover, points_cover_naive


class PointsAndSegments(unittest.TestCase):
    # TODO: replace None with the correct value
    def test_small(self):
        for starts, ends, points in [
            ([0, 7], [5, 10], [1, 6, 11]),
            ([0, 2, 4], [5, 3, 6], [1, 3, 5]),
        ]:
            self.assertEqual(points_cover(list(starts), list(ends), list(points)),
                             points_cover_naive(starts, ends, points))

    def test_random(self):
        from random import randint
        for _ in range(20):
            n = randint(1, 20)
            m = randint(1, 20)
            starts = [randint(0, 50) for _ in range(n)]
            ends = [s + randint(0, 30) for s in starts]
            points = [randint(0, 80) for _ in range(m)]
            self.assertEqual(
                points_cover(starts, ends, points),
                points_cover_naive(starts, ends, points)
            )

    def test_large(self):
        n = m = 500
        starts = list(range(0, n))
        ends = list(range(n, 2 * n))
        points = list(range(0, 2 * n, 2))
        self.assertEqual(
            points_cover(starts, ends, points),
            points_cover_naive(starts, ends, points)
        )


if __name__ == '__main__':
    unittest.main()
