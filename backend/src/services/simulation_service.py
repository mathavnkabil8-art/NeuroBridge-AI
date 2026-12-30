"""
NeuroBridge AI — Stateless Simulation Service Layer
Coordinates domain simulation calls, parameter validation, and response shaping
for FastAPI route handlers.
"""

from typing import List

from core.catalog import (
    BIO_VS_ARTIFICIAL_COMPARISON,
    DEFAULT_SIMULATION_PARAMS,
    DIGITAL_TWIN_STATES,
    LABS_CATALOG,
    NEURON_ANATOMY,
    PARAM_BOUNDS,
    SIGNAL_STAGES,
    SIGNAL_TRANSMISSION_PATH,
    SIMULATION_PRESETS,
)
from schemas.simulation import (
    ActionPotentialRequest,
    ArtificialNeuronRequest,
    ArtificialNeuronResponse,
    ArtificialNeuronResult,
    BenchmarkRunItem,
    FICurveData,
    LabDetailResponse,
    LabSummary,
    NeuronExperimentRequest,
    NeuronExperimentResponse,
    RefractoryComparisonSummary,
    RefractoryPeriodRequest,
    RefractoryPeriodResponse,
    ResultsResponse,
    SimulationTraceResponse,
)
from simulation.artificial_model import ACTIVATION_FUNCTIONS, ArtificialNeuron
from simulation.neuron_parameters import NeuronParameters
from simulation.simulation_engine import compare_refractory_scenarios, simulate_lif


def list_labs() -> List[LabSummary]:
    return [LabSummary(**item) for item in LABS_CATALOG]


def get_lab_detail(lab_id: str) -> LabDetailResponse | None:
    lab = next((item for item in LABS_CATALOG if item["id"] == lab_id), None)
    if lab is None:
        return None

    detail = LabDetailResponse(
        lab=LabSummary(**lab),
        defaults=DEFAULT_SIMULATION_PARAMS,
        param_bounds=PARAM_BOUNDS,
    )
    if lab_id == "action-potential":
        detail.presets = SIMULATION_PRESETS
    elif lab_id == "neuron-explorer":
        detail.anatomy = NEURON_ANATOMY
        detail.signal_path = SIGNAL_TRANSMISSION_PATH
        detail.signal_stages = SIGNAL_STAGES
        detail.digital_twin_states = DIGITAL_TWIN_STATES
    elif lab_id == "artificial-neuron":
        detail.comparison_matrix = BIO_VS_ARTIFICIAL_COMPARISON
        detail.activation_functions = list(ACTIVATION_FUNCTIONS.keys())
    return detail


def run_action_potential(req: ActionPotentialRequest) -> SimulationTraceResponse:
    params = NeuronParameters(
        V_rest=req.V_rest,
        V_thresh=req.V_thresh,
        V_reset=req.V_reset,
        tau_m=req.tau_m,
        R_m=req.R_m,
        I_inj=req.I_inj,
        t_ref=req.t_ref,
        duration=req.duration,
        dt=req.dt,
        spike_peak=req.spike_peak,
        enable_relative_refractory=req.enable_relative_refractory,
        rel_ref_decay=req.rel_ref_decay,
        rel_ref_elevation=req.rel_ref_elevation,
    )
    result = simulate_lif(params=params)
    return SimulationTraceResponse(**result.to_payload())


def run_refractory_period(req: RefractoryPeriodRequest) -> RefractoryPeriodResponse:
    if req.mode == "comparison":
        base_params = NeuronParameters(
            V_rest=req.V_rest,
            V_thresh=req.V_thresh,
            V_reset=req.V_reset,
            tau_m=req.tau_m,
            R_m=req.R_m,
            I_inj=req.I_inj,
            duration=req.duration,
            dt=req.dt,
        )
        res_a, res_b = compare_refractory_scenarios(
            base_params=base_params,
            t_ref_scenario_a=req.t_ref_a,
            t_ref_scenario_b=req.t_ref_b,
        )
        spike_diff = res_a.spike_count - res_b.spike_count
        freq_diff = res_a.firing_rate_hz - res_b.firing_rate_hz
        pct_reduction = (abs(freq_diff) / res_a.firing_rate_hz * 100.0) if res_a.firing_rate_hz > 0 else 0.0
        return RefractoryPeriodResponse(
            mode="comparison",
            scenario_a=SimulationTraceResponse(**res_a.to_payload()),
            scenario_b=SimulationTraceResponse(**res_b.to_payload()),
            comparison=RefractoryComparisonSummary(
                spike_difference=spike_diff,
                frequency_difference_hz=round(freq_diff, 4),
                percent_reduction=round(pct_reduction, 2),
                ceiling_a_hz=round(1000.0 / req.t_ref_a, 2),
                ceiling_b_hz=round(1000.0 / req.t_ref_b, 2),
            ),
        )

    rel_params = NeuronParameters(
        V_rest=req.V_rest,
        V_thresh=req.V_thresh,
        V_reset=req.V_reset,
        tau_m=20.0,
        R_m=req.R_m,
        I_inj=req.I_inj,
        t_ref=req.t_ref_relative,
        duration=min(req.duration, 300.0),
        dt=req.dt,
        enable_relative_refractory=True,
        rel_ref_decay=req.rel_ref_decay,
        rel_ref_elevation=req.rel_ref_elevation,
    )
    rel_res = simulate_lif(params=rel_params)
    return RefractoryPeriodResponse(
        mode="relative",
        relative_trace=SimulationTraceResponse(**rel_res.to_payload()),
        peak_threshold_mv=round(req.V_thresh + req.rel_ref_elevation, 2),
    )


