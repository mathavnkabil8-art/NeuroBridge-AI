# 02. System Architecture — NeuroBridge AI

## Architectural Overview

**NeuroBridge AI** is architected as a modular, multi-tier computational application built on Python 3.13 and Streamlit 1.52.2. The software adheres to the **Model-View-Controller (MVC)** design pattern adapted for reactive, state-driven scientific web dashboards.

The architecture decouples the continuous-time biophysical ODE numerical solvers from the presentation, layout, and visualization subsystems. This separation guarantees that mathematical calculations remain independent, easily testable via automated scripts, and immune to frontend layout alterations.

```
+-------------------------------------------------------------------------------+
|                       1. PRESENTATION & INTERFACE LAYER                       |
|               (Streamlit 1.52.2 Runtime, app.py, assets/styles.css)           |
|  - Scientific Light Theme Design System (#F5F8FC canvas, #FFFFFF cards)       |
|  - Global Sidebar Router, Session Telemetry Counter, and Status Indicator     |
+-------------------------------------------------------------------------------+
                                      |
                                      v
+-------------------------------------------------------------------------------+
|                      2. APPLICATION CONTROLLER & MODULES                      |
|                                (modules/)                                     |
|  - neuron_explorer.py       - action_potential.py      - refractory_period.py |
|  - artificial_neuron.py     - experiment_studio.py     - results_dashboard.py |
+-------------------------------------------------------------------------------+
                         |                             |
                         v                             v
+------------------------------------+  +---------------------------------------+
|  3A. BIOLOGICAL SIMULATION ENGINE  |  |    3B. ARTIFICIAL COMPUTATION ENGINE  |
|            (simulation/)           |  |             (simulation/)             |
|  - neuron_parameters.py (Dataclass)|  |  - artificial_model.py (Perceptron)   |
|  - lif_model.py (Euler ODE Solver) |  |  - Linear Dot Product: z = w·x + b    |
|  - simulation_engine.py (Telemetry)|  |  - Activation: Sigmoid, Step, ReLU    |
+------------------------------------+  +---------------------------------------+
                         \                             /
                          \                           /
                           v                         v
+-------------------------------------------------------------------------------+
|                 4. SCIENTIFIC VISUALIZATION & EXPORT SUBSYSTEM                |
|                    (visualization/ & utils/rendering.py)                      |
|  - Plotly Interactive Canvases (Voltage Traces, Dual-Scenario Subplots, f-I)  |
|  - Base64 Dynamic Vector SVG Engines (9 Anatomy Regions, 8-Stage Signal)     |
|  - Session Persistence, History Overlays, and Verified CSV Telemetry Exporter |
+-------------------------------------------------------------------------------+
```

---

## 1. Multi-Tier Architectural Layers

### Layer 1: Presentation and Interface Layer
- **Component:** `app.py`, `assets/styles.css`
- **Role:** The master single-page application entry point. It configures the browser viewport (`st.set_page_config(layout="wide")`), injects the global light-theme CSS stylesheet, displays the sidebar brand card and live session telemetry, and acts as the central view switcher.
- **Key Characteristics:**
  - Standardized modern scientific light palette: `#F5F8FC` (canvas), `#FFFFFF` (card surfaces), `#2563EB` (primary blue), `#0EA5E9` (secondary cyan), `#17243A` (primary text), and `#64748B` (muted subtext).
  - Responsive multi-column grid layouts with zero horizontal clipping.
  - Fully compliant with Streamlit 1.52.2 standards (zero deprecated `use_container_width` calls; migrated entirely to modern `width="stretch"`).

### Layer 2: Application Controller and Scientific Routing
- **Component:** `modules/` directory containing 6 specialized scientific sub-applications:
  1. `neuron_explorer.py`: 8-stage electrochemical signal player, 9 anatomical region inspector, and neural digital twin.
  2. `action_potential.py`: Real-time LIF differential solver with interactive parameter sliders, 8 KPI cards, and boundary-safe time scrubber.
  3. `refractory_period.py`: Comparative dual-scenario simulator isolating absolute vs. relative refractory recovery dynamics.
  4. `artificial_neuron.py`: Side-by-side comparative laboratory evaluating continuous biological integration against artificial matrix dot products.
  5. `experiment_studio.py`: 4 structured scientific inquiry missions with automatic progress verification.
  6. `results_dashboard.py`: Multi-run overlay comparison, session parameter auditing, confirmation-guarded session resets, and validated CSV downloads.
