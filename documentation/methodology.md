# NeuroBridge AI — Engineering & Research Methodology

## 1. System Engineering Philosophy

NeuroBridge AI was engineered following modern scientific computing and modular software engineering principles:

1. **Decoupled Architecture**: Numerical solvers (`simulation/`) do not import or depend on UI frameworks (`streamlit`). This ensures pure deterministic execution and enables automated headless testing.
2. **Defensive Parameter Validation**: All user inputs pass through physical plausibility validators (`NeuronParameters.validate()`) that enforce thermodynamic and numerical stability limits before differential equation loops execute.
3. **Reactive UI State Management**: Streamlit session state stores simulation results across tabs so students can adjust parameters in one module and immediately inspect telemetry in the Results Dashboard.
4. **Authentic Data Flow**: Every chart, table, and exported CSV file is computed live during execution from genuine numerical arrays; no fabricated static numbers are ever returned.

---

## 2. Electrophysiological Modeling Methodology

### 2.1 The Point-Neuron Assumption
The Leaky Integrate-and-Fire model represents the neuron as an isopotential point compartment. Spatial variations across the dendritic tree are collapsed into an aggregate membrane resistance $R_m$ and capacitance $C_m$. While this abstracts away cable attenuation along dendritic branches, it preserves the essential input-output frequency transformation and threshold gating mechanics required for introductory engineering pedagogy.

### 2.2 Numerical Stability & Euler Step Selection
Explicit forward Euler integration is conditionally stable. For the linear differential equation:
$$\frac{dV}{dt} = -\frac{V}{\tau_m} + \dots$$
Numerical stability requires:
$$\Delta t < 2 \tau_m$$
Given biological membrane time constants $\tau_m \ge 2.0\ \text{ms}$, choosing $\Delta t = 0.1\ \text{ms}$ maintains a step ratio of:
$$\frac{\Delta t}{\tau_m} \le 0.05 \ll 2.0$$
This guarantees numerical stability, preventing numerical oscillation or energy divergence.

---

## 3. Comparative Research Methodology: Bio vs. Artificial

To avoid promoting misleading analogies, the platform categorizes relationships into three rigorous levels of analogy:

1. **High Analogy**:
   - Both biological and artificial neurons perform scalar input summation.
   - Both utilize non-linear thresholding to transform continuous subthreshold drive into decisive output states.
2. **Moderate Analogy**:
   - Synaptic connection weight ($w_i$) mirrors biological synaptic efficacy (vesicle count and receptor density).
   - Artificial activation output $y \in [0, 1]$ represents mean population firing rate, abstracting away millisecond temporal spike timing.
3. **Critical Divergence**:
   - Biological neurons are continuous-time dynamical systems with refractory memory, channel kinetics, and energy dissipation.
   - Standard feed-forward artificial neurons are memoryless, static algebraic functions.
   - Biological learning relies on localized Hebbian plasticity and neuromodulation, whereas artificial neural networks rely on non-local mathematical backpropagation of gradients.
