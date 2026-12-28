"""
NeuroBridge AI — Artificial Neuron Model Module
Implements mathematical computation for standard artificial neurons (Perceptrons/ANN nodes):
z = ∑(w_i * x_i) + b
y = activation(z)
"""

from typing import List, Dict, Callable, Union
import numpy as np


def step_activation(z: float, threshold: float = 0.0) -> float:
    """McCulloch-Pitts binary threshold step function: 1.0 if z >= threshold else 0.0."""
    return 1.0 if z >= threshold else 0.0


def sigmoid_activation(z: float) -> float:
    """Logistic sigmoid activation function: 1 / (1 + exp(-z)). Numerically stable."""
    if z >= 40.0:
        return 1.0
    elif z <= -40.0:
        return 0.0
    return 1.0 / (1.0 + np.exp(-z))


def relu_activation(z: float) -> float:
    """Rectified Linear Unit: max(0.0, z)."""
    return max(0.0, float(z))


def tanh_activation(z: float) -> float:
    """Hyperbolic tangent activation: tanh(z)."""
    return float(np.tanh(z))


def linear_activation(z: float) -> float:
    """Identity / linear activation: z."""
    return float(z)


ACTIVATION_FUNCTIONS: Dict[str, Callable[[float], float]] = {
    "Step (Binary Threshold)": step_activation,
    "Sigmoid (Logistic)": sigmoid_activation,
    "ReLU (Rectified Linear)": relu_activation,
    "Tanh (Hyperbolic Tangent)": tanh_activation,
    "Linear (Identity)": linear_activation
}


class ArtificialNeuron:
    """
    Standard Artificial Neuron (Perceptron Unit)
    Computes weighted linear aggregation followed by a non-linear activation map.
    """

    def __init__(
        self,
        weights: Union[List[float], np.ndarray],
        bias: float = 0.0,
        activation_name: str = "Sigmoid (Logistic)"
    ):
        self.weights = np.array(weights, dtype=np.float64)
        self.bias = float(bias)
        self.activation_name = activation_name

        if activation_name not in ACTIVATION_FUNCTIONS:
            raise ValueError(
                f"Unknown activation function '{activation_name}'. "
                f"Available: {list(ACTIVATION_FUNCTIONS.keys())}"
            )
        self.activation_func = ACTIVATION_FUNCTIONS[activation_name]

    def compute_weighted_sum(self, inputs: Union[List[float], np.ndarray]) -> float:
        """
        Computes the net input z:
        z = ∑(w_i * x_i) + b
        """
        x = np.array(inputs, dtype=np.float64)
        if len(x) != len(self.weights):
            raise ValueError(
                f"Input dimension ({len(x)}) does not match weight dimension ({len(self.weights)})."
            )
        return float(np.dot(self.weights, x) + self.bias)

    def forward(self, inputs: Union[List[float], np.ndarray]) -> float:
        """
        Performs forward inference:
        y = activation(∑(w_i * x_i) + b)
        """
        z = self.compute_weighted_sum(inputs)
        return self.activation_func(z)

    def compute_contributions(self, inputs: Union[List[float], np.ndarray]) -> List[float]:
        """Calculates each individual component w_i * x_i for breakdown visualization."""
        x = np.array(inputs, dtype=np.float64)
        if len(x) != len(self.weights):
            raise ValueError("Input dimension must match weight dimension.")
        return (self.weights * x).tolist()
