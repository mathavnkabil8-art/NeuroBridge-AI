# NeuroBridge AI — Comprehensive Course Project Report

**Course**: Biology for Engineering (Semester 3)  
**Academic Year**: 2026-2027  
**Submission Deadline**: 17 November 2026  
**Authors**: [Student Author 1 Name], [Student Author 2 Name], [Student Author 3 Name], [Student Author 4 Name]  
**Supervisor**: [Faculty Mentor Name]  

---

## Executive Summary

NeuroBridge AI is an interactive, fully software-based educational simulation platform designed to bridge biological neuron electrophysiology and artificial neural network (ANN) computation. Developed in Python with Streamlit, Plotly, NumPy, and Pandas, it allows students to perform quantitative in-silico electrophysiology on standard Windows personal computers without requiring laboratory access, living biological tissue, or paid cloud APIs.

---

## 1. Introduction & Background

Biological neurons communicate using all-or-none electrical impulses called **action potentials**. Understanding how transmembrane ion fluxes produce membrane potentials, threshold crossings, and refractory periods is essential for biomedical engineers, computational neuroscientists, and AI practitioners.

Concurrently, artificial neural networks (ANNs) were historically inspired by biological neurons. However, standard educational curricula often isolate these subjects: biology students study qualitative anatomy, while computer science students treat neural nodes as abstract algebraic matrix multiplications ($z = \mathbf{W}^T \mathbf{x} + b$). NeuroBridge AI bridges this gap through an interactive computational platform.

---

## 2. Biological Neuron Structure (9 Anatomical Zones)

1. **Dendrites**: Branching cytoplasmic arborizations collecting chemical neurotransmitters via postsynaptic receptors.
2. **Cell Body (Soma)**: Metabolic command center performing spatial and temporal summation of graded potentials.
3. **Nucleus**: Organelle housing genomic DNA; regulates long-term synaptic receptor densities.
4. **Axon Hillock**: The trigger zone possessing the densest concentration of voltage-gated $\text{Na}_v$ channels where all-or-none action potentials initiate.
5. **Axon**: Cylindrical nerve fiber conducting self-regenerating electrical spikes over distances up to 1 meter.
6. **Myelin Sheath**: Glial lipid wraps providing electrical insulation and lowering membrane capacitance.
7. **Nodes of Ranvier**: Microscopic unmyelinated gaps where saltatory conduction boosts electrical propagation.
8. **Axon Terminals**: Distal boutons containing synaptic vesicles and voltage-gated $\text{Ca}^{2+}$ channels.
9. **Synapse**: Sub-microscopic (20 nm) cleft where neurotransmitters convert electrical spikes into chemical diffusion gradients.

**Signal Flow Pathway:**
$$\text{Dendrites} \longrightarrow \text{Soma} \longrightarrow \text{Axon Hillock} \longrightarrow \text{Axon} \longrightarrow \text{Axon Terminals} \longrightarrow \text{Synapse}$$

---

## 3. Mathematical Formulation of the Leaky Integrate-and-Fire (LIF) Model

Applying Kirchhoff's current law to a parallel RC membrane circuit:

$$\tau_m \frac{dV(t)}{dt} = -(V(t) - V_{\text{rest}}) + R_m I_{\text{inj}}(t)$$

Where:
- $V(t)$: Membrane potential (mV)
- $V_{\text{rest}}$: Resting potential (-70.0 mV)
- $V_{\text{thresh}}$: Firing threshold (-55.0 mV)
- $V_{\text{reset}}$: Post-spike reset potential (-70.0 mV)
- $\tau_m$: Membrane time constant ($R_m C_m = 20.0\ \text{ms}$)
- $R_m$: Membrane input resistance ($10.0\ \text{M}\Omega$)
- $I_{\text{inj}}$: Injected depolarizing current (nA)
- $t_{\text{ref}}$: Absolute refractory period (ms)

### Discrete Update Equation (Forward Euler):
$$V[k+1] = V[k] + \frac{\Delta t}{\tau_m} \left( -(V[k] - V_{\text{rest}}) + R_m I_{\text{inj}}[k] \right)$$

