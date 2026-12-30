"""
NeuroBridge AI — Pydantic v2 Request & Response Schemas
Enforces strict validation, scientific units, and typed OpenAPI contracts.
"""

from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field, model_validator


# ---------------------------------------------------------------------------
# Health & Catalog
# ---------------------------------------------------------------------------
class HealthResponse(BaseModel):
    status: str = "ok"
    service: str = "neurobridge-ai-api"
    version: str = "2.1.0"
    runtime: str
    simulation_engine: str = "pure-python-lif-v1"
    stateless: bool = True


class LabSummary(BaseModel):
    id: str
    title: str
    short_title: str
    description: str
    category: str
    route: str
    endpoint: Optional[str] = None
    accent: str
    learning_objectives: List[str]


class LabsListResponse(BaseModel):
    labs: List[LabSummary]
    count: int


class LabDetailResponse(BaseModel):
    lab: LabSummary
    defaults: Dict[str, Any]
    param_bounds: Dict[str, Dict[str, Any]]
    presets: Optional[Dict[str, Dict[str, Any]]] = None
    anatomy: Optional[Dict[str, Dict[str, Any]]] = None
    signal_path: Optional[List[str]] = None
    signal_stages: Optional[List[Dict[str, Any]]] = None
    digital_twin_states: Optional[List[Dict[str, Any]]] = None
    comparison_matrix: Optional[List[Dict[str, str]]] = None
    activation_functions: Optional[List[str]] = None


# ---------------------------------------------------------------------------
# Shared Simulation Output Models
# ---------------------------------------------------------------------------
class SimulationMetrics(BaseModel):
    spike_count: int
    firing_rate_hz: float
    max_theoretical_frequency_hz: Optional[float]
    rheobase_current_na: float
    asymptotic_potential_mv: float
    mean_voltage_mv: float
    min_voltage_mv: float
    max_voltage_mv: float
    peak_voltage_mv: float
    time_to_peak_ms: Optional[float]
    inter_spike_intervals_ms: List[float]
    mean_isi_ms: float
    isi_std_ms: float
    is_suprathreshold: bool
    spike_detected: bool
    step_count: int


class SimulationTraceResponse(BaseModel):
    parameters: Dict[str, Any]
    time: List[float]
    voltage: List[float]
    is_spike: List[bool]
    is_refractory: List[bool]
    spike_times: List[float]
    effective_threshold: List[float]
    input_current: List[float]
    metrics: SimulationMetrics


# ---------------------------------------------------------------------------
# Action Potential Lab
# ---------------------------------------------------------------------------
class ActionPotentialRequest(BaseModel):
    V_rest: float = Field(default=-70.0, ge=-90.0, le=-50.0, description="Resting potential (mV)")
    V_thresh: float = Field(default=-55.0, ge=-65.0, le=-35.0, description="Firing threshold (mV)")
    V_reset: float = Field(default=-70.0, ge=-90.0, le=-55.0, description="Post-spike reset potential (mV)")
    tau_m: float = Field(default=20.0, gt=0.0, le=50.0, description="Membrane time constant (ms)")
    R_m: float = Field(default=10.0, gt=0.0, le=50.0, description="Membrane resistance (MΩ)")
    I_inj: float = Field(default=2.2, ge=0.0, le=10.0, description="Injected current (nA)")
    t_ref: float = Field(default=3.0, ge=0.0, le=15.0, description="Absolute refractory period (ms)")
    duration: float = Field(default=150.0, gt=0.0, le=500.0, description="Simulation duration (ms)")
    dt: float = Field(default=0.1, ge=0.01, le=1.0, description="Integration step (ms)")
    spike_peak: float = Field(default=30.0, ge=0.0, le=60.0, description="Display spike peak (mV)")
    enable_relative_refractory: bool = False
    rel_ref_decay: float = Field(default=5.0, gt=0.0, le=50.0)
    rel_ref_elevation: float = Field(default=10.0, ge=0.0, le=50.0)

    @model_validator(mode="after")
    def check_biophysical_order(self) -> "ActionPotentialRequest":
        if self.V_thresh <= self.V_rest:
            raise ValueError(
                f"Firing threshold ({self.V_thresh} mV) must be strictly greater than resting potential ({self.V_rest} mV)."
            )
        if self.V_reset > self.V_thresh:
            raise ValueError(
                f"Reset potential ({self.V_reset} mV) cannot exceed firing threshold ({self.V_thresh} mV)."
            )
        if self.dt >= self.duration:
            raise ValueError(
                f"Time step dt ({self.dt} ms) must be smaller than total duration ({self.duration} ms)."
            )
        if int(self.duration / self.dt) > 50000:
            raise ValueError("Requested resolution exceeds API edge safety limit (50,000 steps).")
        return self


# ---------------------------------------------------------------------------
# Refractory Period Lab
# ---------------------------------------------------------------------------
class RefractoryPeriodRequest(BaseModel):
    mode: Literal["comparison", "relative"] = "comparison"
    I_inj: float = Field(default=3.5, ge=0.0, le=10.0)
    duration: float = Field(default=150.0, ge=20.0, le=500.0)
    tau_m: float = Field(default=15.0, gt=0.0, le=50.0)
    R_m: float = Field(default=10.0, gt=0.0, le=50.0)
    V_rest: float = Field(default=-70.0, ge=-90.0, le=-50.0)
    V_thresh: float = Field(default=-55.0, ge=-65.0, le=-35.0)
    V_reset: float = Field(default=-70.0, ge=-90.0, le=-55.0)
    dt: float = Field(default=0.1, ge=0.05, le=1.0)
    # Comparison mode
    t_ref_a: float = Field(default=1.5, ge=0.5, le=15.0)
    t_ref_b: float = Field(default=8.0, ge=0.5, le=15.0)
    # Relative mode
    t_ref_relative: float = Field(default=2.5, ge=0.5, le=15.0)
    rel_ref_decay: float = Field(default=6.0, gt=0.0, le=30.0)
    rel_ref_elevation: float = Field(default=15.0, ge=0.0, le=40.0)

    @model_validator(mode="after")
    def check_bounds(self) -> "RefractoryPeriodRequest":
        if self.V_thresh <= self.V_rest:
            raise ValueError("Firing threshold must be strictly greater than resting potential.")
        if self.V_reset > self.V_thresh:
            raise ValueError("Reset potential cannot exceed firing threshold.")
        return self


