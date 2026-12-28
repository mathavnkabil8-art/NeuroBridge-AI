# NeuroBridge AI — Mathematical Model Documentation

## 1. Biophysical Foundation: The Leaky Integrate-and-Fire (LIF) Model

The Leaky Integrate-and-Fire (LIF) model abstracts the neuronal cell membrane as an electrical circuit comprising a capacitor $C_m$ in parallel with a passive leak resistor $R_m$ and an electromotive potential representing the resting membrane potential $V_{\text{rest}}$.

### 1.1 Circuit Derivation (Kirchhoff's Current Law)

The total current injected into the intracellular compartment $I_{\text{inj}}(t)$ divides into a capacitive charging current $I_C(t)$ across the lipid bilayer and a resistive ionic leak current $I_L(t)$ across transmembrane non-gated channels:

$$I_{\text{inj}}(t) = I_C(t) + I_L(t)$$

Substituting standard circuit constitutive relations:
- Capacitive displacement current: $I_C(t) = C_m \frac{dV}{dt}$
- Resistive Ohm's law current: $I_L(t) = \frac{V(t) - V_{\text{rest}}}{R_m}$

We obtain:
$$C_m \frac{dV(t)}{dt} + \frac{V(t) - V_{\text{rest}}}{R_m} = I_{\text{inj}}(t)$$

Multiplying across by the membrane resistance $R_m$:
$$R_m C_m \frac{dV(t)}{dt} + (V(t) - V_{\text{rest}}) = R_m I_{\text{inj}}(t)$$

Defining the **membrane time constant** $\tau_m = R_m C_m$, we arrive at the canonical LIF differential equation:
$$\tau_m \frac{dV(t)}{dt} = -(V(t) - V_{\text{rest}}) + R_m I_{\text{inj}}(t)$$

Rearranging for the derivative $\frac{dV}{dt}$:
$$\frac{dV(t)}{dt} = \frac{-(V(t) - V_{\text{rest}}) + R_m I_{\text{inj}}(t)}{\tau_m}$$

---

## 2. Dimensional Consistency and Units

To avoid numerical scaling bugs, all quantities within NeuroBridge AI strictly obey physical dimensional analysis:

| Quantity | Symbol | Standard Scientific Unit | Scaling Factor |
| :--- | :--- | :--- | :--- |
| **Membrane Potential** | $V(t), V_{\text{rest}}, V_{\text{thresh}}, V_{\text{reset}}$ | Millivolts (mV) | $10^{-3}\ \text{V}$ |
| **Membrane Resistance** | $R_m$ | Megaohms (MΩ) | $10^{6}\ \Omega$ |
| **Injected Current** | $I_{\text{inj}}$ | Nanoamperes (nA) | $10^{-9}\ \text{A}$ |
| **Membrane Capacitance** | $C_m$ | Nanofarads (nF) | $10^{-9}\ \text{F}$ |
| **Time Constant / Timesteps** | $\tau_m, t_{\text{ref}}, dt, T$ | Milliseconds (ms) | $10^{-3}\ \text{s}$ |

### Verification:
$$R_m \times I_{\text{inj}} = (10^6\ \Omega) \times (10^{-9}\ \text{A}) = 10^{-3}\ \text{V} = 1\ \text{mV}$$
$$\tau_m = R_m \times C_m = (10^6\ \Omega) \times (10^{-9}\ \text{F}) = 10^{-3}\ \text{s} = 1\ \text{ms}$$

Hence, no ad-hoc unit conversion coefficients are required in the discrete updates.

---

## 3. Numerical Integration (Forward Euler Discretization)

We discretize continuous time $t$ into uniform discrete steps $t_k = k \cdot \Delta t$, where $\Delta t$ is typically $0.1\ \text{ms}$.

Approximating the time derivative via first-order finite differences:
$$\frac{dV}{dt} \approx \frac{V[k+1] - V[k]}{\Delta t}$$

Substituting into the differential equation:
$$\frac{V[k+1] - V[k]}{\Delta t} = \frac{-(V[k] - V_{\text{rest}}) + R_m I_{\text{inj}}[k]}{\tau_m}$$

Solving for the state at the subsequent time step $V[k+1]$:
$$V[k+1] = V[k] + \frac{\Delta t}{\tau_m} \left( -(V[k] - V_{\text{rest}}) + R_m I_{\text{inj}}[k] \right)$$