def _run_perceptron(
    weights: List[float],
    inputs: List[float],
    bias: float,
    activation_name: str,
    z_range: float = 6.0,
) -> ArtificialNeuronResult:
    neuron = ArtificialNeuron(weights=weights, bias=bias, activation_name=activation_name)
    z_val = neuron.compute_weighted_sum(inputs)
    y_val = neuron.forward(inputs)
    contribs = neuron.compute_contributions(inputs)
    curve = neuron.sample_curve(z_range=z_range)
    return ArtificialNeuronResult(
        weights=[round(w, 4) for w in weights],
        inputs=[round(x, 4) for x in inputs],
        bias=round(bias, 4),
        activation_name=activation_name,
        weighted_sum_z=round(z_val, 6),
        output_y=round(y_val, 6),
        contributions=[round(c, 6) for c in contribs],
        curve_z=curve["z"],
        curve_y=curve["y"],
    )


def run_artificial_neuron(req: ArtificialNeuronRequest) -> ArtificialNeuronResponse:
    art_result = _run_perceptron(
        weights=req.weights,
        inputs=req.inputs,
        bias=req.bias,
        activation_name=req.activation_name,
        z_range=req.z_range,
    )
    bio_params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=req.bio_V_thresh,
        V_reset=-70.0,
        tau_m=20.0,
        R_m=10.0,
        I_inj=req.bio_I_inj,
        t_ref=req.bio_t_ref,
        duration=req.bio_duration,
        dt=req.bio_dt,
    )
    bio_res = simulate_lif(params=bio_params)
    return ArtificialNeuronResponse(
        artificial=art_result,
        biological=SimulationTraceResponse(**bio_res.to_payload()),
        comparison_matrix=BIO_VS_ARTIFICIAL_COMPARISON,
    )


