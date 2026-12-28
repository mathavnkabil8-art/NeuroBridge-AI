"""
Unit tests for the Leaky Integrate-and-Fire (LIF) numerical simulation core.
"""

import pytest
import numpy as np
from simulation.neuron_parameters import NeuronParameters, ParameterValidationError
from simulation.lif_model import run_lif_simulation
from simulation.simulation_engine import simulate_lif


def test_zero_current_maintains_resting_potential():
    """
    Test 1: With zero injected current (I_inj = 0.0 nA), the membrane potential
    should remain stably at resting potential V_rest throughout the simulation.
    """
    params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        I_inj=0.0,
        duration=50.0,
        dt=0.1
    )
    result = simulate_lif(params=params)

    # Voltage array should stay within numerical tolerance of V_rest
    assert np.allclose(result.voltage, -70.0, atol=1e-5), "Membrane drifted from V_rest with 0 nA current"
    assert result.spike_count == 0, "Spikes occurred without input current"
    assert len(result.spike_times) == 0


def test_subthreshold_input_behavior():
    """
    Test 2: When I_inj < I_rheobase, membrane potential must charge asymptotically
    toward V_inf = V_rest + R_m * I_inj, never crossing V_thresh, resulting in 0 spikes.
    """
    # Rheobase is (-55 - (-70)) / 10 = 1.5 nA. We inject 1.0 nA (subthreshold).
    # Theoretical asymptote is -70 + (10 * 1.0) = -60.0 mV.
    params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=20.0,
        R_m=10.0,
        I_inj=1.0,
        duration=120.0,
        dt=0.1
    )
    result = simulate_lif(params=params)

    assert result.spike_count == 0, "Subthreshold current triggered unexpected spike"
    # Final voltage should approach theoretical asymptote (-60 mV)
    v_final = result.voltage[-1]
    expected_asymptote = -60.0
    assert abs(v_final - expected_asymptote) < 0.2, (
        f"Final voltage ({v_final:.2f} mV) did not reach asymptote ({expected_asymptote} mV)"
    )
    # Voltage must strictly remain below threshold throughout
    assert np.all(result.voltage < params.V_thresh)


def test_invalid_parameters_throw_exceptions():
    """
    Test 8: Ensure ParameterValidationError is raised for unphysical or unstable inputs.
    """
    # Negative duration
    with pytest.raises(ParameterValidationError, match="duration must be positive"):
        NeuronParameters(duration=-10.0)

    # dt <= 0
    with pytest.raises(ParameterValidationError, match="dt must be positive"):
        NeuronParameters(dt=0.0)

    # dt too coarse
    with pytest.raises(ParameterValidationError, match="too coarse"):
        NeuronParameters(dt=2.5)

    # Threshold below or equal to resting potential
    with pytest.raises(ParameterValidationError, match="strictly greater than resting"):
        NeuronParameters(V_rest=-60.0, V_thresh=-65.0)

    # Negative resistance
    with pytest.raises(ParameterValidationError, match="strictly positive"):
        NeuronParameters(R_m=-5.0)

    # Negative time constant
    with pytest.raises(ParameterValidationError, match="strictly positive"):
        NeuronParameters(tau_m=0.0)


def test_array_dimensions_and_step_counts():
    """
    Test numerical alignment: time and voltage arrays must have identical matching length.
    """
    params = NeuronParameters(duration=100.0, dt=0.2)
    result = simulate_lif(params=params)

    expected_len = int(np.round(100.0 / 0.2)) + 1
    assert len(result.time) == expected_len
    assert len(result.voltage) == expected_len
    assert len(result.spike_train) == expected_len
    assert len(result.refractory_state) == expected_len


def test_csv_export_dataframe():
    """
    Test CSV Export: to_dataframe() produces a valid DataFrame with all expected
    columns and types for time-series export.
    """
    params = NeuronParameters(duration=50.0, dt=0.5, I_inj=2.0)
    result = simulate_lif(params=params)
    df = result.to_dataframe()

    expected_cols = ["time_ms", "voltage_mv", "is_spike", "is_refractory", "effective_threshold_mv", "input_current_na"]
    for col in expected_cols:
        assert col in df.columns, f"Missing column {col} in CSV export DataFrame"

    assert len(df) == len(result.time)
    assert df["is_spike"].isin([0, 1]).all()
    assert df["is_refractory"].isin([0, 1]).all()


def test_rheobase_and_frequency_ceiling_properties():
    """
    Test theoretical calculation properties on NeuronParameters.
    """
    params = NeuronParameters(V_rest=-70.0, V_thresh=-55.0, R_m=10.0, t_ref=2.5)
    # I_rheo = (-55 - (-70)) / 10 = 1.5 nA
    assert params.rheobase_current == pytest.approx(1.5, abs=1e-5)
    # f_max = 1000 / 2.5 = 400.0 Hz
    assert params.max_theoretical_frequency == pytest.approx(400.0, abs=1e-5)
    # V_inf = -70 + (10 * 2.0) = -50.0 mV
    assert params.asymptotic_potential == pytest.approx(-50.0, abs=1e-5)

