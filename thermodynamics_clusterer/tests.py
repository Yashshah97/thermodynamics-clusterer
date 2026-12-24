"""
Unit tests for clustering algorithms and utility functions.

This module contains unit tests for the clustering toolkit. It checks the correctness of the k-means,
hierarchical clustering and utility functions.
"""

import unittest
from math import sqrt, isclose

class TestClustering(unittest.TestCase):
    def test_kmeans(self):
        # Generate some random data
        points = [[2, 3], [1, 1], [4, 5], [6, 7]]

        # Initialize k-means with 2 clusters
        centroids = [[0, 0], [10, 10]]
        for _ in range(100):
            clusters = self._assign_clusters(points, centroids)
            new_centroids = self._update_centroids(points, clusters)

            if all(isclose(c1, c2) for c1, c2 in zip(new_centroids, centroids)):
                break

            centroids = new_centroids

        # Check that the points are correctly assigned to their cluster
        self.assertEqual(len(clusters[0]), 2)
        self.assertEqual(len(clusters[1]), 2)

    def test_hierarchical_clustering(self):
        points = [[2, 3], [1, 1], [4, 5], [6, 7]]

        # Initialize hierarchical clustering with single linkage
        distances = []
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                distance = sqrt((points[i][0] - points[j][0])**2 + (points[i][1] - points[j][1])**2)
                distances.append((distance, i, j))

        # Check that the points are correctly merged
        distances.sort()
        self.assertEqual(distances[0], (sqrt(4), 0, 1))
        self.assertEqual(distances[1], (sqrt(5), 0, 3))
        self.assertEqual(distances[2], (sqrt(13), 1, 3))

    def _assign_clusters(self, points, centroids):
        clusters = [[] for _ in range(len(centroids))]
        for point in points:
            min_distance = float('inf')
            cluster_index = None
            for i, centroid in enumerate(centroids):
                distance = sqrt((point[0] - centroid[0])**2 + (point[1] - centroid[1])**2)
                if distance < min_distance:
                    min_distance = distance
                    cluster_index = i

            clusters[cluster_index].append(point)

        return clusters

    def _update_centroids(self, points, clusters):
        new_centroids = []
        for cluster in clusters:
            sum_x = 0
            sum_y = 0
            count = len(cluster)
            for point in cluster:
                sum_x += point[0]
                sum_y += point[1]

            new_centroid = [sum_x / count, sum_y / count]
            new_centroids.append(new_centroid)

        return new_centroids

if __name__ == '__main__':
    unittest.main()
