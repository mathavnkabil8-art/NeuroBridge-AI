# 04. Module Descriptions — NeuroBridge AI

## System Navigation Overview

**NeuroBridge AI** organizes its scientific functionality into 6 dedicated laboratory modules, supplemented by an executive Overview portal and an academic About view. Navigation is mediated by the global sidebar router and synchronized cross-module launch cards.

| Module Name | File Location | Core Function | Associated Screenshot |
| :--- | :--- | :--- | :--- |
| **0. Overview Dashboard** | `app.py` | Central executive dashboard, quick-launch portal cards, session telemetry metrics. | `overview_dashboard.png` |
| **1. Neuron Explorer** | `modules/neuron_explorer.py` | 9-region anatomy explorer, 8-stage deterministic electrochemical signal player. | `neuron_explorer.png` |
| **2. Action Potential Lab** | `modules/action_potential.py` | Real-time Forward Euler LIF differential solver, 8 KPI cards, dynamic presets. | `action_potential_lab.png` |
| **3. Refractory Period Lab** | `modules/refractory_period.py` | Dual-scenario refractory comparison, dynamic relative threshold recovery curves. | `refractory_period_lab.png` |
| **4. Biological vs Artificial Neuron** | `modules/artificial_neuron.py` | Side-by-side comparative laboratory, 4 activation curves, 7-domain analogy matrix. | `biological_vs_artificial_neuron.png` |
| **5. Neuro Experiment Studio** | `modules/experiment_studio.py` | 4 structured scientific missions with real-time verification and automated progress tracking. | `experiment_studio.png` |
| **6. Results Dashboard** | `modules/results_dashboard.py` | Session telemetry, multi-run overlay comparison, confirmation-guarded session resets, CSV downloads. | `results_dashboard.png` |
| **7. About NeuroBridge AI** | `app.py` | Academic course metadata, team roles, literature citations, software versioning. | *Integrated in App* |

---

## Module 1: Overview Dashboard (`app.py`)

### Purpose and Learning Objectives
Serves as the high-level scientific welcome center and mission launcher. It introduces students to the core engineering objectives of the platform, presents quick-launch cards to each laboratory module, and surfaces live session telemetry counters.

### Key Components & Controls
- **Hero Banner:** Displays the course name (*Biology for Engineering*), project title, and scientific subtitle.
- **Session Telemetry Bar:** Displays real-time counts of simulations executed, total action potentials triggered, and active laboratory status.
- **6 Interactive Portal Cards:** Direct one-click navigation buttons linking to each specialized module via `navigate_to()`.
- **System Health Indicator:** Confirms the operational readiness of the Forward Euler numerical integration engine.

### Screenshot Reference
![Overview Dashboard](screenshots/overview_dashboard.png)

---

## Module 2: Biological Neuron Explorer (`modules/neuron_explorer.py`)

### Purpose and Learning Objectives
Enables students to master the structural anatomy of the biological neuron and understand how polarized morphology directly governs directional electrochemical signal propagation.

### Key Components & Controls
1. **Interactive 9-Region Anatomy Inspector:**
   - Visualizes all 9 essential structural zones: *Dendrites, Soma, Nucleus, Axon Hillock, Axon, Myelin Sheath, Nodes of Ranvier, Axon Terminals, and Synaptic Cleft*.
   - Selecting any region displays an authoritative scientific breakdown:
     - *Biological Function:* Cellular role and organelle machinery.
     - *Transmission Role:* Specific contribution to passive integration or active conduction.
     - *Engineering Analogy:* Intuitive hardware comparison (e.g., *Axon Hillock = Threshold Trigger Gate*).
     - *Educational Fast Fact:* Quantitative biological metrics (e.g., *Purkinje cells receive >100,000 synaptic inputs*).
2. **8-Stage Electrochemical Signal Propagation Animator:**
   - Deterministic sequential player allowing students to step through the complete life cycle of neural transmission:
     - *Stage 0:* Resting Potential Equilibrium ($-70\text{ mV}$)
     - *Stage 1:* Chemical Neurotransmitter Reception at Dendrites
     - *Stage 2:* Electrotonic Passive Current Flow across Soma
     - *Stage 3:* Axon Hillock Threshold Evaluation ($-55\text{ mV}$)
     - *Stage 4:* Saltatory Conduction Jump along Nodes of Ranvier
     - *Stage 5:* Depolarization Arrival at Axon Terminals
     - *Stage 6:* Calcium Influx ($Ca^{2+}$) and Vesicular Exocytosis
     - *Stage 7:* Post-Spike Absolute Refractory Inactivation
   - Controls: `[⏮ Reset]`, `[◀ Previous]`, `[▶ Next Stage]`, and direct stage jumping.
