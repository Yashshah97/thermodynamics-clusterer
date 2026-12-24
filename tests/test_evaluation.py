import unittest
from thermodynamics_clusterer import evaluation

class TestEvaluation(unittest.TestCase):

    def test_calculate_silhouette_score(self):
        data = [[1, 2], [3, 4], [5, 6]]
        labels = [0, 0, 1]
        self.assertEqual(len(evaluation.calculate_silhouette_score(data, labels)), len(data))

    def test_calculate_calinski_harabasz_index(self):
        data = [[1, 2], [3, 4], [5, 6]]
        labels = [0, 0, 1]
        self.assertIsInstance(evaluation.calculate_calinski_harabasz_index(data, labels), float)

if __name__ == '__main__':
    unittest.main()
