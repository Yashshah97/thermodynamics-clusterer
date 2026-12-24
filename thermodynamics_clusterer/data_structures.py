"""
Custom data structures for efficient storage of simulation results.

This module provides two custom data structures:
- `SimulationData`: stores simulation results with associated metadata.
- `ClusterData`: stores cluster assignments and properties for each point in a simulation.
"""

class SimulationData:
    """
    Stores simulation results with associated metadata.

    Attributes:
        points (list): List of points in the simulation.
        metadata (dict): Dictionary of metadata for the simulation.
    """

    def __init__(self):
        self.points = []
        self.metadata = {}

    def add_point(self, point, **kwargs):
        """
        Add a point to the simulation data.

        Args:
            point: Point to add to the simulation.
            **kwargs: Additional metadata associated with the point.
        """
        self.points.append(point)
        for key, value in kwargs.items():
            self.metadata[key] = value

class ClusterData:
    """
    Stores cluster assignments and properties for each point in a simulation.

    Attributes:
        points (list): List of points in the simulation.
        cluster_assignments (dict): Dictionary mapping points to their cluster assignments.
        cluster_properties (dict): Dictionary storing properties for each cluster.
    """

    def __init__(self):
        self.points = []
        self.cluster_assignments = {}
        self.cluster_properties = {}

    def add_point(self, point, assignment=None, **kwargs):
        """
        Add a point to the cluster data.

        Args:
            point: Point to add to the simulation.
            assignment (int): Cluster assignment for the point. Defaults to None.
            **kwargs: Additional properties associated with the point's cluster.
        """
        self.points.append(point)
        if assignment is not None:
            self.cluster_assignments[point] = assignment
        for key, value in kwargs.items():
            self.cluster_properties.setdefault(assignment, {})[key] = value

    def get_cluster(self, cluster_id):
        """
        Get the points and properties associated with a given cluster.

        Args:
            cluster_id (int): ID of the cluster to retrieve.

        Returns:
            dict: Dictionary containing points and properties for the specified cluster.
        """
        return {
            'points': [point for point in self.points if self.cluster_assignments[point] == cluster_id],
            'properties': self.cluster_properties.get(cluster_id, {})
        }
