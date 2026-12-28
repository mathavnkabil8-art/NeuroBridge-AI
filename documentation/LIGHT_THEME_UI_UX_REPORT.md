# NEUROBRIDGE AI — NEXT-GENERATION SCIENTIFIC LIGHT THEME TRANSFORMATION REPORT

**Project Name:** NeuroBridge AI  
**Subtitle:** The Virtual Neural Laboratory — Biological Neuron Simulation and Artificial Neural Network Comparison  
**Academic Course:** Biology for Engineering (Semester 3, 2026–2027)  
**Submission Deadline:** 17 November 2026  
**Engineering Team:** 4 Student Researchers  
**Theme:** Next-Generation Neuroscience Research Interface (Scientific Light Theme)  
**Platform Nature:** 100% In-Silico Software Simulation (Streamlit, Plotly, NumPy, Pandas)

---

## 1. EXECUTIVE SUMMARY

The **NeuroBridge AI** platform has been completely transformed from its initial dark-themed prototype into a world-class, publication-grade **Next-Generation Neuroscience Research Interface**. Engineered specifically for undergraduate engineering students studying biological and artificial neural architectures, the application now delivers the aesthetic polish, clarity, and visual hierarchy of modern scientific laboratory software (such as Benchling, Allen Brain Map, and modern clinical dashboards).

### Core Goals Achieved
1. **100% Light Theme Conversion:** Complete elimination of dark backgrounds (`#070B18`, `#0C1426`, `#111E33`), replaced with clean, layered scientific neutrals (`#F4F7FC` main background, `#EEF3F9` secondary panels, and `#FFFFFF` elevated cards).
2. **Strict Scientific Preservation:** Zero modifications to underlying electrophysiological differential equations (Leaky Integrate-and-Fire numerical solver), biological parameters, or artificial neuron dot-product mechanics. All interactive sliders, state scrubbers, and live experiment controls remain fully operational.
3. **Medical Vector Quality:** All SVG diagrams (Multipolar Neuron Anatomy, 8-Stage Signal Conduction, Synchronized Membrane Activity, and Neural Digital Twin) have been updated with high-contrast scientific fills, dark charcoal labels, and crisp `#E2E8F0` borders.
4. **Enhanced Data Visualizations:** All Plotly charts now feature pure white plot areas (`#FFFFFF`), subtle gridlines (`#E2E8F0`), vibrant high-contrast traces (Primary Blue `#2563EB`, Electric Cyan `#06B6D4`, Recovery Violet `#7C3AED`, Firing Amber `#F59E0B`, and Danger Red `#DC2626`), and translucent bordered legends.
5. **Comprehensive Automated Verification:** The test suite passes **37 of 37 automated tests** (`pytest tests -v`), confirming mathematical consistency, parameter bounds, safe string escaping, and SVG generation integrity.

---

## 2. COLOR PALETTE ARCHITECTURE & SPECIFICATION

The new design adheres strictly to the **Phase 2 Scientific Light Theme** specification:

| Token | Hex Code | Semantic Role | Application in Interface |
| :--- | :--- | :--- | :--- |
| **MAIN BACKGROUND** | `#F4F7FC` | Canvas Background | Global app canvas, main viewport area |
| **SECONDARY BACKGROUND** | `#EEF3F9` | Grouping / Sidebar | Sidebar background, metric strip backdrops, table headers |
| **CARD BACKGROUND** | `#FFFFFF` | Surface / Elevation | All metric cards, laboratory suite containers, Plotly plot areas |
| **CARD BORDER** | `#E2E8F0` | Structural Separation | 1px clean hairline borders separating cards and panels |
| **PRIMARY BLUE** | `#2563EB` | Primary Action / Biological | Primary CTA buttons, action potential curves, active nav pills |
| **ELECTRIC CYAN** | `#06B6D4` | Accent / Inflow | Current injection indicators, dendritic reception phase, badges |
| **VIOLET** | `#7C3AED` | Recovery / AI | Relative refractory recovery threshold, Artificial Perceptron theme |
| **SUCCESS GREEN** | `#16A34A` | Confirmed / Spike | Spike detection indicators, saltatory myelin sheaths, completion tags |
| **FIRING AMBER** | `#F59E0B` | Warning / Threshold | Firing threshold dashed line (-55 mV), action potential overshoot peak |
| **ERROR / CLAMP** | `#DC2626` | Speed Limit / Clamping | Absolute refractory clamping zone, operating point reference lines |
| **MAIN TEXT** | `#17243A` | High-Contrast Typography | Primary headings, KPI numbers, mathematical labels, card titles |
| **SECONDARY TEXT** | `#64748B` | Subtext / Metadata | Unit labels, subtitles, time telemetry indicators, captions |
| **GRID LINES** | `#E2E8F0` | Chart Calibration | Subtly calibrated gridlines on Plotly Cartesian axes |

