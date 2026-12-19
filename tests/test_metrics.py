import pytest

from ai_engineering.evaluation.metrics import accuracy, mean_squared_error


def test_mean_squared_error():
    assert mean_squared_error([1, 2, 3], [1, 2, 3]) == 0
    assert mean_squared_error([1, 2], [2, 4]) == 2.5


def test_mean_squared_error_requires_matching_values():
    with pytest.raises(ValueError):
        mean_squared_error([], [])
    with pytest.raises(ValueError):
        mean_squared_error([1], [1, 2])


def test_accuracy():
    assert accuracy([0, 1, 1, 0], [0, 1, 0, 0]) == 0.75
