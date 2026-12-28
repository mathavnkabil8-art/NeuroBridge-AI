# NeuroBridge AI — Critical Bug Fix & System Stabilization Report
**Date:** 8 November 2026  
**Project:** NeuroBridge AI — The Virtual Neural Laboratory  
**Target Submission Deadline:** 17 November 2026  
**Environment:** Python 3.13.5 | Streamlit 1.52.2 | Windows 11  

---

## Executive Summary

This engineering report documents the diagnosis, root-cause analysis, mathematical modeling, code repairs, and verification for two critical issues identified in the **NeuroBridge AI** platform:

1. **Issue 1 — Refractory Period Simulation Crash:**  
   Runtime failure: `TypeError: simulate_lif() got an unexpected keyword argument 'rel_ref_decay'` triggered from `modules/refractory_period.py:191`.
2. **Issue 2 — Live Signal Conduction Control Usability & Button Truncation:**  
   Button text clipping (`Run Full ...`, `Reset Si...`), cramped single-row layout, lack of pause/resume states, and absence of deterministic state-based automated playback in `modules/neuron_explorer.py`.

Both issues have been resolved while strictly preserving existing features, the **Midnight Neural Lab** visual theme, mathematical integrity, and backward compatibility. The comprehensive test suite now contains **28 passing unit and regression tests** (up from 21).

---

## 1. Issue 1: Refractory Period Simulation Crash Analysis & Fix

### 1.1 Root Cause Analysis

The exception traceback pointed to:
```
File "app.py", line 286, in render_refractory_period_simulator()
File "modules/refractory_period.py", line 191, in render_refractory_period_simulator
  res_rel = simulate_lif(
      params=p_rel,
      enable_relative_refractory=True,
      rel_ref_decay=rel_tau,
      rel_ref_elevation=rel_elevation
  )
TypeError: simulate_lif() got an unexpected keyword argument 'rel_ref_decay'
```

#### Diagnostic Findings:
1. **Signature Inconsistency:**  
   `simulate_lif()` in `simulation/simulation_engine.py` explicitly declared keyword arguments (`input_current`, `resting_potential`, `threshold`, etc.) but omitted `rel_ref_decay`, `rel_ref_scale`, and `rel_ref_elevation`, while failing to accept arbitrary `**kwargs`.
2. **Ignored Parameter Overrides:**  
   When the caller passed `params=p_rel`, `simulate_lif()` executed `if params is not None: active_params = params`. Any accompanying keyword arguments intended to override or parameterize the run were completely ignored.
3. **Parameter Aliasing Incompleteness:**  
   `NeuronParameters` in `simulation/neuron_parameters.py` named its threshold elevation field `rel_ref_scale`, while the UI slider in `modules/refractory_period.py` passed `rel_ref_elevation`. The lack of alias synchronization meant parameter dictionaries missing either key would fail validation or discard user input.

---

### 1.2 Mathematical Formulation: Relative Refractory Period & Dynamic Threshold Recovery

Biological neurons cannot fire another action potential immediately after a spike due to **voltage-gated $\text{Na}^+$ channel inactivation** (the absolute refractory period, $t_{\text{ref}}$). Following the absolute refractory period, $\text{Na}^+$ channels recover from inactivation, but prolonged activation of delayed-rectifier $\text{K}^+$ channels and inward-rectifying channels causes hyperpolarization and reduced membrane resistance.

In the Leaky Integrate-and-Fire model, this is phenomenologically formulated as a **time-dependent dynamic firing threshold** $V_{\text{thresh, eff}}(t)$:

$$V_{\text{thresh, eff}}(t) = V_{\text{thresh, baseline}} + \Delta V_{\text{threshold}}(t)$$

Where the transient threshold elevation $\Delta V_{\text{threshold}}(t)$ obeys first-order exponential recovery kinetics:

$$\Delta V_{\text{threshold}}(t) = \Delta V_{\text{initial}} \cdot \exp\left(-\frac{t - t_{\text{spike}} - t_{\text{ref}}}{\tau_{\text{rel}}}\right) \quad \text{for } t > t_{\text{spike}} + t_{\text{ref}}$$

During the absolute refractory interval ($t_{\text{spike}} \le t \le t_{\text{spike}} + t_{\text{ref}}$):
- The neuron's membrane potential is clamped to $V_{\text{reset}}$.
- The effective threshold is held at maximum elevation $V_{\text{thresh, baseline}} + \Delta V_{\text{initial}}$.
- No depolarizing input can trigger an action potential.

During the relative refractory interval ($t > t_{\text{spike}} + t_{\text{ref}}$):
- The threshold decays back toward $V_{\text{thresh, baseline}}$ with time constant $\tau_{\text{rel}}$.
- An action potential can only be generated if the injected current $I_{\text{inj}}$ is sufficiently supranormal to overcome the elevated threshold.

