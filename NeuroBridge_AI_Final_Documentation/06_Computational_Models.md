# 06. Computational Models — NeuroBridge AI

## Mathematical Formulation Overview

**NeuroBridge AI** bridges the domains of computational neuroscience and artificial intelligence through rigorous mathematical formulations. This document details the governing differential equations, analytical derivations, dimensional consistency rules, and numerical algorithms implemented in the software.

---

## 1. The Leaky Integrate-and-Fire (LIF) Differential Equation

The biological neuron's cell membrane is modeled as a parallel resistor-capacitor ($RC$) circuit driven by an injected transmembrane current $I_{\text{inj}}(t)$:

```
           +--------------+
           |   I_inj(t)   |
           +-------+------+
                   |
       +-----------+-----------+
       |                       |
     +---+                   +---+
     |   | C_m               |   | R_m
     +---+ (Capacitance)     +---+ (Resistance)
       |                       |
       |                     +---+
       |                     | - | V_rest (Battery)
       |                     +---+
       |                       |
   ----+-----------------------+---- (Intracellular Ground)
```

Applying Kirchhoff's Current Law:
$$I_{\text{inj}}(t) = I_C(t) + I_R(t)$$

Substituting the constitutive relations for capacitance ($I_C = C_m \frac{dV}{dt}$) and ionic resistance ($I_R = \frac{V(t) - V_{\text{rest}}}{R_m}$):
$$I_{\text{inj}}(t) = C_m \frac{dV(t)}{dt} + \frac{V(t) - V_{\text{rest}}}{R_m}$$

Multiplying through by $R_m$ and defining the **membrane time constant** $\tau_m = R_m C_m$:
$$\tau_m \frac{dV(t)}{dt} = -(V(t) - V_{\text{rest}}) + R_m I_{\text{inj}}(t)$$

Where:
- $V(t)$: Membrane potential as a function of time [$\text{mV}$].
- $V_{\text{rest}}$: Resting membrane potential [$\text{mV}$] (typically $-70\text{ mV}$).
- $\tau_m$: Membrane time constant [$\text{ms}$] (typically $10\text{--}30\text{ ms}$).
- $R_m$: Total membrane resistance [$\text{M}\Omega$].
- $I_{\text{inj}}(t)$: Injected depolarizing current [$\text{nA}$].

---

## 2. Dimensional Analysis and Unit Consistency

A common source of error in biological modeling is unit inconsistency. In **NeuroBridge AI**, unit compatibility is rigorously verified:

$$\text{Resistance } [R_m] = \text{M}\Omega = 10^6\ \Omega$$
$$\text{Current } [I_{\text{inj}}] = \text{nA} = 10^{-9}\ \text{A}$$
$$\text{Product: } R_m \cdot I_{\text{inj}} = (10^6\ \Omega) \cdot (10^{-9}\ \text{A}) = 10^{-3}\ \text{V} = 1\ \text{mV}$$

Thus, the driving term $R_m I_{\text{inj}}$ directly produces millivolts [$\text{mV}$], perfectly matching the dimensions of $V(t)$ and $V_{\text{rest}}$.

---

## 3. Subthreshold Analytical Solution for Constant Input Current

For a constant step current $I_{\text{inj}}(t) = I_0$ applied starting at $t=0$ with the initial condition $V(0) = V_{\text{rest}}$, the linear first-order non-homogeneous ODE has the exact analytical solution:

$$V(t) = V_{\text{rest}} + R_m I_0 \left( 1 - e^{-t / \tau_m} \right)$$

As $t \to \infty$, the membrane charges asymptotically toward the steady-state potential:
$$V_{\infty} = \lim_{t \to \infty} V(t) = V_{\text{rest}} + R_m I_0$$

---

## 4. Analytical Rheobase Current Derivation

The **Rheobase** ($I_{\text{rheo}}$) is defined as the minimum injected step current of infinite duration required to depolarize the membrane potential from $V_{\text{rest}}$ to the firing threshold $V_{\text{thresh}}$.

Setting $V_{\infty} = V_{\text{thresh}}$:
$$V_{\text{thresh}} = V_{\text{rest}} + R_m I_{\text{rheo}}$$

Solving for $I_{\text{rheo}}$:
$$I_{\text{rheo}} = \frac{V_{\text{thresh}} - V_{\text{rest}}}{R_m}$$

### Baseline Verification Example:
Using default biological parameters ($V_{\text{rest}} = -70.0\text{ mV}$, $V_{\text{thresh}} = -55.0\text{ mV}$, $R_m = 10.0\text{ M}\Omega$):
$$I_{\text{rheo}} = \frac{-55.0 - (-70.0)}{10.0} = \frac{15.0\text{ mV}}{10.0\text{ M}\Omega} = 1.50\text{ nA}$$

- For any $I_{\text{inj}} < 1.50\text{ nA}$: The neuron is subthreshold; $V_{\infty} < V_{\text{thresh}}$ and zero spikes are fired.
- For any $I_{\text{inj}} > 1.50\text{ nA}$: The neuron is suprathreshold; periodic action potentials are triggered.

---

## 5. Time-to-First-Spike and Inter-Spike Interval (ISI)

When $I_{\text{inj}} > I_{\text{rheo}}$, the time $t_{\text{spike}}$ required for the membrane to charge from reset $V_{\text{reset}}$ to threshold $V_{\text{thresh}}$ is obtained by setting $V(t_{\text{spike}}) = V_{\text{thresh}}$:

$$V_{\text{thresh}} = V_{\text{rest}} + R_m I_{\text{inj}} \left( 1 - e^{-t_{\text{spike}} / \tau_m} \right) + (V_{\text{reset}} - V_{\text{rest}}) e^{-t_{\text{spike}} / \tau_m}$$

