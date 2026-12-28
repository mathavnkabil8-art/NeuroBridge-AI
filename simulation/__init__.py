"""
NeuroBridge AI — Simulation Package
Contains core LIF biophysical models, parameter objects, and numerical solver.
"""

from simulation.neuron_parameters import NeuronParameters, ParameterValidationError
from simulation.lif_model import run_lif_simulation
from simulation.simulation_engine import SimulationResult, simulate_lif, compare_refractory_scenarios

__all__ = [
    "NeuronParameters",
    "ParameterValidationError",
    "run_lif_simulation",
    "SimulationResult",
    "simulate_lif",
    "compare_refractory_scenarios",
]
