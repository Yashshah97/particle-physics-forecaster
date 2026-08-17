"""Smoke tests for backtester."""
import unittest

from particle_physics_forecaster import backtester


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(backtester, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(backtester) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
