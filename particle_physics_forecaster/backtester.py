"""
Backtesting module for Particle Physics Forecasting Model.

This module contains functions to evaluate the performance of a forecaster on historical data.
"""

from typing import List, Tuple
import statistics


def mean_absolute_error(y_true: List[float], y_pred: List[float]) -> float:
    """
    Calculate Mean Absolute Error (MAE) between true and predicted values.

    Args:
        y_true (List[float]): True values.
        y_pred (List[float]): Predicted values.

    Returns:
        float: MAE value.
    """
    return statistics.mean(abs(y - y_pred) for y, y_pred in zip(y_true, y_pred))


def mean_squared_error(y_true: List[float], y_pred: List[float]) -> float:
    """
    Calculate Mean Squared Error (MSE) between true and predicted values.

    Args:
        y_true (List[float]): True values.
        y_pred (List[float]): Predicted values.

    Returns:
        float: MSE value.
    """
    return statistics.mean((y - y_pred) ** 2 for y, y_pred in zip(y_true, y_pred))


def root_mean_squared_error(y_true: List[float], y_pred: List[float]) -> float:
    """
    Calculate Root Mean Squared Error (RMSE) between true and predicted values.

    Args:
        y_true (List[float]): True values.
        y_pred (List[float]): Predicted values.

    Returns:
        float: RMSE value.
    """
    return statistics.sqrt(mean_squared_error(y_true, y_pred))


def mean_absolute_percentage_error(y_true: List[float], y_pred: List[float]) -> float:
    """
    Calculate Mean Absolute Percentage Error (MAPE) between true and predicted values.

    Args:
        y_true (List[float]): True values.
        y_pred (List[float]): Predicted values.

    Returns:
        float: MAPE value.
    """
    return statistics.mean(abs((y - y_pred) / y) * 100 for y, y_pred in zip(y_true, y_pred))


def evaluate_forecaster(
    true_values: List[float], predicted_values: List[float]
) -> Tuple[float, float, float, float]:
    """
    Evaluate the performance of a forecaster on historical data.

    Args:
        true_values (List[float]): True values.
        predicted_values (List[float]): Predicted values.

    Returns:
        Tuple[float, float, float, float]: MAE, MSE, RMSE, and MAPE values.
    """
    mae = mean_absolute_error(true_values, predicted_values)
    mse = mean_squared_error(true_values, predicted_values)
    rmse = root_mean_squared_error(true_values, predicted_values)
    mape = mean_absolute_percentage_error(true_values, predicted_values)

    return mae, mse, rmse, mape