#### Biophysical Units & Standards:
- Baseline Threshold ($V_{\text{thresh}}$): $-55.0\text{ mV}$
- Threshold Elevation ($\Delta V_{\text{initial}}$ / `rel_ref_scale` / `rel_ref_elevation`): $5.0 \text{ to } 30.0\text{ mV}$
- Relative Recovery Time Constant ($\tau_{\text{rel}}$ / `rel_ref_decay`): $2.0 \text{ to } 15.0\text{ ms}$
- Absolute Refractory Period ($t_{\text{ref}}$): $1.0 \text{ to } 5.0\text{ ms}$
- Membrane Potential Integration Time Step ($dt$): $0.1\text{ ms}$

---

### 1.3 Architectural & Code Repairs

#### A. Updated `simulation/neuron_parameters.py`:
- Added `rel_ref_elevation: Optional[float] = None` as a first-class field.
- In `__post_init__()`, synchronized `rel_ref_elevation` and `rel_ref_scale` bidirectionally.
- Added strict parameter validations:
  - $\tau_{\text{rel}} > 0\text{ ms}$ (`rel_ref_decay > 0`).
  - $\Delta V \ge 0\text{ mV}$ (`rel_ref_scale >= 0`).
- Updated `NeuronParameters.from_dict()` to map alias keys reliably.

#### B. Updated `simulation/simulation_engine.py`:
- Refactored `simulate_lif()` signature to accept:
  ```python
  def simulate_lif(
      input_current: Optional[float] = None,
      resting_potential: Optional[float] = None,
      threshold: Optional[float] = None,
      reset_potential: Optional[float] = None,
      membrane_time_constant: Optional[float] = None,
      resistance: Optional[float] = None,
      refractory_period: Optional[float] = None,
      duration: Optional[float] = None,
      dt: Optional[float] = None,
      spike_peak: Optional[float] = None,
      enable_relative_refractory: Optional[bool] = None,
      rel_ref_decay: Optional[float] = None,
      rel_ref_scale: Optional[float] = None,
      rel_ref_elevation: Optional[float] = None,
      params: Optional[NeuronParameters] = None,
      custom_current: Optional[np.ndarray] = None,
      **kwargs: Any
  ) -> SimulationResult:
  ```
- Implemented robust parameter dictionary precedence:
  1. If `params` is provided, initialize `p_dict = params.to_dict()`.
  2. Map all explicitly passed keyword arguments (`I_inj`, `V_rest`, `t_ref`, `rel_ref_decay`, `rel_ref_elevation`, etc.) into `p_dict`, allowing clean overrides.
  3. Absorb any dynamic `**kwargs`.
  4. Instantiate validated `active_params = NeuronParameters.from_dict(p_dict)`.

#### C. Continuous Threshold Recovery in `simulation/lif_model.py`:
- Refined the numerical solver so the effective threshold trace is continuous across absolute and relative refractory periods, eliminating graph step-discontinuities.

#### D. Enhanced UI Telemetry in `modules/refractory_period.py`:
- In Tab 2, added real-time diagnostic cards:
  - **Spike Output & Firing Rate:** Total spikes and sustained firing frequency ($\text{Hz}$).
  - **Threshold Dynamics:** Baseline threshold ($-55\text{ mV}$) vs Peak threshold ($V_{\text{thresh}} + \Delta V$).
  - **Recovery Kinetics:** Recovery time constant $\tau_{\text{rel}}$ and observed Mean ISI.

---

## 2. Issue 2: Live Signal Propagation Usability & Button Truncation Fix

### 2.1 Root Cause Analysis

In the live browser interface:
1. **Layout Starvation:**  
   5 buttons plus a slider widget were crammed into a single 5-column row:
   `col_ctrl1, col_ctrl2, col_ctrl3, col_ctrl4, col_ctrl5 = st.columns([1.2, 1.2, 1.2, 1.2, 2.2])`
   Each button received only ~14% of the container width (~140px).
2. **CSS Padding & Text Overflow:**  
   Global CSS `.stButton > button` had `padding: 0.55rem 1.3rem !important;` (2.6rem total horizontal padding). Multi-word labels exceeded the button width, causing Streamlit's default CSS ellipsis truncation (`Run Full ...`, `Reset Si...`).
3. **Non-Deterministic / Static Playback:**  
   The previous `▶ Run Full Cycle` button jumped directly to stage 8 (`st.session_state["signal_stage"] = 8`) rather than animating through each intermediate anatomical step.
4. **Missing States:**  
   There was no `Pause Sequence` button, no status badge (`READY`, `PLAYING`, `PAUSED`, `COMPLETED`), and no safeguard against re-render loop starvation.

