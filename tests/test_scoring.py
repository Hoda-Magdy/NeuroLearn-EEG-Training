import unittest

from neurolearn.scoring import fraction_inside, tracking_rmse


class TrackingRmseTests(unittest.TestCase):
    def test_perfect_track_is_zero(self) -> None:
        path = [0.0, 0.5, -0.25, 1.0]
        self.assertEqual(tracking_rmse(path, path), 0.0)

    def test_known_error(self) -> None:
        # Errors are 0 and 2. Mean square is 2. RMSE is sqrt(2).
        score = tracking_rmse([0.0, 0.0], [0.0, 2.0])
        self.assertAlmostEqual(score, 2.0 ** 0.5)

    def test_rejects_mismatched_lengths(self) -> None:
        with self.assertRaises(ValueError):
            tracking_rmse([0.0], [0.0, 1.0])

    def test_rejects_empty(self) -> None:
        with self.assertRaises(ValueError):
            tracking_rmse([], [])


class FractionInsideTests(unittest.TestCase):
    def test_all_inside(self) -> None:
        self.assertEqual(fraction_inside([0.0, 0.5, 1.0], 0.0, 1.0), 1.0)

    def test_edges_count_as_inside(self) -> None:
        self.assertEqual(fraction_inside([-1.0, 1.0], -1.0, 1.0), 1.0)

    def test_half_inside(self) -> None:
        self.assertEqual(fraction_inside([-0.2, 0.0, 0.2, 5.0], -0.5, 0.5), 0.75)

    def test_rejects_reversed_bounds(self) -> None:
        with self.assertRaises(ValueError):
            fraction_inside([0.0], 1.0, 0.0)

    def test_rejects_empty(self) -> None:
        with self.assertRaises(ValueError):
            fraction_inside([], -1.0, 1.0)


if __name__ == "__main__":
    unittest.main()
