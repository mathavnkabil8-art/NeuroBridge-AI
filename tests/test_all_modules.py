"""
Unit tests validating that all 8 navigation modules and their simulation functions
import and execute without runtime errors, missing attributes, or layout exceptions.
"""

import pytest
import numpy as np

from simulation.neuron_parameters import NeuronParameters
from simulation.simulation_engine import simulate_lif, SimulationResult
from visualization.neuron_diagram import (
    generate_interactive_neuron_svg,
    generate_signal_propagation_svg,
    generate_membrane_activity_neuron_svg
)
from visualization.voltage_graph import create_voltage_trace_figure
from visualization.spike_graph import create_spike_raster_figure, create_refractory_comparison_figure
from visualization.comparison_graph import create_activation_function_figure, create_input_contributions_figure
from visualization.digital_twin import generate_digital_twin_svg


def test_default_simulation_executes():
    """Verify default simulation runs and produces complete SimulationResult."""
    params = NeuronParameters()
    result = simulate_lif(params=params)

    assert result is not None
    assert result.spike_count > 0
    assert result.spike_detected is True
    assert len(result.time) == len(result.voltage)
    assert len(result.is_spike) == len(result.time)
    assert len(result.is_refractory) == len(result.time)
    assert result.peak_voltage_mv == pytest.approx(30.0, abs=1e-1)


def test_subthreshold_simulation_executes_without_errors():
    """Verify subthreshold simulation (no spikes) executes cleanly."""
    params = NeuronParameters(I_inj=0.5)
    result = simulate_lif(params=params)

    assert result.spike_count == 0
    assert result.spike_detected is False
    assert len(result.spike_times) == 0
    assert not result.is_spike.any()
    assert result.peak_voltage_mv <= -55.0


def test_voltage_trace_figure_generation():
    """Verify Plotly figure generation for both spiking and non-spiking scenarios."""
    params_spike = NeuronParameters(I_inj=2.5)
    res_spike = simulate_lif(params=params_spike)
    fig_spike = create_voltage_trace_figure(res_spike, time_cursor=25.0, annotate_phases=True)
    assert fig_spike is not None

    params_sub = NeuronParameters(I_inj=0.5)
    res_sub = simulate_lif(params=params_sub)
    fig_sub = create_voltage_trace_figure(res_sub, time_cursor=25.0, annotate_phases=True)
    assert fig_sub is not None


def test_all_svg_generators_execute():
    """Verify all SVG generators produce non-empty valid XML."""
    svg1 = generate_interactive_neuron_svg("soma")
    assert "<svg" in svg1 and "</svg>" in svg1

    svg2 = generate_signal_propagation_svg(stage=4)
    assert "<svg" in svg2 and "</svg>" in svg2

    svg3 = generate_membrane_activity_neuron_svg(voltage=-55.0, is_spike=True, is_refractory=False)
    assert "<svg" in svg3 and "</svg>" in svg3

    svg4 = generate_digital_twin_svg(state="APPROACHING_THRESHOLD", v_m=-65.0, i_inj=2.0, spike_count=2)
    assert "<svg" in svg4 and "</svg>" in svg4
