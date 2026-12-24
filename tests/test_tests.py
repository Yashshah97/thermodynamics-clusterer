import unittest
from thermodynamics_clusterer import tests

class TestTests(unittest.TestCase):
    def test_import(self):
        self.assertIsNotNone(tests)

    def test_module_has_tests_class(self):
        self.assertIsInstance(tests, type)
        self.assertTrue(issubclass(tests, unittest.TestCase))

if __name__ == '__main__':
    unittest.main()
