"""
NeuroBridge AI — Simulation Engine & Analysis Module
Provides high-level simulation coordination, result packaging, statistical metrics,
and multi-scenario comparison utilities for the LIF model.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Tuple
import numpy as np
import pandas as pd

from simulation.neuron_parameters import NeuronParameters, ParameterValidationError
from simulation.lif_model import run_lif_simulation


@dataclass
class SimulationResult:
    """Encapsulates the complete quantitative outputs and telemetry of a LIF simulation."""
    parameters: NeuronParameters
    time: np.ndarray
    voltage: np.ndarray
    spike_train: np.ndarray
    spike_times: np.ndarray
    refractory_state: np.ndarray
    effective_threshold: np.ndarray
    input_current: np.ndarray

    # Derived summary metrics
    spike_count: int = 0
    firing_rate_hz: float = 0.0
    mean_voltage_mv: float = 0.0
    min_voltage_mv: float = 0.0
    max_voltage_mv: float = 0.0
    inter_spike_intervals: List[float] = field(default_factory=list)
    mean_isi_ms: float = 0.0
    isi_std_ms: float = 0.0
    is_suprathreshold: bool = False

    def __post_init__(self):
        """Calculate statistical metrics from raw simulation traces."""
        self.spike_count = int(np.sum(self.spike_train))
        duration_sec = self.parameters.duration / 1000.0
        self.firing_rate_hz = (self.spike_count / duration_sec) if duration_sec > 0 else 0.0

        if len(self.voltage) > 0:
            self.mean_voltage_mv = float(np.mean(self.voltage))
            self.min_voltage_mv = float(np.min(self.voltage))
            self.max_voltage_mv = float(np.max(self.voltage))

        # Inter-spike interval analysis
        if len(self.spike_times) >= 2:
            intervals = np.diff(self.spike_times).tolist()
            self.inter_spike_intervals = intervals
            self.mean_isi_ms = float(np.mean(intervals))
            self.isi_std_ms = float(np.std(intervals))
        else:
            self.inter_spike_intervals = []
            self.mean_isi_ms = 0.0
            self.isi_std_ms = 0.0

        self.is_suprathreshold = self.parameters.I_inj >= self.parameters.rheobase_current

    @property
    def is_spike(self) -> np.ndarray:
        """1D boolean array indicating whether a spike occurred at each integration time step."""
        return self.spike_train > 0

    @property
    def is_refractory(self) -> np.ndarray:
        """1D boolean array indicating whether the neuron is in absolute refractory state at each time step."""
        return self.refractory_state

    @property
    def spike_detected(self) -> bool:
        """Boolean flag indicating whether at least one action potential spike was generated."""
        return self.spike_count > 0

    @property
    def peak_voltage_mv(self) -> float:
        """Maximum peak membrane potential achieved during the simulation run (mV)."""
        return self.max_voltage_mv

    @property
    def time_to_peak_ms(self) -> Optional[float]:
        """Timestamp (ms) of the first action potential peak or maximum voltage achieved."""
        if len(self.spike_times) > 0:
            return float(self.spike_times[0])
        elif len(self.voltage) > 0:
            return float(self.time[int(np.argmax(self.voltage))])
        return None

    def to_dataframe(self) -> pd.DataFrame:
        """Export simulation trace arrays as a structured pandas DataFrame for CSV export."""
        df = pd.DataFrame({
            "time_ms": np.round(self.time, 4),
            "voltage_mv": np.round(self.voltage, 3),
            "is_spike": self.spike_train.astype(int),
            "is_refractory": self.refractory_state.astype(int),
            "effective_threshold_mv": np.round(self.effective_threshold, 2),
            "input_current_na": np.round(self.input_current, 3)
        })
        return df

    def get_summary_dict(self) -> Dict[str, Any]:
        """Produce a human-readable dictionary of key simulation metrics."""
        return {
            "Spike Count": self.spike_count,
            "Firing Frequency (Hz)": round(self.firing_rate_hz, 2),
            "Theoretical Max Frequency (Hz)": round(self.parameters.max_theoretical_frequency, 1),
            "Rheobase Current (nA)": round(self.parameters.rheobase_current, 2),
            "Injected Current (nA)": round(self.parameters.I_inj, 2),
            "Regime": "Suprathreshold (Spiking)" if self.is_suprathreshold else "Subthreshold (Passive)",
            "Mean Membrane Potential (mV)": round(self.mean_voltage_mv, 2),
            "Mean ISI (ms)": round(self.mean_isi_ms, 2) if self.mean_isi_ms > 0 else "N/A (< 2 spikes)",
            "Duration (ms)": self.parameters.duration,
            "Time Step dt (ms)": self.parameters.dt,
            "Refractory Period (ms)": self.parameters.t_ref
        }


def simulate_lif(
    input_current: Optional[float] = None,
    resting_potential: Optional[float] = None,
    threshold: Optional[float] = None,
    reset_potential: Optional[float] = None,
    membrane_time_constant: Optional[float] = None,
    resistance: Optional[float] = None,
    refractory_period: Optional[float] = None,
    duration: Optional[float] = None,
    dt: Optional[float] = None,
    spike_peak: Optional[float] = None,
    enable_relative_refractory: Optional[bool] = None,
    rel_ref_decay: Optional[float] = None,
    rel_ref_scale: Optional[float] = None,
    rel_ref_elevation: Optional[float] = None,
    params: Optional[NeuronParameters] = None,
    custom_current: Optional[np.ndarray] = None,
    **kwargs: Any
) -> SimulationResult:
    """
    Primary interface function to execute a Leaky Integrate-and-Fire simulation.

    Accepts either an existing NeuronParameters instance or individual keyword arguments.
    Keyword arguments take precedence over and cleanly override attributes in `params`.
    Ensures rigorous parameter validation prior to computation.

    Parameters:
        input_current / I_inj: Sustained input current in nanoamperes (nA).
        resting_potential / V_rest: Resting membrane potential in millivolts (mV).
        threshold / V_thresh: Baseline action potential firing threshold in millivolts (mV).
        reset_potential / V_reset: Post-spike hyperpolarization reset potential in millivolts (mV).
        membrane_time_constant / tau_m: RC passive membrane integration time constant in milliseconds (ms).
        resistance / R_m: Total membrane input resistance in megaohms (MΩ).
        refractory_period / t_ref: Absolute refractory period duration in milliseconds (ms).
        duration: Total simulation time horizon in milliseconds (ms).
        dt: Integration time step for forward Euler solver in milliseconds (ms).
        spike_peak: Peak voltage value recorded at action potential spike time in millivolts (mV).
        enable_relative_refractory: Boolean flag enabling dynamic threshold elevation recovery.
        rel_ref_decay: Relative refractory decay time constant τ_rel in milliseconds (ms).
        rel_ref_scale / rel_ref_elevation: Transient threshold elevation ΔV in millivolts (mV).
        params: Optional base NeuronParameters dataclass instance.
        custom_current: Optional 1D numpy array of time-varying input currents (nA).
    """
    if params is not None:
        p_dict: Dict[str, Any] = params.to_dict()
    else:
        p_dict = {}

    # Map named alias arguments
    if input_current is not None:
        p_dict["I_inj"] = float(input_current)
    if resting_potential is not None:
        p_dict["V_rest"] = float(resting_potential)
    if threshold is not None:
        p_dict["V_thresh"] = float(threshold)
    if reset_potential is not None:
        p_dict["V_reset"] = float(reset_potential)
    if membrane_time_constant is not None:
        p_dict["tau_m"] = float(membrane_time_constant)
    if resistance is not None:
        p_dict["R_m"] = float(resistance)
    if refractory_period is not None:
        p_dict["t_ref"] = float(refractory_period)
    if duration is not None:
        p_dict["duration"] = float(duration)
    if dt is not None:
        p_dict["dt"] = float(dt)
    if spike_peak is not None:
        p_dict["spike_peak"] = float(spike_peak)
    if enable_relative_refractory is not None:
        p_dict["enable_relative_refractory"] = bool(enable_relative_refractory)
    if rel_ref_decay is not None:
        p_dict["rel_ref_decay"] = float(rel_ref_decay)
    if rel_ref_scale is not None:
        p_dict["rel_ref_scale"] = float(rel_ref_scale)
        p_dict["rel_ref_elevation"] = float(rel_ref_scale)
    if rel_ref_elevation is not None:
        p_dict["rel_ref_elevation"] = float(rel_ref_elevation)
        p_dict["rel_ref_scale"] = float(rel_ref_elevation)

    # Process any remaining kwargs passed dynamically
    for k, v in kwargs.items():
        if k in ("I_inj", "V_rest", "V_thresh", "V_reset", "tau_m", "R_m", "t_ref", "duration", "dt", "spike_peak"):
            p_dict[k] = float(v)
        elif k in ("enable_relative_refractory",):
            p_dict[k] = bool(v)
        elif k in ("rel_ref_decay", "rel_ref_scale", "rel_ref_elevation"):
            p_dict[k] = float(v)
            if k == "rel_ref_elevation":
                p_dict["rel_ref_scale"] = float(v)
            elif k == "rel_ref_scale":
                p_dict["rel_ref_elevation"] = float(v)

    active_params = NeuronParameters.from_dict(p_dict) if p_dict else NeuronParameters()

    # Execute simulation core
    time_arr, voltage_arr, spike_train, spike_times, refractory_arr, threshold_arr = run_lif_simulation(
        active_params, custom_current=custom_current
    )

    if custom_current is not None:
        current_arr = np.array(custom_current, dtype=np.float64)
    else:
        current_arr = np.full(len(time_arr), active_params.I_inj, dtype=np.float64)

    return SimulationResult(
        parameters=active_params,
        time=time_arr,
        voltage=voltage_arr,
        spike_train=spike_train,
        spike_times=spike_times,
        refractory_state=refractory_arr,
        effective_threshold=threshold_arr,
        input_current=current_arr
    )


def compare_refractory_scenarios(
    base_params: NeuronParameters,
    t_ref_scenario_a: float = 2.0,
    t_ref_scenario_b: float = 8.0
) -> Tuple[SimulationResult, SimulationResult]:
    """
    Executes a controlled comparative experiment isolating the refractory period variable.
    Scenario A: Short refractory period (High firing ceiling)
    Scenario B: Long refractory period (Suppressed firing ceiling)
    """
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
        enable_relative_refractory=base_params.enable_relative_refractory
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
        enable_relative_refractory=base_params.enable_relative_refractory
    )

    res_a = simulate_lif(params=params_a)
    res_b = simulate_lif(params=params_b)

    return res_a, res_b