---

### 2.2 Layout & UI/UX Redesign

#### A. Structured Two-Row Control Hierarchy
1. **Dedicated Playback Control Bar (Row 1):**  
   Five equal, comfortably proportioned columns spanning the full container width:
   - `[⏮ Previous Step]`
   - `[Next Step ⏭]`
   - `[▶ Run Full Sequence]`
   - `[⏸ Pause Sequence]`
   - `[↺ Reset Simulation]`
2. **Conduction Phase Scrubber & Live Status Group (Row 2):**  
   - Dedicated column for the full-width slider (`Stage 0 to 8`) with descriptive label and tooltips.
   - Dedicated column for the scientific **Simulation Status Badge**:
     - `● READY` (Electric Cyan)
     - `▶ PLAYING` (Amber)
     - `⏸ PAUSED` (Violet)
     - `✓ COMPLETED` (Emerald)

#### B. Deterministic 8-Stage Conduction Architecture
```mermaid
stateDiagram-v2
    [*] --> READY: App Initialization / Reset
    READY --> PLAYING: "Run Full Sequence" Clicked
    READY --> PAUSED: "Next Step" or Manual Scrub
    PLAYING --> PLAYING: Non-blocking 0.7s Stage Step
    PLAYING --> PAUSED: "Pause Sequence" Clicked
    PLAYING --> COMPLETED: Stage 8 Reached
    PAUSED --> PLAYING: "Run Full Sequence" Resumed
    PAUSED --> READY: "Reset Simulation"
    COMPLETED --> READY: "Reset Simulation"
    COMPLETED --> PLAYING: "Run Full Sequence" (Loops from 0)
```

The 8 biological stages correspond to the physiological pathway:
- **Stage 0:** Baseline Resting Potential ($-70\text{ mV}$)
- **Stage 1:** Dendritic Chemical Reception & Ligand-Gated EPSPs
- **Stage 2:** Soma Spatio-Temporal Algebraic Summation
- **Stage 3:** Axon Hillock Voltage Gate Threshold Crossing ($-55\text{ mV}$)
- **Stage 4:** Saltatory Conduction across Myelin Internode 1 to Node of Ranvier 1
- **Stage 5:** High-Speed Nodal Recharging at Nodes 2 & 3 ($+30\text{ mV}$)
- **Stage 6:** Axon Terminal Depolarization & Presynaptic $\text{Ca}^{2+}$ Influx
- **Stage 7:** SNARE-Mediated Synaptic Vesicle Exocytosis & Neurotransmitter Release
- **Stage 8:** Postsynaptic Receptor Binding, $\text{Na}^+$ Channel Inactivation, and Refractory Recovery

#### C. Non-Blocking Streamlit Fragment Execution
The player is encapsulated in `@st.fragment`:
```python
@st.fragment
def render_signal_propagation_player():
    ...
    if st.session_state["signal_status"] == "PLAYING":
        if st.session_state["signal_stage"] < 8:
            time.sleep(0.7)
            st.session_state["signal_stage"] += 1
            st.rerun(scope="fragment")
        else:
            st.session_state["signal_status"] = "COMPLETED"
            st.rerun(scope="fragment")
```

**Key Advantages:**
- `scope="fragment"` re-renders **only** the signal player component without triggering full-page reruns, scroll jumps, sidebar flickers, or re-computation of other modules.
- Non-blocking: clicking `Pause Sequence` or scrubbing the slider immediately intercepts the playback state.
- Deterministic bounds checking guarantees the stage never drifts below 0 or above 8.

#### D. CSS Styling Upgrades (`assets/styles.css`)
- Set `white-space: nowrap !important;` on `.stButton > button` to strictly forbid ellipsis truncation.
- Adjusted horizontal padding from `1.3rem` to `0.5rem` and font size to `0.88rem`, providing optimal balance between button touch area and text visibility.
- Configured graceful `:disabled` styles (`opacity: 0.65; cursor: not-allowed;`) for intuitive user feedback.

---

## 3. Verification & Test Suite Results

The automated regression test suite was expanded with new tests validating:
1. `simulate_lif()` accepting relative refractory keyword arguments (`rel_ref_decay`, `rel_ref_scale`, `rel_ref_elevation`).
2. Keyword parameter overrides cleanly taking precedence over base `NeuronParameters`.
3. Mathematical validation of relative refractory exponential decay ($\Delta V(t) = \Delta V_0 \cdot e^{-t/\tau_{\text{rel}}}$).
4. Validation error enforcement for negative or zero recovery parameters.
5. Completeness and validity of all 9 signal propagation stages (0 through 8).