When $V_{\text{reset}} = V_{\text{rest}}$ (standard biological reset):
$$e^{-t_{\text{spike}} / \tau_m} = 1 - \frac{V_{\text{thresh}} - V_{\text{rest}}}{R_m I_{\text{inj}}}$$

Taking the natural logarithm:
$$t_{\text{spike}} = -\tau_m \ln \left( 1 - \frac{V_{\text{thresh}} - V_{\text{rest}}}{R_m I_{\text{inj}}} \right) = \tau_m \ln \left( \frac{R_m I_{\text{inj}}}{R_m I_{\text{inj}} - (V_{\text{thresh}} - V_{\text{rest}})} \right)$$

The total **Inter-Spike Interval ($T_{\text{isi}}$)** includes both the charging time and the absolute refractory period $t_{\text{ref}}$:
$$T_{\text{isi}} = t_{\text{ref}} + t_{\text{spike}} = t_{\text{ref}} + \tau_m \ln \left( \frac{R_m I_{\text{inj}} - (V_{\text{reset}} - V_{\text{rest}})}{R_m I_{\text{inj}} - (V_{\text{thresh}} - V_{\text{rest}})} \right)$$

---

## 6. Firing Frequency and the Refractory Frequency Ceiling

The steady-state firing frequency $f$ (in Hertz) is the reciprocal of the Inter-Spike Interval:
$$f(I_{\text{inj}}) = \frac{1000}{T_{\text{isi}}} = \frac{1000}{t_{\text{ref}} + \tau_m \ln \left( \frac{R_m I_{\text{inj}}}{R_m I_{\text{inj}} - (V_{\text{thresh}} - V_{\text{rest}})} \right)}\ [\text{Hz}]$$

As input current increases without bound ($I_{\text{inj}} \to \infty$):
$$\lim_{I_{\text{inj}} \to \infty} \ln \left( \frac{R_m I_{\text{inj}}}{R_m I_{\text{inj}} - (V_{\text{thresh}} - V_{\text{rest}})} \right) = \ln(1) = 0$$

Therefore, the charging time approaches zero ($t_{\text{spike}} \to 0$), and the firing frequency is bounded by the **Absolute Refractory Frequency Ceiling**:
$$f_{\text{max}} = \lim_{I_{\text{inj}} \to \infty} f(I_{\text{inj}}) = \frac{1000}{t_{\text{ref}}}\ [\text{Hz}]$$

### Theoretical Ceiling Examples:
- If $t_{\text{ref}} = 3.0\text{ ms}$: $f_{\text{max}} = \frac{1000}{3.0} \approx 333.3\text{ Hz}$.
- If $t_{\text{ref}} = 8.0\text{ ms}$: $f_{\text{max}} = \frac{1000}{8.0} = 125.0\text{ Hz}$.
- If $t_{\text{ref}} = 1.0\text{ ms}$: $f_{\text{max}} = \frac{1000}{1.0} = 1000.0\text{ Hz}$.

---

## 7. Dynamic Relative Refractory Threshold Elevation

During the relative refractory period, residual inactivation of voltage-gated $Na^+$ channels and prolonged activation of delayed-rectifier $K^+$ channels make the neuron harder to excite.

In **NeuroBridge AI**, this is modeled as an exponential decay of an elevated effective threshold:
$$V_{\text{thresh\_eff}}(t) = V_{\text{thresh}} + \Delta V_{\text{rel}} \cdot \exp\left( -\frac{t - t_{\text{last\_spike}} - t_{\text{ref}}}{\tau_{\text{rel}}} \right) \quad \text{for } t \ge t_{\text{last\_spike}} + t_{\text{ref}}$$

Where:
- $\Delta V_{\text{rel}}$: Maximum threshold elevation immediately upon exiting the absolute refractory period (default: $+15.0\text{ mV}$).
- $\tau_{\text{rel}}$: Relative refractory recovery time constant (default: $5.0\text{ ms}$).

This ensures that strong subsequent inputs can still elicit a spike, but require a higher depolarizing potential.

---

## 8. Artificial Neural Network Model (Perceptron)

The artificial neuron model simplifies biological spatio-temporal dynamics into an instantaneous weighted sum followed by a static non-linear activation:

$$\mathbf{x} = [x_1, x_2, \dots, x_n]^T \in \mathbb{R}^n \quad (\text{Input Feature Vector})$$
$$\mathbf{w} = [w_1, w_2, \dots, w_n]^T \in \mathbb{R}^n \quad (\text{Synaptic Weight Vector})$$
$$b \in \mathbb{R} \quad (\text{Threshold Bias})$$

### Net Linear Input:
$$z = \mathbf{w}^T \mathbf{x} + b = \sum_{i=1}^n w_i x_i + b$$

### Activation Functions:
1. **Sigmoid (Logistic):**
   $$\sigma(z) = \frac{1}{1 + e^{-z}}, \quad \sigma(z) \in (0, 1)$$
2. **McCulloch-Pitts Step:**
   $$H(z) = \begin{cases} 1 & \text{if } z \ge 0 \\ 0 & \text{if } z < 0 \end{cases}$$
3. **Rectified Linear Unit (ReLU):**
   $$\text{ReLU}(z) = \max(0, z), \quad \text{ReLU}(z) \in [0, \infty)$$
4. **Hyperbolic Tangent (Tanh):**
   $$\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}} = \frac{1 - e^{-2z}}{1 + e^{-2z}}, \quad \tanh(z) \in (-1, 1)$$
