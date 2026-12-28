"""
NeuroBridge AI — Membrane Potential Voltage Graph Module
Generates high-contrast, publication-quality Plotly interactive charts
for the Leaky Integrate-and-Fire membrane potential trajectories.
"""

from typing import Optional
import numpy as np
import plotly.graph_objects as go

from simulation.simulation_engine import SimulationResult
from config.settings import THEME_COLORS


def create_voltage_trace_figure(
    result: SimulationResult,
    show_spikes: bool = True,
    show_threshold: bool = True,
    show_rest: bool = True,
    show_refractory_zones: bool = True,
    time_cursor: Optional[float] = None,
    title: Optional[str] = None,
    annotate_phases: bool = False
) -> go.Figure:
    """
    Renders an interactive Plotly figure displaying the membrane potential V_m(t),
    threshold boundaries, resting baseline, spike events, and optional playback time cursor.
    """
    fig = go.Figure()
    params = result.parameters
    time = result.time
    voltage = result.voltage

    # 1. Main Membrane Potential Trace
    fig.add_trace(go.Scatter(
        x=time,
        y=voltage,
        mode="lines",
        name="Membrane Potential V<sub>m</sub>(t)",
        line=dict(color=THEME_COLORS["primary"], width=2.4),
        hovertemplate="Time: %{x:.2f} ms<br>Potential: %{y:.2f} mV<extra></extra>"
    ))

    # 2. Threshold Reference Line
    if show_threshold:
        if params.enable_relative_refractory:
            # Dynamic effective threshold
            fig.add_trace(go.Scatter(
                x=time,
                y=result.effective_threshold,
                mode="lines",
                name="Effective Threshold V<sub>thresh</sub>(t)",
                line=dict(color=THEME_COLORS["accent_amber"], width=1.8, dash="dash"),
                hovertemplate="Time: %{x:.2f} ms<br>Threshold: %{y:.2f} mV<extra></extra>"
            ))
        else:
            # Static threshold
            fig.add_hline(
                y=params.V_thresh,
                line=dict(color=THEME_COLORS["accent_amber"], width=1.8, dash="dash"),
                annotation_text=f"Firing Threshold ({params.V_thresh} mV)",
                annotation_position="top right",
                annotation_font=dict(color=THEME_COLORS["accent_amber"], size=11)
            )

    # 3. Resting Potential Reference Line
    if show_rest:
        fig.add_hline(
            y=params.V_rest,
            line=dict(color=THEME_COLORS["text_muted"], width=1.4, dash="dot"),
            annotation_text=f"Resting Potential ({params.V_rest} mV)",
            annotation_position="bottom right",
            annotation_font=dict(color=THEME_COLORS["text_muted"], size=11)
        )

    # 4. Spike Event Markers
    if show_spikes and len(result.spike_times) > 0:
        spike_voltages = [params.spike_peak] * len(result.spike_times)
        fig.add_trace(go.Scatter(
            x=result.spike_times,
            y=spike_voltages,
            mode="markers",
            name=f"Spike Events (Count: {result.spike_count})",
            marker=dict(
                symbol="diamond",
                size=9,
                color="#7C3AED",
                line=dict(color="#FFFFFF", width=1.5)
            ),
            hovertemplate="Spike Event<br>Time: %{x:.2f} ms<extra></extra>"
        ))

    # 5. Refractory Period Indicators
    if show_refractory_zones and len(result.spike_times) > 0:
        for t_spike in result.spike_times:
            t_end = min(t_spike + params.t_ref, params.duration)
            fig.add_vrect(
                x0=t_spike,
                x1=t_end,
                fillcolor="rgba(220, 38, 38, 0.08)",
                opacity=0.9,
                layer="below",
                line_width=0,
                annotation_text="",
            )

    # 5b. Scientific Biological Phase Annotations
    if annotate_phases:
        if result.spike_count > 0:
            first_spk = float(result.spike_times[0])
            # Phase 1: Resting Potential
            fig.add_annotation(
                x=0, y=params.V_rest,
                text="1. Resting Potential",
                showarrow=True, arrowhead=2, arrowsize=1, arrowwidth=1.2,
                arrowcolor=THEME_COLORS["secondary"],
                font=dict(size=10, color=THEME_COLORS["secondary"]),
                ax=-20, ay=-25
            )
            # Phase 2 & 3: Depolarization & Threshold
            t_depol = max(0.0, first_spk - (params.tau_m * 0.4))
            v_depol = (params.V_rest + params.V_thresh) / 2.0
            fig.add_annotation(
                x=t_depol, y=v_depol,
                text="2. Depolarization",
                showarrow=True, arrowhead=2, arrowsize=1, arrowwidth=1.2,
                arrowcolor="#38BDF8",
                font=dict(size=10, color="#38BDF8"),
                ax=-30, ay=-30
            )
            # Phase 4: Peak / Overshoot
            fig.add_annotation(
                x=first_spk, y=params.spike_peak,
                text="3. Peak (+30 mV)",
                showarrow=True, arrowhead=2, arrowsize=1, arrowwidth=1.2,
                arrowcolor=THEME_COLORS["accent_rose"],
                font=dict(size=10, color=THEME_COLORS["accent_rose"]),
                ax=0, ay=-28
            )
            # Phase 5: Repolarization & Hyperpolarization Reset
            t_reset = min(first_spk + (params.dt * 2), params.duration)
            fig.add_annotation(
                x=t_reset, y=params.V_reset,
                text="4. Repol / Reset",
                showarrow=True, arrowhead=2, arrowsize=1, arrowwidth=1.2,
                arrowcolor="#A78BFA",
                font=dict(size=10, color="#A78BFA"),
                ax=35, ay=-20
            )
            # Phase 6: Refractory Recovery
            t_recov = min(first_spk + params.t_ref, params.duration)
            fig.add_annotation(
                x=t_recov, y=params.V_reset + 2.0,
                text="5. Refractory Recovery",
                showarrow=True, arrowhead=2, arrowsize=1, arrowwidth=1.2,
                arrowcolor="#10B981",
                font=dict(size=10, color="#10B981"),
                ax=40, ay=25
            )
        else:
            # Subthreshold passive charging phases
            fig.add_annotation(
                x=0, y=params.V_rest,
                text="1. Resting Potential",
                showarrow=True, arrowhead=2, arrowsize=1, arrowwidth=1.2,
                arrowcolor=THEME_COLORS["secondary"],
                font=dict(size=10, color=THEME_COLORS["secondary"]),
                ax=-20, ay=-25
            )
            asymp_v = min(params.asymptotic_potential, params.V_thresh - 0.5)
            fig.add_annotation(
                x=params.duration * 0.75, y=asymp_v,
                text="2. Subthreshold Asymptote (No Spike)",
                showarrow=True, arrowhead=2, arrowsize=1, arrowwidth=1.2,
                arrowcolor=THEME_COLORS["accent_amber"],
                font=dict(size=10, color=THEME_COLORS["accent_amber"]),
                ax=0, ay=-30
            )

    # 6. Optional Time Cursor (Playback Scrubber)
    if time_cursor is not None:
        fig.add_vline(
            x=time_cursor,
            line=dict(color="#FFB547", width=2.5, dash="dot"),
            annotation_text=f"t = {time_cursor:.1f} ms",
            annotation_position="top left",
            annotation_font=dict(color="#FFB547", size=11, family="monospace")
        )

    # 7. Styling and Layout
    chart_title = title or (
        f"Membrane Potential Dynamics — {result.spike_count} Spikes "
        f"({result.firing_rate_hz:.1f} Hz)"
    )

    fig.update_layout(
        title=dict(
            text=chart_title,
            font=dict(family="Segoe UI, Roboto, sans-serif", size=16, color=THEME_COLORS["text_main"]),
            x=0.02,
            y=0.96
        ),
        xaxis=dict(
            title=dict(text="Time (ms)", font=dict(color=THEME_COLORS["text_main"], size=13)),
            tickfont=dict(color=THEME_COLORS["text_muted"]),
            gridcolor=THEME_COLORS["grid_color"],
            zerolinecolor=THEME_COLORS["grid_color"],
            showgrid=True,
            range=[0, params.duration]
        ),
        yaxis=dict(
            title=dict(text="Membrane Potential (mV)", font=dict(color=THEME_COLORS["text_main"], size=13)),
            tickfont=dict(color=THEME_COLORS["text_muted"]),
            gridcolor=THEME_COLORS["grid_color"],
            zerolinecolor=THEME_COLORS["grid_color"],
            showgrid=True,
            range=[params.V_rest - 10.0, params.spike_peak + 10.0]
        ),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1.0,
            font=dict(color=THEME_COLORS["text_main"], size=11),
            bgcolor="rgba(255, 255, 255, 0.92)",
            bordercolor="#E2E8F0",
            borderwidth=1
        ),
        margin=dict(l=60, r=30, t=70, b=50),
        hovermode="closest",
        height=450
    )

    return fig
