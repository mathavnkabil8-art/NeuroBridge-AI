"""Backend API tests for NeuroBridge AI FastAPI service."""

import sys
from pathlib import Path

from fastapi.testclient import TestClient

BACKEND_SRC = Path(__file__).resolve().parents[1] / "src"
if str(BACKEND_SRC) not in sys.path:
    sys.path.insert(0, str(BACKEND_SRC))

from main import app  # noqa: E402

client = TestClient(app)


def test_health_endpoint():
    r = client.get("/api/health")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert body["service"] == "neurobridge-ai-api"
    assert body["stateless"] is True
    assert "version" in body


def test_list_labs():
    r = client.get("/api/labs")
    assert r.status_code == 200
    body = r.json()
    assert body["count"] == 6
    ids = {lab["id"] for lab in body["labs"]}
    assert {
        "neuron-explorer",
        "action-potential",
        "refractory-period",
        "artificial-neuron",
        "experiment-studio",
        "results-dashboard",
    }.issubset(ids)


def test_get_lab_details_and_404():
    r_ap = client.get("/api/labs/action-potential")
    assert r_ap.status_code == 200
    assert r_ap.json()["presets"] is not None

    r_exp = client.get("/api/labs/neuron-explorer")
    assert r_exp.status_code == 200
    exp_body = r_exp.json()
    assert len(exp_body["anatomy"]) == 9
    assert len(exp_body["signal_stages"]) == 9
    assert len(exp_body["digital_twin_states"]) == 5

    r_art = client.get("/api/labs/artificial-neuron")
    assert r_art.status_code == 200
    assert len(r_art.json()["comparison_matrix"]) == 7

    r_404 = client.get("/api/labs/non-existent-lab")
    assert r_404.status_code == 404


def test_action_potential_suprathreshold_and_subthreshold():
    r_sub = client.post(
        "/api/simulations/action-potential",
        json={"I_inj": 1.0, "duration": 120.0, "dt": 0.1},
    )
    assert r_sub.status_code == 200
    sub = r_sub.json()
    assert sub["metrics"]["spike_count"] == 0
    assert sub["metrics"]["is_suprathreshold"] is False
    assert abs(sub["metrics"]["rheobase_current_na"] - 1.5) < 1e-4

    r_sup = client.post(
        "/api/simulations/action-potential",
        json={"I_inj": 2.5, "duration": 150.0, "dt": 0.1, "t_ref": 3.0},
    )
    assert r_sup.status_code == 200
    sup = r_sup.json()
    assert sup["metrics"]["spike_count"] > 0
    assert sup["metrics"]["spike_detected"] is True
    assert sup["metrics"]["firing_rate_hz"] <= sup["metrics"]["max_theoretical_frequency_hz"]
    assert len(sup["time"]) == len(sup["voltage"]) == len(sup["is_spike"])


def test_action_potential_invalid_parameters():
    # Threshold <= resting
    r1 = client.post(
        "/api/simulations/action-potential",
        json={"V_rest": -60.0, "V_thresh": -62.0},
    )
    assert r1.status_code == 422

    # Negative current
    r2 = client.post(
        "/api/simulations/action-potential",
        json={"I_inj": -1.5},
    )
    assert r2.status_code == 422

    # dt too large
    r3 = client.post(
        "/api/simulations/action-potential",
        json={"dt": 2.5},
    )
    assert r3.status_code == 422

    # Reset > threshold
    r4 = client.post(
        "/api/simulations/action-potential",
        json={"V_thresh": -55.0, "V_reset": -55.0 - 0.0 + 1.0},
    )
    assert r4.status_code == 422


