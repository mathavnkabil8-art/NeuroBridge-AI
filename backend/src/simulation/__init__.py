"""Mathematically equivalent pure-Python simulation core for edge execution."""

from .neuron_parameters import NeuronParameters, ParameterValidationError
from .lif_model import run_lif_simulation
from .simulation_engine import SimulationResult, simulate_lif, compare_refractory_scenarios
from .artificial_model import (
    ACTIVATION_FUNCTIONS,
    ArtificialNeuron,
    linear_activation,
    relu_activation,
    sigmoid_activation,
    step_activation,
    tanh_activation,
)

__all__ = [
    "NeuronParameters",
    "ParameterValidationError",
    "run_lif_simulation",
    "SimulationResult",
    "simulate_lif",
    "compare_refractory_scenarios",
    "ACTIVATION_FUNCTIONS",
    "ArtificialNeuron",
    "step_activation",
    "sigmoid_activation",
    "relu_activation",
    "tanh_activation",
    "linear_activation",
]
