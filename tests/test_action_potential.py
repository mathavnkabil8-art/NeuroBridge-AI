"""
Unit tests for action potential threshold crossing, spike generation, and reset.
"""

import pytest
import numpy as np
from simulation.neuron_parameters import NeuronParameters
from simulation.simulation_engine import simulate_lif


def test_suprathreshold_generates_spikes():
    """
    Test 3 & 4: An input current greater than rheobase (1.5 nA) must cross
    the threshold and generate action potential spikes.
    """
    params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=20.0,
        R_m=10.0,
        I_inj=2.5,  # Suprathreshold: asymptote is -70 + 25 = -45 mV > -55 mV
        duration=150.0,
        dt=0.1
    )
    result = simulate_lif(params=params)

    assert result.spike_count > 0, "No spikes generated for suprathreshold input"
    assert len(result.spike_times) == result.spike_count
    # All spike times must fall within the simulation duration
    assert np.all(result.spike_times <= params.duration)
    assert np.all(result.spike_times >= 0.0)


def test_voltage_resets_immediately_after_spike():
    """
    Test 5: Directly following a spike event, the membrane potential must be clamped
    to V_reset for the refractory duration.
    """
    params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-75.0,  # Distinct reset value to check exact voltage
        tau_m=20.0,
        R_m=10.0,
        I_inj=3.0,
        t_ref=3.0,
        duration=100.0,
        dt=0.1
    )
    result = simulate_lif(params=params)

    spike_indices = np.where(result.spike_train == 1.0)[0]
    assert len(spike_indices) > 0, "Expected spikes to test reset mechanism"

    for idx in spike_indices:
        # Check that right after the spike point (idx + 1), potential is clamped to V_reset
        if idx + 1 < len(result.voltage):
            assert result.voltage[idx + 1] == pytest.approx(params.V_reset, abs=1e-3), (
                f"Membrane failed to reset to {params.V_reset} mV after spike at index {idx}"
            )


def test_higher_input_current_increases_firing_frequency():
    """
    Test 7: The neuron must exhibit an increasing f-I (frequency-current) curve:
    a higher sustained depolarizing current should increase the spike count and firing rate.
    """
    params_low = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=20.0,
        R_m=10.0,
        I_inj=2.0,
        duration=200.0,
        dt=0.1
    )
    params_high = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=20.0,
        R_m=10.0,
        I_inj=4.0,
        duration=200.0,
        dt=0.1
    )

    res_low = simulate_lif(params=params_low)
    res_high = simulate_lif(params=params_high)

    assert res_high.spike_count > res_low.spike_count, (
        f"Higher current produced fewer/equal spikes ({res_high.spike_count} vs {res_low.spike_count})"
    )
    assert res_high.firing_rate_hz > res_low.firing_rate_hz


def test_simulation_result_attributes_and_spike_properties():
    """
    Regression test for AttributeError: 'SimulationResult' object has no attribute 'is_spike'.
    Validates that is_spike, is_refractory, spike_detected, peak_voltage_mv, and time_to_peak_ms
    exist and match underlying numerical simulation arrays.
    """
    params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=20.0,
        R_m=10.0,
        I_inj=2.5,
        duration=100.0,
        dt=0.1
    )
    result = simulate_lif(params=params)

    # 1. Check attribute existence
    assert hasattr(result, "is_spike"), "SimulationResult must have 'is_spike' attribute/property"
    assert hasattr(result, "is_refractory"), "SimulationResult must have 'is_refractory' attribute/property"
    assert hasattr(result, "spike_detected"), "SimulationResult must have 'spike_detected' attribute/property"
    assert hasattr(result, "peak_voltage_mv"), "SimulationResult must have 'peak_voltage_mv' attribute/property"
    assert hasattr(result, "time_to_peak_ms"), "SimulationResult must have 'time_to_peak_ms' attribute/property"

    # 2. Check types and dimensions
    assert isinstance(result.is_spike, np.ndarray)
    assert isinstance(result.is_refractory, np.ndarray)
    assert len(result.is_spike) == len(result.time)
    assert len(result.is_refractory) == len(result.time)
    assert len(result.voltage) == len(result.time)

    # 3. Check property logic
    assert result.spike_detected is True
    assert result.is_spike.sum() == result.spike_count
    assert result.peak_voltage_mv == pytest.approx(30.0, abs=1e-2)
    assert result.time_to_peak_ms == pytest.approx(result.spike_times[0], abs=1e-3)


