import unittest
from particle_physics_forecaster import forecasting_model

class TestForecastingModel(unittest.TestCase):
    def test_init(self):
        model = forecasting_model.ForecastingModel()
        self.assertEqual(model.window_size, 10)
        self.assertEqual(model.history, [])

    def test_update(self):
        model = forecasting_model.ForecastingModel()
        model.update(1)
        model.update(2)
        self.assertEqual(model.history, [1, 2])
        model.update(3)
        self.assertEqual(model.history, [1, 2, 3])

    def test_forecast_empty_history(self):
        model = forecasting_model.ForecastingModel()
        with self.assertRaises(IndexError):
            model.forecast()

    def test_forecast(self):
        model = forecasting_model.ForecastingModel()
        model.update(1)
        model.update(2)
        model.update(3)
        self.assertAlmostEqual(model.forecast(), 2.0)

if __name__ == '__main__':
    unittest.main()
