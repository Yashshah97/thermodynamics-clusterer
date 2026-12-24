import unittest
from thermodynamics_clusterer import cluster

class TestCluster(unittest.TestCase):

    def test_euclidean_distance(self):
        self.assertAlmostEqual(cluster.euclidean_distance([1, 2], [3, 4]), 5)
        self.assertAlmostEqual(cluster.euclidean_distance([0, 0], [0, 0]), 0)

    def test_kmeans(self):
        data = [[1, 2], [3, 4], [5, 6]]
        result = cluster.kmeans(data, 2)
        self.assertEqual(len(result), len(data))
        self.assertIn(0, result)
        self.assertIn(1, result)

    def test_hierarchical_clustering(self):
        data = [[1, 2], [3, 4], [5, 6]]
        result = cluster.hierarchical_clustering(data)
        self.assertEqual(len(result), len(data))
        self.assertEqual(max(result), 0)


if __name__ == "__main__":
    unittest.main()
