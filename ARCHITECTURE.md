# NeuroBridge AI — System Architecture

NeuroBridge AI supports **two independent, mathematically equivalent implementations** inside the same repository:

1. **Original Academic Edition (Streamlit)** — `app.py`, `modules/`, `simulation/`, `visualization/`, `config/`, `utils/` (100% preserved and runnable offline).
2. **Modern Full-Stack Web Edition (Next.js + FastAPI)** — `frontend/` (Vercel-ready) + `backend/` (Cloudflare Python Workers-ready).

---

## 1. Modern Four-Tier Architecture

```text
+------------------------------------------------------------------------------+
|  TIER 1: PRESENTATION & INTERACTIVE UI (Vercel / Next.js App Router)         |
|  frontend/app/**, frontend/components/**, Tailwind CSS, Framer Motion        |
|  - Landing (/), Dashboard (/dashboard), Labs (/labs), Results (/results)     |
|  - Interactive SVG anatomy & signal propagation, Plotly.js charts            |
|  - Browser localStorage persistence for session runs & mission progress      |
+------------------------------------------------------------------------------+
                                     |
                          HTTPS / JSON (CORS-guarded)
                          NEXT_PUBLIC_API_BASE_URL
                                     v
+------------------------------------------------------------------------------+
|  TIER 2: EDGE API CONTROLLER (Cloudflare Python Workers / FastAPI ASGI)      |
|  backend/src/main.py (workers.asgi), backend/src/api/routes.py               |
|  - Strict Pydantic v2 request/response validation                            |
|  - Stateless REST endpoints (/api/health, /api/labs, /api/simulations/*)     |
|  - Dynamic ALLOWED_ORIGINS CORS & safe exception handling                    |
+------------------------------------------------------------------------------+
                                     |
                                     v
+------------------------------------------------------------------------------+
|  TIER 3: SERVICE & SCIENTIFIC SIMULATION LAYER (Pure Python stdlib)          |
|  backend/src/services/simulation_service.py                                  |
|  backend/src/simulation/{neuron_parameters,lif_model,simulation_engine,      |
|                          artificial_model}.py                                |
|  - Exact Forward Euler LIF solver: tau_m * dV/dt = -(V - V_rest) + R_m * I   |
|  - Exact Perceptron model: z = sum(w_i * x_i) + b ; y = f(z)                 |
|  - Verified equivalent to NumPy original (backend/tests/test_equivalence.py) |
+------------------------------------------------------------------------------+
                                     |
                                     v
+------------------------------------------------------------------------------+
|  TIER 4: SCIENTIFIC VISUALIZATION & CLIENT EXPORT                            |
|  frontend/components/charts/*.tsx (plotly.js-dist-min)                       |
|  frontend/components/neuron/NeuronVisuals.tsx (interactive vector SVG)       |
|  frontend/lib/csv.ts (zero-backend CSV dataset generator)                    |
+------------------------------------------------------------------------------+
```

---

## 2. Key Architectural Decisions

### Why Stateless Edge Backend (No Database)?
- All simulations are deterministic mathematical evaluations completed in milliseconds.
- Server benchmarks are computed live from `SIMULATION_PRESETS` via `GET /api/simulations/results`.
- Custom user experiment history and studio mission progress are stored locally in browser `localStorage`.
- Zero authentication, zero database credentials, zero PII persistence.

### Why Pure Python in `backend/src/simulation/`?
- Original `simulation/lif_model.py` and `simulation/artificial_model.py` depend on `numpy`, and `simulation/simulation_engine.py` depends on `pandas` solely for `to_dataframe()`.
- Although Cloudflare Python Workers supports `numpy`, porting the simple Euler loop and dot product to pure Python stdlib eliminates unnecessary Wasm bundle size and cold-start overhead while eliminating `pandas` completely.
- `backend/tests/test_equivalence.py` proves floating-point equivalence (`<= 1e-9`–`1e-12` tolerance) against the original NumPy implementation across 6 LIF regimes (including `dt=0.05` and relative refractory decay) and all 5 activation functions.

### Cloudflare Python Workers Entrypoint
- `backend/src/main.py` exposes `app = create_app()` for local CPython tooling (`pytest`, `uvicorn`) and conditionally defines:
  ```python
  class Default(WorkerEntrypoint):
      async def fetch(self, request):
          _sync_worker_env(self.env)
          return await asgi.fetch(create_app(), request, self.env)
  ```
- This matches the official Cloudflare Python Workers ASGI documentation (`python_workers` compatibility flag in `backend/wrangler.jsonc`).

### Security Controls
- Environment-based API URL (`NEXT_PUBLIC_API_BASE_URL`).
- Explicit CORS origin allowlist (`ALLOWED_ORIGINS`) with `allow_credentials=False`.
- Pydantic v2 schema validation enforcing biophysical & memory-safety step caps (`<= 50,000` steps per API call).
- Generic `500` error handler preventing stack-trace or path leakage.
