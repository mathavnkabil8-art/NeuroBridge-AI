"""
NeuroBridge AI — FastAPI Route Definitions
All required endpoints for the Virtual Neuroscience Laboratory.
"""

import sys
from fastapi import APIRouter, HTTPException

from core.catalog import APP_VERSION
from schemas.simulation import (
    ActionPotentialRequest,
    ArtificialNeuronRequest,
    ArtificialNeuronResponse,
    HealthResponse,
    LabDetailResponse,
    LabsListResponse,
    NeuronExperimentRequest,
    NeuronExperimentResponse,
    RefractoryPeriodRequest,
    RefractoryPeriodResponse,
    ResultsResponse,
    SimulationTraceResponse,
)
from services.simulation_service import (
    get_benchmark_results,
    get_lab_detail,
    list_labs,
    run_action_potential,
    run_artificial_neuron,
    run_neuron_experiment,
    run_refractory_period,
)
from simulation.neuron_parameters import ParameterValidationError

router = APIRouter(prefix="/api", tags=["NeuroBridge AI"])


@router.get("/health", response_model=HealthResponse, summary="Service health check")
async def health_check() -> HealthResponse:
    runtime = "cloudflare-pyodide" if sys.platform == "emscripten" else f"python-{sys.version_info.major}.{sys.version_info.minor}"
    return HealthResponse(
        status="ok",
        service="neurobridge-ai-api",
        version=APP_VERSION,
        runtime=runtime,
        simulation_engine="pure-python-lif-v1",
        stateless=True,
    )


@router.get("/labs", response_model=LabsListResponse, summary="List all neuroscience laboratories")
async def get_labs() -> LabsListResponse:
    labs = list_labs()
    return LabsListResponse(labs=labs, count=len(labs))


@router.get("/labs/{lab_id}", response_model=LabDetailResponse, summary="Get laboratory metadata & defaults")
async def get_lab(lab_id: str) -> LabDetailResponse:
    detail = get_lab_detail(lab_id)
    if detail is None:
        raise HTTPException(status_code=404, detail=f"Laboratory '{lab_id}' not found.")
    return detail


@router.post(
    "/simulations/action-potential",
    response_model=SimulationTraceResponse,
    summary="Run Leaky Integrate-and-Fire (LIF) action potential simulation",
)
async def simulate_action_potential(req: ActionPotentialRequest) -> SimulationTraceResponse:
    try:
        return run_action_potential(req)
    except (ParameterValidationError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post(
    "/simulations/artificial-neuron",
    response_model=ArtificialNeuronResponse,
    summary="Run synchronized biological LIF vs. artificial Perceptron simulation",
)
async def simulate_artificial_neuron(req: ArtificialNeuronRequest) -> ArtificialNeuronResponse:
    try:
        return run_artificial_neuron(req)
    except (ParameterValidationError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post(
    "/simulations/refractory-period",
    response_model=RefractoryPeriodResponse,
    summary="Run refractory period comparison or dynamic relative threshold recovery",
)
async def simulate_refractory_period(req: RefractoryPeriodRequest) -> RefractoryPeriodResponse:
    try:
        return run_refractory_period(req)
    except (ParameterValidationError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post(
    "/simulations/neuron-experiment",
    response_model=NeuronExperimentResponse,
    summary="Run a guided mission in the Neuro Experiment Studio",
)
async def simulate_neuron_experiment(req: NeuronExperimentRequest) -> NeuronExperimentResponse:
    try:
        return run_neuron_experiment(req)
    except (ParameterValidationError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.get(
    "/simulations/results",
    response_model=ResultsResponse,
    summary="Get server-computed benchmark simulation results",
)
async def get_simulation_results() -> ResultsResponse:
    return get_benchmark_results()
