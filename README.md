# NeuroBridge AI
### Virtual Neuroscience Laboratory

[![Python](https://img.shields.io/badge/Python-3.13%20tested-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![NumPy](https://img.shields.io/badge/NumPy-1.24%2B-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![Plotly](https://img.shields.io/badge/Plotly-5.18%2B-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

---

## 1. Project Overview

**NeuroBridge AI** (v2.1.0) is an interactive, software-based virtual neuroscience laboratory built with Python and Streamlit for the **Biology for Engineering** course (Semester 3, 2026–2027). It simulates simplified biological neuron electrophysiology using the **Leaky Integrate-and-Fire (LIF)** differential model and contrasts continuous biological spike dynamics with static **Artificial Neuron (Perceptron)** computation.

The platform runs **100% locally** with zero external API dependencies, no hardware sensors, and no cloud credentials required.

---

## 2. Problem Statement

Engineering students often study biological neurons solely through static textbook diagrams and isolated equations. Key dynamic phenomena—membrane charging, rheobase threshold crossing, all-or-none firing, and refractory frequency ceilings—are difficult to build intuition for without interactive experimentation. Conversely, physical electrophysiology wet-labs require costly equipment and living tissue. NeuroBridge AI addresses this gap by providing an accessible, reproducible in-silico laboratory running on a standard laptop.

---

## 3. Project Objectives

1. Provide an interactive anatomical explorer covering 9 core structures of a multipolar biological neuron and directional signal propagation.
2. Numerically simulate membrane potential dynamics, action potential firing, and refractory behavior using a validated Forward Euler LIF solver.
3. Demonstrate how absolute and relative refractory periods bound neuronal firing rates.
4. Contrast continuous-time biological neuron dynamics with feed-forward artificial neuron (Perceptron) weighted summation and activation functions.
5. Guide learners through hypothesis-driven virtual experiments and provide transparent telemetry and CSV data export.

---

## 4. Key Features

The Streamlit application (`app.py`) organizes functionality into an **Overview Dashboard**, **6 interactive laboratory modules**, and an **About** documentation page:

- **Overview Dashboard (`app.py`)**: Live session telemetry counters (simulations executed, cumulative action potentials, experiments completed, average firing rate), engine health status strip, 6 quick-launch portal cards, and the computational architecture banner.
- **Neuron Explorer (`modules/neuron_explorer.py`)**:
  - 9-region interactive anatomy inspector with biological function, signal transmission role, student-friendly explanation, and educational fact.
  - 8-stage electrochemical signal propagation player with Play/Pause/Step/Reset controls.
  - Dynamic SVG Neural Digital Twin panel reflecting simulation state.
- **Action Potential Lab (`modules/action_potential.py`)**:
  - Real-time Forward Euler LIF solver with adjustable biophysical parameters and preset scenarios (*PRESET A — Subthreshold Input*, *PRESET B — Threshold Reached*, *PRESET C — Strong Input*, *Fast-Spiking Interneuron*, *Strong Refractory Suppression*).
  - Interactive Plotly membrane potential waveform showing biological phases and a trajectory time-cursor scrubber.
- **Refractory Period Lab (`modules/refractory_period.py`)**:
  - Controlled dual-scenario comparison contrasting shorter vs. longer absolute refractory periods ($t_{\text{ref}}$).
  - Relative refractory exponential threshold elevation and theoretical frequency ceiling analysis ($f_{\text{max}} = 1000 / t_{\text{ref}}$).
- **Biological vs. Artificial Neuron (`modules/artificial_neuron.py`)**:
  - Synchronized side-by-side comparison of temporal biological LIF integration and static Perceptron inference ($z = \sum w_i x_i + b$, $y = f(z)$).
  - Interactive activation curve plotting (*Step*, *Sigmoid*, *ReLU*, *Tanh*, and linear helper available in `simulation/artificial_model.py`), input contribution bar chart, and a 7-domain biological-vs-artificial analogy matrix.
- **Neuro Experiment Studio (`modules/experiment_studio.py`)**:
  - 4 guided virtual missions with session-state progress tracking:
    1. *Mission 01*: Threshold Discovery (Rheobase Identification)
    2. *Mission 02*: Recovery Challenge (Refractory Period Ceilings)
    3. *Mission 03*: Signal Strength Investigation ($f$-$I$ Frequency Scaling Curve)
    4. *Mission 04*: Bio-AI Comparison
- **Results Dashboard (`modules/results_dashboard.py`)**:
  - Aggregate session metrics, multi-run historical comparison charts, spike raster visualizations, formatted experiment ledger, confirmation-guarded session history reset, and downloadable CSV time-series export.
- **About NeuroBridge AI (`app.py`)**: Academic context, team role placeholders, and peer-reviewed references.

---

## 5. Neuroscience Concepts Covered

1. **Neuron Morphology**: Dendrites, Cell Body (Soma), Nucleus, Axon Hillock, Axon, Myelin Sheath, Nodes of Ranvier, Axon Terminals, and Synapse.
2. **Resting Membrane Potential ($V_{\text{rest}}$)**: Passive RC leak equilibrium (default $-70.0\ \text{mV}$).
3. **Threshold Crossing & All-or-None Firing ($V_{\text{thresh}}$)**: Triggering spikes at threshold (default $-55.0\ \text{mV}$) with post-spike reset ($V_{\text{reset}}$).
4. **Rheobase Current ($I_{\text{rheo}}$)**: Analytical minimum sustained current required to reach threshold:
   $$I_{\text{rheo}} = \frac{V_{\text{thresh}} - V_{\text{rest}}}{R_m}$$
5. **LIF Membrane Equation** (solved via Forward Euler integration):
   $$\tau_m \frac{dV(t)}{dt} = -(V(t) - V_{\text{rest}}) + R_m I_{\text{inj}}(t)$$
   With dimensional consistency: $R_m\ [\text{M}\Omega] \times I_{\text{inj}}\ [\text{nA}] = 1\ \text{mV}$.
6. **Absolute & Relative Refractory Periods**: Clamped post-spike recovery enforcing minimum inter-spike interval ($\text{ISI} \ge t_{\text{ref}}$), maximum firing rate ($f_{\text{max}} = 1000 / t_{\text{ref}}\ \text{Hz}$), and exponential threshold decay.
7. **Biological vs. Artificial Computation**: Temporal spike dynamics versus static weighted sums ($z = \mathbf{w}^T \mathbf{x} + b$) and non-linear activations ($y = f(z)$).

---

## 6. Technology Stack

| Category | Technology | Role in Project |
| :--- | :--- | :--- |
| **Language** | Python (tested on 3.13.5) | Core application, simulation solvers, scripts, and tests |
| **Web Framework** | Streamlit (`>=1.35.0,<1.67.0`) | Interactive UI, sidebar routing, session state, CSV downloads |
| **Numerical Computing** | NumPy (`>=1.24.0`) | Vectorized LIF solver arrays, Perceptron math, statistics |
| **Data Processing** | Pandas (`>=2.0.0`) | Simulation ledgers and CSV export DataFrames |
| **Interactive Plotting** | Plotly (`>=5.18.0`) | Membrane waveforms, spike rasters, refractory & activation plots |
| **Static Graphics / Assets** | Matplotlib (`>=3.8.0`), Pillow (`>=10.0.0`) | Deliverable screenshot/diagram generation scripts |
| **Document Generators** | `python-docx` (`>=1.1.0`), `python-pptx` (`>=1.0.0`) | Academic Word report and PowerPoint deck scripts |
| **Testing** | Pytest (`>=8.0.0`) & Streamlit `AppTest` | Unit, integration, SVG, rendering, and headless UI tests |

---

## 7. Four-Tier Architecture

The codebase separates UI presentation, module routing, pure numerical engines, and scientific visualization:

```text
+-------------------------------------------------------------------------------+
|                       1. PRESENTATION & INTERFACE LAYER                       |
|                   (app.py, .streamlit/config.toml, assets/)                   |
|  - Scientific Light Theme design system (#F5F8FC canvas, #FFFFFF cards)       |
|  - Sidebar navigation router, session telemetry, status indicator             |
+-------------------------------------------------------------------------------+
                                       |
                                       v
+-------------------------------------------------------------------------------+
|                      2. APPLICATION CONTROLLER & MODULES                      |
|                                  (modules/)                                   |
|  - neuron_explorer.py      - action_potential.py     - refractory_period.py   |
|  - artificial_neuron.py    - experiment_studio.py    - results_dashboard.py   |
+-------------------------------------------------------------------------------+
                         |                             |
                         v                             v
+------------------------------------+  +---------------------------------------+
|  3A. BIOLOGICAL SIMULATION ENGINE  |  |    3B. ARTIFICIAL COMPUTATION ENGINE  |
|            (simulation/)           |  |             (simulation/)             |
|  - neuron_parameters.py            |  |  - artificial_model.py                |
|  - lif_model.py (Forward Euler)    |  |  - z = sum(w_i * x_i) + b             |
|  - simulation_engine.py            |  |  - Step, Sigmoid, ReLU, Tanh, Linear  |
+------------------------------------+  +---------------------------------------+
                         \                             /
                          v                           v
+-------------------------------------------------------------------------------+
|                 4. SCIENTIFIC VISUALIZATION & EXPORT SUBSYSTEM                |
|                     (visualization/ & utils/rendering.py)                     |
|  - Plotly interactive charts (voltage traces, rasters, comparisons)           |
|  - Base64 dynamic SVG engines (anatomy, signal propagation, digital twin)     |
|  - Escaped HTML UI rendering helpers & verified CSV dataset export            |
+-------------------------------------------------------------------------------+
```

---

## 8. Project Folder Structure

```text
NeuroBridge-AI/
├── app.py                                # Master Streamlit application entry point
├── requirements.txt                      # Verified project dependencies
├── README.md                             # Project documentation (this file)
├── LICENSE                               # MIT License
├── .gitignore                            # Git exclusions (venv, caches, secrets, temp files)
├── .streamlit/
│   └── config.toml                       # Light theme & headless server configuration
├── config/
│   ├── __init__.py
│   └── settings.py                       # App metadata, theme colors, presets, anatomy data
├── modules/
│   ├── __init__.py
│   ├── neuron_explorer.py                # Module 1: Anatomy explorer & 8-stage signal player
│   ├── action_potential.py               # Module 2: LIF Action Potential Laboratory
│   ├── refractory_period.py              # Module 3: Refractory Period Laboratory
│   ├── artificial_neuron.py              # Module 4: Biological vs Artificial Neuron
│   ├── experiment_studio.py              # Module 5: 4-mission Neuro Experiment Studio
│   └── results_dashboard.py              # Module 6: Analytics dashboard & CSV export
├── simulation/
│   ├── __init__.py
│   ├── neuron_parameters.py              # Validated biophysical parameter dataclass
│   ├── lif_model.py                      # Forward Euler LIF differential solver
│   ├── simulation_engine.py              # High-level simulation runner & scenario comparison
│   └── artificial_model.py               # Perceptron weighted sum & activation functions
├── visualization/
│   ├── __init__.py
│   ├── voltage_graph.py                  # Plotly membrane potential waveform charts
│   ├── spike_graph.py                    # Spike raster & refractory comparison figures
│   ├── comparison_graph.py               # Activation function & input contribution charts
│   ├── neuron_diagram.py                 # Dynamic SVG anatomy & signal propagation renderer
│   └── digital_twin.py                   # Dynamic SVG neural digital twin renderer
├── utils/
│   ├── __init__.py
│   └── rendering.py                      # HTML escaping & reusable UI card components
├── assets/
│   ├── logo.svg                          # Vector project logo
│   ├── neuron_diagram.svg                # 9-region biological neuron vector diagram
│   ├── project_banner.svg                # Overview banner SVG
│   └── styles.css                        # Scientific Light Theme stylesheet
├── data/
│   ├── README.md                         # Reference dataset parameter documentation
│   └── sample_parameters.csv             # Example LIF simulation configurations
├── tests/
│   ├── __init__.py
│   ├── test_action_potential.py          # Firing, reset, scaling & repeatability tests
│   ├── test_all_modules.py               # Module, figure & SVG smoke tests
│   ├── test_artificial_neuron.py         # Perceptron dot product & activation tests
│   ├── test_digital_twin.py              # Digital twin & stage SVG tests
│   ├── test_lif_model.py                 # Rest, subthreshold, validation & CSV tests
│   ├── test_refractory_period.py         # Absolute & relative refractory enforcement tests
│   ├── test_rendering.py                 # HTML escaping & UI helper tests
│   ├── test_signal_propagation.py        # 8-stage signal propagation bounds & metadata tests
│   └── test_ui_navigation_and_controls.py# Headless Streamlit AppTest navigation & controls
├── scripts/
│   ├── run_tests.py                      # Automated pytest runner script
│   ├── generate_figures.py               # Generates PNG figures in deliverables/screenshots/
│   ├── generate_svg_diagrams.py          # Generates architecture & workflow SVG diagrams
│   ├── generate_report.py                # Generates Word report (.docx)
│   └── generate_presentation.py          # Generates PowerPoint slides (.pptx)
├── documentation/                        # Engineering, math, methodology & QA reports
├── NeuroBridge_AI_Final_Documentation/   # 11-chapter academic documentation, diagrams & PNGs
├── NeuroBridge_AI_Submission/            # Final Word report, generator script & diagram PNGs
└── deliverables/                         # Generated DOCX, PPTX & publication PNG captures
```

---

## 9. Installation Instructions

### Prerequisites
- Python 3.10 or newer (tested on **Python 3.13.5**)
- `pip`

### Setup (Windows PowerShell)
```powershell
git clone <repository-url>
cd NeuroBridge-AI
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Setup (macOS / Linux)
```bash
git clone <repository-url>
cd NeuroBridge-AI
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 10. Environment Configuration

NeuroBridge AI runs **100% locally** and does **not** require a `.env` file, API keys, database credentials, or external services.

- UI theme and Streamlit server defaults are defined in [`.streamlit/config.toml`](.streamlit/config.toml) (no secrets).
- Local secrets files (`.streamlit/secrets.toml`, `.env`, `.env.*`) are excluded via [`.gitignore`](.gitignore).

---

## 11. How to Run the Application

From the repository root with your virtual environment activated:

```bash
streamlit run app.py
```

By default, Streamlit serves the app locally at `http://localhost:8501`.

---

## 12. Testing Instructions

Run the automated test suite with:

```bash
python -m pytest tests -v
```

Or use the included runner script:

```bash
python scripts/run_tests.py
```

Verified baseline test run (Python 3.13.5, Streamlit 1.52.2, pytest 8.3.4):

```text
46 passed in 15.43s
```

> **Compatibility Note:** `tests/test_ui_navigation_and_controls.py` calls `AppTest.from_file("app.py")`. In Streamlit 1.67+, relative paths passed to `AppTest.from_file()` are resolved relative to the test file rather than the repository root. Keeping `streamlit<1.67.0` (as specified in `requirements.txt`) ensures all 46 tests pass without modifying test files.

---

## 13. Screenshots

The repository includes generated light-theme module visuals and simulation figures under [`deliverables/light_theme_screenshots/`](deliverables/light_theme_screenshots/) and [`deliverables/screenshots/`](deliverables/screenshots/).

| View | Visual Asset |
| :--- | :--- |
| **Overview Dashboard** | ![Overview Dashboard](deliverables/light_theme_screenshots/overview_dashboard.png) |
| **Neuron Explorer** | ![Neuron Explorer](deliverables/light_theme_screenshots/neuron_explorer.png) |
| **Action Potential Lab** | ![Action Potential Lab](deliverables/light_theme_screenshots/action_potential_lab.png) |
| **Refractory Period Lab** | ![Refractory Period Lab](deliverables/light_theme_screenshots/refractory_period_lab.png) |
| **Biological vs. Artificial Neuron** | ![Biological vs Artificial Neuron](deliverables/light_theme_screenshots/biological_vs_artificial_neuron.png) |
| **Neuro Experiment Studio** | ![Experiment Studio](deliverables/light_theme_screenshots/experiment_studio.png) |
| **Results Dashboard** | ![Results Dashboard](deliverables/light_theme_screenshots/results_dashboard.png) |

### Live Browser Screenshot Placeholders
*Replace the placeholders below with live captures from your running Streamlit browser session if desired:*

- `[Placeholder: Live browser screenshot — Overview Dashboard (1920x1080)]`
- `[Placeholder: Live browser screenshot — Action Potential Lab interactive slider run]`
- `[Placeholder: Live browser screenshot — Results Dashboard CSV export view]`

---

## 14. Limitations

- **Single-Compartment Point-Neuron Model**: The LIF solver treats the neuron as an isopotential point compartment and does not model spatial dendritic cable attenuation.
- **Phenomenological Spike Reset**: Action potentials use threshold crossing and instantaneous reset rather than Hodgkin–Huxley voltage-gated $\text{Na}^+/\text{K}^+$ channel kinetics ($m, h, n$).
- **Deterministic Current Drive**: Simulations inject noiseless continuous current rather than stochastic *in vivo* synaptic bombardment.
- **Single-Neuron Scope**: Does not simulate recurrent multi-neuron networks, oscillations, or autonomous synaptic learning (STDP/backpropagation).
- **Static Artificial Comparison**: Feed-forward artificial neurons evaluate instantaneous scalar rate approximations rather than continuous temporal spike trains.

---

## 15. Future Enhancements

- 4-variable Hodgkin–Huxley conductance solver mode with channel-blocker toggles (TTX/TEA).
- Multi-compartment passive/active cable modeling for dendritic attenuation.
- Small-scale recurrent Spiking Neural Network (SNN) simulations with Spike-Timing-Dependent Plasticity (STDP).
- Export formats compatible with neuromorphic simulation frameworks.

---

## 16. Contributors

| Member | Role | Attribution |
| :--- | :--- | :--- |
| `[Student Author 1 Name]` | Computational Modeling & LIF Engine | `simulation/lif_model.py`, `simulation/neuron_parameters.py`, core LIF tests |
| `[Student Author 2 Name]` | Visualization & Streamlit Architecture | `app.py`, Plotly figures, `modules/results_dashboard.py` |
| `[Student Author 3 Name]` | Biological Morphology & Explorer | `config/settings.py` anatomy metadata, SVG diagrams, `modules/neuron_explorer.py` |
| `[Student Author 4 Name]` | Artificial Neuron Bridge, QA & Docs | `simulation/artificial_model.py`, `modules/artificial_neuron.py`, reports & slides |

**Faculty Supervisor:** `[Faculty Mentor Name]` — Department placeholder (`[Department / University Name]`).

*See [`documentation/team_contribution.md`](documentation/team_contribution.md) to fill in final team details before public submission.*

---

## 17. License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for the full text (`Copyright (c) 2026 NeuroBridge AI Team`).
