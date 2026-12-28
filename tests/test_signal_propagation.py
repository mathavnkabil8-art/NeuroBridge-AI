"""
Unit tests for Module 1 Signal Propagation states, stages, and SVG rendering.
"""

import pytest
from visualization.neuron_diagram import generate_signal_propagation_svg
from modules.neuron_explorer import SIGNAL_STAGES_INFO


def test_signal_stages_info_completeness():
    """Verify that all 9 stages (0 through 8) are fully configured with color and description."""
    assert len(SIGNAL_STAGES_INFO) == 9
    for i, (title, color, desc) in enumerate(SIGNAL_STAGES_INFO):
        assert f"Stage {i}" in title
        assert color.startswith("#")
        assert len(desc) > 20


def test_signal_propagation_svg_generation_all_stages():
    """Verify SVG output is well-formed for all 9 stages."""
    for stage_idx in range(9):
        svg = generate_signal_propagation_svg(stage=stage_idx)
        assert "<svg" in svg
        assert "</svg>" in svg
        assert f"STAGE {stage_idx} OF 8" in svg


def test_signal_propagation_bounds():
    """Verify negative and out-of-range stage indices clamp safely."""
    svg_neg = generate_signal_propagation_svg(-1)
    assert "STAGE 0 OF 8" in svg_neg

    svg_high = generate_signal_propagation_svg(99)
    assert "STAGE 8 OF 8" in svg_high
