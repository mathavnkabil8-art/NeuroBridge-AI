"""
NeuroBridge AI — Edge-Compatible Artificial Neuron Model Module
Pure-Python port of original simulation/artificial_model.py.
z = sum(w_i * x_i) + b
y = activation(z)
"""

import math
from typing import Callable, Dict, List


def step_activation(z: float, threshold: float = 0.0) -> float:
    return 1.0 if z >= threshold else 0.0


def sigmoid_activation(z: float) -> float:
    if z >= 40.0:
        return 1.0
    if z <= -40.0:
        return 0.0
    return 1.0 / (1.0 + math.exp(-z))


def relu_activation(z: float) -> float:
    return max(0.0, float(z))


def tanh_activation(z: float) -> float:
    return math.tanh(float(z))


def linear_activation(z: float) -> float:
    return float(z)


ACTIVATION_FUNCTIONS: Dict[str, Callable[[float], float]] = {
    "Step (Binary Threshold)": step_activation,
    "Sigmoid (Logistic)": sigmoid_activation,
    "ReLU (Rectified Linear)": relu_activation,
    "Tanh (Hyperbolic Tangent)": tanh_activation,
    "Linear (Identity)": linear_activation,
}


class ArtificialNeuron:
    """Standard Artificial Neuron (Perceptron Unit)."""

    def __init__(
        self,
        weights: List[float],
        bias: float = 0.0,
        activation_name: str = "Sigmoid (Logistic)",
    ) -> None:
        self.weights = [float(w) for w in weights]
        self.bias = float(bias)
        self.activation_name = activation_name

        if activation_name not in ACTIVATION_FUNCTIONS:
            raise ValueError(
                f"Unknown activation function '{activation_name}'. "
                f"Available: {list(ACTIVATION_FUNCTIONS.keys())}"
            )
        self.activation_func = ACTIVATION_FUNCTIONS[activation_name]

    def compute_weighted_sum(self, inputs: List[float]) -> float:
        x = [float(v) for v in inputs]
        if len(x) != len(self.weights):
            raise ValueError(
                f"Input dimension ({len(x)}) does not match weight dimension ({len(self.weights)})."
            )
        return sum(w * xi for w, xi in zip(self.weights, x)) + self.bias

    def forward(self, inputs: List[float]) -> float:
        return self.activation_func(self.compute_weighted_sum(inputs))

    def compute_contributions(self, inputs: List[float]) -> List[float]:
        x = [float(v) for v in inputs]
        if len(x) != len(self.weights):
            raise ValueError("Input dimension must match weight dimension.")
        return [w * xi for w, xi in zip(self.weights, x)]

    def sample_curve(self, z_range: float = 6.0, points: int = 241) -> Dict[str, List[float]]:
        if points < 2:
            points = 2
        step = (2.0 * z_range) / (points - 1)
        z_vals = [-z_range + i * step for i in range(points)]
        y_vals = [self.activation_func(zv) for zv in z_vals]
        return {
            "z": [round(zv, 4) for zv in z_vals],
            "y": [round(yv, 6) for yv in y_vals],
        }
