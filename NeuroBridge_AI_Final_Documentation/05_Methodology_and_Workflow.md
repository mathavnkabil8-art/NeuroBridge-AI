# 05. Methodology and Workflow — NeuroBridge AI

## Scientific Development Methodology Overview

The engineering development of **NeuroBridge AI** followed a rigorous, multi-phase **Agile Engineering & Scientific Software Methodology**. Rather than treating the platform as a simple demonstration script, the team employed formal systems engineering principles:
1. Mathematical modeling and derivation from established biophysical literature.
2. Numerical algorithm design and stability discretization.
3. Test-driven verification and automated regression testing.
4. Human-centered scientific UI/UX design calibrated for undergraduate biomedical engineering education.

```
+-----------------------------------------------------------------------------------+
|               PHASE 1: BIOPHYSICAL MODELING & NUMERICAL FORMULATION               |
|  - Literature review: Hodgkin-Huxley (1952), Lapicque (1907), Gerstner (2002)     |
|  - Mathematical derivation of the Leaky Integrate-and-Fire (LIF) ODE              |
|  - Selection and stability analysis of Forward Euler numerical integration (dt)   |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|               PHASE 2: SIMULATION ENGINE IMPLEMENTATION & TESTING                 |
|  - Strongly typed parameter containers with boundary assertions (NeuronParameters)|
|  - Pure numerical ODE solver (simulation/lif_model.py)                            |
|  - Pytest automated test harness development (tests/test_lif_model.py)            |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|               PHASE 3: UI/UX ARCHITECTURE & DESIGN SYSTEM REFACTORING             |
|  - Migration from legacy dark theme to Scientific Light Theme (#F5F8FC canvas)    |
|  - Elimination of container width deprecations (migrated to width="stretch")      |
|  - Modular page decomposition and state-safe router callbacks (navigate_to)       |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|               PHASE 4: SCIENTIFIC MODULE EXPANSION & EXPERIMENTAL MISSIONS        |
|  - 8-stage live electrochemical signal propagation player & 9-region anatomy      |
|  - Dual-scenario refractory comparison & dynamic relative threshold recovery      |
|  - 4 structured experimental missions with automated validation (ExperimentStudio)|
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|               PHASE 5: RIGOROUS VERIFICATION, AUDITING & DOCUMENTATION            |
|  - Headless UI testing with Streamlit AppTest harness (46 of 46 tests passed)     |
|  - Generation of vector SVG workflow diagrams and high-resolution screen captures |
|  - Compilation of official academic university documentation package              |
+-----------------------------------------------------------------------------------+
```

---

## 1. Biophysical and Numerical Discretization Methodology

### 1.1 The Leaky Integrate-and-Fire Formulation
Biological neuron membranes function as parallel resistor-capacitor ($RC$) circuits. The lipid bilayer acts as a dielectric capacitor ($C_m$) that accumulates electrical charge, while trans-membrane ion channels provide a resistive leak conductance pathway ($g_L = \frac{1}{R_m}$).

Applying Kirchhoff’s Current Law to the membrane boundary:
$$I_{\text{inj}}(t) = I_C(t) + I_R(t) = C_m \frac{dV(t)}{dt} + \frac{V(t) - V_{\text{rest}}}{R_m}$$

Multiplying through by membrane resistance $R_m$ and substituting the membrane time constant $\tau_m = R_m C_m$:
$$\tau_m \frac{dV(t)}{dt} = -(V(t) - V_{\text{rest}}) + R_m I_{\text{inj}}(t)$$

### 1.2 Forward Euler Numerical Integration Scheme
To solve this differential equation in discrete digital simulation steps, the continuous time derivative $\frac{dV}{dt}$ is approximated using the forward finite difference:
$$\frac{dV}{dt} \approx \frac{V[i] - V[i-1]}{\Delta t}$$

Substituting into the governing ODE yields the explicit update equation:
$$V[i] = V[i-1] + \frac{\Delta t}{\tau_m} \left( -(V[i-1] - V_{\text{rest}}) + R_m I_{\text{inj}}[i] \right)$$

