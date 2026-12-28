"""
NeuroBridge AI — Asset and High-Resolution Figure Generator
Generates genuine publication-quality figures directly from the simulation engine
and saves them to deliverables/screenshots/ for inclusion in the Word report and PowerPoint presentation.
"""

import os
import sys

# Ensure root workspace directory is on sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib
# Set non-interactive backend
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from simulation.neuron_parameters import NeuronParameters
from simulation.simulation_engine import simulate_lif, compare_refractory_scenarios
from simulation.artificial_model import ArtificialNeuron, sigmoid_activation, step_activation


def setup_style():
    """Configures clean scientific dark-mode and light-mode styles for publication figures."""
    plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
    plt.rcParams["font.sans-serif"] = "DejaVu Sans"
    plt.rcParams["axes.edgecolor"] = "#CBD5E1"
    plt.rcParams["axes.linewidth"] = 1.0


def generate_action_potential_figure(output_path: str):
    """Generates genuine high-resolution Action Potential simulation graph."""
    params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=20.0,
        R_m=10.0,
        I_inj=2.5,
        t_ref=3.0,
        duration=150.0,
        dt=0.1
    )
    result = simulate_lif(params=params)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), gridspec_kw={"height_ratios": [3.5, 1]}, sharex=True)
    fig.patch.set_facecolor("#0B1120")
    ax1.set_facecolor("#0F172A")
    ax2.set_facecolor("#0F172A")

    # Membrane Potential Trace
    ax1.plot(result.time, result.voltage, color="#38BDF8", linewidth=2.0, label="Membrane Potential $V_m(t)$")
    ax1.axhline(params.V_thresh, color="#F59E0B", linestyle="--", linewidth=1.5, label=f"Threshold ($V_{{thresh}} = {params.V_thresh}$ mV)")
    ax1.axhline(params.V_rest, color="#94A3B8", linestyle=":", linewidth=1.2, label=f"Resting ($V_{{rest}} = {params.V_rest}$ mV)")

    # Spike Markers & Refractory Zones
    if len(result.spike_times) > 0:
        ax1.scatter(result.spike_times, [params.spike_peak] * len(result.spike_times),
                    color="#F43F5E", s=45, marker="D", zorder=5, label=f"Spikes ({result.spike_count})")
        for t_sp in result.spike_times:
            ax1.axvspan(t_sp, min(t_sp + params.t_ref, params.duration), color="#F43F5E", alpha=0.15)

    ax1.set_ylabel("Membrane Potential (mV)", color="#F8FAFC", fontsize=11, fontweight="bold")
    ax1.set_title(f"NeuroBridge AI — Leaky Integrate-and-Fire Simulation ({result.spike_count} Spikes, {result.firing_rate_hz:.1f} Hz)",
                  color="#F8FAFC", fontsize=13, fontweight="bold", pad=12)
    ax1.tick_params(colors="#94A3B8")
    ax1.grid(color="#1E293B", linestyle="--", alpha=0.6)
    ax1.legend(loc="upper right", facecolor="#1E293B", edgecolor="#334155", labelcolor="#F8FAFC", fontsize=9)
    ax1.set_ylim(-80, 40)

    # Spike Raster Event Track
    if len(result.spike_times) > 0:
        ax2.vlines(result.spike_times, 0, 1, color="#10B981", linewidth=2.0)
    ax2.set_xlabel("Time (ms)", color="#F8FAFC", fontsize=11, fontweight="bold")
    ax2.set_ylabel("Spikes", color="#F8FAFC", fontsize=10, fontweight="bold")
    ax2.set_yticks([])
    ax2.set_xlim(0, params.duration)
    ax2.tick_params(colors="#94A3B8")
    ax2.grid(color="#1E293B", linestyle="--", alpha=0.6)

    plt.tight_layout()
    plt.savefig(output_path, dpi=200, facecolor=fig.get_facecolor(), edgecolor="none")
    plt.close()
    print(f"Generated: {output_path}")


