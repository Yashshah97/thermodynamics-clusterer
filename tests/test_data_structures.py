import unittest
from thermodynamics_clusterer import data_structures

class TestDataStructures(unittest.TestCase):

    def test_simulation_data_init(self):
        simulation = data_structures.SimulationData()
        self.assertEqual(simulation.points, [])
        self.assertEqual(simulation.metadata, {})

    def test_simulation_data_add_point(self):
        simulation = data_structures.SimulationData()
        point = 'test_point'
        simulation.add_point(point)
        self.assertIn(point, simulation.points)
        self.assertEqual(simulation.metadata, {})

    def test_cluster_data_init(self):
        cluster = data_structures.ClusterData()
        self.assertEqual(cluster.points, [])
        self.assertEqual(cluster.cluster_assignments, {})
        self.assertEqual(cluster.cluster_properties, {})

    def test_cluster_data_add_point(self):
        cluster = data_structures.ClusterData()
        point = 'test_point'
        cluster.add_point(point)
        self.assertIn(point, cluster.points)
        self.assertEqual(cluster.cluster_assignments, {})
        self.assertEqual(cluster.cluster_properties, {})

    def test_cluster_data_get_cluster(self):
        cluster = data_structures.ClusterData()
        point1 = 'point1'
        point2 = 'point2'
        cluster.add_point(point1, assignment=0)
        cluster.add_point(point2, assignment=0)
        result = cluster.get_cluster(0)
        self.assertEqual(result['points'], [point1, point2])
        self.assertEqual(result['properties'], {})

if __name__ == '__main__':
    unittest.main()
