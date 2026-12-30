# NeuroBridge AI — REST API Documentation

Base URL (local FastAPI / Uvicorn): `http://localhost:8000`  
Base URL (local Cloudflare `pywrangler dev`): `http://localhost:8787`  
Interactive OpenAPI docs (FastAPI): `<base-url>/docs`

All endpoints are stateless JSON endpoints under `/api`. Validation errors return HTTP `422 Unprocessable Entity` with structured Pydantic details.

---

## 1. `GET /api/health`
Returns service health, version, and runtime identifier.

**Response `200 OK`:**
```json
{
  "status": "ok",
  "service": "neurobridge-ai-api",
  "version": "2.1.0",
  "runtime": "python-3.13",
  "simulation_engine": "pure-python-lif-v1",
  "stateless": true
}
```

---

## 2. `GET /api/labs`
Lists all 6 virtual neuroscience laboratories with routes, endpoints, accents, and learning objectives.

**Response `200 OK`:** `{ "labs": [...], "count": 6 }`

---

## 3. `GET /api/labs/{lab_id}`
Returns detailed metadata, default parameters, and parameter bounds for a specific lab.

Valid `lab_id` values:
- `neuron-explorer` (includes `anatomy`, `signal_path`, `signal_stages`, `digital_twin_states`)
- `action-potential` (includes `presets`)
- `refractory-period`
- `artificial-neuron` (includes `comparison_matrix`, `activation_functions`)
- `experiment-studio`
- `results-dashboard`

Unknown IDs return `404 Not Found`.

---

## 4. `POST /api/simulations/action-potential`
Executes Forward Euler numerical integration of the Leaky Integrate-and-Fire (LIF) equation.

**Request Body:**
```json
{
  "V_rest": -70.0,
  "V_thresh": -55.0,
  "V_reset": -70.0,
  "tau_m": 20.0,
  "R_m": 10.0,
  "I_inj": 2.2,
  "t_ref": 3.0,
  "duration": 150.0,
  "dt": 0.1,
  "spike_peak": 30.0,
  "enable_relative_refractory": false,
  "rel_ref_decay": 5.0,
  "rel_ref_elevation": 10.0
}
```

**Validation Constraints:**
- `V_thresh > V_rest`
- `V_reset <= V_thresh`
- `tau_m > 0`, `R_m > 0`, `I_inj >= 0`, `t_ref >= 0`
- `dt < duration` and `duration / dt <= 50,000`

**Response `200 OK`:** `SimulationTraceResponse` containing `parameters`, `time`, `voltage`, `is_spike`, `is_refractory`, `spike_times`, `effective_threshold`, `input_current`, and `metrics`.

---

## 5. `POST /api/simulations/refractory-period`
Supports two modes via `"mode"`:
- `"comparison"`: Runs Scenario A (`t_ref_a`) vs. Scenario B (`t_ref_b`) under identical `I_inj`, returning both traces plus `comparison` deltas (`spike_difference`, `frequency_difference_hz`, `percent_reduction`, `ceiling_a_hz`, `ceiling_b_hz`).
- `"relative"`: Runs dynamic exponential threshold recovery (`enable_relative_refractory=True`), returning `relative_trace` and `peak_threshold_mv`.

---

## 6. `POST /api/simulations/artificial-neuron`
Executes synchronized biological LIF simulation and artificial Perceptron inference (`z = sum(w_i * x_i) + b`, `y = f(z)`).

**Request Body:**
```json
{
  "weights": [0.8, 1.5, -0.5],
  "inputs": [1.2, -0.8, 2.0],
  "bias": 0.5,
  "activation_name": "Sigmoid (Logistic)",
  "bio_I_inj": 2.4,
  "bio_V_thresh": -55.0,
  "bio_t_ref": 3.0,
  "bio_duration": 120.0,
  "bio_dt": 0.1
}
```

Allowed `activation_name` values:
- `"Sigmoid (Logistic)"`
- `"Step (Binary Threshold)"`
- `"ReLU (Rectified Linear)"`
- `"Tanh (Hyperbolic Tangent)"`
- `"Linear (Identity)"`

**Validation:** `len(weights) == len(inputs)` (1–16 elements).

---

## 7. `POST /api/simulations/neuron-experiment`
Runs one of the 4 guided Experiment Studio missions via `"mission"`:
- `"rheobase"` (uses `I_inj`)
- `"recovery"` (uses `shared_current`, `t_ref_a`, `t_ref_b`)
- `"fi_curve"` (uses `fi_max_current`, `fi_points`)
- `"bio_ai"` (uses `bio_current`, `weight`, `bias`)

---

## 8. `GET /api/simulations/results`
Computes and returns live reference benchmark runs for all 5 `SIMULATION_PRESETS` (`total_runs`, `total_spikes`, `average_firing_rate_hz`, `runs`). Stateless: no database is used.