def generate_refractory_comparison_figure(output_path: str):
    """Generates genuine high-resolution Refractory Period comparative graph."""
    base = NeuronParameters(V_rest=-70.0, V_thresh=-55.0, V_reset=-70.0, tau_m=15.0, R_m=10.0, I_inj=3.2, duration=140.0, dt=0.1)
    res_a, res_b = compare_refractory_scenarios(base, t_ref_scenario_a=1.5, t_ref_scenario_b=8.0)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6.5), sharex=True)
    fig.patch.set_facecolor("#0B1120")
    ax1.set_facecolor("#0F172A")
    ax2.set_facecolor("#0F172A")

    # Scenario A (Short Refractory)
    ax1.plot(res_a.time, res_a.voltage, color="#06B6D4", linewidth=1.8,
             label=f"Scenario A ($t_{{ref}} = 1.5$ ms): {res_a.spike_count} Spikes ({res_a.firing_rate_hz:.1f} Hz)")
    ax1.axhline(-55.0, color="#F59E0B", linestyle="--", alpha=0.7)
    ax1.set_ylabel("Potential (mV)", color="#F8FAFC", fontsize=10, fontweight="bold")
    ax1.set_title("Controlled Refractory Comparison: Short (1.5 ms) vs Long (8.0 ms)",
                  color="#F8FAFC", fontsize=13, fontweight="bold", pad=10)
    ax1.tick_params(colors="#94A3B8")
    ax1.grid(color="#1E293B", linestyle="--", alpha=0.6)
    ax1.legend(loc="upper right", facecolor="#1E293B", edgecolor="#334155", labelcolor="#F8FAFC", fontsize=9.5)
    ax1.set_ylim(-80, 40)

    # Scenario B (Long Refractory)
    ax2.plot(res_b.time, res_b.voltage, color="#A855F7", linewidth=1.8,
             label=f"Scenario B ($t_{{ref}} = 8.0$ ms): {res_b.spike_count} Spikes ({res_b.firing_rate_hz:.1f} Hz)")
    ax2.axhline(-55.0, color="#F59E0B", linestyle="--", alpha=0.7)
    for t_sp in res_b.spike_times:
        ax2.axvspan(t_sp, min(t_sp + 8.0, 140.0), color="#F43F5E", alpha=0.2, label="Refractory Clamp" if t_sp == res_b.spike_times[0] else "")

    ax2.set_xlabel("Time (ms)", color="#F8FAFC", fontsize=11, fontweight="bold")
    ax2.set_ylabel("Potential (mV)", color="#F8FAFC", fontsize=10, fontweight="bold")
    ax2.tick_params(colors="#94A3B8")
    ax2.grid(color="#1E293B", linestyle="--", alpha=0.6)
    ax2.legend(loc="upper right", facecolor="#1E293B", edgecolor="#334155", labelcolor="#F8FAFC", fontsize=9.5)
    ax2.set_ylim(-80, 40)
    ax2.set_xlim(0, 140)

    plt.tight_layout()
    plt.savefig(output_path, dpi=200, facecolor=fig.get_facecolor(), edgecolor="none")
    plt.close()
    print(f"Generated: {output_path}")


def generate_artificial_neuron_figure(output_path: str):
    """Generates genuine high-resolution Artificial Neuron Activation graph."""
    neuron = ArtificialNeuron(weights=[0.8, -1.2, 1.5], bias=0.5, activation_name="Sigmoid (Logistic)")
    inputs = [1.0, 2.0, -1.0]
    z_cur = neuron.compute_weighted_sum(inputs)
    y_cur = neuron.forward(inputs)

    z_vals = np.linspace(-6, 6, 250)
    y_vals = [sigmoid_activation(z) for z in z_vals]

    fig, ax = plt.subplots(figsize=(8, 4.8))
    fig.patch.set_facecolor("#0B1120")
    ax.set_facecolor("#0F172A")

    ax.plot(z_vals, y_vals, color="#38BDF8", linewidth=2.5, label="Sigmoid Activation Curve $\\sigma(z)$")
    ax.scatter([z_cur], [y_cur], color="#F43F5E", s=120, zorder=5, marker="*",
               label=f"Current Operating Point (z={z_cur:.2f}, y={y_cur:.3f})")
    ax.axvline(z_cur, color="#F59E0B", linestyle="--", linewidth=1.2, alpha=0.8)
    ax.axhline(0.5, color="#64748B", linestyle=":", linewidth=1.0)

    ax.set_title("Artificial Neuron Activation Mechanics: $y = \\sigma(\\sum w_i x_i + b)$",
                 color="#F8FAFC", fontsize=12, fontweight="bold", pad=12)
    ax.set_xlabel("Net Weighted Input $z = \\sum (w_i x_i) + b$", color="#F8FAFC", fontsize=10, fontweight="bold")
    ax.set_ylabel("Activation Output $y$", color="#F8FAFC", fontsize=10, fontweight="bold")
    ax.tick_params(colors="#94A3B8")
    ax.grid(color="#1E293B", linestyle="--", alpha=0.6)
    ax.legend(facecolor="#1E293B", edgecolor="#334155", labelcolor="#F8FAFC", fontsize=9.5)
    ax.set_ylim(-0.05, 1.05)

    plt.tight_layout()
    plt.savefig(output_path, dpi=200, facecolor=fig.get_facecolor(), edgecolor="none")
    plt.close()
    print(f"Generated: {output_path}")


