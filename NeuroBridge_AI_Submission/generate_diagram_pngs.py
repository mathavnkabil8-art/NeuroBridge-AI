"""
Generate high-resolution PNG versions of the 4 architectural and workflow diagrams
for inclusion into the Microsoft Word final report.
All outputs are strictly saved inside NeuroBridge_AI_Submission/diagram_pngs/.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os

out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "diagram_pngs")
os.makedirs(out_dir, exist_ok=True)

# Common styling
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'

# ==============================================================================
# 1. System Architecture Diagram
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6.8), dpi=300)
ax.set_facecolor('#F8FAFC')
fig.patch.set_facecolor('#F8FAFC')
ax.axis('off')

# Title Card
ax.add_patch(patches.FancyBboxPatch((0.03, 0.90), 0.94, 0.08, boxstyle="round,pad=0.01", ec="#E2E8F0", fc="#FFFFFF", lw=1.5))
ax.text(0.06, 0.95, "NEUROBRIDGE AI — MULTI-TIER SYSTEM ARCHITECTURE", fontsize=13, fontweight='bold', color="#17243A", va='center')
ax.text(0.06, 0.92, "Course: Biology for Engineering | Streamlit 1.52.2 | Pure Python 3.13", fontsize=9, color="#64748B", va='center')

# Layer 1: Presentation Layer
ax.add_patch(patches.FancyBboxPatch((0.03, 0.73), 0.94, 0.14, boxstyle="round,pad=0.01", ec="#BFDBFE", fc="#FFFFFF", lw=1.5))
ax.add_patch(patches.Rectangle((0.03, 0.73), 0.012, 0.14, ec=None, fc="#2563EB"))
ax.text(0.06, 0.84, "1. PRESENTATION & INTERFACE LAYER (app.py & assets/styles.css)", fontsize=10.5, fontweight='bold', color="#1E3A8A")
ax.text(0.06, 0.81, "Single-page application orchestrator with centralized session telemetry, sidebar routing, and light design system.", fontsize=8, color="#64748B")

labels_l1 = ["Overview Portal", "Neuron Explorer", "Action Potential Lab", "Refractory Lab", "Bio vs ANN", "Experiment & Results"]
for idx, lbl in enumerate(labels_l1):
    x_pos = 0.06 + idx * 0.148
    ax.add_patch(patches.FancyBboxPatch((x_pos, 0.745), 0.138, 0.045, boxstyle="round,pad=0.005", ec="#DBEAFE", fc="#EFF6FF", lw=1))
    ax.text(x_pos + 0.069, 0.767, lbl, fontsize=7.5, fontweight='bold', color="#1E40AF", ha='center', va='center')

# Arrow L1 -> L2
ax.annotate('', xy=(0.5, 0.69), xytext=(0.5, 0.725), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=6))

# Layer 2: Controller Layer
ax.add_patch(patches.FancyBboxPatch((0.03, 0.53), 0.94, 0.15, boxstyle="round,pad=0.01", ec="#E2E8F0", fc="#FFFFFF", lw=1.5))
ax.add_patch(patches.Rectangle((0.03, 0.53), 0.012, 0.15, ec=None, fc="#0EA5E9"))
ax.text(0.06, 0.65, "2. CONTROLLER & SCIENTIFIC MODULE ROUTING (modules/)", fontsize=10.5, fontweight='bold', color="#0369A1")
ax.text(0.06, 0.62, "Modular view controllers managing parameter validations, callback event loops, and telemetry dispatch.", fontsize=8, color="#64748B")

labels_l2 = [
    "neuron_explorer.py\n(8-Stage Signal & 9 Anatomy)",
    "action_potential.py\n(LIF Forward Euler Solver)",
    "refractory_period.py\n(Dual Subplots & Recovery)",
    "experiment_studio.py\n(4 Scientific Missions)"
]
for idx, lbl in enumerate(labels_l2):
    x_pos = 0.06 + idx * 0.225
    ax.add_patch(patches.FancyBboxPatch((x_pos, 0.545), 0.21, 0.06, boxstyle="round,pad=0.005", ec="#BAE6FD", fc="#F0F9FF", lw=1))
    ax.text(x_pos + 0.105, 0.575, lbl, fontsize=7.2, fontweight='bold', color="#0369A1", ha='center', va='center')

# Arrows L2 -> L3
ax.annotate('', xy=(0.28, 0.49), xytext=(0.28, 0.525), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=6))
ax.annotate('', xy=(0.72, 0.49), xytext=(0.72, 0.525), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=6))

# Layer 3A: Biological Simulation Engine
ax.add_patch(patches.FancyBboxPatch((0.03, 0.29), 0.455, 0.19, boxstyle="round,pad=0.01", ec="#E2E8F0", fc="#FFFFFF", lw=1.5))
ax.add_patch(patches.Rectangle((0.03, 0.29), 0.012, 0.19, ec=None, fc="#16A34A"))
ax.text(0.06, 0.45, "3A. BIOLOGICAL SIMULATION (simulation/)", fontsize=9.5, fontweight='bold', color="#15803D")
ax.text(0.06, 0.42, "Forward Euler numerical ODE integrator for LIF model.", fontsize=7.5, color="#64748B")
ax.add_patch(patches.FancyBboxPatch((0.06, 0.36), 0.40, 0.045, boxstyle="round,pad=0.005", ec="#DCFCE7", fc="#F0FDF4", lw=1))
ax.text(0.26, 0.382, r"lif_model.py: $\tau_m \frac{dV}{dt} = -(V - V_{rest}) + R_m I_{inj}$", fontsize=7.5, color="#166534", ha='center', va='center')
ax.add_patch(patches.FancyBboxPatch((0.06, 0.305), 0.40, 0.045, boxstyle="round,pad=0.005", ec="#DCFCE7", fc="#F0FDF4", lw=1))
ax.text(0.26, 0.327, "neuron_parameters.py & simulation_engine.py", fontsize=7.5, color="#166534", ha='center', va='center')

# Layer 3B: Artificial Neural Computation
ax.add_patch(patches.FancyBboxPatch((0.515, 0.29), 0.455, 0.19, boxstyle="round,pad=0.01", ec="#E2E8F0", fc="#FFFFFF", lw=1.5))
ax.add_patch(patches.Rectangle((0.515, 0.29), 0.012, 0.19, ec=None, fc="#7C3AED"))
ax.text(0.545, 0.45, "3B. ARTIFICIAL COMPUTATION (simulation/)", fontsize=9.5, fontweight='bold', color="#6D28D9")
ax.text(0.545, 0.42, "Vectorized scalar dot-product perceptron & activation functions.", fontsize=7.5, color="#64748B")
ax.add_patch(patches.FancyBboxPatch((0.545, 0.36), 0.40, 0.045, boxstyle="round,pad=0.005", ec="#F3E8FF", fc="#FAF5FF", lw=1))
ax.text(0.745, 0.382, r"artificial_model.py: $z = \sum w_i x_i + b \quad | \quad y = f(z)$", fontsize=7.5, color="#581C87", ha='center', va='center')
ax.add_patch(patches.FancyBboxPatch((0.545, 0.305), 0.40, 0.045, boxstyle="round,pad=0.005", ec="#F3E8FF", fc="#FAF5FF", lw=1))
ax.text(0.745, 0.327, "Activations: Sigmoid, McCulloch-Pitts Step, ReLU, Tanh", fontsize=7.5, color="#581C87", ha='center', va='center')

# Arrow L3 -> L4
ax.annotate('', xy=(0.5, 0.245), xytext=(0.5, 0.285), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=6))

# Layer 4: Visualization Layer
ax.add_patch(patches.FancyBboxPatch((0.03, 0.04), 0.94, 0.195, boxstyle="round,pad=0.01", ec="#E2E8F0", fc="#FFFFFF", lw=1.5))
ax.add_patch(patches.Rectangle((0.03, 0.04), 0.012, 0.195, ec=None, fc="#D97706"))
ax.text(0.06, 0.20, "4. VISUALIZATION & SCIENTIFIC PLOTTING SUBSYSTEM (visualization/ & utils/)", fontsize=10, fontweight='bold', color="#B45309")
ax.text(0.06, 0.16, "• Plotly Interactive Graphs: V(t) waveforms with 7 biological phase annotations, dual-scenario subplots, f-I frequency curves.", fontsize=8, color="#64748B")
ax.text(0.06, 0.12, "• Base64 Vector SVG Engine: 9-region anatomical explorer, 8-stage live electrochemical signal player, and neural digital twin.", fontsize=8, color="#64748B")
ax.text(0.06, 0.08, "• Telemetry & CSV Export: Pandas DataFrame serialization with time-series arrays and step-level experimental parameters.", fontsize=8, color="#64748B")

plt.tight_layout()
fig.savefig(os.path.join(out_dir, "system_architecture.png"), dpi=300, bbox_inches='tight')
plt.close(fig)

# ==============================================================================
# 2. Application Workflow Diagram
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.set_facecolor('#F8FAFC')
fig.patch.set_facecolor('#F8FAFC')
ax.axis('off')

# Title Card
ax.add_patch(patches.FancyBboxPatch((0.03, 0.90), 0.94, 0.08, boxstyle="round,pad=0.01", ec="#E2E8F0", fc="#FFFFFF", lw=1.5))
ax.text(0.06, 0.95, "NEUROBRIDGE AI — APPLICATION EXECUTION WORKFLOW", fontsize=13, fontweight='bold', color="#17243A", va='center')
ax.text(0.06, 0.92, "Event-Driven State Engine | Streamlit Reactive Runtime Cycle", fontsize=9, color="#64748B", va='center')

steps_row1 = [
    ("1", "User Launch", "streamlit run app.py\nDefault baseline computed", "#2563EB", "#EFF6FF"),
    ("2", "State Bootstrap", "Initialize session_state\nHistory & mission tracking", "#0EA5E9", "#F0F9FF"),
    ("3", "Module Router", "Sidebar selection sync\nnavigate_to() callback", "#7C3AED", "#FAF5FF"),
    ("4", "Dispatch View", "Render target lab view\nAction Potential / Explorer", "#D97706", "#FEF3C7")
]

for idx, (num, title, sub, border_col, fill_col) in enumerate(steps_row1):
    x_pos = 0.04 + idx * 0.24
    ax.add_patch(patches.FancyBboxPatch((x_pos, 0.65), 0.20, 0.20, boxstyle="round,pad=0.01", ec=border_col, fc="#FFFFFF", lw=1.5))
    ax.add_patch(patches.Circle((x_pos + 0.10, 0.79), 0.035, ec=border_col, fc=fill_col, lw=1.5))
    ax.text(x_pos + 0.10, 0.79, num, fontsize=11, fontweight='bold', color=border_col, ha='center', va='center')
    ax.text(x_pos + 0.10, 0.725, title, fontsize=9.5, fontweight='bold', color="#17243A", ha='center', va='center')
    ax.text(x_pos + 0.10, 0.68, sub, fontsize=7.2, color="#64748B", ha='center', va='center')
    if idx < 3:
        ax.annotate('', xy=(x_pos + 0.24, 0.75), xytext=(x_pos + 0.20, 0.75), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=5))

# Connect Step 4 down to Step 5
ax.plot([0.86, 0.86], [0.65, 0.58], color='#2563EB', lw=1.5)
ax.plot([0.86, 0.50], [0.58, 0.58], color='#2563EB', lw=1.5)
ax.annotate('', xy=(0.50, 0.53), xytext=(0.50, 0.58), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=5))

# Step 5: Parameter Adjustment
ax.add_patch(patches.FancyBboxPatch((0.33, 0.33), 0.34, 0.19, boxstyle="round,pad=0.01", ec="#2563EB", fc="#FFFFFF", lw=2))
ax.add_patch(patches.Circle((0.50, 0.46), 0.032, ec="#2563EB", fc="#EFF6FF", lw=1.5))
ax.text(0.50, 0.46, "5", fontsize=11, fontweight='bold', color="#2563EB", ha='center', va='center')
ax.text(0.50, 0.40, "User Interaction & Validation", fontsize=9.5, fontweight='bold', color="#17243A", ha='center', va='center')
ax.text(0.50, 0.36, "Sliders / Presets modified\nNeuronParameters bounds validated", fontsize=7.5, color="#64748B", ha='center', va='center')

# Arrow Step 5 -> Step 6
ax.annotate('', xy=(0.25, 0.425), xytext=(0.33, 0.425), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=5))

# Step 6: Forward Euler Solver
ax.add_patch(patches.FancyBboxPatch((0.04, 0.33), 0.21, 0.19, boxstyle="round,pad=0.01", ec="#16A34A", fc="#FFFFFF", lw=1.5))
ax.add_patch(patches.Circle((0.145, 0.46), 0.032, ec="#16A34A", fc="#F0FDF4", lw=1.5))
ax.text(0.145, 0.46, "6", fontsize=11, fontweight='bold', color="#16A34A", ha='center', va='center')
ax.text(0.145, 0.40, "Forward Euler Solver", fontsize=9.5, fontweight='bold', color="#17243A", ha='center', va='center')
ax.text(0.145, 0.36, "simulate_lif() computes V(t)\nSpikes, ISIs & telemetry", fontsize=7.5, color="#64748B", ha='center', va='center')

# Arrow Step 6 down to Step 7
ax.annotate('', xy=(0.145, 0.27), xytext=(0.145, 0.33), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=5))

# Step 7: Reactive Render
ax.add_patch(patches.FancyBboxPatch((0.04, 0.05), 0.92, 0.20, boxstyle="round,pad=0.01", ec="#E2E8F0", fc="#FFFFFF", lw=1.5))
ax.add_patch(patches.Rectangle((0.04, 0.05), 0.012, 0.20, ec=None, fc="#2563EB"))
ax.text(0.07, 0.21, "7. REACTIVE VISUALIZATION RENDERING & EVIDENCE EXPORT", fontsize=10.5, fontweight='bold', color="#17243A")
ax.text(0.07, 0.165, "• KPI Metric Cards: Resting Potential (-70 mV), Peak (+30 mV), Firing Rate (Hz), Rheobase Current (1.5 nA), and Refractoriness.", fontsize=8, color="#64748B")
ax.text(0.07, 0.125, "• Interactive Plotly Canvas: Membrane trace V(t) with 7 phase annotations, multi-run comparison overlays, and time-series scrubber.", fontsize=8, color="#64748B")
ax.text(0.07, 0.085, "• Data Persistence & CSV Export: Verified CSV file download with timestamps, full V(t) arrays, and current step telemetry.", fontsize=8, color="#16A34A")

plt.tight_layout()
fig.savefig(os.path.join(out_dir, "application_workflow.png"), dpi=300, bbox_inches='tight')
plt.close(fig)

# ==============================================================================
# 3. Biological Learning Workflow Diagram
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.set_facecolor('#F8FAFC')
fig.patch.set_facecolor('#F8FAFC')
ax.axis('off')

# Title Card
ax.add_patch(patches.FancyBboxPatch((0.03, 0.90), 0.94, 0.08, boxstyle="round,pad=0.01", ec="#E2E8F0", fc="#FFFFFF", lw=1.5))
ax.text(0.06, 0.95, "BIOLOGICAL NEURON LEARNING & SIGNAL TRANSDUCTION WORKFLOW", fontsize=13, fontweight='bold', color="#17243A", va='center')
ax.text(0.06, 0.92, "8-Stage Signal Propagation Pipeline from Dendritic Synapse to Axon Terminal", fontsize=9, color="#64748B", va='center')

bio_stages = [
    ("PHASE 1: RECEPTION", "Dendritic Synapses", "• Neurotransmitters diffuse\n  across 20-40 nm cleft.\n• Ligand-gated channels open.\n• EPSP / IPSP graded potentials.", "#0284C7", "#E0F2FE"),
    ("PHASE 2: INTEGRATION", "Somatic Summation", "• Spatial summation of dendrites.\n• Temporal summation over time.\n• Passive electrotonic current\n  flows toward axon hillock.", "#4F46E5", "#EEF2FF"),
    ("PHASE 3: THRESHOLD", "Axon Hillock Gate", "• High Nav channel density.\n• If V >= -55 mV threshold:\n  massive Na+ influx.\n• All-or-none spike (+30 mV).", "#E11D48", "#FFE4E6"),
    ("PHASE 4: CONDUCTION", "Axon & Terminals", "• Saltatory conduction jumps\n  across Nodes of Ranvier.\n• Reaches axon terminals.\n• Cav influx & vesicle release.", "#059669", "#D1FAE5")
]

for idx, (title, sub, bullets, border_col, fill_col) in enumerate(bio_stages):
    x_pos = 0.04 + idx * 0.238
    ax.add_patch(patches.FancyBboxPatch((x_pos, 0.52), 0.21, 0.35, boxstyle="round,pad=0.01", ec=border_col, fc="#FFFFFF", lw=1.5))
    ax.add_patch(patches.FancyBboxPatch((x_pos, 0.81), 0.21, 0.06, boxstyle="round,pad=0.005", ec=border_col, fc=fill_col, lw=1))
    ax.text(x_pos + 0.105, 0.84, title, fontsize=8.2, fontweight='bold', color=border_col, ha='center', va='center')
    ax.text(x_pos + 0.02, 0.77, sub, fontsize=9.2, fontweight='bold', color="#17243A")
    ax.text(x_pos + 0.02, 0.65, bullets, fontsize=7.2, color="#475569", va='center')
    if idx < 3:
        ax.annotate('', xy=(x_pos + 0.238, 0.68), xytext=(x_pos + 0.21, 0.68), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=5))

# Biological vs Artificial Comparison Box
ax.add_patch(patches.FancyBboxPatch((0.04, 0.05), 0.92, 0.42, boxstyle="round,pad=0.01", ec="#E2E8F0", fc="#FFFFFF", lw=1.5))
ax.add_patch(patches.Rectangle((0.04, 0.41), 0.92, 0.06, ec=None, fc="#EEF2FF"))
ax.text(0.07, 0.44, "BIOLOGICAL VS ARTIFICIAL NEURONAL COMPUTATION MATRIX", fontsize=10.5, fontweight='bold', color="#1E3A8A")

# Matrix Rows
headers = ["STAGE", "BIOLOGICAL NEURON (LIF MODEL)", "ARTIFICIAL NEURON (PERCEPTRON)"]
ax.text(0.07, 0.38, headers[0], fontsize=8, fontweight='bold', color="#64748B")
ax.text(0.28, 0.38, headers[1], fontsize=8, fontweight='bold', color="#2563EB")
ax.text(0.66, 0.38, headers[2], fontsize=8, fontweight='bold', color="#7C3AED")
ax.plot([0.06, 0.94], [0.365, 0.365], color="#E2E8F0", lw=1)

rows = [
    ("1. Inputs", "Neurotransmitter binding across thousands of dendritic spines", "Vectorized floating-point scalars: x = [x1, x2, ..., xn]"),
    ("2. Integration", "Continuous spatio-temporal summation: tau_m dV/dt = -(V - V_rest) + Rm·I", "Instantaneous linear matrix dot-product plus bias: z = w·x + b"),
    ("3. Thresholding", "All-or-none action potential triggered when V >= -55 mV", "Non-linear scalar activation function: y = Sigmoid, ReLU, Step, Tanh"),
    ("4. Dynamics", "Strict absolute and relative refractory periods limit f_max", "Memoryless feedforward mapping; zero refractory ceilings"),
    ("5. Learning", "Hebbian STDP: 'Neurons that fire together, wire together'", "Backpropagation through gradient descent on global loss function")
]

for idx, (c1, c2, c3) in enumerate(rows):
    y_pos = 0.33 - idx * 0.055
    ax.text(0.07, y_pos, c1, fontsize=7.6, fontweight='bold', color="#17243A")
    ax.text(0.28, y_pos, c2, fontsize=7.2, color="#334155")
    ax.text(0.66, y_pos, c3, fontsize=7.2, color="#334155")

plt.tight_layout()
fig.savefig(os.path.join(out_dir, "biological_learning_workflow.png"), dpi=300, bbox_inches='tight')
plt.close(fig)

# ==============================================================================
# 4. Computational Simulation Flowchart
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6.8), dpi=300)
ax.set_facecolor('#F8FAFC')
fig.patch.set_facecolor('#F8FAFC')
ax.axis('off')

# Title Card
ax.add_patch(patches.FancyBboxPatch((0.03, 0.90), 0.94, 0.08, boxstyle="round,pad=0.01", ec="#E2E8F0", fc="#FFFFFF", lw=1.5))
ax.text(0.06, 0.95, "COMPUTATIONAL SIMULATION ENGINE — NUMERICAL INTEGRATION FLOWCHART", fontsize=12, fontweight='bold', color="#17243A", va='center')
ax.text(0.06, 0.92, "Forward Euler Differential Solver (dt = 0.1 ms) for Leaky Integrate-and-Fire Model", fontsize=9, color="#64748B", va='center')

# Box 1: Initialize
ax.add_patch(patches.FancyBboxPatch((0.05, 0.72), 0.26, 0.14, boxstyle="round,pad=0.01", ec="#2563EB", fc="#FFFFFF", lw=1.5))
ax.text(0.18, 0.82, "1. INITIALIZE PARAMETERS", fontsize=8.8, fontweight='bold', color="#2563EB", ha='center')
ax.text(0.18, 0.76, "V_rest = -70 mV, V_thresh = -55 mV\ntau_m = 20 ms, R_m = 10 MΩ, I_inj", fontsize=7.2, color="#64748B", ha='center')

ax.annotate('', xy=(0.36, 0.79), xytext=(0.31, 0.79), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=5))

# Box 2: Time Grid
ax.add_patch(patches.FancyBboxPatch((0.37, 0.72), 0.26, 0.14, boxstyle="round,pad=0.01", ec="#0EA5E9", fc="#FFFFFF", lw=1.5))
ax.text(0.50, 0.82, "2. DISCRETIZE TIME GRID", fontsize=8.8, fontweight='bold', color="#0EA5E9", ha='center')
ax.text(0.50, 0.76, "t = [0.0, 0.1, 0.2, ..., duration] ms\nN_steps = int(duration / dt) + 1", fontsize=7.2, color="#64748B", ha='center')

ax.annotate('', xy=(0.68, 0.79), xytext=(0.63, 0.79), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=5))

# Box 3: Loop Start
ax.add_patch(patches.FancyBboxPatch((0.69, 0.72), 0.26, 0.14, boxstyle="round,pad=0.01", ec="#7C3AED", fc="#FFFFFF", lw=1.5))
ax.text(0.82, 0.82, "3. BEGIN TIME STEP LOOP", fontsize=8.8, fontweight='bold', color="#7C3AED", ha='center')
ax.text(0.82, 0.76, "for step i in range(1, N_steps):\ncurrent_time = i * dt", fontsize=7.2, color="#64748B", ha='center')

# Connect Box 3 down to Refractory Diamond
ax.annotate('', xy=(0.82, 0.65), xytext=(0.82, 0.72), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=5))

# Decision Diamond 1: Refractory?
diamond1 = patches.Polygon([[0.82, 0.64], [0.93, 0.55], [0.82, 0.46], [0.71, 0.55]], closed=True, ec="#D97706", fc="#FFFFFF", lw=1.5)
ax.add_patch(diamond1)
ax.text(0.82, 0.56, "In Absolute\nRefractory?", fontsize=8, fontweight='bold', color="#D97706", ha='center', va='center')

# YES branch -> Clamped
ax.annotate('', xy=(0.58, 0.55), xytext=(0.71, 0.55), arrowprops=dict(facecolor='#DC2626', edgecolor='#DC2626', width=1.5, headwidth=5))
ax.text(0.64, 0.565, "YES", fontsize=8.5, fontweight='bold', color="#DC2626")

ax.add_patch(patches.FancyBboxPatch((0.36, 0.48), 0.21, 0.14, boxstyle="round,pad=0.01", ec="#DC2626", fc="#FEF2F2", lw=1.2))
ax.text(0.465, 0.57, "Clamp Potential", fontsize=8.5, fontweight='bold', color="#991B1B", ha='center')
ax.text(0.465, 0.51, "V[i] = V_reset (-70 mV)\nis_refractory[i] = True", fontsize=7.2, color="#64748B", ha='center')

# NO branch down to Leaky Integrator
ax.annotate('', xy=(0.82, 0.39), xytext=(0.82, 0.46), arrowprops=dict(facecolor='#16A34A', edgecolor='#16A34A', width=1.5, headwidth=5))
ax.text(0.835, 0.425, "NO", fontsize=8.5, fontweight='bold', color="#16A34A")

# Box 4: Euler Integrator
ax.add_patch(patches.FancyBboxPatch((0.69, 0.25), 0.26, 0.14, boxstyle="round,pad=0.01", ec="#16A34A", fc="#F0FDF4", lw=1.5))
ax.text(0.82, 0.35, "LEAKY INTEGRATOR STEP", fontsize=8.5, fontweight='bold', color="#15803D", ha='center')
ax.text(0.82, 0.29, r"dV = (dt/$\tau_m$)*[-(V-V_rest) + Rm·I]" + "\nV[i] = V[i-1] + dV", fontsize=7.2, color="#166534", ha='center')

# Arrow Euler -> Spike Diamond
ax.annotate('', xy=(0.58, 0.32), xytext=(0.69, 0.32), arrowprops=dict(facecolor='#2563EB', edgecolor='#2563EB', width=1.5, headwidth=5))

# Decision Diamond 2: Spike?
diamond2 = patches.Polygon([[0.465, 0.39], [0.575, 0.32], [0.465, 0.25], [0.355, 0.32]], closed=True, ec="#7C3AED", fc="#FFFFFF", lw=1.5)
ax.add_patch(diamond2)
ax.text(0.465, 0.32, "V[i] >=\nV_threshold?", fontsize=7.8, fontweight='bold', color="#7C3AED", ha='center', va='center')

# YES branch -> Spike
ax.annotate('', xy=(0.26, 0.32), xytext=(0.355, 0.32), arrowprops=dict(facecolor='#16A34A', edgecolor='#16A34A', width=1.5, headwidth=5))
ax.text(0.30, 0.335, "YES", fontsize=8.5, fontweight='bold', color="#16A34A")

ax.add_patch(patches.FancyBboxPatch((0.05, 0.25), 0.20, 0.14, boxstyle="round,pad=0.01", ec="#D97706", fc="#FFFBEB", lw=1.5))
ax.text(0.15, 0.35, "ACTION POTENTIAL", fontsize=8.5, fontweight='bold', color="#B45309", ha='center')
ax.text(0.15, 0.29, "• Record spike_times[k]\n• V[i] = +30 mV (peak)\n• Clamp next t_ref steps", fontsize=7.2, color="#92400E", ha='center')

# Summary Bar
ax.add_patch(patches.FancyBboxPatch((0.05, 0.04), 0.90, 0.16, boxstyle="round,pad=0.01", ec="#E2E8F0", fc="#FFFFFF", lw=1.5))
ax.add_patch(patches.Rectangle((0.05, 0.04), 0.012, 0.16, ec=None, fc="#16A34A"))
ax.text(0.08, 0.15, "4. POST-SIMULATION TELEMETRY & STATISTICAL METRICS", fontsize=10, fontweight='bold', color="#17243A")
ax.text(0.08, 0.105, r"• Firing Frequency: $f = \frac{N_{spikes}}{Duration_{sec}} \text{ [Hz]}$ | Theoretical Ceiling: $f_{max} = \frac{1000}{t_{ref}} \text{ [Hz]}$", fontsize=8, color="#64748B")
ax.text(0.08, 0.065, r"• Analytical Rheobase: $I_{rheo} = \frac{V_{thresh} - V_{rest}}{R_m} = 1.50 \text{ nA}$ | Inter-Spike Intervals (ISI): Mean, Std Dev", fontsize=8, color="#64748B")

plt.tight_layout()
fig.savefig(os.path.join(out_dir, "computational_simulation_flowchart.png"), dpi=300, bbox_inches='tight')
plt.close(fig)

print("Generated all 4 PNG diagrams in:", out_dir)
