# 07. Source Code Explanations — NeuroBridge AI

## Source Code Architecture Overview

This document provides a line-level technical walkthrough of the core source files in **NeuroBridge AI**. Each section highlights the specific function signatures, parameter boundaries, algorithmic flow, and mathematical mechanisms implemented in the repository.

---

## 1. Parameter Validation Engine (`simulation/neuron_parameters.py`)

### Role and Design Pattern
The `NeuronParameters` class uses Python's `@dataclass` pattern combined with a custom `validate()` method. It guarantees dimensional consistency and physiological bounds before any ODE integration starts.

### Code Excerpt (`simulation/neuron_parameters.py`, Lines 16–50):
```python
@dataclass
class NeuronParameters:
    V_rest: float = -70.0          # Resting membrane potential (mV)
    V_thresh: float = -55.0        # Firing threshold (mV)
    V_reset: float = -70.0         # Post-spike reset potential (mV)
    tau_m: float = 20.0            # Membrane time constant (ms) [tau = R_m * C_m]
    R_m: float = 10.0              # Total membrane input resistance (MΩ)
    I_inj: float = 2.0             # Injected sustained depolarizing current (nA)
    t_ref: float = 3.0             # Absolute refractory period (ms)
    rel_ref_decay: float = 5.0     # Relative refractory decay time constant (ms) [tau_rel]
    rel_ref_scale: float = 10.0    # Transient threshold elevation during relative refractory (mV)
    rel_ref_elevation: Optional[float] = None  # Educational alias for rel_ref_scale (mV)
    duration: float = 100.0        # Total simulation duration (ms)
    dt: float = 0.1                # Integration time step (ms)
    spike_peak: float = 30.0       # Visual display peak voltage during spike (mV)
    enable_relative_refractory: bool = False  # Whether to simulate relative refractory period

    def __post_init__(self):
        if self.rel_ref_elevation is not None:
            self.rel_ref_scale = float(self.rel_ref_elevation)
        else:
            self.rel_ref_elevation = float(self.rel_ref_scale)
        self.validate()
```

### Boundary Constraints Enforced in `validate()` (Lines 51–105):
- **Numerical Stability:** $\Delta t \le 1.0\text{ ms}$ (coarse step rejection) and $\Delta t < \text{duration}$.
- **Memory Safety:** Total integration steps $N = \frac{\text{duration}}{\Delta t} \le 500,000$ to prevent browser memory exhaustion.
- **Biophysical Logic:**
  - $\tau_m > 0$ and $R_m > 0$.
  - $t_{\text{ref}} \ge 0$.
  - $V_{\text{thresh}} > V_{\text{rest}}$ (raising `ParameterValidationError` if threshold is below rest).
  - $V_{\text{reset}} < V_{\text{thresh}}$ (ensuring hyperpolarization reset).

---

## 2. Leaky Integrate-and-Fire Numerical ODE Solver (`simulation/lif_model.py`)

### Role and Algorithmic Flow
The function `run_lif_simulation()` implements the numerical Forward Euler solver, handles absolute refractory clamping, dynamic relative refractory threshold decay, and visual spike peak synthesis.

### Code Excerpt (`simulation/lif_model.py`, Lines 71–121):
```python
    # Numerical Integration Loop (Forward Euler)
    for i in range(1, n_steps):
        t_now = time_arr[i]
        time_since_last_spike += dt

        # Calculate dynamic threshold (supports educational relative refractory period)
        if params.enable_relative_refractory:
            if time_since_last_spike <= params.t_ref:
                # During absolute refractory period, effective threshold remains maximally elevated
                current_threshold = params.V_thresh + params.rel_ref_scale
            else:
                # During relative refractory period, threshold decays exponentially:
                # ΔV_threshold(t) = ΔV_initial * exp(-t / τ_rel)
                time_in_rel = time_since_last_spike - params.t_ref
                thresh_boost = params.rel_ref_scale * np.exp(-time_in_rel / params.rel_ref_decay)
                current_threshold = params.V_thresh + thresh_boost
        else:
            current_threshold = params.V_thresh
        threshold_arr[i] = current_threshold

        # Case A: Neuron is in Absolute Refractory Period
        if refractory_counter > 0:
            voltage_arr[i] = params.V_reset
            refractory_arr[i] = True
            refractory_counter -= 1
            continue

        # Case B: Neuron is actively integrating membrane voltage
        v_prev = voltage_arr[i - 1]
        i_inj = current_arr[i - 1]

        # Forward Euler: dV = dt * [ -(V - V_rest) + R_m * I ] / tau_m
        dv = (dt / params.tau_m) * (-(v_prev - params.V_rest) + (params.R_m * i_inj))
        v_next = v_prev + dv

        # Check for threshold crossing (Spike Generation)
        if v_next >= current_threshold:
            spike_train[i] = 1.0
            spike_times_list.append(t_now)
            time_since_last_spike = 0.0

            # Set visual spike peak for educational visualization clarity
            voltage_arr[i] = params.spike_peak

            # Activate absolute refractory clamp for subsequent steps
            refractory_counter = refractory_steps_total
            refractory_arr[i] = True
        else:
            voltage_arr[i] = v_next
            refractory_arr[i] = False
```

