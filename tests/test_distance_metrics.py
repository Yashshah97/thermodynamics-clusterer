"""Smoke tests for distance_metrics."""
import unittest

from thermodynamics_clusterer import distance_metrics


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(distance_metrics, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(distance_metrics) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
