"""
Miscellaneous utility functions for particle physics forecasting model.

This module contains various utility functions used throughout the project,
including data processing and statistical calculations.
"""

import math
from typing import List, Tuple

def calculate_mean(data: List[float]) -> float:
    """
    Calculate the mean of a list of numbers.

    Args:
        data (List[float]): A list of numbers.

    Returns:
        float: The mean of the input data.
    """
    return sum(data) / len(data)


def calculate_std_dev(data: List[float], mean: float = None) -> float:
    """
    Calculate the standard deviation of a list of numbers.

    Args:
        data (List[float]): A list of numbers.
        mean (float, optional): The mean of the input data. Defaults to None.

    Returns:
        float: The standard deviation of the input data.
    """
    if mean is None:
        mean = calculate_mean(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    return math.sqrt(variance)


def split_data(data: List[Tuple[float, float]], ratio: float = 0.8) -> Tuple[List[Tuple[float, float]], List[Tuple[float, float]]]:
    """
    Split a list of tuples into training and testing sets.

    Args:
        data (List[Tuple[float, float]]): A list of tuples.
        ratio (float, optional): The proportion of the data to use for training. Defaults to 0.8.

    Returns:
        Tuple[List[Tuple[float, float]], List[Tuple[float, float]]]: A tuple containing the training and testing sets.
    """
    split_index = int(len(data) * ratio)
    return data[:split_index], data[split_index:]