def test_refractory_period_both_modes():
    r_cmp = client.post(
        "/api/simulations/refractory-period",
        json={"mode": "comparison", "I_inj": 3.5, "t_ref_a": 1.5, "t_ref_b": 8.0, "duration": 150.0},
    )
    assert r_cmp.status_code == 200
    cmp_body = r_cmp.json()
    assert cmp_body["mode"] == "comparison"
    assert cmp_body["scenario_a"]["metrics"]["spike_count"] > cmp_body["scenario_b"]["metrics"]["spike_count"]
    assert cmp_body["comparison"]["ceiling_a_hz"] > cmp_body["comparison"]["ceiling_b_hz"]

    r_rel = client.post(
        "/api/simulations/refractory-period",
        json={"mode": "relative", "I_inj": 3.2, "rel_ref_decay": 6.0, "rel_ref_elevation": 15.0},
    )
    assert r_rel.status_code == 200
    rel_body = r_rel.json()
    assert rel_body["mode"] == "relative"
    assert rel_body["peak_threshold_mv"] == -40.0
    assert max(rel_body["relative_trace"]["effective_threshold"]) > -55.0


def test_artificial_neuron_endpoint_and_validation():
    r = client.post(
        "/api/simulations/artificial-neuron",
        json={
            "weights": [0.8, 1.5, -0.5],
            "inputs": [1.2, -0.8, 2.0],
            "bias": 0.5,
            "activation_name": "Sigmoid (Logistic)",
            "bio_I_inj": 2.4,
        },
    )
    assert r.status_code == 200
    body = r.json()
    expected_z = 0.8 * 1.2 + 1.5 * (-0.8) + (-0.5) * 2.0 + 0.5
    assert abs(body["artificial"]["weighted_sum_z"] - expected_z) < 1e-5
    assert 0.0 < body["artificial"]["output_y"] < 1.0
    assert len(body["artificial"]["curve_z"]) == len(body["artificial"]["curve_y"])
    assert body["biological"]["metrics"]["spike_count"] > 0
    assert len(body["comparison_matrix"]) == 7

    # Dimension mismatch
    r_bad = client.post(
        "/api/simulations/artificial-neuron",
        json={"weights": [1.0, 2.0], "inputs": [1.0]},
    )
    assert r_bad.status_code == 422


def test_neuron_experiment_all_four_missions():
    r1 = client.post("/api/simulations/neuron-experiment", json={"mission": "rheobase", "I_inj": 2.0})
    assert r1.status_code == 200
    assert r1.json()["rheobase_trace"]["metrics"]["spike_count"] > 0

    r2 = client.post("/api/simulations/neuron-experiment", json={"mission": "recovery", "shared_current": 4.0})
    assert r2.status_code == 200
    assert r2.json()["recovery_a"]["metrics"]["spike_count"] > r2.json()["recovery_b"]["metrics"]["spike_count"]

    r3 = client.post("/api/simulations/neuron-experiment", json={"mission": "fi_curve", "fi_max_current": 5.0, "fi_points": 15})
    assert r3.status_code == 200
    fi = r3.json()["fi_curve"]
    assert len(fi["currents_na"]) == 15
    assert fi["firing_rates_hz"][0] == 0.0
    assert fi["firing_rates_hz"][-1] > 0.0

    r4 = client.post("/api/simulations/neuron-experiment", json={"mission": "bio_ai", "bio_current": 2.5})
    assert r4.status_code == 200
    assert r4.json()["bio_ai_artificial"]["output_y"] > 0.0

    r_bad = client.post("/api/simulations/neuron-experiment", json={"mission": "unknown"})
    assert r_bad.status_code == 422


def test_benchmark_results_endpoint():
    r = client.get("/api/simulations/results")
    assert r.status_code == 200
    body = r.json()
    assert body["source"] == "stateless-server-benchmarks"
    assert body["total_runs"] == 5
    assert len(body["runs"]) == 5
    assert body["total_spikes"] > 0


def test_cors_headers():
    allowed = client.options(
        "/api/health",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert allowed.status_code == 200
    assert allowed.headers.get("access-control-allow-origin") == "http://localhost:3000"

    disallowed = client.options(
        "/api/health",
        headers={
            "Origin": "https://evil-untrusted-site.example",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert "access-control-allow-origin" not in disallowed.headers