3. **Neural Digital Twin:**
   - Real-time SVG schematic highlighting active current flows corresponding to the chosen stage.

### Screenshot Reference
![Neuron Explorer](screenshots/neuron_explorer.png)

---

## Module 3: Action Potential Simulator (`modules/action_potential.py`)

### Purpose and Learning Objectives
Provides an interactive laboratory for the Leaky Integrate-and-Fire (LIF) electrophysiological model. Students discover the non-linear relationship between injected current and spike firing rate, observe post-spike membrane resets, and identify the analytical rheobase current.

### Key Components & Controls
1. **Electrophysiological Parameter Sliders:**
   - Injected Current ($I_{\text{inj}} \in [0.0, 10.0]\text{ nA}$)
   - Membrane Resistance ($R_m \in [1.0, 50.0]\text{ M}\Omega$)
   - Membrane Time Constant ($\tau_m \in [2.0, 50.0]\text{ ms}$)
   - Resting Potential ($V_{\text{rest}} \in [-90.0, -50.0]\text{ mV}$)
   - Firing Threshold ($V_{\text{thresh}} \in [-65.0, -35.0]\text{ mV}$)
   - Reset Potential ($V_{\text{reset}} \in [-90.0, -55.0]\text{ mV}$)
   - Absolute Refractory Period ($t_{\text{ref}} \in [0.5, 15.0]\text{ ms}$)
2. **Preset Selector:**
   - Pre-configured biological scenarios: *Subthreshold Input, Threshold Reached, High Frequency Drive, Fast-Spiking Cortical Interneuron, and Strong Refractory Suppression*.
3. **8 Quantitative KPI Metric Cards:**
   - Resting Potential ($-70.0\text{ mV}$), Peak Membrane Potential ($+30.0\text{ mV}$), Action Potential Spikes Count, Firing Rate ($\text{Hz}$), Analytical Rheobase Current ($I_{\text{rheo}} = 1.50\text{ nA}$), Applied Current ($2.00\text{ nA}$), Current Step Count, and Refractory State indicator.
4. **Interactive Plotly Waveform Canvas:**
   - High-resolution $V_m(t)$ voltage curve with 7 biological phase annotations:
     1. Resting State ($-70\text{ mV}$)
     2. Stimulus Application
     3. Graded Depolarization
     4. Threshold Crossing ($-55\text{ mV}$)
     5. Rapid Overshoot Spike ($+30\text{ mV}$)
     6. Repolarization Reset
     7. Hyperpolarization / Refractory Recovery

### Screenshot Reference
![Action Potential Lab](screenshots/action_potential_lab.png)

---

## Module 4: Refractory Period Lab (`modules/refractory_period.py`)

### Purpose and Learning Objectives
Isolates and visualizes the critical biophysical mechanisms of neuronal refractoriness. Students observe how absolute refractoriness enforces a strict theoretical maximum firing frequency ($f_{\text{max}} = \frac{1000}{t_{\text{ref}}}$) and how relative refractoriness dynamically elevates the firing threshold post-spike.

### Key Components & Controls
1. **Dual-Scenario Comparative Subplots:**
   - Displays two synchronized simulations side-by-side:
     - **Scenario A (Standard Baseline):** Standard refractory duration ($t_{\text{ref}} = 3.0\text{ ms}$).
     - **Scenario B (Extended Refractory):** User-adjusted refractory duration ($t_{\text{ref}} = 1.0\text{ to } 12.0\text{ ms}$).
2. **Relative Refractory Dynamics Switch:**
   - Toggle to enable dynamic exponential threshold recovery:
     $$V_{\text{thresh\_eff}}(t) = V_{\text{thresh}} + \Delta V_{\text{rel}} \cdot e^{-\frac{t - t_{\text{spike}} - t_{\text{ref}}}{\tau_{\text{rel}}}}$$
3. **Refractory Frequency Ceiling Card:**
   - Calculates and displays the theoretical frequency ceiling $f_{\text{max}} = \frac{1000}{t_{\text{ref}}}\text{ Hz}$ compared to the actual observed firing rate.

### Screenshot Reference
![Refractory Period Lab](screenshots/refractory_period_lab.png)

---

## Module 5: Biological vs Artificial Neuron (`modules/artificial_neuron.py`)

### Purpose and Learning Objectives
Draws a direct architectural bridge between biological neurobiology and modern artificial intelligence. Students compare the biophysical continuous-time LIF model with the discrete scalar Perceptron model.

