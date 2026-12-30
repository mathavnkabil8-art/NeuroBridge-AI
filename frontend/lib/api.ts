import type {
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
} from "@/types/neurobridge";

export const API_BASE_URL = (
  process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8787"
).replace(/\/+$/, "");

export class ApiError extends Error {
  status: number;
  constructor(message: string, status: number) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}

async function requestJson<T>(path: string, init?: RequestInit): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`${API_BASE_URL}${path}`, {
      ...init,
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json",
        ...(init?.headers || {}),
      },
      cache: "no-store",
    });
  } catch {
    throw new ApiError(
      `Unable to reach the simulation backend at ${API_BASE_URL}. Confirm the FastAPI / Cloudflare Worker server is running.`,
      0
    );
  }

  if (!response.ok) {
    let detail = `Request failed (${response.status})`;
    try {
      const errBody = await response.json();
      if (typeof errBody?.detail === "string") {
        detail = errBody.detail;
      } else if (Array.isArray(errBody?.detail) && errBody.detail[0]?.msg) {
        detail = errBody.detail.map((d: { msg: string }) => d.msg).join("; ");
      }
    } catch {
      // ignore non-JSON error bodies
    }
    throw new ApiError(detail, response.status);
  }

  return (await response.json()) as T;
}

export const api = {
  health: () => requestJson<HealthResponse>("/api/health"),
  labs: () => requestJson<LabsListResponse>("/api/labs"),
  labDetail: (labId: string) =>
    requestJson<LabDetailResponse>(`/api/labs/${encodeURIComponent(labId)}`),
  runActionPotential: (payload: ActionPotentialRequest) =>
    requestJson<SimulationTraceResponse>("/api/simulations/action-potential", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  runRefractoryPeriod: (payload: RefractoryPeriodRequest) =>
    requestJson<RefractoryPeriodResponse>("/api/simulations/refractory-period", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  runArtificialNeuron: (payload: ArtificialNeuronRequest) =>
    requestJson<ArtificialNeuronResponse>("/api/simulations/artificial-neuron", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  runNeuronExperiment: (payload: NeuronExperimentRequest) =>
    requestJson<NeuronExperimentResponse>("/api/simulations/neuron-experiment", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  results: () => requestJson<ResultsResponse>("/api/simulations/results"),
};