def test_subthreshold_no_spike_safety():
    """
    Validates that a subthreshold passive charging simulation (no action potentials)
    does not crash and produces valid, finite metrics and safe property values.
    """
    params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=20.0,
        R_m=10.0,
        I_inj=0.8,  # Strictly subthreshold: asymptote is -70 + 8 = -62 mV < -55 mV
        duration=100.0,
        dt=0.1
    )
    result = simulate_lif(params=params)

    assert result.spike_count == 0
    assert result.spike_detected is False
    assert len(result.spike_times) == 0
    assert not result.is_spike.any()
    assert result.firing_rate_hz == 0.0
    assert result.peak_voltage_mv <= -55.0
    assert result.time_to_peak_ms is not None
    assert 0.0 <= result.time_to_peak_ms <= params.duration

    # Export to DataFrame must remain structurally consistent
    df = result.to_dataframe()
    assert len(df) == len(result.time)
    assert df["is_spike"].sum() == 0


def test_duration_and_dt_scaling_no_index_errors():
    """
    Validates that changing simulation duration and integration step dt
    rescales all time-series arrays consistently without generating index out of bound errors.
    """
    for duration in [40.0, 100.0, 250.0]:
        for dt in [0.05, 0.1, 0.2, 0.5]:
            params = NeuronParameters(
                I_inj=2.2,
                duration=duration,
                dt=dt
            )
            result = simulate_lif(params=params)
            expected_len = int(np.round(duration / dt)) + 1

            assert len(result.time) == expected_len
            assert len(result.voltage) == expected_len
            assert len(result.is_spike) == expected_len
            assert len(result.is_refractory) == expected_len

            # Indexing at arbitrary cursor positions must be safe
            for test_t in [0.0, duration / 2.0, duration]:
                idx = int(np.clip(round(test_t / dt), 0, len(result.time) - 1))
                _ = result.voltage[idx]
                _ = result.is_spike[idx]
                _ = result.is_refractory[idx]


def test_simulation_repeatability():
    """Validates that repeated runs with identical parameters yield strictly deterministic numerical results."""
    params = NeuronParameters(I_inj=2.5, duration=100.0, dt=0.1)
    res1 = simulate_lif(params=params)
    res2 = simulate_lif(params=params)

    assert res1.spike_count == res2.spike_count
    assert np.array_equal(res1.voltage, res2.voltage)
    assert np.array_equal(res1.is_spike, res2.is_spike)
    assert np.array_equal(res1.spike_times, res2.spike_times)


def test_membrane_activity_neuron_svg_generation():
    """Validates that generate_membrane_activity_neuron_svg generates valid XML across biological states."""
    from visualization.neuron_diagram import generate_membrane_activity_neuron_svg

    # State 1: Resting
    svg_rest = generate_membrane_activity_neuron_svg(voltage=-70.0, is_spike=False, is_refractory=False)
    assert "<svg" in svg_rest
    assert "RESTING EQUILIBRIUM" in svg_rest

    # State 2: Depolarizing
    svg_depol = generate_membrane_activity_neuron_svg(voltage=-58.0, is_spike=False, is_refractory=False)
    assert "PASSIVE RC DEPOLARIZING" in svg_depol

    # State 3: Spike Peak
    svg_spike = generate_membrane_activity_neuron_svg(voltage=30.0, is_spike=True, is_refractory=False)
    assert "ACTION POTENTIAL" in svg_spike

    # State 4: Refractory
    svg_ref = generate_membrane_activity_neuron_svg(voltage=-70.0, is_spike=False, is_refractory=True)
    assert "REFRACTORY RECOVERY" in svg_ref