---

## 3. COMPONENT & LAYOUT ARCHITECTURE

### 3.1 Centralized Configuration (`.streamlit/config.toml`)
Native Streamlit configuration enforces light mode from initial page bootstrap:
```toml
[theme]
base = "light"
primaryColor = "#2563EB"
backgroundColor = "#F4F7FC"
secondaryBackgroundColor = "#EEF3F9"
textColor = "#17243A"
font = "sans serif"
```

### 3.2 Cascading Style Sheets (`assets/styles.css`)
The stylesheet incorporates modern CSS custom properties and responsive components:
- **CSS Variables:** Universal definition of `--bg-main`, `--bg-secondary`, `--bg-card`, `--border-color`, and typography scales.
- **Card Hierarchy (`.neuro-card`):** Pure `#FFFFFF` backgrounds, `1px solid #E2E8F0` borders, `12px` border radii, and soft multi-layered box shadows (`0 1px 3px rgba(0,0,0,0.04), 0 4px 12px rgba(0,0,0,0.02)`).
- **Vibrant Buttons (`.stButton > button`):** Modern gradient (`linear-gradient(135deg, #2563EB 0%, #0284C7 50%, #06B6D4 100%)`) with white bold text, subtle elevation on hover, and active feedback states.
- **Metric Cards (`.metric-card`):** Structured KPI containers with uppercase muted labels (`#64748B`), bold numerical figures, and contextual status subtexts.

### 3.3 Reusable Component Library (`utils/rendering.py`)
All HTML/SVG rendering functions were audited and updated to ensure strict light-theme rendering:
- `render_card()`: Emits clean white cards with optional color-coded top accent bars.
- `render_callout()`: Generates soft pastel callouts (blue, green, amber, red) with dark text.
- `render_page_header()`: Renders professional header breadcrumbs, titles, and status tags.
- `render_status_badge()`: Produces high-contrast pill badges (e.g. `ONLINE`, `SPIKE DETECTED`, `PAUSED`).
- `render_digital_twin_panel()`: Renders structured telemetric status strips.

---

## 4. SIDEBAR & NAVIGATION DOCK REDESIGN

The application sidebar has been updated to serve as a clean, clinical research control dock:
1. **Brand Identity Box:** High-contrast logo displaying **NeuroBridge AI** with a vibrant blue badge and the subtitle `THE VIRTUAL NEURAL LABORATORY`.
2. **Active Navigation Pill:** Active module selection highlighted via rounded pill styling (`#EFF6FF` background with `#2563EB` border and typography).
3. **Active Lab HUD Indicator:** Dynamic badge confirming currently loaded laboratory module.
4. **Live Session Telemetry Widget:** Clean `#FFFFFF` card tracking total simulations executed and cumulative threshold spikes fired during the browser session.
5. **Academic Attribution Card:** Soft gray panel documenting academic course (*Biology for Engineering*), submission deadline (*17 November 2026*), and system version (*v2.2 Light*).

---

## 5. OVERVIEW DASHBOARD ARCHITECTURE

The landing page provides an immediate academic and operational orientation:
1. **Hero Header:** Academic Neuroscience & AI Lab badge, platform description, and `ONLINE` status tag.
2. **Real-time KPI Metrics Bar (4 Cards):**
   - *Simulations Executed*: Active session run count.
   - *Total Spikes Generated*: Cumulative action potentials fired.
   - *Experiment Missions*: 4 structured scientific protocols available.
   - *Platform Status*: `ONLINE` (LIF differential engine ready).
3. **Dual Action Buttons:** Quick-launch buttons linking directly to the **Action Potential Control Room** and **Neuro Experiment Studio**.
4. **Core Scientific Concepts Card:** Summary of biological neuron morphology, RC cable charging, action potential thresholds, refractory ceilings, and perceptron nodes.
5. **Interactive Laboratory Portals (6 Cards):** One-click launch cards with icons, descriptions, and launch buttons for all simulation suites.
6. **Featured Experiment Spotlight:** Prominently featured banner highlighting *Mission 01: Critical Rheobase Current Discovery*.

---

## 6. MODULE-BY-MODULE UI/UX ENHANCEMENTS

### Module 1: Neuron Explorer
- **Interactive Morphology:** 9 anatomical regions selectable via dropdown or progressive `◀ Prev` / `Next ▶` buttons.
- **Base64 Vector Diagram:** Vector multipolar neuron rendered with dynamic region illumination, clean white container, and dark labels.
- **8-Stage Signal Conduction Player:** Deterministic playback engine demonstrating sequential propagation from dendritic reception through soma integration, axon hillock triggering, saltatory conduction across Nodes of Ranvier, to synaptic vesicle release.
- **Biophysical Telemetry Card:** Phase indicator, event description, and sequential conduction summary.

