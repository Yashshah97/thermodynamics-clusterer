def calculate_silhouette_score(data, labels):
    """
    Calculate the silhouette score for each data point.

    The silhouette score is a measure of how similar an object is to its own cluster (cohesion)
    compared to other clusters (separation).

    Parameters:
        data (list): List of feature vectors.
        labels (list): Corresponding cluster labels.

    Returns:
        list: Silhouette scores for each data point.
    """
    from math import sqrt

    def calculate_distance(point1, point2):
        return sum((a - b) ** 2 for a, b in zip(point1, point2)) ** 0.5

    cluster_centers = [tuple(sum(x[i] for x in group) / len(group) for i in range(len(group[0]))) 
                       for group in [[data[j] for j in range(len(data)) if labels[j] == label] 
                                     for label in set(labels)]]

    silhouette_scores = []
    for point, label in zip(data, labels):
        a = min(calculate_distance(point, center) for center in cluster_centers if cluster_centers.index(center) != list(set(labels)).index(label))
        b = (sum(calculate_distance(point, center) for center in cluster_centers if cluster_centers.index(center) != list(set(labels)).index(label)) / len([center for center in cluster_centers if cluster_centers.index(center) != list(set(labels)).index(label)]))
        silhouette_scores.append((a - b) / max(a, b))

    return silhouette_scores

def calculate_calinski_harabasz_index(data, labels):
    """
    Calculate the Calinski-Harabasz index for evaluating the quality of clusters.

    The Calinski-Harabasz index is a measure of how well-separated and compact the clusters are.

    Parameters:
        data (list): List of feature vectors.
        labels (list): Corresponding cluster labels.

    Returns:
        float: Calinski-Harabasz index value.
    """
    from math import sqrt

    def calculate_distance(point1, point2):
        return sum((a - b) ** 2 for a, b in zip(point1, point2)) ** 0.5

    cluster_centers = [tuple(sum(x[i] for x in group) / len(group) for i in range(len(group[0]))) 
                       for group in [[data[j] for j in range(len(data)) if labels[j] == label] 
                                     for label in set(labels)]]

    total_within_cluster_distance = sum(calculate_distance(point, cluster_centers[list(set(labels)).index(label)]) 
                                        for point, label in zip(data, labels))
    
    total_between_cluster_distance = 0
    for i in range(len(cluster_centers)):
        for j in range(i + 1, len(cluster_centers)):
            within_cluster_distances = sum(calculate_distance(point, cluster_centers[i]) 
                                           for point, label in zip(data, labels) if label == i)
            between_cluster_distances = sum(calculate_distance(point, cluster_centers[j]) 
                                            for point, label in zip(data, labels) if label == j)
            total_between_cluster_distance += (len([point for point, label in zip(data, labels) if label == i]) * len([point for point, label in zip(data, labels) if label == j])) / ((len([point for point, label in zip(data, labels) if label == i])) + (len([point for point, label in zip(data, labels) if label == j]))) * between_cluster_distances

    return total_between_cluster_distance / total_within_cluster_distance
