import pytest

from ai_engineering.data.linear_regression import LinearRegression


def test_linear_regression_learns_positive_relationship():
    model = LinearRegression(learning_rate=0.1, epochs=1000)
    model.fit([1, 2, 3, 4, 5], [2, 4, 6, 8, 10])

    predictions = model.predict([6, 7])
    assert predictions[0] == pytest.approx(12, abs=0.1)
    assert predictions[1] == pytest.approx(14, abs=0.1)