### Module 2: Action Potential Control Room
- **Parameter Controls:** Sliders for Injected Current $I_{\text{inj}}$, Membrane Resistance $R_m$, Capacitive Time Constant $\tau_m$, Firing Threshold $V_{\text{thresh}}$, Reset Potential $V_{\text{reset}}$, and Refractory Duration $t_{\text{ref}}$.
- **8 KPI Metric Cards:** Peak Voltage, Firing Frequency, Rheobase Current, Asymptotic Potential, Inter-Spike Interval, Theoretical Frequency Ceiling, Total Spikes, and Dynamic Simulation Status.
- **Interactive Scrubber:** Progressive time slider allowing frame-by-frame inspection of membrane potential trajectories.
- **Synchronized Vector Diagram:** Biological neuron vector diagram with dynamic soma color and traveling pulse synchronized with cursor time.
- **Scientific Explanations:** Numerical observations and biophysical explanations comparing injected stimulus with analytical rheobase barriers.

### Module 3: Refractory Period Lab
- **Tab 1: Comparative Scenarios:** Side-by-side synchronized subplots contrasting short ($t_{\text{ref}} = 1.5$ ms) versus long ($t_{\text{ref}} = 7.0$ ms) refractory periods, visually highlighting the unexcitable refractory intervals.
- **Tab 2: Relative Refractory Recovery:** Real-time simulation of transient threshold elevation decaying exponentially ($V_{\text{thresh\_eff}}(t) = V_{\text{thresh}} + \Delta V_{\text{rel}} \cdot e^{-\Delta t / \tau_{\text{rel}}}$).
- **Biophysical Mechanism Cards:** Soft red and purple cards detailing voltage-gated $\text{Na}^+$ channel ball-and-chain inactivation ($h$-gate) and delayed-rectifier $\text{K}^+$ conductance hyperpolarization.

### Module 4: Biological vs Artificial Neuron
- **Side-by-Side Comparison:** Direct visual comparison of a continuous dynamical LIF system (in-silico biological cell) against a static rate-based Perceptron node.
- **Interactive Perceptron Controls:** Selectable activation functions (Sigmoid, Step, ReLU, Tanh), bias slider, and 3 synaptic input/weight pairs.
- **Contribution Breakdown:** Waterfall bar chart displaying individual weighted products ($w_i \cdot x_i$) and bias contribution alongside continuous activation curve $y = f(z)$.
- **7-Domain Analogy Matrix:** Comprehensive expandable cards contrasting Signal Nature, Integration Mechanism, Thresholding Behavior, Temporal Dimension, Learning Rule, Energy Budget, and Structural Complexity.

### Module 5: Neuro Experiment Studio
- **Completion Tracker HUD:** Top banner with progress bar tracking completion of 4 structured scientific missions.
- **Mission 01: Critical Rheobase Current Discovery:** Procedure, hypothesis testing, and empirical verification of minimum current required to trigger spikes.
- **Mission 02: Refractory Period Speed Limits:** Dual-condition experiment proving frequency ceilings ($f_{\text{max}} = 1000 / t_{\text{ref}}$).
- **Mission 03: Signal Strength & Firing Frequency ($f$-$I$ Curve):** 20-step automated parameter sweep generating empirical frequency-current curve with rheobase and saturation annotations.
- **Mission 04: Bio-AI Translation Challenge:** Direct input mapping comparing sparse spike trains with scalar activation values.

### Module 6: Results Dashboard & Analytics
- **Executive Telemetry Bar:** Total simulations, total spikes, average firing rate, and latest run status.
- **Historical Comparison Subplots:** Allows selecting any two previous runs from session history for overlay comparison.
- **Simulation History Table:** Structured log of all executed runs with parameter configurations.
- **Verified CSV Data Export:** One-click download of authentic discretized time-series data ($t$, $V_m$, $\text{is\_spike}$, $\text{is\_refractory}$, $I_{\text{inj}}$).

### Module 7: About NeuroBridge AI
- **Academic Context:** Course details, institutional background, and student team member roles (4 authors).
- **Literature References:** Formatted scientific citations covering Gerstner & Kistler (2002), Dayan & Abbott (2001), Hodgkin & Huxley (1952), and McCulloch & Pitts (1943).

---

## 7. AUTOMATED TEST SUITE & QUALITY ASSURANCE

Automated testing was conducted via pytest. All 37 tests passed successfully:

