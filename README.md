# NeuroBridge AI
### Virtual Neuroscience Laboratory

[![Python](https://img.shields.io/badge/Python-3.13%20tested-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Next.js](https://img.shields.io/badge/Next.js-15-000000?logo=nextdotjs&logoColor=white)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Cloudflare%20Workers-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

---

## Project Overview

**NeuroBridge AI** (v2.1.0) is an interactive computational neuroscience platform built for **Biology for Engineering** (Semester 3, 2026–2027). It simulates simplified biological neuron electrophysiology using the **Leaky Integrate-and-Fire (LIF)** differential equation and contrasts continuous biological spike dynamics with static **Artificial Neuron (Perceptron)** computation.

This repository hosts **two complete, mathematically equivalent editions** side-by-side:

| Edition | Stack | Location | Deployment Target | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Original Academic App** | Python, Streamlit, NumPy, Pandas, Plotly | `app.py`, `modules/`, `simulation/`, `visualization/` | Local / Streamlit | Preserved & runnable (`46/46` tests passing) |
| **Modern Full-Stack Web App** | Next.js, React, TypeScript, Tailwind, Framer Motion, Plotly.js + FastAPI (`workers.asgi`) | `frontend/` & `backend/` | Vercel (frontend) + Cloudflare Python Workers (backend) | Built & locally tested *(not yet deployed)* |

---

## Core Scientific Models

- **Leaky Integrate-and-Fire (LIF) Membrane Equation** (Forward Euler):
  $$\tau_m \frac{dV(t)}{dt} = -(V(t) - V_{\text{rest}}) + R_m I_{\text{inj}}(t)$$
  Dimensional consistency: $R_m\ [\text{M}\Omega] \times I_{\text{inj}}\ [\text{nA}] = 1\ \text{mV}$.
- **Analytical Rheobase Current**:
  $$I_{\text{rheo}} = \frac{V_{\text{thresh}} - V_{\text{rest}}}{R_m}$$
- **Absolute & Relative Refractory Dynamics**:
  Maximum theoretical firing ceiling $f_{\text{max}} = 1000 / t_{\text{ref}}\ \text{Hz}$ and exponential threshold recovery during the relative window.
- **Artificial Neuron (Perceptron)**:
  $$z = \sum_{i=1}^{n} w_i x_i + b, \qquad y = f(z)$$
  Supports *Sigmoid*, *Step*, *ReLU*, *Tanh*, and *Linear* activations.

---

## Repository Structure

```text
NeuroBridge-AI/
├── app.py                              # Original Streamlit entry point (preserved)
├── modules/                            # Original 6 Streamlit lab modules
├── simulation/                         # Original NumPy/Pandas simulation core
├── visualization/                      # Original Plotly/SVG helpers
├── config/, utils/, assets/, data/     # Original config, styling, SVGs & datasets
├── tests/                              # Original 46-test Streamlit/unit suite
├── frontend/                           # Modern Next.js + React + TypeScript app (Vercel)
│   ├── app/                            # Landing, Dashboard, Labs, 6 lab pages, Results, About
│   ├── components/                     # Navbar, Footer, UI primitives, Plotly & SVG components
│   ├── hooks/                          # localStorage session & mission progress hooks
│   ├── lib/                            # Typed API client & CSV export utility
│   ├── types/                          # Shared TypeScript interfaces
│   └── .env.example                    # Placeholder NEXT_PUBLIC_API_BASE_URL
├── backend/                            # Modern FastAPI edge API (Cloudflare Python Workers)
│   ├── src/
│   │   ├── main.py                     # FastAPI app + workers.asgi Default entrypoint
│   │   ├── api/routes.py               # REST API endpoints (/api/*)
│   │   ├── core/catalog.py             # Presets, anatomy, stages, analogy matrix
│   │   ├── schemas/simulation.py       # Strict Pydantic v2 schemas
│   │   ├── services/                   # Stateless simulation orchestration
│   │   └── simulation/                 # Pure-Python LIF & Perceptron engine (verified equivalent)
│   ├── tests/                          # API tests + NumPy equivalence verification
│   ├── pyproject.toml                  # Cloudflare pywrangler & FastAPI config
│   ├── wrangler.jsonc                  # python_workers compatibility configuration
│   └── .dev.vars.example               # Placeholder local Wrangler env vars
├── documentation/                      # Engineering & academic reports
├── NeuroBridge_AI_Final_Documentation/ # 11-chapter academic package & diagrams
├── NeuroBridge_AI_Submission/          # Final Word report & generator scripts
├── deliverables/                       # Generated DOCX, PPTX & PNG assets
├── ARCHITECTURE.md                     # Full-stack architecture documentation
├── API_DOCUMENTATION.md                # REST API endpoint specification
├── FEATURE_MAPPING.md                  # Streamlit-to-React/FastAPI feature mapping
├── LOCAL_DEVELOPMENT.md                # Running both editions locally
├── DEPLOYMENT_GUIDE.md                 # Manual Cloudflare + Vercel deployment guide
├── requirements.txt                    # Original Streamlit dependencies
└── LICENSE                             # MIT License
```

---

## Documentation Index

- [ARCHITECTURE.md](ARCHITECTURE.md) — Four-tier architecture, edge pure-Python rationale, security controls.
- [API_DOCUMENTATION.md](API_DOCUMENTATION.md) — Complete specification of all 8 `/api/*` endpoints.
- [FEATURE_MAPPING.md](FEATURE_MAPPING.md) — Module-by-module mapping between Streamlit and React + FastAPI.
- [LOCAL_DEVELOPMENT.md](LOCAL_DEVELOPMENT.md) — Exact commands to run original and modern editions locally.
- [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) — Step-by-step manual deployment to Cloudflare Workers & Vercel.

---

## Quick Start

### 1. Run Original Streamlit Application
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```
Serves at `http://localhost:8501`.

### 2. Run Modern Backend API (Local)
```powershell
cd backend
pip install fastapi pydantic uvicorn httpx pytest
uvicorn main:app --app-dir src --reload --port 8787
```
Health check: `http://localhost:8787/api/health` · OpenAPI docs: `http://localhost:8787/docs`.

*(Or with Cloudflare tooling: `uv run pywrangler dev` inside `backend/`.)*

### 3. Run Modern Frontend (Local)
```powershell
cd frontend
Copy-Item .env.example .env.local
npm install
npm run dev
```
Serves at `http://localhost:3000` (connects to `NEXT_PUBLIC_API_BASE_URL`).

---

## Automated Testing

| Suite | Command | Description |
| :--- | :--- | :--- |
| **Original Streamlit Suite** | `python -m pytest tests -v` | Unit, LIF, refractory, perceptron, SVG, rendering & headless UI (`AppTest`) tests |
| **Backend API & Equivalence Suite** | `python -m pytest backend/tests -v` | All REST endpoints, Pydantic validation, CORS, and exact NumPy numerical equivalence |
| **Frontend Typecheck & Build** | `npm --prefix frontend run typecheck` & `npm --prefix frontend run build` | TypeScript strict check & Next.js production build |

---

## Cloud Deployment (Manual — Not Yet Deployed)

Deployment configs (`backend/wrangler.jsonc`, `backend/pyproject.toml`, `frontend/next.config.ts`, `.env.example`) are ready. See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) to deploy:
1. Backend to **Cloudflare Python Workers** via `uv run pywrangler deploy`.
2. Frontend to **Vercel** with Root Directory set to `frontend` and `NEXT_PUBLIC_API_BASE_URL` pointing to your Worker URL.
3. Update `ALLOWED_ORIGINS` on Cloudflare to match your production Vercel domain.

---

## Screenshots (Original Academic Edition Assets)

| View | Preview |
| :--- | :--- |
| **Action Potential Lab** | ![Action Potential Lab](deliverables/light_theme_screenshots/action_potential_lab.png) |
| **Refractory Period Lab** | ![Refractory Period Lab](deliverables/light_theme_screenshots/refractory_period_lab.png) |
| **Biological vs. Artificial Neuron** | ![Bio vs AI](deliverables/light_theme_screenshots/biological_vs_artificial_neuron.png) |

---

## Limitations & Future Work

- Single-compartment point-neuron LIF model (no dendritic cable attenuation or Hodgkin–Huxley gating kinetics).
- Deterministic current drive (no stochastic *in vivo* synaptic noise).
- No database or authentication (stateless API; session history stored in browser `localStorage`).
- Future: Hodgkin–Huxley solver, multi-compartment cables, recurrent SNNs with STDP, and live browser screenshots.

---

## Contributors

| Member | Role |
| :--- | :--- |
| `[Student Author 1 Name]` | Computational Modeling & LIF Engine |
| `[Student Author 2 Name]` | Visualization & Frontend Architecture |
| `[Student Author 3 Name]` | Biological Morphology & SVG Explorer |
| `[Student Author 4 Name]` | Bio-AI Perceptron, QA & Documentation |

See [`documentation/team_contribution.md`](documentation/team_contribution.md) to fill in team attribution before public submission.

---

## License

MIT License — see [LICENSE](LICENSE).
