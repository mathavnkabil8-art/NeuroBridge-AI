"""
NeuroBridge AI — Edge-Compatible Simulation Engine & Analysis Module
Pure-Python port of original simulation/simulation_engine.py (excludes pandas
for lightweight Cloudflare Python Workers execution).
"""

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

from .lif_model import run_lif_simulation
from .neuron_parameters import NeuronParameters


@dataclass
class SimulationResult:
    """Complete quantitative outputs and telemetry of a LIF simulation."""

    parameters: NeuronParameters
    time: List[float]
    voltage: List[float]
    spike_train: List[float]
    spike_times: List[float]
    refractory_state: List[bool]
    effective_threshold: List[float]
    input_current: List[float]

    spike_count: int = 0
    firing_rate_hz: float = 0.0
    mean_voltage_mv: float = 0.0
    min_voltage_mv: float = 0.0
    max_voltage_mv: float = 0.0
    inter_spike_intervals: List[float] = field(default_factory=list)
    mean_isi_ms: float = 0.0
    isi_std_ms: float = 0.0
    is_suprathreshold: bool = False

    def __post_init__(self) -> None:
        self.spike_count = int(sum(self.spike_train))
        duration_sec = self.parameters.duration / 1000.0
        self.firing_rate_hz = (self.spike_count / duration_sec) if duration_sec > 0 else 0.0

        if self.voltage:
            self.mean_voltage_mv = sum(self.voltage) / len(self.voltage)
            self.min_voltage_mv = min(self.voltage)
            self.max_voltage_mv = max(self.voltage)

        if len(self.spike_times) >= 2:
            intervals = [
                self.spike_times[i] - self.spike_times[i - 1]
                for i in range(1, len(self.spike_times))
            ]
            self.inter_spike_intervals = intervals
            mean_isi = sum(intervals) / len(intervals)
            self.mean_isi_ms = mean_isi
            # Population std matches numpy.std(..., ddof=0)
            variance = sum((x - mean_isi) ** 2 for x in intervals) / len(intervals)
            self.isi_std_ms = math.sqrt(variance)
        else:
            self.inter_spike_intervals = []
            self.mean_isi_ms = 0.0
            self.isi_std_ms = 0.0

        self.is_suprathreshold = self.parameters.I_inj >= self.parameters.rheobase_current

    @property
    def spike_detected(self) -> bool:
        return self.spike_count > 0

    @property
    def peak_voltage_mv(self) -> float:
        return self.max_voltage_mv

    @property
    def time_to_peak_ms(self) -> Optional[float]:
        if self.spike_times:
            return float(self.spike_times[0])
        if self.voltage:
            max_idx = max(range(len(self.voltage)), key=lambda i: self.voltage[i])
            return float(self.time[max_idx])
        return None

    def to_payload(self) -> Dict[str, Any]:
        """Serialize simulation traces and telemetry into JSON-safe Python primitives."""
        max_freq = self.parameters.max_theoretical_frequency
        return {
            "parameters": self.parameters.to_dict(),
            "time": [round(t, 4) for t in self.time],
            "voltage": [round(v, 4) for v in self.voltage],
            "is_spike": [bool(s > 0) for s in self.spike_train],
            "is_refractory": list(self.refractory_state),
            "spike_times": [round(t, 4) for t in self.spike_times],
            "effective_threshold": [round(th, 4) for th in self.effective_threshold],
            "input_current": [round(c, 4) for c in self.input_current],
            "metrics": {
                "spike_count": self.spike_count,
                "firing_rate_hz": round(self.firing_rate_hz, 4),
                "max_theoretical_frequency_hz": round(max_freq, 4) if math.isfinite(max_freq) else None,
                "rheobase_current_na": round(self.parameters.rheobase_current, 4),
                "asymptotic_potential_mv": round(self.parameters.asymptotic_potential, 4),
                "mean_voltage_mv": round(self.mean_voltage_mv, 4),
                "min_voltage_mv": round(self.min_voltage_mv, 4),
                "max_voltage_mv": round(self.max_voltage_mv, 4),
                "peak_voltage_mv": round(self.peak_voltage_mv, 4),
                "time_to_peak_ms": round(self.time_to_peak_ms, 4) if self.time_to_peak_ms is not None else None,
                "inter_spike_intervals_ms": [round(x, 4) for x in self.inter_spike_intervals],
                "mean_isi_ms": round(self.mean_isi_ms, 4),
                "isi_std_ms": round(self.isi_std_ms, 4),
                "is_suprathreshold": self.is_suprathreshold,
                "spike_detected": self.spike_detected,
                "step_count": len(self.time),
            },
        }


def simulate_lif(
    params: Optional[NeuronParameters] = None,
    custom_current: Optional[List[float]] = None,
    **kwargs: Any,
) -> SimulationResult:
    p_dict: Dict[str, Any] = params.to_dict() if params is not None else {}
    for k, v in kwargs.items():
        if v is None:
            continue
        p_dict[k] = v
        if k == "rel_ref_elevation":
            p_dict["rel_ref_scale"] = float(v)
        elif k == "rel_ref_scale":
            p_dict["rel_ref_elevation"] = float(v)

    active_params = NeuronParameters.from_dict(p_dict) if p_dict else NeuronParameters()
    time_arr, voltage_arr, spike_train, spike_times, refractory_arr, threshold_arr = (
        run_lif_simulation(active_params, custom_current=custom_current)
    )
    current_arr = (
        [float(v) for v in custom_current]
        if custom_current is not None
        else [float(active_params.I_inj)] * len(time_arr)
    )

    return SimulationResult(
        parameters=active_params,
        time=time_arr,
        voltage=voltage_arr,
        spike_train=spike_train,
        spike_times=spike_times,
        refractory_state=refractory_arr,
        effective_threshold=threshold_arr,
        input_current=current_arr,
    )


def compare_refractory_scenarios(
    base_params: NeuronParameters,
    t_ref_scenario_a: float = 2.0,
    t_ref_scenario_b: float = 8.0,
) -> Tuple[SimulationResult, SimulationResult]:
    params_a = NeuronParameters(
        V_rest=base_params.V_rest,
        V_thresh=base_params.V_thresh,
        V_reset=base_params.V_reset,
        tau_m=base_params.tau_m,
        R_m=base_params.R_m,
        I_inj=base_params.I_inj,
        t_ref=t_ref_scenario_a,
        duration=base_params.duration,
        dt=base_params.dt,
        spike_peak=base_params.spike_peak,
        enable_relative_refractory=base_params.enable_relative_refractory,
        rel_ref_decay=base_params.rel_ref_decay,
        rel_ref_scale=base_params.rel_ref_scale,
    )
    params_b = NeuronParameters(
        V_rest=base_params.V_rest,
        V_thresh=base_params.V_thresh,
        V_reset=base_params.V_reset,
        tau_m=base_params.tau_m,
        R_m=base_params.R_m,
        I_inj=base_params.I_inj,
        t_ref=t_ref_scenario_b,
        duration=base_params.duration,
        dt=base_params.dt,
        spike_peak=base_params.spike_peak,
        enable_relative_refractory=base_params.enable_relative_refractory,
        rel_ref_decay=base_params.rel_ref_decay,
        rel_ref_scale=base_params.rel_ref_scale,
    )
    return simulate_lif(params=params_a), simulate_lif(params=params_b)
