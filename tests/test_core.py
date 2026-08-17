import unittest
from particle_physics_forecaster import core

class TestCoreFunctions(unittest.TestCase):
    def test_calculate_mean(self):
        self.assertAlmostEqual(core.calculate_mean([1, 2, 3]), 2)

    def test_calculate_std_dev(self):
        data = [1, 2, 3]
        mean = core.calculate_mean(data)
        self.assertAlmostEqual(core.calculate_std_dev(data, mean), math.sqrt(0.6666666666666666))

    def test_forecast(self):
        data = [1, 2, 3]
        forecasted_data = core.forecast(data, 5, core.calculate_std_dev(data, core.calculate_mean(data)))
        self.assertEqual(len(forecasted_data['mean']), 5)
        self.assertEqual(len(forecasted_data['std_dev']), 5)

    def test_backtest(self):
        data = [1, 2, 3]
        forecasts = [core.forecast(data, 3, core.calculate_std_dev(data, core.calculate_mean(data)))]
        actuals = [4, 5, 6]
        self.assertAlmostEqual(core.backtest(forecasts, actuals), 0.6666666666666666)

if __name__ == '__main__':
    unittest.main()
