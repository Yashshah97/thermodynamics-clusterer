import unittest
from thermodynamics_clusterer import distance_metrics

class TestDistanceMetrics(unittest.TestCase):

    def test_euclidean_distance(self):
        vector1 = [1, 2, 3]
        vector2 = [4, 5, 6]
        self.assertAlmostEqual(distance_metrics.euclidean_distance(vector1, vector2), 9.165031536855764)

    def test_manhattan_distance(self):
        vector1 = [1, 2, 3]
        vector2 = [4, 5, 6]
        self.assertEqual(distance_metrics.manhattan_distance(vector1, vector2), 9)

    def test_minkowski_distance_p_2(self):
        vector1 = [1, 2, 3]
        vector2 = [4, 5, 6]
        self.assertAlmostEqual(distance_metrics.minkowski_distance(vector1, vector2, p=2), 9.165031536855764)

    def test_cosine_distance(self):
        vector1 = [1, 2, 3]
        vector2 = [4, 5, 6]
        self.assertAlmostEqual(distance_metrics.cosine_distance(vector1, vector2), 0.33333333333333326)

    def test_hamming_distance(self):
        vector1 = [1, 0, 1]
        vector2 = [1, 0, 0]
        self.assertEqual(distance_metrics.hamming_distance(vector1, vector2), 1)


if __name__ == '__main__':
    unittest.main()
