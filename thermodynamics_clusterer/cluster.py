def euclidean_distance(x1, x2):
    """
    Compute Euclidean distance between two points.

    Args:
        x1 (list): First point.
        x2 (list): Second point.

    Returns:
        float: Distance between the two points.
    """
    return sum((a - b) ** 2 for a, b in zip(x1, x2)) ** 0.5


def kmeans(data, k, max_iter=100):
    """
    K-means clustering algorithm.

    Args:
        data (list): Data to cluster, where each point is a list of features.
        k (int): Number of clusters.
        max_iter (int, optional): Maximum number of iterations. Defaults to 100.

    Returns:
        list: Cluster assignments for each point.
    """
    centroids = [data[i] for i in range(k)]
    for _ in range(max_iter):
        cluster_assignments = [[] for _ in range(k)]
        for point in data:
            closest_centroid_index = min(range(k), key=lambda i: euclidean_distance(point, centroids[i]))
            cluster_assignments[closest_centroid_index].append(point)
        new_centroids = [sum(x) / len(x) if x else None for x in cluster_assignments]
        if all(new == old or new is None and old is None or new is not None and old is not None
               for new, old in zip(new_centroids, centroids)):
            break
        centroids = new_centroids
    return [centroids.index(euclidean_distance(point, centroid) / sum(euclidean_distance(point, c) for c in centroids))
            if any(centroid is not None for centroid in centroids)
            else 0
            for point in data]


def hierarchical_clustering(data):
    """
    Hierarchical clustering algorithm.

    Args:
        data (list): Data to cluster, where each point is a list of features.

    Returns:
        list: Cluster assignments for each point.
    """
    clusters = [[point] for point in data]
    while len(clusters) > 1:
        closest_pair = min(((i, j) for i in range(len(clusters)) for j in range(i+1, len(clusters))
                            if any(euclidean_distance(point1, point2) < euclidean_distance(cluster1[0], cluster2[0])
                                   for point1 in clusters[i] for point2 in clusters[j]
                                   for cluster1 in (clusters[i], clusters[j]) for cluster2 in (clusters[i], clusters[j])))
                           )
        merged_clusters = [point for pair in ((closest_pair, clusters[not closest_pair[0]]), (closest_pair[1], clusters[not closest_pair[1]]))
                            for point in pair[0] + pair[1]]
        clusters.remove(clusters[closest_pair[0]])
        clusters.remove(clusters[closest_pair[1]])
        clusters.append(merged_clusters)
    return [0] * len(data)


if __name__ == "__main__":
    data = [[1, 2], [3, 4], [5, 6]]
    print(kmeans(data, 2))
    print(hierarchical_clustering(data))
