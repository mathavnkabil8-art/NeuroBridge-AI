"""
NeuroBridge AI — Light Theme Screenshot & Deliverable Generator
Generates high-resolution publication PNG captures of all simulation graphs,
anatomical diagrams, and dashboard views in the Next-Gen Scientific Light Theme.
"""

import os
import sys
import tempfile

# Set non-interactive backend & writable cache directory
os.environ["MPLCONFIGDIR"] = tempfile.mkdtemp()
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw

# Ensure repository root is in python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from simulation.simulation_engine import simulate_lif
from simulation.neuron_parameters import NeuronParameters
from simulation.artificial_model import ArtificialNeuron

OUT_DIR = os.path.join(os.path.dirname(__file__), "light_theme_screenshots")
os.makedirs(OUT_DIR, exist_ok=True)

print(f"Generating Light Theme visual deliverables into: {OUT_DIR}")

# -----------------------------------------------------------------------------
# 1. Action Potential Lab Figure
# -----------------------------------------------------------------------------
params = NeuronParameters(I_inj=2.4, t_ref=3.0, duration=100.0)
res = simulate_lif(params=params)

fig, ax = plt.subplots(figsize=(12, 6), dpi=150)
fig.patch.set_facecolor("#FFFFFF")
ax.set_facecolor("#FFFFFF")

ax.plot(res.time, res.voltage, color="#2563EB", linewidth=2.0, label="Membrane Potential V_m(t)")
ax.axhline(params.V_thresh, color="#F59E0B", linestyle="--", linewidth=1.8, label=f"Firing Threshold ({params.V_thresh:.1f} mV)")
ax.axhline(params.V_rest, color="#64748B", linestyle=":", linewidth=1.5, label=f"Resting Potential ({params.V_rest:.1f} mV)")
ax.axhline(params.V_reset, color="#7C3AED", linestyle="-.", linewidth=1.2, label=f"Reset Potential ({params.V_reset:.1f} mV)")

# Mark spikes
for t_sp in res.spike_times:
    ax.scatter([t_sp], [30.0], color="#DC2626", s=60, zorder=5, edgecolors="#FFFFFF", linewidth=1.5)

ax.set_title("Action Potential Lab — Membrane Potential Dynamics V_m(t)", fontsize=14, fontweight="bold", color="#17243A", pad=15)
ax.set_xlabel("Time (ms)", fontsize=11, fontweight="bold", color="#17243A")
ax.set_ylabel("Membrane Potential (mV)", fontsize=11, fontweight="bold", color="#17243A")
ax.tick_params(colors="#64748B")
for spine in ax.spines.values():
    spine.set_color("#E2E8F0")
ax.grid(True, color="#E2E8F0", linestyle="-", linewidth=0.8, alpha=0.9)
ax.legend(facecolor="#FFFFFF", edgecolor="#E2E8F0", fontsize=9, loc="upper right")
plt.tight_layout()
fig.savefig(os.path.join(OUT_DIR, "action_potential_lab.png"))
plt.close(fig)
print("Saved: action_potential_lab.png")

# -----------------------------------------------------------------------------
# 2. Refractory Comparison Figure
# -----------------------------------------------------------------------------
params_a = NeuronParameters(I_inj=3.5, t_ref=1.5, duration=120.0)
params_b = NeuronParameters(I_inj=3.5, t_ref=7.0, duration=120.0)
res_a = simulate_lif(params=params_a)
res_b = simulate_lif(params=params_b)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 7.5), dpi=150, sharex=True)
fig.patch.set_facecolor("#FFFFFF")