class RefractoryComparisonSummary(BaseModel):
    spike_difference: int
    frequency_difference_hz: float
    percent_reduction: float
    ceiling_a_hz: float
    ceiling_b_hz: float


class RefractoryPeriodResponse(BaseModel):
    mode: Literal["comparison", "relative"]
    scenario_a: Optional[SimulationTraceResponse] = None
    scenario_b: Optional[SimulationTraceResponse] = None
    comparison: Optional[RefractoryComparisonSummary] = None
    relative_trace: Optional[SimulationTraceResponse] = None
    peak_threshold_mv: Optional[float] = None


# ---------------------------------------------------------------------------
# Artificial Neuron vs Biological Neuron Lab
# ---------------------------------------------------------------------------
class ArtificialNeuronRequest(BaseModel):
    # Artificial perceptron parameters
    weights: List[float] = Field(default=[0.8, 1.5, -0.5], min_length=1, max_length=16)
    inputs: List[float] = Field(default=[1.2, -0.8, 2.0], min_length=1, max_length=16)
    bias: float = Field(default=0.5, ge=-20.0, le=20.0)
    activation_name: Literal[
        "Sigmoid (Logistic)",
        "Step (Binary Threshold)",
        "ReLU (Rectified Linear)",
        "Tanh (Hyperbolic Tangent)",
        "Linear (Identity)",
    ] = "Sigmoid (Logistic)"
    z_range: float = Field(default=6.0, ge=1.0, le=20.0)
    # Biological LIF side-by-side parameters
    bio_I_inj: float = Field(default=2.4, ge=0.0, le=10.0)
    bio_V_thresh: float = Field(default=-55.0, ge=-65.0, le=-35.0)
    bio_t_ref: float = Field(default=3.0, ge=0.5, le=15.0)
    bio_duration: float = Field(default=120.0, ge=20.0, le=500.0)
    bio_dt: float = Field(default=0.1, ge=0.05, le=1.0)

    @model_validator(mode="after")
    def check_dimensions(self) -> "ArtificialNeuronRequest":
        if len(self.weights) != len(self.inputs):
            raise ValueError(
                f"Input dimension ({len(self.inputs)}) must match weight dimension ({len(self.weights)})."
            )
        return self


class ArtificialNeuronResult(BaseModel):
    weights: List[float]
    inputs: List[float]
    bias: float
    activation_name: str
    weighted_sum_z: float
    output_y: float
    contributions: List[float]
    curve_z: List[float]
    curve_y: List[float]


class ArtificialNeuronResponse(BaseModel):
    artificial: ArtificialNeuronResult
    biological: SimulationTraceResponse
    comparison_matrix: List[Dict[str, str]]


# ---------------------------------------------------------------------------
# Neuro Experiment Studio (4 Missions)
# ---------------------------------------------------------------------------
class NeuronExperimentRequest(BaseModel):
    mission: Literal["rheobase", "recovery", "fi_curve", "bio_ai"]
    # Mission 01: Rheobase
    I_inj: float = Field(default=1.2, ge=0.0, le=10.0)
    # Mission 02: Recovery
    shared_current: float = Field(default=4.0, ge=1.5, le=10.0)
    t_ref_a: float = Field(default=1.5, ge=0.5, le=10.0)
    t_ref_b: float = Field(default=7.0, ge=1.0, le=15.0)
    # Mission 03: f-I Curve
    fi_max_current: float = Field(default=5.0, ge=2.0, le=10.0)
    fi_points: int = Field(default=15, ge=5, le=30)
    # Mission 04: Bio-AI
    bio_current: float = Field(default=2.5, ge=0.0, le=10.0)
    weight: float = Field(default=1.2, ge=-5.0, le=5.0)
    bias: float = Field(default=0.2, ge=-5.0, le=5.0)


class FICurveData(BaseModel):
    currents_na: List[float]
    spike_counts: List[int]
    firing_rates_hz: List[float]
    rheobase_na: float
    refractory_ceiling_hz: float


class NeuronExperimentResponse(BaseModel):
    mission: Literal["rheobase", "recovery", "fi_curve", "bio_ai"]
    title: str
    objective: str
    verified: bool
    summary: str
    rheobase_trace: Optional[SimulationTraceResponse] = None
    recovery_a: Optional[SimulationTraceResponse] = None
    recovery_b: Optional[SimulationTraceResponse] = None
    fi_curve: Optional[FICurveData] = None
    bio_ai_biological: Optional[SimulationTraceResponse] = None
    bio_ai_artificial: Optional[ArtificialNeuronResult] = None


# ---------------------------------------------------------------------------
# Benchmark / Reference Results Endpoint
# ---------------------------------------------------------------------------
class BenchmarkRunItem(BaseModel):
    id: str
    name: str
    description: str
    parameters: Dict[str, Any]
    metrics: SimulationMetrics
    time: List[float]
    voltage: List[float]
    spike_times: List[float]


class ResultsResponse(BaseModel):
    source: str = "stateless-server-benchmarks"
    note: str
    runs: List[BenchmarkRunItem]
    total_runs: int
    total_spikes: int
    average_firing_rate_hz: float
