"""
Unit tests for the ForecastingModel class.

This module contains unit tests for the ForecastingModel class. It ensures that the model's methods behave as expected.
"""

import unittest
from dataclasses import FrozenInstanceError
from typing import List, Tuple
from datetime import date

class TestForecastingModel(unittest.TestCase):

    def test_empty_model(self):
        """Test an empty forecasting model."""
        from particle_physics_forecaster.forecasting_model import ForecastingModel
        model = ForecastingModel()
        self.assertEqual(model.data, [])

    def test_add_data_point(self):
        """Test adding a data point to the forecasting model."""
        from particle_physics_forecaster.forecasting_model import ForecastingModel
        model = ForecastingModel()
        model.add_data_point(1.0, date.today())
        self.assertEqual(len(model.data), 1)

    def test_add_multiple_data_points(self):
        """Test adding multiple data points to the forecasting model."""
        from particle_physics_forecaster.forecasting_model import ForecastingModel
        model = ForecastingModel()
        for i in range(10):
            model.add_data_point(i, date.today() + i)
        self.assertEqual(len(model.data), 10)

    def test_predict(self):
        """Test the predict method of the forecasting model."""
        from particle_physics_forecaster.forecasting_model import ForecastingModel
        model = ForecastingModel()
        for i in range(10):
            model.add_data_point(i, date.today() + i)
        prediction = model.predict(date.today() + 10)
        self.assertIsInstance(prediction, float)

    def test_predict_none(self):
        """Test the predict method when there is no data."""
        from particle_physics_forecaster.forecasting_model import ForecastingModel
        model = ForecastingModel()
        with self.assertRaises(FrozenInstanceError):
            model.predict(date.today())

if __name__ == '__main__':
    unittest.main()