def run_neuron_experiment(req: NeuronExperimentRequest) -> NeuronExperimentResponse:
    if req.mission == "rheobase":
        params = NeuronParameters(
            V_rest=-70.0,
            V_thresh=-55.0,
            V_reset=-70.0,
            tau_m=20.0,
            R_m=10.0,
            I_inj=req.I_inj,
            duration=120.0,
            dt=0.1,
        )
        res = simulate_lif(params=params)
        verified = res.spike_detected or req.I_inj >= 0.5
        summary = (
            f"At I_inj = {req.I_inj:.2f} nA, the neuron fired {res.spike_count} spikes "
            f"({res.firing_rate_hz:.1f} Hz), "
            f"{'above' if req.I_inj >= params.rheobase_current else 'below'} the 1.50 nA rheobase threshold."
        )
        return NeuronExperimentResponse(
            mission="rheobase",
            title="Mission 01 — Threshold Discovery & Rheobase Identification",
            objective="Determine the minimum continuous current required to transition from passive charging to spiking (I_rheo = 1.50 nA).",
            verified=verified,
            summary=summary,
            rheobase_trace=SimulationTraceResponse(**res.to_payload()),
        )

    if req.mission == "recovery":
        base_params = NeuronParameters(
            V_rest=-70.0,
            V_thresh=-55.0,
            V_reset=-70.0,
            tau_m=15.0,
            R_m=10.0,
            I_inj=req.shared_current,
            duration=150.0,
            dt=0.1,
        )
        res_a, res_b = compare_refractory_scenarios(
            base_params=base_params,
            t_ref_scenario_a=req.t_ref_a,
            t_ref_scenario_b=req.t_ref_b,
        )
        summary = (
            f"Condition A ({req.t_ref_a:.1f} ms) generated {res_a.spike_count} spikes ({res_a.firing_rate_hz:.1f} Hz) "
            f"vs Condition B ({req.t_ref_b:.1f} ms) with {res_b.spike_count} spikes ({res_b.firing_rate_hz:.1f} Hz)."
        )
        return NeuronExperimentResponse(
            mission="recovery",
            title="Mission 02 — Recovery Challenge & Refractory Ceilings",
            objective="Demonstrate how voltage-gated Nav inactivation enforces f_max = 1000 / t_ref (Hz).",
            verified=True,
            summary=summary,
            recovery_a=SimulationTraceResponse(**res_a.to_payload()),
            recovery_b=SimulationTraceResponse(**res_b.to_payload()),
        )

    if req.mission == "fi_curve":
        # Match np.linspace(0.5, fi_max_current, fi_points)
        n = req.fi_points
        step = (req.fi_max_current - 0.5) / (n - 1)
        currents = [0.5 + i * step for i in range(n)]
        spikes: List[int] = []
        freqs: List[float] = []
        for curr in currents:
            p = NeuronParameters(
                V_rest=-70.0,
                V_thresh=-55.0,
                V_reset=-70.0,
                tau_m=20.0,
                R_m=10.0,
                I_inj=curr,
                t_ref=3.0,
                duration=150.0,
                dt=0.1,
            )
            r = simulate_lif(params=p)
            spikes.append(r.spike_count)
            freqs.append(round(r.firing_rate_hz, 2))
        return NeuronExperimentResponse(
            mission="fi_curve",
            title="Mission 03 — Signal Strength Investigation (f-I Curve)",
            objective="Observe non-linear frequency saturation bounded by RC charging and the 333.3 Hz refractory ceiling.",
            verified=True,
            summary=(
                f"Swept {n} current values from 0.50 nA to {req.fi_max_current:.2f} nA. "
                f"Peak observed rate: {max(freqs):.1f} Hz (ceiling: 333.3 Hz)."
            ),
            fi_curve=FICurveData(
                currents_na=[round(c, 3) for c in currents],
                spike_counts=spikes,
                firing_rates_hz=freqs,
                rheobase_na=1.5,
                refractory_ceiling_hz=round(1000.0 / 3.0, 2),
            ),
        )

    # Mission 04: bio_ai
    bio_params = NeuronParameters(
        V_rest=-70.0,
        V_thresh=-55.0,
        V_reset=-70.0,
        tau_m=20.0,
        R_m=10.0,
        I_inj=req.bio_current,
        duration=100.0,
        dt=0.1,
    )
    bio_res = simulate_lif(params=bio_params)
    art_res = _run_perceptron(
        weights=[req.weight],
        inputs=[req.bio_current],
        bias=req.bias,
        activation_name="Sigmoid (Logistic)",
        z_range=6.0,
    )
    return NeuronExperimentResponse(
        mission="bio_ai",
        title="Mission 04 — Bio-AI Signal Processing Dynamics",
        objective="Contrast continuous temporal LIF spike generation with static scalar Sigmoid activation.",
        verified=True,
        summary=(
            f"Input {req.bio_current:.1f} nA produced {bio_res.spike_count} biological spikes "
            f"({bio_res.firing_rate_hz:.1f} Hz) and artificial output y = {art_res.output_y:.4f} "
            f"(z = {art_res.weighted_sum_z:.2f})."
        ),
        bio_ai_biological=SimulationTraceResponse(**bio_res.to_payload()),
        bio_ai_artificial=art_res,
    )


def get_benchmark_results() -> ResultsResponse:
    """
    Returns stateless server-computed reference benchmark simulations derived directly
    from SIMULATION_PRESETS using the real Forward Euler LIF engine.
    Browser sessions store custom user runs client-side (no database required).
    """
    runs: List[BenchmarkRunItem] = []
    for idx, (name, preset) in enumerate(SIMULATION_PRESETS.items(), start=1):
        p = NeuronParameters(
            V_rest=preset["V_rest"],
            V_thresh=preset["V_thresh"],
            V_reset=preset["V_reset"],
            tau_m=preset["tau_m"],
            R_m=preset["R_m"],
            I_inj=preset["I_inj"],
            t_ref=preset["t_ref"],
            duration=preset["duration"],
            dt=preset["dt"],
        )
        res = simulate_lif(params=p)
        payload = res.to_payload()
        runs.append(
            BenchmarkRunItem(
                id=f"preset-{idx}",
                name=name,
                description=preset["description"],
                parameters=payload["parameters"],
                metrics=payload["metrics"],
                time=payload["time"],
                voltage=payload["voltage"],
                spike_times=payload["spike_times"],
            )
        )

    total_spikes = sum(r.metrics.spike_count for r in runs)
    avg_freq = sum(r.metrics.firing_rate_hz for r in runs) / len(runs) if runs else 0.0
    return ResultsResponse(
        source="stateless-server-benchmarks",
        note=(
            "Stateless Cloudflare Worker backend: returns live-computed reference preset runs. "
            "Custom interactive user runs are persisted locally in the browser session."
        ),
        runs=runs,
        total_runs=len(runs),
        total_spikes=total_spikes,
        average_firing_rate_hz=round(avg_freq, 2),
    )
