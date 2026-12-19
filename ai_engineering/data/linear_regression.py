"""Linear regression trained with batch gradient descent."""

from dataclasses import dataclass
import math
from typing import Sequence


@dataclass
class LinearRegression:
    learning_rate: float = 0.01
    epochs: int = 1000
    weight: float = 0.0
    bias: float = 0.0

    def fit(self, features: Sequence[float], targets: Sequence[float]) -> "LinearRegression":
        if not features:
            raise ValueError("features and targets must not be empty")
        if len(features) != len(targets):
            raise ValueError("features and targets must have the same length")

        mean_x = sum(features) / len(features)
        mean_y = sum(targets) / len(targets)
        std_x = math.sqrt(sum((value - mean_x) ** 2 for value in features) / len(features))
        if std_x == 0:
            raise ValueError("features must contain at least two different values")

        normalized_x = [(value - mean_x) / std_x for value in features]

        for _ in range(self.epochs):
            weight_gradient = 0.0
            bias_gradient = 0.0
            for x_value, y_value in zip(normalized_x, targets):
                error = self.weight * x_value + self.bias - y_value
                weight_gradient += error * x_value
                bias_gradient += error

            count = len(normalized_x)
            self.weight -= self.learning_rate * weight_gradient / count
            self.bias -= self.learning_rate * bias_gradient / count

        normalized_weight = self.weight / std_x
        self.bias = self.bias - normalized_weight * mean_x
        self.weight = normalized_weight
        return self

    def predict(self, features: Sequence[float]) -> list[float]:
        return [self.weight * value + self.bias for value in features]