- **Routing Mechanism:** Uses a dedicated `navigate_to(target_view)` callback function and `_on_sidebar_nav_change()` listener to synchronize `st.session_state["current_nav"]` and `st.session_state["main_nav_radio"]`, preventing state collisions during cross-card button clicks.

### Layer 3A: Biological Simulation Engine
- **Component:** `simulation/neuron_parameters.py`, `simulation/lif_model.py`, `simulation/simulation_engine.py`
- **Role:** Pure Python / NumPy numerical computational engine.
- **Key Characteristics:**
  - `NeuronParameters`: A strongly typed `@dataclass` enforcing rigorous biological parameter validation:
    $$V_{\text{rest}} \in [-90, -50] \text{ mV}, \quad V_{\text{thresh}} \in [-65, -35] \text{ mV}, \quad V_{\text{thresh}} > V_{\text{rest}}, \quad \tau_m \in [2, 50] \text{ ms}$$
  - `lif_model.py`: Discretizes the continuous Leaky Integrate-and-Fire differential equation using the **Forward Euler numerical integration scheme** ($\Delta t = 0.1 \text{ ms}$):
    $$\tau_m \frac{dV}{dt} = -(V - V_{\text{rest}}) + R_m I_{\text{inj}}$$
  - `SimulationResult`: Dataclass encapsulating full time-series arrays ($t$, $V(t)$, $I(t)$), boolean spike indicators, refractory state masks, and summary telemetry properties (`spike_count`, `firing_rate_hz`, `mean_isi_ms`, `is_spike`).

### Layer 3B: Artificial Computation Engine
- **Component:** `simulation/artificial_model.py`
- **Role:** Simulates the classical artificial neuron (Frank Rosenblatt's Perceptron):
  $$z = \sum_{i=1}^n w_i x_i + b = \mathbf{w}^T \mathbf{x} + b$$
  $$y = f(z)$$
- **Supported Activation Functions:**
  - **Sigmoid:** $\sigma(z) = \frac{1}{1 + e^{-z}}$
  - **McCulloch-Pitts Step:** $H(z) = 1 \text{ if } z \ge 0 \text{ else } 0$
  - **Rectified Linear Unit (ReLU):** $\text{ReLU}(z) = \max(0, z)$
  - **Hyperbolic Tangent (Tanh):** $\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}}$

### Layer 4: Visualization and Rendering Subsystem
- **Component:** `visualization/` and `utils/rendering.py`
- **Role:** Generates interactive figures and vector illustrations.
- **Key Characteristics:**
  - **Plotly Express & Graph Objects:** Generates interactive, GPU-accelerated web charts featuring crosshairs, zoom/pan tools, phase boundary annotations, and dual-run overlay comparisons.
  - **Base64 Vector SVG Engine:** Dynamically generates resolution-independent SVG diagrams for the 9 anatomical neuron zones, 8-stage live signal propagation sequence, and neural digital twin without external image file dependencies.
  - **Safe HTML Escaping:** All dynamic strings pass through `html.escape()` via `safe_text()` before injection to prevent XSS vulnerabilities and rendering glitches.

---

## 2. Global State Management and Lifecycle

Streamlit operates on an execution model where user interactions trigger a complete script rerun from top to bottom. To maintain persistent scientific data across reruns, **NeuroBridge AI** utilizes `st.session_state` with explicit initialization safeguards:

| Session State Key | Data Type | Initialization Value | Functional Purpose |
| :--- | :--- | :--- | :--- |
| `current_nav` | `str` | `"Overview"` | Stores the currently active laboratory view. |
| `main_nav_radio` | `str` | `"Overview"` | Synchronizes the sidebar radio widget state. |
| `missions_completed` | `Dict[str, bool]` | `{"exp1": False, ..., "exp4": False}` | Tracks real-time completion status across the 4 Experiment Studio missions. |
| `latest_simulation` | `SimulationResult` | Computed on startup (`simulate_lif()`) | Caches the most recently executed biological simulation for instant KPI card rendering. |
| `simulation_history` | `List[Dict]` | `[Default Baseline Simulation]` | Accumulates all executed simulation runs during the user's session for multi-run overlay comparison. |
| `active_stage` | `int` | `0` | Tracks the active step (0 to 7) in the 8-Stage Electrochemical Signal Propagation Animator. |

