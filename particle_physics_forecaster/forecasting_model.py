"""
Module for main forecasting model class.

This module contains the main forecasting model class. It uses a simple moving average
to forecast future values.
"""

class ForecastingModel:
    """
    Main forecasting model class.

    Attributes:
        history (list): List of past values.
        window_size (int): Size of the moving average window.
    """

    def __init__(self, window_size=10):
        """
        Initialize the forecasting model.

        Args:
            window_size (int, optional): Size of the moving average window. Defaults to 10.
        """
        self.history = []
        self.window_size = window_size

    def update(self, value):
        """
        Update the forecasting model with a new value.

        Args:
            value (float): New value to add to the history.
        """
        self.history.append(value)
        if len(self.history) > self.window_size:
            self.history.pop(0)

    def forecast(self):
        """
        Forecast the next value using a simple moving average.

        Returns:
            float: Forecasted value.
        """
        return sum(self.history[-self.window_size:]) / self.window_size

def test_forecasting_model():
    model = ForecastingModel()
    model.update(1)
    model.update(2)
    model.update(3)
    assert model.forecast() == 2.0
