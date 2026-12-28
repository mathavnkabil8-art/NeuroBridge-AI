"""
Unit tests for absolute and relative refractory period dynamics.
"""

import pytest
import numpy as np
from simulation.neuron_parameters import NeuronParameters
from simulation.simulation_engine import simulate_lif, compare_refractory_scenarios


def test_refractory_period_enforces_minimum_inter_spike_interval():
    """
    Test 6: The inter-spike interval (ISI) must be strictly greater than or equal to
    the absolute refractory period t_ref. No two spikes can occur within t_ref ms.
    """
    t_ref_target = 4.0  # ms
    params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=10.0,
        R_m=10.0,
        I_inj=6.0,  # High current to force rapid re-firing
        t_ref=t_ref_target,
        duration=200.0,
        dt=0.1
    )
    result = simulate_lif(params=params)

    assert result.spike_count >= 3, "Need at least 3 spikes to measure ISIs"
    isis = np.diff(result.spike_times)

    for i, isi in enumerate(isis):
        assert isi >= (t_ref_target - 1e-4), (
            f"ISI at index {i} ({isi:.2f} ms) is shorter than absolute refractory period ({t_ref_target} ms)"
        )


def test_longer_refractory_period_reduces_firing_rate():
    """
    Test that increasing t_ref strictly lowers or bounds the firing rate.
    """
    base_params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=15.0,
        R_m=10.0,
        I_inj=4.0,
        duration=150.0,
        dt=0.1
    )

    res_short, res_long = compare_refractory_scenarios(
        base_params=base_params,
        t_ref_scenario_a=2.0,
        t_ref_scenario_b=8.0
    )

    assert res_short.spike_count > res_long.spike_count, (
        f"Short refractory should yield more spikes ({res_short.spike_count}) than long ({res_long.spike_count})"
    )
    assert res_short.firing_rate_hz > res_long.firing_rate_hz

    # Firing rate must obey the theoretical ceiling 1000 / t_ref
    ceiling_long = 1000.0 / 8.0  # 125 Hz
    assert res_long.firing_rate_hz <= ceiling_long


def test_relative_refractory_threshold_elevation():
    """
    Test relative refractory period: effective threshold is elevated above baseline
    immediately after the absolute refractory period ends, then decays back to baseline.
    """
    params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=20.0,
        R_m=10.0,
        I_inj=3.0,
        t_ref=2.0,
        duration=100.0,
        dt=0.1,
        enable_relative_refractory=True,
        rel_ref_scale=10.0,
        rel_ref_decay=5.0
    )
    result = simulate_lif(params=params)

    # Effective threshold should rise above baseline (-55.0) after a spike
    max_threshold = np.max(result.effective_threshold)
    assert max_threshold > params.V_thresh, "Relative refractory did not elevate effective threshold"


def test_simulate_lif_accepts_relative_refractory_kwargs():
    """
    Regression test for Issue 1:
    simulate_lif() must accept rel_ref_decay, rel_ref_elevation, rel_ref_scale,
    and enable_relative_refractory without throwing TypeError.
    """
    p_base = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=20.0,
        R_m=10.0,
        I_inj=3.2,
        t_ref=2.5,
        duration=120.0,
        dt=0.1
    )

    # Exact invocation shape that triggered the previous crash in modules/refractory_period.py
    res = simulate_lif(
        params=p_base,
        enable_relative_refractory=True,
        rel_ref_decay=6.0,
        rel_ref_elevation=15.0
    )

    assert res is not None
    assert res.parameters.enable_relative_refractory is True
    assert res.parameters.rel_ref_decay == 6.0
    assert res.parameters.rel_ref_scale == 15.0
    assert res.parameters.rel_ref_elevation == 15.0
    assert len(res.effective_threshold) == len(res.time)
    assert np.max(res.effective_threshold) > -55.0


def test_simulate_lif_keyword_parameter_overrides():
    """Verify simulate_lif keyword arguments override properties on base params."""
    p_base = NeuronParameters(I_inj=1.0, duration=100.0, dt=0.1)
    
    # Override I_inj from 1.0 to 4.5 via kwargs
    res = simulate_lif(params=p_base, I_inj=4.5)
    assert res.parameters.I_inj == 4.5
    assert res.spike_count > 0


def test_relative_refractory_exponential_decay_dynamics():
    """
    Verify mathematical formulation of relative refractory recovery:
    Threshold elevates by ΔV then decays with exponential constant τ_rel:
    ΔV(t) = ΔV_initial * exp(-t / τ_rel)
    """
    rel_elevation = 12.0
    rel_decay = 4.0
    t_ref = 3.0
    base_thresh = -55.0

    res = simulate_lif(
        resting_potential=-70.0,
        threshold=base_thresh,
        reset_potential=-70.0,
        membrane_time_constant=20.0,
        resistance=10.0,
        input_current=4.0,
        refractory_period=t_ref,
        duration=150.0,
        dt=0.1,
        enable_relative_refractory=True,
        rel_ref_scale=rel_elevation,
        rel_ref_decay=rel_decay
    )

    assert len(res.spike_times) >= 1, "Expected at least one spike"
    first_spike = res.spike_times[0]
    
    # Check effective threshold 2.0 ms after absolute refractory ends
    t_eval = first_spike + t_ref + 2.0
    idx_eval = int(np.round(t_eval / 0.1))
    
    expected_elevation = rel_elevation * np.exp(-2.0 / rel_decay)
    expected_threshold = base_thresh + expected_elevation
    actual_threshold = res.effective_threshold[idx_eval]

    assert abs(actual_threshold - expected_threshold) < 0.25, (
        f"Expected threshold {expected_threshold:.2f} mV, got {actual_threshold:.2f} mV"
    )


def test_invalid_relative_refractory_parameters_raise_error():
    """Verify ParameterValidationError is raised for non-physical relative refractory values."""
    from simulation.neuron_parameters import ParameterValidationError

    with pytest.raises(ParameterValidationError):
        NeuronParameters(rel_ref_decay=-2.0)

    with pytest.raises(ParameterValidationError):
        NeuronParameters(rel_ref_scale=-5.0)
