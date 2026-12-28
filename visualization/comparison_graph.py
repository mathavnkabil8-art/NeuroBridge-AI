"""
NeuroBridge AI — Biological vs Artificial Neuron Visualizer
Generates interactive Plotly figures comparing biological electrophysiology
with artificial neural network (ANN) weighted sum and activation mechanics.
"""

from typing import List
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from simulation.artificial_model import ArtificialNeuron, ACTIVATION_FUNCTIONS
from config.settings import THEME_COLORS


def create_activation_function_figure(
    neuron: ArtificialNeuron,
    inputs: List[float],
    z_range: float = 6.0
) -> go.Figure:
    """
    Plots the continuous activation function curve y = f(z) and highlights
    the exact operating point computed from the current inputs, weights, and bias.
    """
    z_current = neuron.compute_weighted_sum(inputs)
    y_current = neuron.forward(inputs)

    # Generate sampling curve for activation function
    z_samples = np.linspace(-z_range, z_range, 300)
    func = neuron.activation_func
    y_samples = [func(z_val) for z_val in z_samples]

    fig = go.Figure()

    # 1. Activation Function Curve
    fig.add_trace(go.Scatter(
        x=z_samples,
        y=y_samples,
        mode="lines",
        name=f"{neuron.activation_name} Curve",
        line=dict(color=THEME_COLORS["secondary"], width=2.8),
        hovertemplate="Net Sum z: %{x:.2f}<br>Output y: %{y:.3f}<extra></extra>"
    ))

    # 2. Operating Point Marker
    fig.add_trace(go.Scatter(
        x=[z_current],
        y=[y_current],
        mode="markers",
        name=f"Current Operating Point (z={z_current:.2f}, y={y_current:.3f})",
        marker=dict(
            color=THEME_COLORS["accent_rose"],
            size=14,
            symbol="star",
            line=dict(color="#FFFFFF", width=1.5)
        ),
        hovertemplate="Operating Point<br>z = %{x:.2f}<br>y = %{y:.3f}<extra></extra>"
    ))

    # Vertical reference line to operating point
    fig.add_vline(
        x=z_current,
        line=dict(color=THEME_COLORS["accent_amber"], width=1.2, dash="dash")
    )

    fig.update_layout(
        title=dict(
            text=f"Artificial Neuron Activation Response — {neuron.activation_name}",
            font=dict(family="Segoe UI, Roboto, sans-serif", size=15, color=THEME_COLORS["text_main"]),
            x=0.02, y=0.95
        ),
        xaxis=dict(
            title=dict(text="Net Linear Sum: z = ∑(wᵢ · xᵢ) + b", font=dict(color=THEME_COLORS["text_main"], size=12)),
            tickfont=dict(color=THEME_COLORS["text_muted"]),
            gridcolor=THEME_COLORS["grid_color"],
            range=[-z_range, z_range]
        ),
        yaxis=dict(
            title=dict(text="Neuron Activation Output y = f(z)", font=dict(color=THEME_COLORS["text_main"], size=12)),
            tickfont=dict(color=THEME_COLORS["text_muted"]),
            gridcolor=THEME_COLORS["grid_color"]
        ),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        legend=dict(
            orientation="h",
            yanchor="bottom", y=1.02,
            xanchor="right", x=1.0,
            font=dict(color=THEME_COLORS["text_main"], size=11),
            bgcolor="rgba(255, 255, 255, 0.95)",
            bordercolor=THEME_COLORS["bg_card_border"],
            borderwidth=1
        ),
        margin=dict(l=50, r=20, t=60, b=45),
        height=380
    )

    return fig


def create_input_contributions_figure(
    neuron: ArtificialNeuron,
    inputs: List[float]
) -> go.Figure:
    """
    Renders a horizontal waterfall / breakdown bar chart displaying each input's
    weighted contribution (w_i * x_i) alongside the constant bias b.
    """
    contributions = neuron.compute_contributions(inputs)
    labels = [f"x{i+1} · w{i+1} ({inputs[i]:.2f} × {neuron.weights[i]:.2f})" for i in range(len(inputs))]
    labels.append(f"Bias b ({neuron.bias:.2f})")
    values = contributions + [neuron.bias]

    colors = [THEME_COLORS["primary"] if v >= 0 else THEME_COLORS["accent_rose"] for v in values]

    fig = go.Figure(go.Bar(
        x=values,
        y=labels,
        orientation="h",
        marker=dict(color=colors, line=dict(color=THEME_COLORS["bg_card_border"], width=1)),
        hovertemplate="Component: %{y}<br>Contribution: %{x:.2f}<extra></extra>"
    ))

    fig.add_vline(x=0, line=dict(color=THEME_COLORS["text_muted"], width=1))

    z_total = sum(values)

    fig.update_layout(
        title=dict(
            text=f"Weighted Component Contributions — Total Net Input z = {z_total:.2f}",
            font=dict(family="Segoe UI, Roboto, sans-serif", size=14, color=THEME_COLORS["text_main"]),
            x=0.02, y=0.95
        ),
        xaxis=dict(
            title=dict(text="Contribution to z", font=dict(color=THEME_COLORS["text_main"], size=11)),
            tickfont=dict(color=THEME_COLORS["text_muted"]),
            gridcolor=THEME_COLORS["grid_color"]
        ),
        yaxis=dict(
            tickfont=dict(color=THEME_COLORS["text_main"], size=11),
            gridcolor=THEME_COLORS["grid_color"]
        ),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        margin=dict(l=140, r=20, t=50, b=40),
        height=280
    )
    return fig
