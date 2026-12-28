"""
Unit tests for the Neural Digital Twin and Signal Propagation vector generators.
"""

import pytest
from visualization.digital_twin import generate_digital_twin_svg
from visualization.neuron_diagram import generate_signal_propagation_svg


def test_digital_twin_svg_generation():
    """Verify digital twin SVG generates properly across all 5 states."""
    states = ["RESTING", "RECEIVING_INPUT", "APPROACHING_THRESHOLD", "FIRING", "REFRACTORY_RECOVERY"]
    
    for s in states:
        svg = generate_digital_twin_svg(
            state=s,
            v_m=-60.0,
            v_thresh=-55.0,
            v_rest=-70.0,
            i_inj=2.0,
            spike_count=3
        )
        assert "<svg" in svg
        assert "</svg>" in svg
        assert "DIGITAL TWIN STATUS" in svg
        assert "-60.0 mV" in svg


def test_signal_propagation_svg_stages():
    """Verify all 8+1 signal propagation stages generate valid SVG with expected titles."""
    for stage in range(9):
        svg = generate_signal_propagation_svg(stage)
        assert "<svg" in svg
        assert "</svg>" in svg
        assert f"STAGE {stage} OF 8" in svg

    # Boundary handling
    svg_under = generate_signal_propagation_svg(-5)
    assert "STAGE 0 OF 8" in svg_under

    svg_over = generate_signal_propagation_svg(99)
    assert "STAGE 8 OF 8" in svg_over
