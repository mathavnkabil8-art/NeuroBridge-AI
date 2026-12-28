"""
Unit tests for the artificial neuron (Perceptron/ANN node) mathematical model.
"""

import pytest
import numpy as np
from simulation.artificial_model import (
    ArtificialNeuron,
    step_activation,
    sigmoid_activation,
    relu_activation,
    tanh_activation,
    linear_activation
)


def test_artificial_neuron_weighted_sum():
    """
    Test 9: Verify accurate calculation of the dot product and bias addition:
    z = w1*x1 + w2*x2 + w3*x3 + b
    """
    weights = [0.5, -1.2, 2.0]
    bias = 0.3
    inputs = [2.0, 3.0, 1.5]

    neuron = ArtificialNeuron(weights=weights, bias=bias, activation_name="Linear (Identity)")
    z = neuron.compute_weighted_sum(inputs)

    # Expected: (0.5*2.0) + (-1.2*3.0) + (2.0*1.5) + 0.3 = 1.0 - 3.6 + 3.0 + 0.3 = 0.7
    assert z == pytest.approx(0.7, abs=1e-5)


def test_artificial_neuron_dimension_mismatch():
    """
    Verify ValueError is raised if input dimensions do not match weight vector dimension.
    """
    neuron = ArtificialNeuron(weights=[1.0, 2.0], bias=0.0)
    with pytest.raises(ValueError, match="Input dimension"):
        neuron.compute_weighted_sum([1.0, 2.0, 3.0])


def test_activation_functions():
    """
    Test 10: Test standard artificial neuron activation functions against mathematical properties.
    """
    # 1. Step activation
    assert step_activation(0.5) == 1.0
    assert step_activation(-0.5) == 0.0
    assert step_activation(0.0) == 1.0

    # 2. Sigmoid activation
    assert sigmoid_activation(0.0) == pytest.approx(0.5, abs=1e-5)
    assert sigmoid_activation(10.0) == pytest.approx(1.0, abs=1e-4)
    assert sigmoid_activation(-10.0) == pytest.approx(0.0, abs=1e-4)
    assert 0.0 < sigmoid_activation(1.5) < 1.0

    # 3. ReLU activation
    assert relu_activation(3.5) == 3.5
    assert relu_activation(-2.0) == 0.0
    assert relu_activation(0.0) == 0.0

    # 4. Tanh activation
    assert tanh_activation(0.0) == pytest.approx(0.0, abs=1e-5)
    assert tanh_activation(5.0) == pytest.approx(1.0, abs=1e-2)
    assert tanh_activation(-5.0) == pytest.approx(-1.0, abs=1e-2)

    # 5. Linear activation
    assert linear_activation(4.2) == 4.2
    assert linear_activation(-8.1) == -8.1


def test_artificial_neuron_forward_inference():
    """
    Test complete forward pass of ArtificialNeuron with Sigmoid and Step activations.
    """
    weights = [1.0, 1.0]
    bias = -1.5  # Logical AND gate configuration for binary inputs (0, 1)

    neuron_and = ArtificialNeuron(weights=weights, bias=bias, activation_name="Step (Binary Threshold)")

    # AND gate truth table: (0,0)->0, (0,1)->0, (1,0)->0, (1,1)->1
    assert neuron_and.forward([0.0, 0.0]) == 0.0
    assert neuron_and.forward([0.0, 1.0]) == 0.0
    assert neuron_and.forward([1.0, 0.0]) == 0.0
    assert neuron_and.forward([1.0, 1.0]) == 1.0
