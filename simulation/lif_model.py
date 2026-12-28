"""
NeuroBridge AI — Leaky Integrate-and-Fire (LIF) Simulation Core
Implements the numerical solver for the classic Leaky Integrate-and-Fire
differential equation, refractory state management, and spike detection.
"""

from typing import Tuple, List, Optional
import numpy as np
from simulation.neuron_parameters import NeuronParameters


def run_lif_simulation(
    params: NeuronParameters,
    custom_current: Optional[np.ndarray] = None
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Executes forward Euler numerical integration of the Leaky Integrate-and-Fire model.

    Differential Equation:
        tau_m * (dV / dt) = -(V - V_rest) + R_m * I(t)
        => dV/dt = [-(V - V_rest) + R_m * I(t)] / tau_m

    Args:
        params: Validated NeuronParameters object.
        custom_current: Optional pre-defined 1D array of input currents (nA) matching time steps.
                        If None, constant params.I_inj is injected throughout.

    Returns:
        time_arr: 1D numpy array of time points (ms).
        voltage_arr: 1D numpy array of membrane potentials (mV).
        spike_train: 1D binary numpy array (1.0 for spike, 0.0 otherwise).
        spike_times: 1D numpy array containing exact spike timestamps (ms).
        refractory_arr: 1D boolean array indicating absolute refractory state.
        threshold_arr: 1D numpy array of effective firing threshold (mV).
    """
    # 1. Initialize time discretization
    dt = params.dt
    duration = params.duration
    time_arr = np.arange(0.0, duration + (dt * 0.5), dt)
    n_steps = len(time_arr)

    # 2. Setup input current array
    if custom_current is not None:
        if len(custom_current) != n_steps:
            raise ValueError(
                f"Custom current array length ({len(custom_current)}) must match "
                f"simulation step count ({n_steps})."
            )
        current_arr = np.array(custom_current, dtype=np.float64)
    else:
        current_arr = np.full(n_steps, params.I_inj, dtype=np.float64)

    # 3. Pre-allocate state arrays
    voltage_arr = np.empty(n_steps, dtype=np.float64)
    spike_train = np.zeros(n_steps, dtype=np.float64)
    refractory_arr = np.zeros(n_steps, dtype=bool)
    threshold_arr = np.full(n_steps, params.V_thresh, dtype=np.float64)
    spike_times_list: List[float] = []

    # 4. Initial conditions
    voltage_arr[0] = params.V_rest

    # Number of steps corresponding to absolute refractory duration
    refractory_steps_total = int(np.round(params.t_ref / dt))
    refractory_counter = 0

    # Tracking for relative refractory period
    time_since_last_spike = 999999.0

    # 5. Numerical Integration Loop (Forward Euler)
    for i in range(1, n_steps):
        t_now = time_arr[i]
        time_since_last_spike += dt

        # Calculate dynamic threshold (supports educational relative refractory period)
        if params.enable_relative_refractory:
            if time_since_last_spike <= params.t_ref:
                # During absolute refractory period, effective threshold remains maximally elevated
                current_threshold = params.V_thresh + params.rel_ref_scale
            else:
                # During relative refractory period, threshold decays exponentially back to baseline:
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
            # Record spike event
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

    spike_times_arr = np.array(spike_times_list, dtype=np.float64)
    return time_arr, voltage_arr, spike_train, spike_times_arr, refractory_arr, threshold_arr
