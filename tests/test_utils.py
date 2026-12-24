import unittest
from thermodynamics_clusterer import utils

class TestUtils(unittest.TestCase):

    def test_euclidean_distance(self):
        vector1 = [1, 2, 3]
        vector2 = [4, 5, 6]
        self.assertAlmostEqual(utils.euclidean_distance(vector1, vector2), 5.196152422706632)

    def test_manhattan_distance(self):
        vector1 = [1, 2, 3]
        vector2 = [4, 5, 6]
        self.assertEqual(utils.manhattan_distance(vector1, vector2), 9)

    def test_normalize_vector(self):
        vector = [3, 4]
        normalized_vector = utils.normalize_vector(vector)
        self.assertAlmostEqual(sum(a ** 2 for a in normalized_vector), 1)

if __name__ == '__main__':
    unittest.main()