for ax, r, lbl, col in [(ax1, res_a, "Scenario A: Short Refractory (t_ref = 1.5 ms)", "#06B6D4"),
                        (ax2, res_b, "Scenario B: Long Refractory (t_ref = 7.0 ms)", "#7C3AED")]:
    ax.set_facecolor("#FFFFFF")
    ax.plot(r.time, r.voltage, color=col, linewidth=2.0, label=f"{lbl} — {r.spike_count} Spikes ({r.firing_rate_hz:.1f} Hz)")
    ax.axhline(-55.0, color="#F59E0B", linestyle="--", linewidth=1.5, label="Threshold (-55 mV)")
    
    # Shade refractory intervals
    for t_s in r.spike_times:
        t_end = min(t_s + r.parameters.t_ref, r.parameters.duration)
        ax.axvspan(t_s, t_end, color="#DC2626", alpha=0.12)
        
    ax.set_ylabel("V_m (mV)", fontsize=10, fontweight="bold", color="#17243A")
    ax.tick_params(colors="#64748B")
    for spine in ax.spines.values():
        spine.set_color("#E2E8F0")
    ax.grid(True, color="#E2E8F0", linestyle="-", linewidth=0.8)
    ax.legend(facecolor="#FFFFFF", edgecolor="#E2E8F0", fontsize=9, loc="upper right")

ax1.set_title("Refractory Period Lab — Dual-Scenario Refractory Ceiling Comparison", fontsize=13, fontweight="bold", color="#17243A", pad=12)
ax2.set_xlabel("Time (ms)", fontsize=11, fontweight="bold", color="#17243A")
plt.tight_layout()
fig.savefig(os.path.join(OUT_DIR, "refractory_period_lab.png"))
plt.close(fig)
print("Saved: refractory_period_lab.png")

# -----------------------------------------------------------------------------
# 3. Artificial Neuron Comparison Figure
# -----------------------------------------------------------------------------
an = ArtificialNeuron(weights=[0.8, 1.5, -0.5], bias=0.5, activation_name="Sigmoid (Logistic)")
z_samples = np.linspace(-6.0, 6.0, 200)
y_samples = [an.activation_func(z) for z in z_samples]
net_z = an.compute_weighted_sum([1.2, -0.8, 2.0])
out_y = an.forward([1.2, -0.8, 2.0])

fig, ax = plt.subplots(figsize=(12, 5.5), dpi=150)
fig.patch.set_facecolor("#FFFFFF")
ax.set_facecolor("#FFFFFF")

ax.plot(z_samples, y_samples, color="#2563EB", linewidth=2.5, label="Sigmoid Activation Curve y = σ(z)")
ax.scatter([net_z], [out_y], color="#DC2626", s=120, marker="*", zorder=5, label=f"Operating Point (z={net_z:.2f}, y={out_y:.3f})")
ax.axvline(net_z, color="#F59E0B", linestyle="--", linewidth=1.2)
ax.axhline(out_y, color="#F59E0B", linestyle="--", linewidth=1.2)

ax.set_title("Biological vs Artificial Neuron — Perceptron Activation Response y = f(z)", fontsize=13, fontweight="bold", color="#17243A", pad=12)
ax.set_xlabel("Net Weighted Linear Sum: z = ∑(w_i · x_i) + b", fontsize=10, fontweight="bold", color="#17243A")
ax.set_ylabel("Neuron Activation Output y", fontsize=10, fontweight="bold", color="#17243A")
ax.tick_params(colors="#64748B")
for spine in ax.spines.values():
    spine.set_color("#E2E8F0")
ax.grid(True, color="#E2E8F0", linestyle="-", linewidth=0.8)
ax.legend(facecolor="#FFFFFF", edgecolor="#E2E8F0", fontsize=9, loc="upper left")
plt.tight_layout()
fig.savefig(os.path.join(OUT_DIR, "biological_vs_artificial_neuron.png"))
plt.close(fig)
print("Saved: biological_vs_artificial_neuron.png")

# -----------------------------------------------------------------------------
# 4. Spike Raster Figure (Results Dashboard)
# -----------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(12, 3.5), dpi=150)
fig.patch.set_facecolor("#FFFFFF")
ax.set_facecolor("#FFFFFF")

for t_sp in res.spike_times:
    ax.vlines(t_sp, 0.0, 1.0, color="#16A34A", linewidth=2.5)

ax.set_title(f"Spike Raster Event Train — Total: {res.spike_count} Spikes ({res.firing_rate_hz:.1f} Hz)", fontsize=12, fontweight="bold", color="#17243A", pad=10)
ax.set_xlabel("Time (ms)", fontsize=10, fontweight="bold", color="#17243A")
ax.set_yticks([])
ax.set_xlim(0, params.duration)
ax.tick_params(colors="#64748B")
for spine in ax.spines.values():
    spine.set_color("#E2E8F0")
