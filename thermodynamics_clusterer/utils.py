"""
Utility functions for data preprocessing and visualization.

This module provides utility functions to preprocess and visualize data used in clustering algorithms.
"""

import math
import numpy as np


def euclidean_distance(vector1: list, vector2: list) -> float:
    """
    Calculate the Euclidean distance between two vectors.

    Args:
        vector1 (list): The first vector.
        vector2 (list): The second vector.

    Returns:
        float: The Euclidean distance between the two vectors.

    Raises:
        ValueError: If the input vectors have different lengths.
    """
    if len(vector1) != len(vector2):
        raise ValueError("Input vectors must have the same length")

    return math.sqrt(sum((a - b) ** 2 for a, b in zip(vector1, vector2)))


def manhattan_distance(vector1: list, vector2: list) -> float:
    """
    Calculate the Manhattan distance between two vectors.

    Args:
        vector1 (list): The first vector.
        vector2 (list): The second vector.

    Returns:
        float: The Manhattan distance between the two vectors.

    Raises:
        ValueError: If the input vectors have different lengths.
    """
    if len(vector1) != len(vector2):
        raise ValueError("Input vectors must have the same length")

    return sum(abs(a - b) for a, b in zip(vector1, vector2))


def normalize_vector(vector: list) -> list:
    """
    Normalize a vector to have unit length.

    Args:
        vector (list): The input vector.

    Returns:
        list: The normalized vector.
    """
    magnitude = math.sqrt(sum(a ** 2 for a in vector))
    return [a / magnitude for a in vector]


def plot_clusters(data: list, labels: list) -> None:
    """
    Plot the clusters using matplotlib (not included in this module).

    Args:
        data (list): The input data.
        labels (list): The cluster labels.

    Note:
        This function is not implemented as it requires external libraries.
    """
    raise NotImplementedError("Plotting functionality is not implemented")