### 1.3 Step Size Selection and Numerical Stability Analysis
The numerical stability of the Forward Euler method requires that the integration time step $\Delta t$ satisfies the Courant-Friedrichs-Lewy (CFL) condition:
$$\left| 1 - \frac{\Delta t}{\tau_m} \right| < 1 \implies 0 < \Delta t < 2 \tau_m$$

In biological cortical neurons, the membrane time constant typically ranges between $\tau_m \in [10, 30]\text{ ms}$. In **NeuroBridge AI**:
- Default time step: $\Delta t = 0.1\text{ ms}$.
- Smallest permitted membrane time constant: $\tau_{\text{min}} = 2.0\text{ ms}$.
- Ratio: $\frac{\Delta t}{\tau_m} \le \frac{0.1}{2.0} = 0.05 \ll 1.0$.

Because $\frac{\Delta t}{\tau_m} \le 0.05$, the numerical scheme operates well within the asymptotic stability boundary, guaranteeing zero numerical oscillation, truncation stability, and millisecond-level precision without requiring computationally expensive implicit Runge-Kutta solvers.

---

## 2. Iterative Development & Refactoring Phases

The project underwent several major iterations to resolve technical bottlenecks and improve the student experience:

### Phase A: Core Simulation Foundation
- Implemented the numerical Forward Euler solver in pure Python.
- Constructed strongly typed parameter classes (`NeuronParameters`) with runtime validation assertions to prevent unphysical states (e.g., $V_{\text{thresh}} \le V_{\text{rest}}$).

### Phase B: Frontend Layout and Theme Transformation
- Audited the initial prototype, identifying visual clutter, unescaped HTML strings, and horizontal scrolling artifacts.
- Engineered a unified **Scientific Light Theme Design System** (`assets/styles.css`) using a calibrated palette (`#F5F8FC` canvas, `#FFFFFF` card surfaces, `#2563EB` primary blue, `#17243A` high-contrast typography).
- Replaced 33 deprecated Streamlit `use_container_width=True` calls with modern `width="stretch"` layouts.

### Phase C: Refractory Period and Relative Threshold Recovery
- Resolved a critical simulation bug where `simulate_lif()` rejected relative refractory keyword arguments.
- Enhanced the LIF solver to model **dynamic relative refractory threshold recovery**:
  $$V_{\text{thresh\_eff}}(t) = V_{\text{thresh}} + \Delta V_{\text{rel}} \cdot e^{-\frac{t - t_{\text{spike}} - t_{\text{ref}}}{\tau_{\text{rel}}}}$$
- Built dual-scenario synchronized subplots in Plotly (`visualization/spike_graph.py`) to visually demonstrate the physiological impact of altered refractory recovery times.

### Phase D: State-Safe Navigation Architecture
- Fixed a navigation collision where selecting a card in the Overview view was overridden by the sidebar radio widget on subsequent Streamlit execution reruns.
- Implemented `navigate_to(target)` with an explicit `_on_sidebar_nav_change()` callback listener, ensuring 100% synchronized state persistence.

---

## 3. Pedagogical UX and Learning Scaffolding Methodology

To maximize student engagement and comprehension during experiential laboratory sessions, **NeuroBridge AI** applies cognitive load theory principles:
- **Visual Chunking:** Complex scientific data is broken into digestible, cards-based UI surfaces with clear typographic hierarchies.
- **Immediate Sensory Feedback:** Every slider adjustment instantly recomputes and redraws the voltage trace in under 50 milliseconds.
- **Color-Coded Semantics:**
  - Blue (`#2563EB`): Active electrical stimuli and current injection.
  - Green (`#16A34A`): Resting equilibrium and successful mission completions.
  - Amber (`#D97706`): Action potential firing spikes and warning thresholds.
  - Violet (`#7C3AED`): Refractory recovery states and artificial neural computation.
- **Scaffolded Inquiries:** The *Neuro Experiment Studio* provides structured, progressive scientific missions that guide students from fundamental threshold identification to advanced bio-AI comparative translation.