ax.grid(True, color="#E2E8F0", linestyle="-", linewidth=0.8, axis="x")
plt.tight_layout()
fig.savefig(os.path.join(OUT_DIR, "results_dashboard_raster.png"))
plt.close(fig)
print("Saved: results_dashboard_raster.png")

# -----------------------------------------------------------------------------
# 5. Composite Mockup Previews for Markdown / Deliverables
# -----------------------------------------------------------------------------
def create_dashboard_mockup(filename, title_text, subtitle_text, module_tag):
    width, height = 1280, 800
    img = Image.new("RGBA", (width, height), "#F4F7FC")
    draw = ImageDraw.Draw(img)
    
    # Top navbar
    draw.rectangle([0, 0, width, 65], fill="#FFFFFF", outline="#E2E8F0", width=1)
    # Sidebar
    draw.rectangle([0, 0, 260, height], fill="#FFFFFF", outline="#E2E8F0", width=1)
    
    # Brand logo text
    draw.text((25, 20), "NEUROBRIDGE AI", fill="#17243A")
    draw.text((25, 38), "THE VIRTUAL NEURAL LABORATORY", fill="#64748B")
    
    # Active Lab Tag
    draw.rounded_rectangle([25, 90, 235, 130], radius=8, fill="#EFF6FF", outline="#2563EB", width=1)
    draw.text((38, 104), f"ACTIVE: {module_tag}", fill="#2563EB")
    
    # Main hero card
    draw.rounded_rectangle([285, 90, 1250, 220], radius=12, fill="#FFFFFF", outline="#E2E8F0", width=1)
    draw.text((315, 115), title_text, fill="#17243A")
    draw.text((315, 150), subtitle_text, fill="#64748B")
    
    # 4 Metric cards
    for idx, (m_lbl, m_val, m_col) in enumerate([
        ("SIMULATIONS RUN", "12", "#2563EB"),
        ("SPIKES GENERATED", "84", "#F59E0B"),
        ("EXPERIMENTS", "4", "#7C3AED"),
        ("STATUS", "ONLINE", "#16A34A")
    ]):
        x_start = 285 + idx * 245
        draw.rounded_rectangle([x_start, 240, x_start + 230, 345], radius=10, fill="#FFFFFF", outline="#E2E8F0", width=1)
        draw.text((x_start + 18, 260), m_lbl, fill="#64748B")
        draw.text((x_start + 18, 290), m_val, fill=m_col)
    
    # Main content panel
    draw.rounded_rectangle([285, 365, 1250, 765], radius=12, fill="#FFFFFF", outline="#E2E8F0", width=1)
    draw.text((315, 395), "Interactive Scientific Simulation & Electrophysiological Analysis", fill="#17243A")
    draw.text((315, 425), "Next-Generation Light Theme — Pure White Cards (#FFFFFF), Hairline Slate Borders (#E2E8F0), Vibrant Accents", fill="#64748B")
    
    out_path = os.path.join(OUT_DIR, filename)
    img.save(out_path)
    print(f"Saved: {filename}")

create_dashboard_mockup(
    "overview_dashboard.png",
    "Welcome to NeuroBridge AI — The Virtual Neural Laboratory",
    "Next-Generation Neuroscience Research Interface (Scientific Light Theme)",
    "Overview"
)
create_dashboard_mockup(
    "neuron_explorer.png",
    "Neuron Explorer — Morphology & 8-Stage Signal Conduction",
    "Base64 Base-Encoded High-Contrast Vector Anatomy in Medical Light Theme",
    "Neuron Explorer"
)
create_dashboard_mockup(
    "experiment_studio.png",
    "Neuro Experiment Studio — 4 Guided Scientific Missions",
    "Hypothesis Testing: Rheobase Discovery, Refractory Limits, f-I Response Curves",
    "Experiment Studio"
)
create_dashboard_mockup(
    "results_dashboard.png",
    "Simulation Results & Analytics Dashboard",
    "Session Telemetry, Historical Comparison Subplots, and Verified CSV Exports",
    "Results Dashboard"
)

print("All Light Theme screenshot deliverables successfully generated.")