---

## 4. Discontinuous Spike Generation and Reset

The biological action potential is treated in the LIF model as a point threshold event:

1. **Threshold Detection**: At any time step $k$, if $V[k] \ge V_{\text{thresh}}$, an action potential event is triggered:
   $$t_{\text{spike}} = t_k$$
2. **Instantaneous Peak Display**: For educational clarity on Plotly graphs, the instantaneous potential is displayed at $V_{\text{spike\_peak}} = +30\ \text{mV}$.
3. **Hyperpolarizing Reset**: At step $k+1$, the potential is reset to:
   $$V[k+1] = V_{\text{reset}}$$
4. **Absolute Refractory Clamp**: For the subsequent duration $t_{\text{ref}}$, the membrane potential is clamped:
   $$V[t] = V_{\text{reset}} \quad \forall t \in [t_{\text{spike}}, t_{\text{spike}} + t_{\text{ref}}]$$

---

## 5. Analytical Electrophysiological Derivations

### 5.1 Rheobase Current ($I_{\text{rheo}}$)
The rheobase is the minimal sustained input current required to depolarize the membrane from rest to threshold:
$$\left. \frac{dV}{dt} \right|_{V = V_{\text{thresh}}} = 0 \implies -(V_{\text{thresh}} - V_{\text{rest}}) + R_m I_{\text{rheo}} = 0$$
$$I_{\text{rheo}} = \frac{V_{\text{thresh}} - V_{\text{rest}}}{R_m}$$

For default parameters ($V_{\text{rest}} = -70\ \text{mV}$, $V_{\text{thresh}} = -55\ \text{mV}$, $R_m = 10\ \text{M}\Omega$):
$$I_{\text{rheo}} = \frac{-55 - (-70)}{10} = \frac{15}{10} = 1.5\ \text{nA}$$

### 5.2 Steady-State Asymptote ($V_{\infty}$)
For subthreshold inputs ($I_{\text{inj}} < I_{\text{rheo}}$), the membrane voltage asymptotically approaches:
$$V_{\infty} = V_{\text{rest}} + R_m I_{\text{inj}}$$

### 5.3 Analytical Firing Frequency ($f$)
For suprathreshold constant current $I_{\text{inj}} > I_{\text{rheo}}$, the time $T_{\text{charge}}$ required to charge from $V_{\text{reset}}$ to $V_{\text{thresh}}$ is:
$$T_{\text{charge}} = \tau_m \ln \left( \frac{R_m I_{\text{inj}} - (V_{\text{reset}} - V_{\text{rest}})}{R_m I_{\text{inj}} - (V_{\text{thresh}} - V_{\text{rest}})} \right)$$

When $V_{\text{reset}} = V_{\text{rest}}$:
$$T_{\text{charge}} = \tau_m \ln \left( \frac{R_m I_{\text{inj}}}{R_m I_{\text{inj}} - (V_{\text{thresh}} - V_{\text{rest}})} \right)$$

Total period between consecutive spikes:
$$T_{\text{isi}} = t_{\text{ref}} + T_{\text{charge}}$$

Firing frequency:
$$f = \frac{1}{T_{\text{isi}}} = \frac{1}{t_{\text{ref}} + \tau_m \ln \left( \frac{R_m I_{\text{inj}}}{R_m I_{\text{inj}} - (V_{\text{thresh}} - V_{\text{rest}})} \right)}$$

---

## 6. Artificial Neuron Mathematical Model

The artificial neuron abstracts biological dendritic summation and axon hillock gating into linear algebra and functional mapping:

$$z = \sum_{i=1}^n (w_i \cdot x_i) + b = \mathbf{w}^T \mathbf{x} + b$$
$$y = f(z)$$

### Supported Activation Functions:
1. **McCulloch-Pitts Step**:
   $$f(z) = \begin{cases} 1 & \text{if } z \ge 0 \\ 0 & \text{if } z < 0 \end{cases}$$
2. **Logistic Sigmoid**:
   $$\sigma(z) = \frac{1}{1 + e^{-z}}$$
3. **Rectified Linear Unit (ReLU)**:
   $$\text{ReLU}(z) = \max(0, z)$$
4. **Hyperbolic Tangent**:
   $$\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}}$$
