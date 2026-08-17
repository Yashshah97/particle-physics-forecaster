"""
Module for loading and preprocessing collision event data.

This module provides a function to load the data from a CSV file and preprocess it.
"""

import csv
from typing import List, Dict

def load_data(file_path: str) -> List[Dict[str, float]]:
    """
    Loads the collision event data from a CSV file.

    Args:
        file_path (str): Path to the CSV file containing the data.

    Returns:
        List[Dict[str, float]]: A list of dictionaries where each dictionary represents
            a row in the CSV file and has column names as keys and values as floats.
    """
    with open(file_path, 'r') as file:
        reader = csv.DictReader(file)
        data = [row for row in reader]
    
    # Convert all values to float (assuming they are numeric)
    return [{key: float(value) for key, value in row.items()} for row in data]

def preprocess_data(data: List[Dict[str, float]]) -> List[Dict[str, float]]:
    """
    Preprocesses the loaded data by scaling it.

    Args:
        data (List[Dict[str, float]]): The loaded data to be preprocessed.

    Returns:
        List[Dict[str, float]]: The preprocessed data.
    """
    # Calculate the mean and std of each feature
    means = {key: sum(row[key] for row in data) / len(data) for key in data[0]}
    stds = {key: (sum((row[key] - means[key]) ** 2 for row in data) / len(data)) ** 0.5 for key in data[0]}
    
    # Scale the data
    preprocessed_data = []
    for row in data:
        scaled_row = {key: (value - means[key]) / stds[key] for key, value in row.items()}
        preprocessed_data.append(scaled_row)
    
    return preprocessed_data

# Example usage
if __name__ == "__main__":
    file_path = "data.csv"
    data = load_data(file_path)
    preprocessed_data = preprocess_data(data)
    print(preprocessed_data)
