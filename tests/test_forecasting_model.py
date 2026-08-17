"""Smoke tests for forecasting_model."""
import unittest

from particle_physics_forecaster import forecasting_model


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(forecasting_model, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(forecasting_model) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