### Discontinuous Spike and Reset Rule:
$$\text{If } V[k] \ge V_{\text{thresh}} \implies \text{Record Spike at } t_k, \quad V[k+1 \dots k + \text{round}(t_{\text{ref}}/\Delta t)] = V_{\text{reset}}$$

### Analytical Rheobase Current:
$$I_{\text{rheo}} = \frac{V_{\text{thresh}} - V_{\text{rest}}}{R_m} = \frac{-55 - (-70)}{10} = 1.5\ \text{nA}$$

---

## 4. Artificial Neuron Model

The canonical artificial neuron computes:
$$z = \sum_{i=1}^n (w_i \cdot x_i) + b, \quad y = f(z)$$
Supported activation functions $f(z)$:
- **Step (McCulloch-Pitts)**: $f(z) = 1$ if $z \ge 0$ else $0$
- **Logistic Sigmoid**: $\sigma(z) = \frac{1}{1 + e^{-z}}$
- **ReLU**: $\max(0, z)$
- **Tanh**: $\tanh(z)$

---

## 5. Systematic Biological vs Artificial Analogy Matrix

| Feature | Biological Neuron | Artificial Neuron | Analogy Rigor |
| :--- | :--- | :--- | :--- |
| **Input Reception** | Dendrites receive chemical neurotransmitters | Inputs ($x_i$) receive numerical scalar values | Moderate: Biological inputs are dynamic and spatial |
| **Integration** | Soma sums continuous potentials over space and time | Linear dot product: $z = \mathbf{w}^T \mathbf{x} + b$ | High conceptual analogy |
| **Thresholding** | Axon hillock triggers spike if $V_m \ge V_{\text{thresh}}$ | Activation function $f(z)$ gates output | High conceptual analogy |
| **Output** | Discrete all-or-none millisecond electrical spikes | Continuous scalar $y \in [0, 1]$ or $\mathbb{R}$ | Moderate (rate-coding abstraction) |
| **Connection Weight**| Synaptic efficacy (vesicle count & receptor density)| Numerical weight scalar ($w_i$) | Strong conceptual analogy |
| **Refractoriness** | Strict refractory period limits maximum frequency | Feed-forward ANNs are memoryless functions | Critical divergence |
| **Energy Consumption**| ~20 Watts for the entire human brain | High power consumption across dense GPUs | Critical divergence |

---

## 6. Verification and Unit Testing

The test suite (`tests/`) verified 16 comprehensive unit test cases across all simulation modules:
- 100% pass rate in 1.32 seconds.
- Verified subthreshold charging, threshold crossings, immediate reset clamping, minimum inter-spike interval enforcement, Perceptron inference, CSV export data structures, and theoretical rheobase/frequency ceiling bounds.

---

## 7. Deliverables & Laboratory Modules

1. **Module 1**: Interactive Biological Neuron Explorer (dynamic vector region illumination & educational facts).
2. **Module 2**: Action Potential Laboratory (LIF forward Euler solver with Presets A, B, C & Run/Reset triggers).
3. **Module 3**: Refractory Period Laboratory (dual-scenario comparative experiment & relative refractory decay).
4. **Module 4**: Biological vs. Artificial Neuron Laboratory (synchronized dual-panel live comparison & analogy matrix).
5. **Module 5**: 🧪 Neuro Experiment Studio (guided hypothesis-driven virtual experiments: Threshold Discovery, Recovery Challenge, Dual Modality).
6. **Module 6**: Results & Telemetry Dashboard (session history tracking, multi-scenario overlays & verified CSV export).
7. `deliverables/NeuroBridge_AI_Project_Report.docx`: 24-chapter / 32-section formal university project report.
8. `deliverables/NeuroBridge_AI_Presentation.pptx`: 20-slide widescreen presentation in deep navy aesthetic.
9. `deliverables/screenshots/`: High-resolution genuine simulation figures.
10. `app.py`: Full interactive Streamlit application.