### Key Technical Details:
1. **Refractory Clamping:** `refractory_counter` counts down the discrete steps corresponding to $t_{\text{ref}}$ ($N_{\text{ref}} = \text{round}(t_{\text{ref}} / \Delta t)$), clamping $V[i] = V_{\text{reset}}$.
2. **Threshold Elevation:** When `enable_relative_refractory=True`, the threshold decays exponentially back to $V_{\text{thresh}}$ with time constant $\tau_{\text{rel}}$.
3. **Visual Peak Synthesis:** Point-neuron LIF equations instantaneously reset voltage upon crossing threshold. To provide intuitive biological feedback for students, the array artificially registers a $+30\text{ mV}$ spike indicator before enforcing reset on the subsequent time step.

---

## 3. High-Level Engine & Results Packaging (`simulation/simulation_engine.py`)

### Role and Dataclass Encapsulation
The `SimulationResult` class packages time-series arrays and exposes derived electrophysiological properties.

### Code Excerpt (`simulation/simulation_engine.py`, Lines 63–102):
```python
    @property
    def is_spike(self) -> np.ndarray:
        """1D boolean array indicating whether a spike occurred at each time step."""
        return self.spike_train > 0

    @property
    def is_refractory(self) -> np.ndarray:
        """1D boolean array indicating whether the neuron is in absolute refractory state."""
        return self.refractory_state

    @property
    def spike_detected(self) -> bool:
        """Boolean flag indicating whether at least one action potential spike was generated."""
        return self.spike_count > 0

    @property
    def peak_voltage_mv(self) -> float:
        """Maximum peak membrane potential achieved during the simulation run (mV)."""
        return self.max_voltage_mv

    def to_dataframe(self) -> pd.DataFrame:
        """Export simulation trace arrays as a structured pandas DataFrame for CSV export."""
        return pd.DataFrame({
            "time_ms": np.round(self.time, 4),
            "voltage_mv": np.round(self.voltage, 3),
            "is_spike": self.spike_train.astype(int),
            "is_refractory": self.refractory_state.astype(int),
            "effective_threshold_mv": np.round(self.effective_threshold, 2),
            "input_current_na": np.round(self.input_current, 3)
        })
```

---

## 4. Artificial Neuron Model (`simulation/artificial_model.py`)

### Role and Implementation
Simulates Frank Rosenblatt’s Perceptron with support for 4 classical activation functions.

### Code Excerpt (`simulation/artificial_model.py`):
```python
class ArtificialNeuron:
    def __init__(self, weights: np.ndarray, bias: float = 0.0, activation: str = "sigmoid"):
        self.weights = np.array(weights, dtype=np.float64)
        self.bias = float(bias)
        self.activation = activation.lower()

    def compute_weighted_sum(self, inputs: np.ndarray) -> float:
        """Computes scalar linear net input: z = sum(w_i * x_i) + b"""
        x = np.array(inputs, dtype=np.float64)
        if len(x) != len(self.weights):
            raise ValueError(f"Input dimension ({len(x)}) does not match weights ({len(self.weights)}).")
        return float(np.dot(self.weights, x) + self.bias)

    def activate(self, z: float) -> float:
        """Applies non-linear activation function f(z)."""
        if self.activation == "sigmoid":
            return float(1.0 / (1.0 + np.exp(-np.clip(z, -50.0, 50.0))))
        elif self.activation in ("step", "threshold"):
            return 1.0 if z >= 0.0 else 0.0
        elif self.activation == "relu":
            return float(max(0.0, z))
        elif self.activation == "tanh":
            return float(np.tanh(z))
        raise ValueError(f"Unsupported activation function: {self.activation}")
```

---

## 5. Scientific Voltage Graph Visualization (`visualization/voltage_graph.py`)

### Role and Visual Annotations
Constructs an interactive Plotly `Figure` depicting $V_m(t)$, the firing threshold line, and 7 biological phase annotations:

### Annotation Excerpt (`visualization/voltage_graph.py`):
```python
    # Phase Annotations for Action Potential Anatomy
    phases = [
        {"x": t_rest, "y": -70, "text": "1. Resting Potential (-70 mV)"},
        {"x": t_stim, "y": -65, "text": "2. Stimulus Influx"},
        {"x": t_depol, "y": -58, "text": "3. Depolarization"},
        {"x": t_thresh, "y": -55, "text": "4. Threshold Crossing"},
        {"x": t_peak, "y": 30, "text": "5. Overshoot Peak (+30 mV)"},
        {"x": t_repol, "y": -65, "text": "6. Repolarization Reset"},
        {"x": t_hyper, "y": -75, "text": "7. Hyperpolarization / Refractory"}
    ]
```

---

## 6. State-Safe Application Router (`app.py`)

### Role and Routing Callback
Prevents Streamlit session state clobbering when navigating between cards.

### Code Excerpt (`app.py`, Lines 85–94):
```python
def navigate_to(target_view: str) -> None:
    """Safely updates both navigation state and sidebar radio widget state."""
    st.session_state["current_nav"] = target_view
    st.session_state["main_nav_radio"] = target_view

def _on_sidebar_nav_change() -> None:
    """Syncs active view when user selects an item in the sidebar radio."""
    st.session_state["current_nav"] = st.session_state["main_nav_radio"]
```
This guarantees bidirectional state synchronization between sidebar radio buttons and on-canvas mission launch cards.