---

## 3. High-Level Directory Structure

```
NeuroBridge-AI/
├── .streamlit/
│   └── config.toml                  # Streamlit server and theme configuration
├── assets/
│   └── styles.css                   # Scientific Light Theme CSS stylesheet
├── config/
│   └── settings.py                  # Global application constants, palettes, bounds
├── data/
│   └── reference_datasets.py        # Biological and comparative reference data
├── deliverables/
│   ├── light_theme_screenshots/     # High-resolution UI captures
│   ├── NeuroBridge_AI_Presentation.pptx # Technical defense slide deck
│   └── NeuroBridge_AI_Project_Report.docx # University academic project report
├── documentation/                   # Historical development reports and audits
├── modules/
│   ├── action_potential.py          # Action Potential Lab controller
│   ├── artificial_neuron.py         # Biological vs Artificial comparative lab
│   ├── experiment_studio.py         # 4-mission experimental inquiry suite
│   ├── neuron_explorer.py           # Anatomy inspector & 8-stage signal player
│   ├── refractory_period.py         # Dual-scenario refractory simulator
│   └── results_dashboard.py         # Session history, overlays & CSV export
├── NeuroBridge_AI_Final_Documentation/ # Official university documentation package
│   ├── diagrams/                    # Vector SVGs and Mermaid workflow diagrams
│   ├── screenshots/                 # High-resolution verified interface captures
│   ├── 01_Project_Overview.md       # Project background and problem statement
│   ├── 02_System_Architecture.md    # Multi-tier architectural specifications
│   ├── 03_Technology_Stack.md       # Comprehensive technology stack analysis
│   ├── 04_Module_Descriptions.md    # In-depth module documentation
│   ├── 05_Methodology_and_Workflow.md # Scientific methodology & numerical methods
│   ├── 06_Computational_Models.md   # Mathematical derivations and formulas
│   ├── 07_Source_Code_Explanations.md # Source code walkthroughs and algorithms
│   ├── 08_Testing_and_Results.md    # Complete 46-test verification table
│   ├── 09_Limitations_and_Future_Scope.md # Scope boundaries and roadmap
│   ├── 10_References.md             # Academic and textbook bibliography
│   └── 11_Report_Evidence_Checklist.md # Academic Word report evidence checklist
├── simulation/
│   ├── artificial_model.py          # Perceptron mathematical model & activations
│   ├── lif_model.py                 # Forward Euler ODE solver for LIF neuron
│   ├── neuron_parameters.py         # Parameter dataclass & boundary validations
│   └── simulation_engine.py         # High-level simulation orchestrator & results
├── tests/
│   ├── test_action_potential.py     # LIF solver & action potential unit tests
│   ├── test_all_modules.py          # Module execution integration tests
│   ├── test_artificial_neuron.py    # Perceptron & activation function tests
│   ├── test_digital_twin.py         # Digital twin SVG generation tests
│   ├── test_lif_model.py            # Numerical stability & boundary tests
│   ├── test_refractory_period.py    # Refractory clamping & decay tests
│   ├── test_rendering.py            # Safe HTML rendering tests
│   ├── test_signal_propagation.py   # 8-stage signal animation tests
│   └── test_ui_navigation_and_controls.py # Headless AppTest UI verification
├── utils/
│   └── rendering.py                 # Safe HTML rendering & UI card components
├── visualization/
│   ├── comparison_graph.py          # Activation curves & contribution charts
│   ├── digital_twin.py              # Dynamic SVG digital twin generator
│   ├── neuron_diagram.py            # Dynamic SVG anatomy & signal generators
│   ├── spike_graph.py               # Spike raster plots & dual-scenario subplots
│   └── voltage_graph.py             # Plotly membrane potential traces & phases
├── app.py                           # Master application entry point
├── pytest.ini                       # Pytest configuration settings
├── README.md                        # Project landing page and quickstart guide
└── requirements.txt                 # Exact pinned dependency specifications
```
