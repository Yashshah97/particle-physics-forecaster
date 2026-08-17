"""
Particle Physics Forecasting Model: Core module.

This module contains the main domain logic and public entry points of the forecasting model.
"""

import math
from typing import Dict, List

def calculate_mean(data: List[float]) -> float:
    """
    Calculate the mean of a list of numbers.

    Args:
        data (List[float]): A list of numbers.

    Returns:
        float: The mean of the input list.
    """
    return sum(data) / len(data)

def calculate_std_dev(data: List[float], mean: float) -> float:
    """
    Calculate the standard deviation of a list of numbers.

    Args:
        data (List[float]): A list of numbers.
        mean (float): The mean of the input list.

    Returns:
        float: The standard deviation of the input list.
    """
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return math.sqrt(variance)

def forecast(data: List[float], num_steps: int, std_dev: float) -> Dict[str, List[float]]:
    """
    Forecast future values based on historical data.

    Args:
        data (List[float]): Historical data.
        num_steps (int): Number of steps to forecast.
        std_dev (float): Standard deviation of the input list.

    Returns:
        Dict[str, List[float]]: A dictionary with 'mean' and 'std_dev' keys containing lists of predicted values.
    """
    mean = calculate_mean(data)
    std_dev = calculate_std_dev(data, mean)
    forecasted_means = [mean + (x - mean) * std_dev for x in range(num_steps)]
    return {'mean': forecasted_means, 'std_dev': [std_dev] * num_steps}

def backtest(forecasts: List[Dict[str, List[float]]], actuals: List[float]) -> float:
    """
    Backtest a list of forecasts against actual values.

    Args:
        forecasts (List[Dict[str, List[float]]]): A list of dictionaries with 'mean' and 'std_dev' keys containing lists of predicted values.
        actuals (List[float]): Actual values to compare against predictions.

    Returns:
        float: The mean absolute error of the predictions.
    """
    mae = sum(abs(forecasts[i]['mean'][i] - actuals[i]) for i in range(len(actuals))) / len(actuals)
    return mae
