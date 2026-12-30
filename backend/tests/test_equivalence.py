"""
Numerical equivalence verification between the original NumPy-based simulation/
engine and the pure-Python Cloudflare-ready backend/src/simulation/ port.
"""

import importlib.util
import math
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
BACKEND_SRC = REPO_ROOT / "backend" / "src"

# Load original simulation modules using explicit paths to avoid package name collision
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
from simulation.artificial_model import ArtificialNeuron as OrigArtificialNeuron
from simulation.neuron_parameters import NeuronParameters as OrigNeuronParameters
from simulation.simulation_engine import simulate_lif as orig_simulate_lif


def _load_backend_module(name: str, rel_path: str):
    if str(BACKEND_SRC) not in sys.path:
        sys.path.insert(0, str(BACKEND_SRC))
    spec = importlib.util.spec_from_file_location(name, BACKEND_SRC / rel_path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


from simulation import (  # noqa: E402
    __file__ as _orig_sim_file,
)

# Import backend simulation directly via dedicated namespace prefix
sys.path.insert(0, str(BACKEND_SRC))
import importlib
_be_params_mod = importlib.import_module("backend.src.simulation.neuron_parameters")
_be_engine_mod = importlib.import_module("backend.src.simulation.simulation_engine")
_be_art_mod = importlib.import_module("backend.src.simulation.artificial_model")

BackendNeuronParameters = _be_params_mod.NeuronParameters
backend_simulate_lif = _be_engine_mod.simulate_lif
BackendArtificialNeuron = _be_art_mod.ArtificialNeuron


@pytest.mark.parametrize(
    "kwargs",
    [
        {"I_inj": 0.0, "duration": 100.0, "dt": 0.1},
        {"I_inj": 1.0, "duration": 120.0, "dt": 0.1},
        {"I_inj": 2.2, "duration": 150.0, "dt": 0.1, "t_ref": 3.0},
        {"I_inj": 4.5, "duration": 150.0, "dt": 0.1, "t_ref": 3.0},
        {"V_rest": -70.0, "V_thresh": -52.0, "V_reset": -65.0, "tau_m": 10.0, "R_m": 8.0, "I_inj": 3.5, "t_ref": 1.2, "duration": 120.0, "dt": 0.05},
        {"I_inj": 3.2, "t_ref": 2.5, "duration": 120.0, "dt": 0.1, "enable_relative_refractory": True, "rel_ref_decay": 6.0, "rel_ref_elevation": 15.0},
    ],
)
def test_lif_simulation_exact_numerical_equivalence(kwargs):
    orig = orig_simulate_lif(params=OrigNeuronParameters(**kwargs))
    be = backend_simulate_lif(params=BackendNeuronParameters(**kwargs))

    assert len(orig.time) == len(be.time)
    assert orig.spike_count == be.spike_count
    assert math.isclose(orig.firing_rate_hz, be.firing_rate_hz, rel_tol=1e-9, abs_tol=1e-9)
    assert math.isclose(orig.mean_voltage_mv, be.mean_voltage_mv, rel_tol=1e-9, abs_tol=1e-9)
    assert math.isclose(orig.min_voltage_mv, be.min_voltage_mv, rel_tol=1e-9, abs_tol=1e-9)
    assert math.isclose(orig.max_voltage_mv, be.max_voltage_mv, rel_tol=1e-9, abs_tol=1e-9)
    assert math.isclose(orig.mean_isi_ms, be.mean_isi_ms, rel_tol=1e-9, abs_tol=1e-9)
    assert math.isclose(orig.isi_std_ms, be.isi_std_ms, rel_tol=1e-9, abs_tol=1e-9)
    assert orig.is_suprathreshold == be.is_suprathreshold

    for t1, t2 in zip(orig.time, be.time):
        assert math.isclose(float(t1), t2, rel_tol=1e-12, abs_tol=1e-12)
    for v1, v2 in zip(orig.voltage, be.voltage):
        assert math.isclose(float(v1), v2, rel_tol=1e-10, abs_tol=1e-10)
    for th1, th2 in zip(orig.effective_threshold, be.effective_threshold):
        assert math.isclose(float(th1), th2, rel_tol=1e-10, abs_tol=1e-10)
    assert [bool(r) for r in orig.refractory_state] == be.refractory_state


@pytest.mark.parametrize(
    "activation",
    [
        "Step (Binary Threshold)",
        "Sigmoid (Logistic)",
        "ReLU (Rectified Linear)",
        "Tanh (Hyperbolic Tangent)",
        "Linear (Identity)",
    ],
)
def test_artificial_neuron_exact_equivalence(activation):
    weights = [0.8, 1.5, -0.5]
    inputs = [1.2, -0.8, 2.0]
    bias = 0.5

    orig = OrigArtificialNeuron(weights=weights, bias=bias, activation_name=activation)
    be = BackendArtificialNeuron(weights=weights, bias=bias, activation_name=activation)

    assert math.isclose(orig.compute_weighted_sum(inputs), be.compute_weighted_sum(inputs), abs_tol=1e-12)
    assert math.isclose(orig.forward(inputs), be.forward(inputs), abs_tol=1e-12)
    for c1, c2 in zip(orig.compute_contributions(inputs), be.compute_contributions(inputs)):
        assert math.isclose(c1, c2, abs_tol=1e-12)
