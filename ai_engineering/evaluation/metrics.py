"""Small, dependency-free implementations of common evaluation metrics."""

from typing import Iterable, Sequence


def mean_squared_error(actual: Sequence[float], predicted: Sequence[float]) -> float:
    """Return the mean squared error for two numeric sequences."""
    if len(actual) == 0:
        raise ValueError("actual and predicted must not be empty")
    if len(actual) != len(predicted):
        raise ValueError("actual and predicted must have the same length")

    return sum((a - p) ** 2 for a, p in zip(actual, predicted)) / len(actual)


def accuracy(actual: Iterable[int], predicted: Iterable[int]) -> float:
    """Return classification accuracy as a value from 0 to 1."""
    actual_values = list(actual)
    predicted_values = list(predicted)
    if not actual_values:
        raise ValueError("actual and predicted must not be empty")
    if len(actual_values) != len(predicted_values):
        raise ValueError("actual and predicted must have the same length")

    correct = sum(a == p for a, p in zip(actual_values, predicted_values))
    return correct / len(actual_values)
