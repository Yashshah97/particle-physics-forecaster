import unittest
from particle_physics_forecaster.tests_test_forecasting_model import TestForecastingModel

class TestTestForecastingModel(unittest.TestCase):

    def test_import(self):
        from particle_physics_forecaster.forecasting_model import ForecastingModel
        self.assertIsNotNone(ForecastingModel)

    def test_class_instantiation(self):
        model = TestForecastingModel()
        self.assertIsInstance(model, unittest.TestCase)

if __name__ == '__main__':
    unittest.main()
