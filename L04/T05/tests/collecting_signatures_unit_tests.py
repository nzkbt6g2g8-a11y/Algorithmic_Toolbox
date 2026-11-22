import unittest
from L04.T05.collecting_signatures import compute_optimal_points, Segment


class CollectingSignatures(unittest.TestCase):
    # TODO: replace None with the correct value
    def test(self):
        for (segments, answer) in [
            ([Segment(1, 3), Segment(2, 5), Segment(3, 6)], 1),
            ([Segment(4, 7), Segment(1, 3), Segment(2, 5), Segment(5, 6)], 2),
            ([Segment(1, 2), Segment(2, 3), Segment(3, 4)], 2),
        ]:
            self.assertEqual(len(compute_optimal_points(segments)), answer)


if __name__ == '__main__':
    unittest.main()
