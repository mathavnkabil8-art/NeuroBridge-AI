# NeuroBridge AI — Local Development Guide

This repository contains **two independently runnable applications**:
1. Original Streamlit app (`app.py`)
2. Modern full-stack web app (`backend/` + `frontend/`)

---

## 1. Original Streamlit Application (Preserved)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Opens at `http://localhost:8501`.

Run original tests (46/46 passing on Streamlit `<1.67.0`):
```powershell
python -m pytest tests -v
```

---

## 2. Modern Backend API (`backend/`)

### Option A: Standard Local Python / Uvicorn (no Wrangler required)
```powershell
cd backend
pip install fastapi pydantic uvicorn httpx pytest
$env:ALLOWED_ORIGINS = "http://localhost:3000,http://127.0.0.1:3000"
uvicorn main:app --app-dir src --reload --port 8787
```

API health check: `http://localhost:8787/api/health`  
Interactive docs: `http://localhost:8787/docs`

### Option B: Cloudflare Python Workers Local Dev (`uv` + `pywrangler`)
Requires `uv` and Node.js:
```powershell
cd backend
Copy-Item .dev.vars.example .dev.vars
uv run pywrangler dev
```

Serves at `http://localhost:8787` inside the Cloudflare workerd/Pyodide runtime.

### Run Backend Tests
From the repository root:
```powershell
python -m pytest backend/tests -v
```

---

## 3. Modern Frontend (`frontend/`)

```powershell
cd frontend
Copy-Item .env.example .env.local
# Confirm NEXT_PUBLIC_API_BASE_URL=http://localhost:8787
npm install
npm run dev
```

Opens at `http://localhost:3000`.

### Frontend Checks
```powershell
npm --prefix frontend run typecheck
npm --prefix frontend run build
```
