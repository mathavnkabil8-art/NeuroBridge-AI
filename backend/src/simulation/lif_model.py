"""
NeuroBridge AI — Edge-Compatible Leaky Integrate-and-Fire (LIF) Simulation Core
Pure-Python port of original simulation/lif_model.py using identical Forward Euler
recurrence, rounding, threshold recovery, and spike-reset rules.
Compatible with Cloudflare Python Workers without requiring pandas or heavy Wasm bundles.
"""

import math
from typing import List, Optional, Tuple
from .neuron_parameters import NeuronParameters


def _arange(start: float, stop: float, step: float) -> List[float]:
    """Matches numpy.arange(start, stop, step) step-count semantics for positive step."""
    n = max(0, math.ceil((stop - start) / step))
    return [start + i * step for i in range(n)]


def run_lif_simulation(
    params: NeuronParameters,
    custom_current: Optional[List[float]] = None,
) -> Tuple[List[float], List[float], List[float], List[float], List[bool], List[float]]:
    """
    Executes forward Euler numerical integration of the Leaky Integrate-and-Fire model.

    Differential Equation:
        tau_m * (dV / dt) = -(V - V_rest) + R_m * I(t)
    """
    dt = params.dt
    duration = params.duration
    time_arr = _arange(0.0, duration + (dt * 0.5), dt)
    n_steps = len(time_arr)

    if custom_current is not None:
        if len(custom_current) != n_steps:
            raise ValueError(
                f"Custom current array length ({len(custom_current)}) must match "
                f"simulation step count ({n_steps})."
            )
        current_arr = [float(v) for v in custom_current]
    else:
        current_arr = [float(params.I_inj)] * n_steps

    voltage_arr: List[float] = [0.0] * n_steps
    spike_train: List[float] = [0.0] * n_steps
    refractory_arr: List[bool] = [False] * n_steps
    threshold_arr: List[float] = [float(params.V_thresh)] * n_steps
    spike_times_list: List[float] = []

    voltage_arr[0] = float(params.V_rest)

    # Match numpy.round (banker's rounding to nearest even, identical to Python built-in round)
    refractory_steps_total = int(round(params.t_ref / dt))
    refractory_counter = 0
    time_since_last_spike = 999999.0

    for i in range(1, n_steps):
        t_now = time_arr[i]
        time_since_last_spike += dt

        if params.enable_relative_refractory:
            if time_since_last_spike <= params.t_ref:
                current_threshold = params.V_thresh + params.rel_ref_scale
            else:
                time_in_rel = time_since_last_spike - params.t_ref
                thresh_boost = params.rel_ref_scale * math.exp(-time_in_rel / params.rel_ref_decay)
                current_threshold = params.V_thresh + thresh_boost
        else:
            current_threshold = params.V_thresh
        threshold_arr[i] = float(current_threshold)

        if refractory_counter > 0:
            voltage_arr[i] = float(params.V_reset)
            refractory_arr[i] = True
            refractory_counter -= 1
            continue

        v_prev = voltage_arr[i - 1]
        i_inj = current_arr[i - 1]

        dv = (dt / params.tau_m) * (-(v_prev - params.V_rest) + (params.R_m * i_inj))
        v_next = v_prev + dv

        if v_next >= current_threshold:
            spike_train[i] = 1.0
            spike_times_list.append(t_now)
            time_since_last_spike = 0.0
            voltage_arr[i] = float(params.spike_peak)
            refractory_counter = refractory_steps_total
            refractory_arr[i] = True
        else:
            voltage_arr[i] = v_next
            refractory_arr[i] = False

    return time_arr, voltage_arr, spike_train, spike_times_list, refractory_arr, threshold_arr