```text
============================= test session starts =============================
platform win32 -- Python 3.13.5, pytest-8.3.4
rootdir: <repo-root>/NeuroBridge-AI

tests/test_action_potential.py::test_suprathreshold_generates_spikes PASSED
tests/test_action_potential.py::test_voltage_resets_immediately_after_spike PASSED
tests/test_action_potential.py::test_higher_input_current_increases_firing_frequency PASSED
tests/test_action_potential.py::test_simulation_result_attributes_and_spike_properties PASSED
tests/test_action_potential.py::test_subthreshold_no_spike_safety PASSED
tests/test_action_potential.py::test_duration_and_dt_scaling_no_index_errors PASSED
tests/test_action_potential.py::test_simulation_repeatability PASSED
tests/test_action_potential.py::test_membrane_activity_neuron_svg_generation PASSED
tests/test_all_modules.py::test_default_simulation_executes PASSED
tests/test_all_modules.py::test_subthreshold_simulation_executes_without_errors PASSED
tests/test_all_modules.py::test_voltage_trace_figure_generation PASSED
tests/test_all_modules.py::test_all_svg_generators_execute PASSED
tests/test_artificial_neuron.py::test_artificial_neuron_weighted_sum PASSED
tests/test_artificial_neuron.py::test_artificial_neuron_dimension_mismatch PASSED
tests/test_artificial_neuron.py::test_activation_functions PASSED
tests/test_artificial_neuron.py::test_artificial_neuron_forward_inference PASSED
tests/test_digital_twin.py::test_digital_twin_svg_generation PASSED
tests/test_digital_twin.py::test_signal_propagation_svg_stages PASSED
tests/test_lif_model.py::test_zero_current_maintains_resting_potential PASSED
tests/test_lif_model.py::test_subthreshold_input_behavior PASSED
tests/test_lif_model.py::test_invalid_parameters_throw_exceptions PASSED
tests/test_lif_model.py::test_array_dimensions_and_step_counts PASSED
tests/test_lif_model.py::test_csv_export_dataframe PASSED
tests/test_lif_model.py::test_rheobase_and_frequency_ceiling_properties PASSED
tests/test_refractory_period.py::test_refractory_period_enforces_minimum_inter_spike_interval PASSED
tests/test_refractory_period.py::test_longer_refractory_period_reduces_firing_rate PASSED
tests/test_refractory_period.py::test_relative_refractory_threshold_elevation PASSED
tests/test_refractory_period.py::test_simulate_lif_accepts_relative_refractory_kwargs PASSED
tests/test_refractory_period.py::test_simulate_lif_keyword_parameter_overrides PASSED
tests/test_refractory_period.py::test_relative_refractory_exponential_decay_dynamics PASSED
tests/test_refractory_period.py::test_invalid_relative_refractory_parameters_raise_error PASSED
tests/test_rendering.py::test_safe_text_escaping PASSED
tests/test_rendering.py::test_render_badge PASSED
tests/test_rendering.py::test_render_html_no_crash PASSED
tests/test_signal_propagation.py::test_signal_stages_info_completeness PASSED
tests/test_signal_propagation.py::test_signal_propagation_svg_generation_all_stages PASSED
tests/test_signal_propagation.py::test_signal_propagation_bounds PASSED

============================= 37 passed in 6.48s ==============================
```

---

## 8. DELIVERABLES INVENTORY

The visual deliverables have been exported to `deliverables/light_theme_screenshots/`:

| File Name | Dimensions | Description |
| :--- | :--- | :--- |
| `overview_dashboard.png` | 1280 × 800 | Full overview dashboard mockup with KPI bar and portal grid |
| `neuron_explorer.png` | 1280 × 800 | Neuron Explorer view showing Base64 vector anatomy and signal stages |
| `action_potential_lab.png` | 2400 × 1300 | High-resolution Plotly voltage curve with biological phases in light theme |
| `refractory_period_lab.png` | 2400 × 1500 | Synchronized dual-scenario refractory comparison subplots |
| `biological_vs_artificial_neuron.png` | 2400 × 1200 | Perceptron activation curve $y = f(z)$ with operating point in light theme |
| `experiment_studio.png` | 1280 × 800 | Neuro Experiment Studio mockup showing mission tracking and protocols |
| `results_dashboard.png` | 1280 × 800 | Results Dashboard mockup with session telemetry and data export |
| `results_dashboard_raster.png` | 2400 × 800 | Spike raster event train figure in publication light styling |

---

## 9. CONCLUSION & SUBMISSION READINESS

The **NeuroBridge AI — Virtual Neural Laboratory** is now fully optimized as a premier educational software platform for the **Biology for Engineering** academic submission on **17 November 2026**. 

The light-themed visual architecture provides crystal-clear readability, elegant scientific styling, and an intuitive user experience, while 100% preserving the underlying mathematical, physical, and computational models that bridge biological neuroscience with modern artificial intelligence.
