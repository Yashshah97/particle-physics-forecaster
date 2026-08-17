import unittest
from particle_physics_forecaster import backtester


class TestBacktester(unittest.TestCase):

    def test_mean_absolute_error(self):
        y_true = [1, 2, 3]
        y_pred = [4, 5, 6]
        self.assertAlmostEqual(backtester.mean_absolute_error(y_true, y_pred), 1.0)

    def test_mean_squared_error(self):
        y_true = [1, 2, 3]
        y_pred = [4, 5, 6]
        self.assertAlmostEqual(backtester.mean_squared_error(y_true, y_pred), 2.3333333333333335)

    def test_root_mean_squared_error(self):
        y_true = [1, 2, 3]
        y_pred = [4, 5, 6]
        self.assertAlmostEqual(backtester.root_mean_squared_error(y_true, y_pred), 1.5275257313916907)

    def test_mean_absolute_percentage_error(self):
        y_true = [10, 20, 30]
        y_pred = [11, 21, 31]
        self.assertAlmostEqual(backtester.mean_absolute_percentage_error(y_true, y_pred), 3.0)

    def test_evaluate_forecaster(self):
        true_values = [1, 2, 3]
        predicted_values = [4, 5, 6]
        mae, mse, rmse, mape = backtester.evaluate_forecaster(true_values, predicted_values)
        self.assertAlmostEqual(mae, 1.0)
        self.assertAlmostEqual(mse, 2.3333333333333335)
        self.assertAlmostEqual(rmse, 1.5275257313916907)
        self.assertAlmostEqual(mape, 3.0)


if __name__ == '__main__':
    unittest.main()
