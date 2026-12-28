# 09. Limitations and Future Scope — NeuroBridge AI

## Technical Limitations and Academic Honesty Overview

In computational neuroscience, modeling involves a fundamental trade-off between **biophysical realism** and **computational tractability**. **NeuroBridge AI** was intentionally engineered as an interactive educational laboratory for undergraduate engineering students. Consequently, several complex physiological phenomena are abstracted to ensure real-time performance and conceptual clarity.

This document clearly delineates the biological assumptions, mathematical simplifications, and technological boundaries of the current implementation, followed by a concrete engineering roadmap for future development.

---

## 1. Biophysical and Architectural Limitations

### 1.1 Single-Compartment Point-Neuron Assumption
- **Current Implementation:** The Leaky Integrate-and-Fire model treats the entire biological neuron as an isopotential single-compartment sphere (a "point neuron"). Spatial voltage gradients are assumed to equilibrate instantaneously.
- **Biological Reality:** Real biological neurons possess extensive, highly branched dendritic arbors and axonal arborizations. Signal propagation along dendrites is governed by non-linear cable equations (Wilfrid Rall's Cable Theory):
  $$\lambda^2 \frac{\partial^2 V(x, t)}{\partial x^2} - \tau_m \frac{\partial V(x, t)}{\partial t} - (V(x, t) - V_{\text{rest}}) = 0$$
- **Impact on Findings:** The model cannot simulate spatial attenuation, branch-specific dendritic computation, or back-propagating action potentials.

### 1.2 Phenomenological Reset vs. Biophysical Ion Conductances
- **Current Implementation:** The LIF model does not simulate the time-dependent opening and closing of voltage-gated ion channels. Action potentials are registered when $V_m \ge V_{\text{thresh}}$, an artificial $+30\text{ mV}$ peak is rendered for visual clarity, and the membrane potential is instantly reset to $V_{\text{reset}}$.
- **Biological Reality:** In the full Hodgkin-Huxley (1952) model, the action potential waveform emerges naturally from four coupled non-linear differential equations governing sodium ($Na_v$), potassium ($K_v$), and leak conductances with dynamic gating variables $m(V, t)$, $h(V, t)$, and $n(V, t)$:
  $$C_m \frac{dV}{dt} = -\bar{g}_{\text{Na}} m^3 h (V - E_{\text{Na}}) - \bar{g}_{\text{K}} n^4 (V - E_{\text{K}}) - g_L (V - E_L) + I_{\text{inj}}$$
- **Impact on Findings:** The rapid upstroke, sodium channel inactivation, and delayed potassium rectification are phenomenologically approximated rather than emerging from microscopic ionic fluxes.

### 1.3 Deterministic Drive vs. Stochastic In Vivo Synaptic Noise
- **Current Implementation:** The simulator injects deterministic, noiseless constant current steps ($I_{\text{inj}}$) or pre-configured pulse arrays.
- **Biological Reality:** Neurons in the living central nervous system are constantly bombarded by thousands of stochastic synaptic inputs from upstream networks, modeled mathematically as an Ornstein-Uhlenbeck diffusion process or Poisson spike trains.
- **Impact on Findings:** Membrane potentials exhibit perfectly smooth exponential curves and strictly periodic firing, without the trial-to-trial variability and Poisson-like spike statistics observed in vivo.

### 1.4 Single-Neuron Isolation vs. Network-Level Recurrence
- **Current Implementation:** Modules simulate an isolated individual neuron responding to external current injection.
- **Biological Reality:** Cognitive functions, sensory processing, and memory emerge from recurrent networks containing millions of interconnected excitatory (glutamatergic) and inhibitory (GABAergic) neurons.
- **Impact on Findings:** Network-level phenomena such as population oscillations (gamma, theta rhythms), synchronous binding, and balanced excitation-inhibition networks are outside the current computational scope.

### 1.5 Absence of Synaptic Plasticity (Learning)
- **Current Implementation:** The artificial neuron module evaluates static forward-pass inference ($y = f(z)$) with manual slider adjustments. The biological neuron does not adapt its membrane resistance or synaptic weights over time.
- **Biological Reality:** Biological synapses exhibit activity-dependent learning through Spike-Timing-Dependent Plasticity (STDP):
  $$\Delta w = \begin{cases} A_+ \exp\left(-\frac{\Delta t}{\tau_+}\right) & \text{if } \Delta t > 0 \text{ (causal LTP)} \\ -A_- \exp\left(\frac{\Delta t}{\tau_-}\right) & \text{if } \Delta t < 0 \text{ (anti-causal LTD)} \end{cases}$$
- **Impact on Findings:** The application demonstrates signal transmission and comparative architecture, but does not simulate autonomous learning or training epochs.

---

## 2. Future Engineering Scope and Development Roadmap

To extend **NeuroBridge AI** into a research-grade simulation suite, the following technical extensions are planned:

```
+-----------------------------------------------------------------------------------+
|                        NEUROBRIDGE AI: FUTURE ROADMAP                             |
+-----------------------------------------------------------------------------------+
  |
  +---> MILESTONE 1: BIOPHYSICAL CONDUCTANCE MODULE
  |     - Implement full 4-variable Hodgkin-Huxley (HH) numerical ODE solver.
  |     - Expose sodium (g_Na), potassium (g_K), and leak (g_L) channel sliders.
  |     - Include pharmacology toggles (TTX: Tetrodotoxin, TEA: Tetraethylammonium).
  |
  +---> MILESTONE 2: MULTI-COMPARTMENT CABLE SOLVER
  |     - Implement a 3D branching dendritic tree with passive cable discretization.
  |     - Visualize spatial voltage attenuation along the apical dendrite.
  |
  +---> MILESTONE 3: SPIKING NEURAL NETWORK (SNN) & STDP ENGINE
  |     - Small-world recurrent network of 100 LIF neurons.
  |     - Real-time Spike-Timing-Dependent Plasticity (STDP) weight adaptation.
  |     - Neuromorphic pattern recognition tasks (e.g., MNIST digit classification).
  |
  +---> MILESTONE 4: HARDWARE & BCI INTERACTION INTERFACE
        - Real-time electroencephalogram (EEG) / BCI streaming via Lab Streaming Layer.
        - Export spiking datasets formatted for neuromorphic hardware (Intel Loihi).
```

### Summary of Future Milestones:
1. **Milestone 1 — Hodgkin-Huxley Conductance Lab:** Add an optional advanced mode solving the complete 4-variable HH equations with pharmacological blockers.
2. **Milestone 2 — Multi-Compartment Cable Modeling:** Incorporate spatial cable discretization to illustrate dendritic attenuation and non-linear synaptic integration.
3. **Milestone 3 — SNN and Plasticity Engine:** Implement recurrent spiking neural networks governed by Hebbian STDP learning rules.
4. **Milestone 4 — Neuromorphic Export:** Provide direct export to neuromorphic hardware formats (Intel Loihi, BrainScaleS, and PyNN).
