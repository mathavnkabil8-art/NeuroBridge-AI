"""
End-to-End Streamlit AppTest Verification Suite for NeuroBridge AI
Tests every sidebar navigation view, overview launch cards, simulation controls,
experiment studio missions, and results dashboard confirmation flows.
"""

import warnings
from streamlit.testing.v1 import AppTest


def test_app_boots_cleanly_without_exceptions_or_deprecations():
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        at = AppTest.from_file("app.py", default_timeout=15)
        at.run()
        assert not at.exception, f"App raised exception on boot: {at.exception}"
        dep_msgs = [
            str(w.message) for w in caught
            if "use_container_width" in str(w.message)
        ]
        assert len(dep_msgs) == 0, f"Deprecation warnings found: {dep_msgs}"


def test_all_sidebar_navigation_views_render_cleanly():
    nav_items = [
        "Overview",
        "Neuron Explorer",
        "Action Potential Lab",
        "Refractory Period Lab",
        "Biological vs Artificial Neuron",
        "Neuro Experiment Studio",
        "Results Dashboard",
        "About NeuroBridge AI",
    ]
    at = AppTest.from_file("app.py", default_timeout=15)
    at.run()
    assert not at.exception

    for item in nav_items:
        at.sidebar.radio[0].set_value(item).run()
        assert not at.exception, f"Exception on view '{item}': {at.exception}"
        assert at.session_state["current_nav"] == item


def test_overview_launch_button_navigation():
    at = AppTest.from_file("app.py", default_timeout=15)
    at.run()
    assert at.session_state["current_nav"] == "Overview"

    # Click 'Open Action Potential Lab ▶' card button (key="launch_ap")
    btn = at.button(key="launch_ap")
    btn.click().run()
    assert not at.exception
    assert at.session_state["current_nav"] == "Action Potential Lab"


def test_action_potential_parameter_update_and_simulation_run():
    at = AppTest.from_file("app.py", default_timeout=15)
    at.run()
    at.sidebar.radio[0].set_value("Action Potential Lab").run()
    assert not at.exception

    initial_history_len = len(at.session_state["simulation_history"])

    # Change Injected Current slider to 4.0 nA and click Run Simulation
    at.slider(key="ap_i_inj").set_value(4.0).run()
    assert not at.exception
    assert at.session_state["latest_simulation"].parameters.I_inj == 4.0

    # Click Run Simulation to explicitly append to session history
    run_btn = [b for b in at.button if "Run Simulation" in b.label][0]
    run_btn.click().run()
    assert not at.exception
    assert len(at.session_state["simulation_history"]) >= initial_history_len + 1


def test_experiment_studio_mission_execution_and_completion():
    at = AppTest.from_file("app.py", default_timeout=15)
    at.run()
    at.sidebar.radio[0].set_value("Neuro Experiment Studio").run()
    assert not at.exception

    # Run Mission 01
    at.button(key="btn_exp1_run").click().run()
    assert not at.exception
    assert at.session_state["missions_executed"]["exp1"] is True

    # Mark Mission 01 as Completed
    at.button(key="mark_m1").click().run()
    assert not at.exception
    assert at.session_state["missions_completed"]["exp1"] is True


def test_results_dashboard_clear_confirmation_flow():
    at = AppTest.from_file("app.py", default_timeout=15)
    at.run()
    at.sidebar.radio[0].set_value("Results Dashboard").run()
    assert not at.exception
    assert len(at.session_state["simulation_history"]) >= 1

    # Click Clear Session History -> should ask for confirmation, NOT wipe immediately
    at.button(key="btn_req_clear").click().run()
    assert not at.exception
    assert at.session_state["confirm_clear_history"] is True
    assert len(at.session_state["simulation_history"]) >= 1

    # Cancel -> keeps history
    at.button(key="btn_cancel_clear").click().run()
    assert not at.exception
    assert at.session_state["confirm_clear_history"] is False
    assert len(at.session_state["simulation_history"]) >= 1

    # Request again & Confirm -> clears history
    at.button(key="btn_req_clear").click().run()
    at.button(key="btn_confirm_clear").click().run()
    assert not at.exception
    assert len(at.session_state["simulation_history"]) == 0


def test_all_overview_launch_cards_navigate_correctly():
    expected_routes = {
        "launch_exp": "Neuron Explorer",
        "launch_ap": "Action Potential Lab",
        "launch_ref": "Refractory Period Lab",
        "launch_bioai": "Biological vs Artificial Neuron",
        "launch_stu": "Neuro Experiment Studio",
        "launch_dash": "Results Dashboard",
    }
    for btn_key, expected_view in expected_routes.items():
        at = AppTest.from_file("app.py", default_timeout=15)
        at.run()
        at.button(key=btn_key).click().run()
        assert not at.exception
        assert at.session_state["current_nav"] == expected_view
        assert at.session_state["main_nav_radio"] == expected_view


def test_action_potential_preset_selection_updates_parameters():
    at = AppTest.from_file("app.py", default_timeout=15)
    at.run()
    at.sidebar.radio[0].set_value("Action Potential Lab").run()
    assert not at.exception

    # Pick a preset other than Custom Configuration
    preset_sb = at.selectbox(key="ap_preset_choice")
    preset_opts = [opt for opt in preset_sb.options if opt != "Custom Configuration"]
    assert len(preset_opts) > 0
    preset_sb.set_value(preset_opts[0]).run()
    assert not at.exception
    assert at.session_state["ap_last_preset"] == preset_opts[0]


def test_refractory_and_bio_ai_controls_update_without_error():
    at = AppTest.from_file("app.py", default_timeout=15)
    at.run()

    at.sidebar.radio[0].set_value("Refractory Period Lab").run()
    assert not at.exception
    at.slider(key="ref_shared_i").set_value(5.0).run()
    at.slider(key="rel_tau").set_value(10.0).run()
    assert not at.exception

    at.sidebar.radio[0].set_value("Biological vs Artificial Neuron").run()
    assert not at.exception
    at.slider(key="bio_comp_inj").set_value(4.0).run()
    at.selectbox(key="art_comp_act").set_value("ReLU (Rectified Linear)").run()
    assert not at.exception