### Pytest Execution Output
```
============================= test session starts =============================
platform win32 -- Python 3.13.5, pytest-8.3.4, pluggy-1.6.0
rootdir: <repo-root>/NeuroBridge-AI
plugins: anyio-4.13.0, timeout-2.4.0
collected 28 items

tests/test_action_potential.py::test_suprathreshold_generates_spikes PASSED      [  3%]
tests/test_action_potential.py::test_voltage_resets_immediately_after_spike PASSED [  7%]
tests/test_action_potential.py::test_higher_input_current_increases_firing_frequency PASSED [ 10%]
tests/test_artificial_neuron.py::test_artificial_neuron_weighted_sum PASSED     [ 14%]
tests/test_artificial_neuron.py::test_artificial_neuron_dimension_mismatch PASSED [ 17%]
tests/test_artificial_neuron.py::test_activation_functions PASSED             [ 21%]
tests/test_artificial_neuron.py::test_artificial_neuron_forward_inference PASSED [ 25%]
tests/test_digital_twin.py::test_digital_twin_svg_generation PASSED           [ 28%]
tests/test_digital_twin.py::test_signal_propagation_svg_stages PASSED         [ 32%]
tests/test_lif_model.py::test_zero_current_maintains_resting_potential PASSED   [ 35%]
tests/test_lif_model.py::test_subthreshold_input_behavior PASSED              [ 39%]
tests/test_lif_model.py::test_invalid_parameters_throw_exceptions PASSED      [ 42%]
tests/test_lif_model.py::test_array_dimensions_and_step_counts PASSED         [ 46%]
tests/test_lif_model.py::test_csv_export_dataframe PASSED                     [ 50%]
tests/test_lif_model.py::test_rheobase_and_frequency_ceiling_properties PASSED [ 53%]
tests/test_refractory_period.py::test_refractory_period_enforces_minimum_inter_spike_interval PASSED [ 57%]
tests/test_refractory_period.py::test_longer_refractory_period_reduces_firing_rate PASSED [ 60%]
tests/test_refractory_period.py::test_relative_refractory_threshold_elevation PASSED [ 64%]
tests/test_refractory_period.py::test_simulate_lif_accepts_relative_refractory_kwargs PASSED [ 67%]
tests/test_refractory_period.py::test_simulate_lif_keyword_parameter_overrides PASSED [ 71%]
tests/test_refractory_period.py::test_relative_refractory_exponential_decay_dynamics PASSED [ 75%]
tests/test_refractory_period.py::test_invalid_relative_refractory_parameters_raise_error PASSED [ 78%]
tests/test_rendering.py::test_safe_text_escaping PASSED                       [ 82%]
tests/test_rendering.py::test_render_badge PASSED                             [ 85%]
tests/test_rendering.py::test_render_html_no_crash PASSED                     [ 89%]
tests/test_signal_propagation.py::test_signal_stages_info_completeness PASSED [ 92%]
tests/test_signal_propagation.py::test_signal_propagation_svg_stages PASSED   [ 96%]
tests/test_signal_propagation.py::test_signal_propagation_bounds PASSED       [100%]

============================= 28 passed in 7.12s ==============================
```

All project Python files also compiled cleanly with zero syntax or bytecode errors.

---

## 4. How to Run and Verify Locally

The NeuroBridge AI application runs directly on Windows via standard Streamlit.

### Step 1: Start Application
```powershell
streamlit run app.py
```

### Step 2: Verify Refractory Period Lab
1. Navigate to **Module 3: Refractory Period Lab** in the sidebar.
2. Click on **Tab 2: 🔬 Relative Refractory & Threshold Recovery**.
3. Verify that the simulation executes immediately with no `TypeError`.
4. Adjust the **Recovery Time Constant $\tau_{\text{rel}}$** and **Threshold Elevation $\Delta V$** sliders; observe the dynamic dashed threshold curve and real-time telemetry updating smoothly.

### Step 3: Verify Live Signal Propagation Player
1. Navigate to **Module 1: Neuron Explorer & Anatomy** in the sidebar.
2. On **Tab 1: ⚡ Live Signal Propagation**, observe the unclipped, spacious button bar:
   - `[⏮ Previous Step]`, `[Next Step ⏭]`, `[▶ Run Full Sequence]`, `[⏸ Pause Sequence]`, `[↺ Reset Simulation]`.
3. Click `▶ Run Full Sequence`: observe smooth, non-blocking progression from Stage 0 to Stage 8, dynamic SVG updates, and status transitioning from `READY` $\to$ `PLAYING` $\to$ `COMPLETED`.
4. Click `⏸ Pause Sequence` mid-run: observe immediate pausing without reload loops.
5. Scrub the **Conduction Phase Scrubber**: observe instant manual positioning and synchronized telemetry.
