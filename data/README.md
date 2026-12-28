# NeuroBridge AI — Reference Simulation Datasets

This directory contains standardized, scientifically grounded configuration presets for the Leaky Integrate-and-Fire (LIF) biological neuron model.

## Parameter Definitions

- **`preset_name`**: Descriptive label for the electrophysiological regime.
- **`V_rest` (mV)**: Resting membrane potential (typical biological values range from -75 to -60 mV).
- **`V_thresh` (mV)**: Voltage threshold triggering an action potential (typically -55 to -50 mV).
- **`V_reset` (mV)**: Post-spike membrane potential hyperpolarization level.
- **`tau_m` (ms)**: Membrane time constant ($\tau_m = R_m \cdot C_m$), governing charging rate.
- **`R_m` (MΩ)**: Total input resistance of the neuronal membrane.
- **`I_inj` (nA)**: Sustained intracellular depolarizing injected current.
- **`t_ref` (ms)**: Absolute refractory period where voltage is clamped at reset.
- **`duration` (ms)**: Total simulation epoch.
- **`dt` (ms)**: Forward Euler numerical integration time step.

## Dimensional Consistency Verification
$$R_m \times I_{\text{inj}} = (10^6\ \Omega) \times (10^{-9}\ \text{A}) = 10^{-3}\ \text{V} = 1\ \text{mV}$$

The rheobase current $I_{\text{rheo}}$ represents the minimum continuous current required to reach the firing threshold from rest:
$$I_{\text{rheo}} = \frac{V_{\text{thresh}} - V_{\text{rest}}}{R_m} = \frac{-55 - (-70)}{10} = \frac{15}{10} = 1.5\ \text{nA}$$
- For $I_{\text{inj}} < 1.5\ \text{nA}$: Membrane asymptotically approaches $V_{\infty} = V_{\text{rest}} + R_m \cdot I_{\text{inj}} < -55\ \text{mV}$, producing **zero spikes**.
- For $I_{\text{inj}} > 1.5\ \text{nA}$: Membrane crosses -55 mV, generating repetitive action potentials.