### Key Components & Controls
1. **Interactive Artificial Perceptron Simulator:**
   - 3-feature input vector $\mathbf{x} = [x_1, x_2, x_3]$ and adjustable weight vector $\mathbf{w} = [w_1, w_2, w_3]$ with bias $b$.
   - Live computation of linear net input:
     $$z = \sum_{i=1}^3 w_i x_i + b$$
   - Choice of 4 classical activation functions:
     - *Sigmoid:* $\sigma(z) = \frac{1}{1 + e^{-z}}$
     - *McCulloch-Pitts Step:* $H(z) = 1 \text{ if } z \ge 0 \text{ else } 0$
     - *ReLU:* $\max(0, z)$
     - *Tanh:* $\tanh(z)$
2. **Visual Activation Canvas:**
   - Continuous curve of $y = f(z)$ with an active operating point indicator $(\hat{z}, \hat{y})$ and horizontal bar chart illustrating individual feature contributions ($w_i x_i$).
3. **Comprehensive 7-Domain Analogy Matrix:**
   - Tabular comparison spanning *Input Transduction, Signal Integration, Thresholding & Firing, Signal Output, Connection Strength, Adaptation/Learning, and Temporal Dynamics*.

### Screenshot Reference
![Biological vs Artificial Neuron](screenshots/biological_vs_artificial_neuron.png)

---

## Module 6: Neuro Experiment Studio (`modules/experiment_studio.py`)

### Purpose and Learning Objectives
Guides students through four structured scientific research missions that replicate classical laboratory electrophysiology experiments.

### The 4 Structured Missions
1. **Mission 1 — Rheobase Identification:**
   - *Objective:* Determine the exact minimum current required to trigger an action potential.
   - *Formula:* $I_{\text{rheo}} = \frac{V_{\text{thresh}} - V_{\text{rest}}}{R_m} = \frac{-55 - (-70)}{10} = 1.50\text{ nA}$.
   - *Verification Criteria:* The student must configure $I_{\text{inj}} \in [1.4, 1.7]\text{ nA}$ and observe at least 1 spike.
2. **Mission 2 — Refractory Frequency Ceilings:**
   - *Objective:* Demonstrate that strong depolarizing currents cannot overcome the absolute refractory ceiling.
   - *Verification Criteria:* Configure high input current ($I_{\text{inj}} \ge 5.0\text{ nA}$) and verify that the firing rate strictly respects $f \le \frac{1000}{t_{\text{ref}}}$.
3. **Mission 3 — Frequency-Current ($f$-$I$) Curve Generation:**
   - *Objective:* Plot the firing rate response across current steps ($0\text{ to } 8\text{ nA}$) and observe non-linear saturation.
4. **Mission 4 — Biological to Artificial Translation:**
   - *Objective:* Map biological firing frequencies to normalized artificial activation levels.

### Real-Time Completion Tracker
- Each mission features an automated criteria validator. When experimental parameters satisfy the biological hypothesis, the mission status updates to `[COMPLETED]` and increments the global progress badge.

### Screenshot Reference
![Experiment Studio](screenshots/experiment_studio.png)

---

## Module 7: Results Dashboard (`modules/results_dashboard.py`)

### Purpose and Learning Objectives
Serves as the scientific data repository and analytics hub for the entire session. Students review historical simulation runs, overlay multiple membrane potential curves, audit parameter changes, and export data for laboratory reports.

### Key Components & Controls
1. **Session Telemetry Counters:**
   - Total simulations executed, cumulative action potentials observed, and average firing rate across all runs.
2. **Multi-Run Overlay Comparison Chart:**
   - Superimposes multiple historical $V_m(t)$ curves on a single Plotly canvas to observe the direct impact of parameter shifts.
3. **Firing Frequency Bar Chart:**
   - Bar chart illustrating firing rate progression across successive runs.
4. **Audited Parameter Ledger:**
   - Structured tabular summary displaying $V_{\text{rest}}, V_{\text{thresh}}, \tau_m, R_m, I_{\text{inj}}, t_{\text{ref}}$, spike count, and firing frequency for every trial.
5. **Confirmation-Guarded Session Reset:**
   - Prevents accidental loss of experimental data via a two-stage confirmation checkbox.
6. **Verified CSV Data Export:**
   - Generates and downloads a clean, timestamped CSV dataset containing millisecond-resolution time-series data for analysis in Microsoft Excel, MATLAB, or Python.

### Screenshot Reference
![Results Dashboard](screenshots/results_dashboard.png)