def generate_neuron_anatomy_figure(output_path: str):
    """Renders a schematic diagram of the 9 biological neuron regions for the report and presentation."""
    fig, ax = plt.subplots(figsize=(10, 5))
    fig.patch.set_facecolor("#0B1120")
    ax.set_facecolor("#0F172A")

    # Draw Soma
    circle = plt.Circle((0.25, 0.5), 0.12, color="#2563EB", alpha=0.9, ec="#60A5FA", lw=2)
    ax.add_patch(circle)
    # Nucleus
    nuc = plt.Circle((0.25, 0.5), 0.05, color="#8B5CF6", alpha=0.9, ec="#C084FC", lw=1.5)
    ax.add_patch(nuc)

    # Dendrites
    for dy in [-0.2, -0.1, 0.0, 0.1, 0.2]:
        ax.plot([0.25, 0.08], [0.5, 0.5 + dy], color="#38BDF8", lw=2.5, solid_capstyle="round")
        ax.plot([0.08, 0.02], [0.5 + dy, 0.5 + dy + 0.05], color="#38BDF8", lw=1.8)
        ax.scatter([0.02], [0.5 + dy + 0.05], color="#38BDF8", s=30)

    # Axon Hillock
    ax.fill([0.37, 0.43, 0.43, 0.37], [0.54, 0.52, 0.48, 0.46], color="#F43F5E", ec="#FB7185", lw=1.5)

    # Axon core
    ax.plot([0.43, 0.85], [0.5, 0.5], color="#F59E0B", lw=5)

    # Myelin Sheaths
    for x_m in [0.45, 0.55, 0.65, 0.75]:
        rect = plt.Rectangle((x_m, 0.44), 0.08, 0.12, color="#059669", ec="#34D399", lw=1.5)
        ax.add_patch(rect)

    # Axon terminals
    for dy in [-0.15, -0.05, 0.05, 0.15]:
        ax.plot([0.85, 0.94], [0.5, 0.5 + dy], color="#EC4899", lw=2.2)
        ax.scatter([0.94], [0.5 + dy], color="#F43F5E", s=40)

    # Annotations
    ax.text(0.04, 0.82, "1. Dendrites", color="#38BDF8", fontsize=10, fontweight="bold")
    ax.text(0.20, 0.70, "2. Soma", color="#60A5FA", fontsize=10, fontweight="bold")
    ax.text(0.20, 0.32, "3. Nucleus", color="#C084FC", fontsize=10, fontweight="bold")
    ax.text(0.35, 0.65, "4. Axon Hillock", color="#F43F5E", fontsize=10, fontweight="bold")
    ax.text(0.58, 0.33, "5. Axon Cable", color="#F59E0B", fontsize=10, fontweight="bold")
    ax.text(0.46, 0.62, "6. Myelin Sheaths", color="#34D399", fontsize=10, fontweight="bold")
    ax.text(0.63, 0.62, "7. Nodes of Ranvier", color="#06B6D4", fontsize=10, fontweight="bold")
    ax.text(0.85, 0.75, "8. Axon Terminals", color="#EC4899", fontsize=10, fontweight="bold")
    ax.text(0.90, 0.28, "9. Synapse", color="#A855F7", fontsize=10, fontweight="bold")

    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(0.2, 0.88)
    ax.axis("off")
    ax.set_title("Biological Multipolar Neuron Architecture (9 Functional Regions)",
                 color="#F8FAFC", fontsize=13, fontweight="bold", pad=12)

    plt.tight_layout()
    plt.savefig(output_path, dpi=200, facecolor=fig.get_facecolor(), edgecolor="none")
    plt.close()
    print(f"Generated: {output_path}")


def main():
    setup_style()
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    screenshots_dir = os.path.join(base_dir, "deliverables", "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)

    generate_action_potential_figure(os.path.join(screenshots_dir, "action_potential_simulation.png"))
    generate_refractory_comparison_figure(os.path.join(screenshots_dir, "refractory_comparison.png"))
    generate_artificial_neuron_figure(os.path.join(screenshots_dir, "artificial_neuron_activation.png"))
    generate_neuron_anatomy_figure(os.path.join(screenshots_dir, "neuron_anatomy_diagram.png"))


if __name__ == "__main__":
    main()
