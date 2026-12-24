"""Smoke tests for cluster."""
import unittest

from thermodynamics_clusterer import cluster


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(cluster, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(cluster) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
