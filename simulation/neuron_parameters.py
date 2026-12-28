"""
NeuroBridge AI — Simulation Parameters Module
Encapsulates and validates all biophysical and numerical integration
parameters for the Leaky Integrate-and-Fire (LIF) biological neuron model.
"""

from dataclasses import dataclass, asdict
from typing import Dict, Any, Optional


class ParameterValidationError(ValueError):
    """Raised when an electrophysiological or numerical parameter is out of physical/safe bounds."""
    pass


@dataclass
class NeuronParameters:
    """
    Biophysical parameters for a Leaky Integrate-and-Fire (LIF) neuron.

    Dimensional Consistency:
    - Resistance: R_m in Megaohms [MΩ] (10^6 Ω)
    - Current: I_inj in Nanoamperes [nA] (10^-9 A)
    - Product: R_m [MΩ] * I_inj [nA] = 10^6 * 10^-9 = 10^-3 V = 1.0 Millivolt [mV]
    - Time: tau_m, t_ref, duration, dt in Milliseconds [ms]
    - Potential: V_rest, V_thresh, V_reset, spike_peak in Millivolts [mV]
    """
    V_rest: float = -70.0          # Resting membrane potential (mV)
    V_thresh: float = -55.0        # Firing threshold (mV)
    V_reset: float = -70.0         # Post-spike reset potential (mV)
    tau_m: float = 20.0            # Membrane time constant (ms) [tau = R_m * C_m]
    R_m: float = 10.0              # Total membrane input resistance (MΩ)
    I_inj: float = 2.0             # Injected sustained depolarizing current (nA)
    t_ref: float = 3.0             # Absolute refractory period (ms)
    rel_ref_decay: float = 5.0     # Relative refractory decay time constant (ms) [tau_rel]
    rel_ref_scale: float = 10.0    # Transient threshold elevation during relative refractory (mV) [Delta_V]
    rel_ref_elevation: Optional[float] = None  # Educational alias for rel_ref_scale (mV)
    duration: float = 100.0        # Total simulation duration (ms)
    dt: float = 0.1                # Integration time step (ms)
    spike_peak: float = 30.0       # Visual display peak voltage during spike (mV)
    enable_relative_refractory: bool = False  # Whether to simulate relative refractory period

    def __post_init__(self):
        """Synchronize aliases and validate parameter boundaries."""
        if self.rel_ref_elevation is not None:
            self.rel_ref_scale = float(self.rel_ref_elevation)
        else:
            self.rel_ref_elevation = float(self.rel_ref_scale)
        self.validate()

    def validate(self) -> None:
        """
        Enforce biological plausibility and numerical stability constraints.
        Raises ParameterValidationError with clear explanatory message if violated.
        """
        # Time step and duration validation
        if self.duration <= 0:
            raise ParameterValidationError(
                f"Simulation duration must be positive (> 0 ms), got {self.duration} ms."
            )
        if self.duration > 2000.0:
            raise ParameterValidationError(
                f"Simulation duration exceeds maximum safe limit (2000 ms), got {self.duration} ms."
            )
        if self.dt <= 0:
            raise ParameterValidationError(
                f"Integration time step dt must be positive (> 0 ms), got {self.dt} ms."
            )
        if self.dt > 1.0:
            raise ParameterValidationError(
                f"Time step dt ({self.dt} ms) is too coarse for stable Euler integration. Maximum is 1.0 ms."
            )
        if self.dt >= self.duration:
            raise ParameterValidationError(
                f"Time step dt ({self.dt} ms) must be smaller than total duration ({self.duration} ms)."
            )

        # Array length limit to protect browser memory
        num_steps = int(self.duration / self.dt)
        if num_steps > 500000:
            raise ParameterValidationError(
                f"Requested resolution requires {num_steps} steps, exceeding memory limit (500,000 steps)."
            )

        # Biophysical constraints
        if self.tau_m <= 0:
            raise ParameterValidationError(
                f"Membrane time constant tau_m must be strictly positive (> 0 ms), got {self.tau_m} ms."
            )
        if self.R_m <= 0:
            raise ParameterValidationError(
                f"Membrane resistance R_m must be strictly positive (> 0 MΩ), got {self.R_m} MΩ."
            )
        if self.t_ref < 0:
            raise ParameterValidationError(
                f"Refractory period cannot be negative, got {self.t_ref} ms."
            )
        if self.V_thresh <= self.V_rest:
            raise ParameterValidationError(
                f"Firing threshold ({self.V_thresh} mV) must be strictly greater than "
                f"resting potential ({self.V_rest} mV)."
            )
        if self.V_reset > self.V_thresh:
            raise ParameterValidationError(
                f"Reset potential ({self.V_reset} mV) cannot exceed firing threshold ({self.V_thresh} mV)."
            )
        if self.I_inj < 0:
            raise ParameterValidationError(
                f"Injected current I_inj must be non-negative (depolarizing/zero), got {self.I_inj} nA."
            )
        if self.rel_ref_decay <= 0:
            raise ParameterValidationError(
                f"Relative refractory decay time constant must be strictly positive (> 0 ms), got {self.rel_ref_decay} ms."
            )
        if self.rel_ref_scale < 0:
            raise ParameterValidationError(
                f"Relative refractory threshold elevation scale cannot be negative, got {self.rel_ref_scale} mV."
            )

    @property
    def rheobase_current(self) -> float:
        """
        Calculate theoretical rheobase current I_rheo (nA).
        Minimum sustained current required to depolarize membrane from rest to threshold:
        I_rheo = (V_thresh - V_rest) / R_m
        """
        return (self.V_thresh - self.V_rest) / self.R_m

    @property
    def asymptotic_potential(self) -> float:
        """
        Calculate steady-state asymptotic potential V_inf (mV) without threshold reset:
        V_inf = V_rest + R_m * I_inj
        """
        return self.V_rest + (self.R_m * self.I_inj)

    @property
    def max_theoretical_frequency(self) -> float:
        """
        Theoretical absolute upper bound on firing frequency (Hz) enforced by absolute refractory:
        f_max = 1000 / t_ref  (when t_ref > 0)
        """
        if self.t_ref > 0:
            return 1000.0 / self.t_ref
        return float("inf")

    def to_dict(self) -> Dict[str, Any]:
        """Convert parameters to standard dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "NeuronParameters":
        """Construct NeuronParameters from dictionary, filtering unknown keys and mapping aliases."""
        valid_keys = {f.name for f in cls.__dataclass_fields__.values()}
        filtered = {k: v for k, v in data.items() if k in valid_keys}
        if "rel_ref_elevation" in data and "rel_ref_scale" not in filtered:
            filtered["rel_ref_scale"] = data["rel_ref_elevation"]
        return cls(**filtered)
