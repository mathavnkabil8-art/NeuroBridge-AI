"""
NeuroBridge AI — Spike Raster & Frequency Analysis Graphs
Provides Plotly visualizations for spike timing, raster events,
and comparative refractory scenario analysis.
"""

from typing import Tuple, Optional
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from simulation.simulation_engine import SimulationResult
from config.settings import THEME_COLORS


def create_spike_raster_figure(result: SimulationResult) -> go.Figure:
    """
    Renders a spike raster plot showing individual action potential timing events
    along with an instantaneous firing frequency trend.
    """
    fig = go.Figure()
    params = result.parameters

    if len(result.spike_times) > 0:
        # Vertical spike ticks
        for t_spike in result.spike_times:
            fig.add_trace(go.Scatter(
                x=[t_spike, t_spike],
                y=[0.0, 1.0],
                mode="lines",
                line=dict(color=THEME_COLORS["accent_emerald"], width=2.5),
                hoverinfo="text",
                hovertext=f"Spike at {t_spike:.2f} ms",
                showlegend=False
            ))
    else:
        fig.add_annotation(
            text="No action potentials fired (Subthreshold regime)",
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(color=THEME_COLORS["text_muted"], size=14)
        )

    fig.update_layout(
        title=dict(
            text=f"Spike Raster Event Train — Total: {result.spike_count} Spikes",
            font=dict(family="Segoe UI, Roboto, sans-serif", size=15, color=THEME_COLORS["text_main"]),
            x=0.02, y=0.95
        ),
        xaxis=dict(
            title=dict(text="Time (ms)", font=dict(color=THEME_COLORS["text_main"], size=12)),
            tickfont=dict(color=THEME_COLORS["text_muted"]),
            gridcolor=THEME_COLORS["grid_color"],
            range=[0, params.duration]
        ),
        yaxis=dict(
            showticklabels=False,
            range=[-0.2, 1.2],
            gridcolor=THEME_COLORS["grid_color"]
        ),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        margin=dict(l=40, r=20, t=50, b=40),
        height=180
    )
    return fig


def create_refractory_comparison_figure(
    result_a: SimulationResult,
    result_b: SimulationResult,
    label_a: str = "Scenario A (Short Refractory)",
    label_b: str = "Scenario B (Long Refractory)"
) -> go.Figure:
    """
    Renders a synchronized 2-row subplot comparing membrane potential dynamics,
    spike times, and refractory intervals between two distinct refractory durations.
    """
    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.12,
        subplot_titles=(
            f"{label_a}: t_ref = {result_a.parameters.t_ref:.1f} ms | "
            f"Spikes: {result_a.spike_count} | Freq: {result_a.firing_rate_hz:.1f} Hz",
            f"{label_b}: t_ref = {result_b.parameters.t_ref:.1f} ms | "
            f"Spikes: {result_b.spike_count} | Freq: {result_b.firing_rate_hz:.1f} Hz"
        )
    )

    # Styling subplot titles
    for annotation in fig["layout"]["annotations"]:
        annotation["font"] = dict(color=THEME_COLORS["text_main"], size=13)

    # ------------------ Row 1: Scenario A ------------------
    fig.add_trace(go.Scatter(
        x=result_a.time,
        y=result_a.voltage,
        name=label_a,
        line=dict(color=THEME_COLORS["secondary"], width=2.0),
        hovertemplate="Time: %{x:.2f} ms<br>V: %{y:.2f} mV<extra></extra>"
    ), row=1, col=1)

    # Threshold A
    fig.add_hline(
        y=result_a.parameters.V_thresh,
        line=dict(color=THEME_COLORS["accent_amber"], width=1.5, dash="dash"),
        row=1, col=1
    )

    # ------------------ Row 2: Scenario B ------------------
    fig.add_trace(go.Scatter(
        x=result_b.time,
        y=result_b.voltage,
        name=label_b,
        line=dict(color=THEME_COLORS["accent_purple"], width=2.0),
        hovertemplate="Time: %{x:.2f} ms<br>V: %{y:.2f} mV<extra></extra>"
    ), row=2, col=1)

    # Threshold B
    fig.add_hline(
        y=result_b.parameters.V_thresh,
        line=dict(color=THEME_COLORS["accent_amber"], width=1.5, dash="dash"),
        row=2, col=1
    )

    # Highlight refractory zones in Scenario B to clearly demonstrate extended quiet window
    for t_spike in result_b.spike_times:
        t_end = min(t_spike + result_b.parameters.t_ref, result_b.parameters.duration)
        fig.add_vrect(
            x0=t_spike, x1=t_end,
            fillcolor="#DC2626",
            opacity=0.12,
            layer="below", line_width=0,
            row=2, col=1
        )

    # Layout styling
    fig.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        legend=dict(
            orientation="h",
            yanchor="bottom", y=1.05,
            xanchor="right", x=1.0,
            font=dict(color=THEME_COLORS["text_main"], size=11),
            bgcolor="rgba(255, 255, 255, 0.95)",
            bordercolor=THEME_COLORS["bg_card_border"],
            borderwidth=1
        ),
        margin=dict(l=60, r=30, t=70, b=50),
        height=520
    )

    fig.update_xaxes(
        title_text="Time (ms)",
        row=2, col=1,
        gridcolor=THEME_COLORS["grid_color"],
        tickfont=dict(color=THEME_COLORS["text_muted"])
    )
    fig.update_xaxes(
        gridcolor=THEME_COLORS["grid_color"],
        tickfont=dict(color=THEME_COLORS["text_muted"]),
        row=1, col=1
    )
    fig.update_yaxes(
        title_text="Potential (mV)",
        row=1, col=1,
        gridcolor=THEME_COLORS["grid_color"],
        tickfont=dict(color=THEME_COLORS["text_muted"])
    )
    fig.update_yaxes(
        title_text="Potential (mV)",
        row=2, col=1,
        gridcolor=THEME_COLORS["grid_color"],
        tickfont=dict(color=THEME_COLORS["text_muted"])
    )

    return fig
