"""
Distance Metrics for Clustering Algorithms.

This module provides implementations of various distance metrics used in clustering algorithms.
"""

import math


def euclidean_distance(vector1, vector2):
    """
    Euclidean Distance between two vectors.

    Args:
        vector1 (list): First vector.
        vector2 (list): Second vector.

    Returns:
        float: Euclidean distance between the two vectors.
    """
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(vector1, vector2)))


def manhattan_distance(vector1, vector2):
    """
    Manhattan Distance between two vectors.

    Args:
        vector1 (list): First vector.
        vector2 (list): Second vector.

    Returns:
        float: Manhattan distance between the two vectors.
    """
    return sum(abs(a - b) for a, b in zip(vector1, vector2))


def minkowski_distance(vector1, vector2, p=3):
    """
    Minkowski Distance between two vectors.

    Args:
        vector1 (list): First vector.
        vector2 (list): Second vector.
        p (int, optional): Order of the distance. Defaults to 3.

    Returns:
        float: Minkowski distance between the two vectors.
    """
    return sum(abs(a - b) ** p for a, b in zip(vector1, vector2)) ** (1 / p)


def cosine_distance(vector1, vector2):
    """
    Cosine Distance between two vectors.

    Args:
        vector1 (list): First vector.
        vector2 (list): Second vector.

    Returns:
        float: Cosine distance between the two vectors.
    """
    dot_product = sum(a * b for a, b in zip(vector1, vector2))
    magnitude1 = math.sqrt(sum(a ** 2 for a in vector1))
    magnitude2 = math.sqrt(sum(b ** 2 for b in vector2))
    return 1 - (dot_product / (magnitude1 * magnitude2))


def hamming_distance(vector1, vector2):
    """
    Hamming Distance between two vectors.

    Args:
        vector1 (list): First vector.
        vector2 (list): Second vector.

    Returns:
        float: Hamming distance between the two vectors.
    """
    return sum(a != b for a, b in zip(vector1, vector2))
