"""
NeuroBridge AI — Master Application Entry Point
The Virtual Neuroscience Laboratory — Biological Neuron Simulation & Artificial Neural Network Comparison
Biology for Engineering Academic Project
"""

import os
import numpy as np
import streamlit as st

from config.settings import (
    APP_TITLE,
    APP_SUBTITLE,
    APP_VERSION,
    ACADEMIC_COURSE,
    ACADEMIC_YEAR,
    SUBMISSION_DEADLINE,
    THEME_COLORS
)
from modules.neuron_explorer import render_neuron_explorer
from modules.action_potential import render_action_potential_simulator
from modules.refractory_period import render_refractory_period_simulator
from modules.artificial_neuron import render_artificial_neuron_comparison
from modules.experiment_studio import render_experiment_studio
from modules.results_dashboard import render_results_dashboard
from simulation.simulation_engine import simulate_lif
from simulation.neuron_parameters import NeuronParameters
from visualization.neuron_diagram import render_svg_file
from utils.rendering import (
    render_html,
    safe_text,
    render_page_header,
    render_section_header,
    render_card,
    render_portal_card_body,
    render_status_strip
)


# ==============================================================================
# STREAMLIT PAGE CONFIGURATION & CENTRALIZED STYLESHEET
# ==============================================================================
st.set_page_config(
    page_title=f"{APP_TITLE} — Virtual Neuroscience Laboratory",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

css_path = os.path.join(os.path.dirname(__file__), "assets", "styles.css")
if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Initialize verified session state
if "current_nav" not in st.session_state:
    st.session_state["current_nav"] = "Overview"

if "missions_completed" not in st.session_state:
    st.session_state["missions_completed"] = {
        "exp1": False, "exp2": False, "exp3": False, "exp4": False
    }

engine_ready = True
if "latest_simulation" not in st.session_state or st.session_state["latest_simulation"] is None:
    try:
        default_p = NeuronParameters()
        st.session_state["latest_simulation"] = simulate_lif(params=default_p)
    except Exception:
        engine_ready = False

if "simulation_history" not in st.session_state:
    if st.session_state.get("latest_simulation") is not None:
        sim0 = st.session_state["latest_simulation"]
        st.session_state["simulation_history"] = [{
            "name": "Default Baseline Simulation",
            "result": sim0,
            "spikes": sim0.spike_count,
            "freq": round(sim0.firing_rate_hz, 1)
        }]
    else:
        st.session_state["simulation_history"] = []


def navigate_to(target_view: str) -> None:
    """Safely updates both navigation state and sidebar radio widget state."""
    st.session_state["current_nav"] = target_view
    st.session_state["main_nav_radio"] = target_view


def _on_sidebar_nav_change() -> None:
    """Syncs active view when user selects an item in the sidebar radio."""
    st.session_state["current_nav"] = st.session_state["main_nav_radio"]


# ==============================================================================
# SIDEBAR NAVIGATION & COMPACT TELEMETRY
# ==============================================================================
nav_options = [
    "Overview",
    "Neuron Explorer",
    "Action Potential Lab",
    "Refractory Period Lab",
    "Biological vs Artificial Neuron",
    "Neuro Experiment Studio",
    "Results Dashboard",
    "About NeuroBridge AI"
]

if "main_nav_radio" not in st.session_state or st.session_state["main_nav_radio"] not in nav_options:
    st.session_state["main_nav_radio"] = st.session_state["current_nav"]

with st.sidebar:
    render_html(
        """
        <div class="sidebar-brand-box">
            <div style="font-size: 1.25rem; font-weight: 800; color: #17243A; letter-spacing: -0.02em; display: flex; align-items: center; gap: 8px;">
                <span>🧠</span>
                <span>NEURO<span style="color: #2563EB;">BRIDGE</span> AI</span>
            </div>
            <div style="font-size: 0.74rem; color: #64748B; font-weight: 600; margin-top: 4px; letter-spacing: 0.03em;">
                Virtual Neuroscience Laboratory
            </div>
        </div>
        """
    )

    st.radio(
        "Laboratory Navigation",
        options=nav_options,
        key="main_nav_radio",
        on_change=_on_sidebar_nav_change,
        help="Select a computational neuroscience module."
    )

    # Actual Session Telemetry
    history = st.session_state.get("simulation_history", [])
    sims_executed = len(history)
    total_spikes_sidebar = sum(h.get("spikes", 0) for h in history)
    avg_freq_sidebar = float(np.mean([h.get("freq", 0.0) for h in history])) if history else 0.0
    session_status = "Active" if sims_executed > 0 else "Ready"
    status_dot_color = "#16A34A" if engine_ready else "#DC2626"

    render_html(
        f"""
        <div class="sidebar-telemetry-card">
            <div style="font-size: 0.70rem; color: #64748B; text-transform: uppercase; font-weight: 700; letter-spacing: 0.05em; margin-bottom: 8px;">
                Session Telemetry
            </div>
            <div style="display: flex; justify-content: space-between; font-size: 0.80rem; color: #17243A; margin-bottom: 5px;">
                <span style="color: #64748B;">Simulations Executed:</span>
                <b>{sims_executed}</b>
            </div>
            <div style="display: flex; justify-content: space-between; font-size: 0.80rem; color: #17243A; margin-bottom: 5px;">
                <span style="color: #64748B;">Action Potentials:</span>
                <b style="color: #D97706;">{total_spikes_sidebar}</b>
            </div>
            <div style="display: flex; justify-content: space-between; font-size: 0.80rem; color: #17243A; margin-bottom: 5px; gap: 6px;">
                <span style="color: #64748B; flex-shrink: 0;">Active Lab:</span>
                <b style="color: #2563EB; text-align: right; font-size: 0.76rem;">{safe_text(st.session_state['current_nav'])}</b>
            </div>
            <div style="display: flex; justify-content: space-between; font-size: 0.80rem; color: #17243A; padding-top: 6px; border-top: 1px solid #E2E8F0; margin-top: 6px;">
                <span style="color: #64748B;">Session Status:</span>
                <b style="color: {status_dot_color};">● {safe_text(session_status)}</b>
            </div>
        </div>
        """
    )

    render_html(
        f"""
        <div style="font-size: 0.74rem; color: #64748B; line-height: 1.6; padding: 12px 4px 4px 4px;">
            <b>Course:</b> {safe_text(ACADEMIC_COURSE)}<br>
            <b>Submission:</b> {safe_text(SUBMISSION_DEADLINE)}<br>
            <b>Version:</b> v{safe_text(APP_VERSION)} (Light)
        </div>
        """
    )


# ==============================================================================
# VIEW ROUTING
# ==============================================================================
current_view = st.session_state["current_nav"]

if current_view == "Overview":
    # ------------------ TOP HERO SECTION ------------------
    render_page_header(
        title="Welcome to NeuroBridge AI",
        subtitle=(
            "Explore biological neural mechanisms through interactive computational simulations "
            "and artificial neuron comparisons."
        ),
        badge="Virtual Neuroscience Laboratory",
        breadcrumb="Overview",
        status="READY" if engine_ready else "ERROR"
    )

    render_status_strip(
        engine_ready=engine_ready,
        model_name="LIF",
        env_name="Local Simulation"
    )

    # ------------------ STATISTICS SECTION (4 METRIC CARDS) ------------------
    missions_done = sum(1 for v in st.session_state.get("missions_completed", {}).values() if v)
    k1, k2, k3, k4 = st.columns(4, gap="medium")
    with k1:
        render_html(
            f"""
            <div class="metric-card">
                <div class="metric-card-label">TOTAL SIMULATIONS</div>
                <div class="metric-card-value" style="color: #2563EB;">{sims_executed}</div>
                <div class="metric-card-subtext">Executed in current session</div>
            </div>
            """
        )
    with k2:
        render_html(
            f"""
            <div class="metric-card">
                <div class="metric-card-label">ACTION POTENTIALS</div>
                <div class="metric-card-value" style="color: #D97706;">{total_spikes_sidebar}</div>
                <div class="metric-card-subtext">Cumulative spikes fired</div>
            </div>
            """
        )
    with k3:
        render_html(
            f"""
            <div class="metric-card">
                <div class="metric-card-label">EXPERIMENTS COMPLETED</div>
                <div class="metric-card-value" style="color: #16A34A;">{missions_done} / 4</div>
                <div class="metric-card-subtext">Verified studio missions</div>
            </div>
            """
        )
    with k4:
        render_html(
            f"""
            <div class="metric-card">
                <div class="metric-card-label">AVERAGE FIRING RATE</div>
                <div class="metric-card-value" style="color: #0EA5E9;">{avg_freq_sidebar:.1f} Hz</div>
                <div class="metric-card-subtext">Mean across session runs</div>
            </div>
            """
        )

    # ------------------ LABORATORY LAUNCH SECTION (3x2 UNIFORM GRID) ------------------
    render_section_header("Laboratory Modules", icon="🔬")

    lab_cards = [
        {
            "icon": "🧬",
            "title": "Neuron Explorer",
            "desc": "Inspect 9 anatomical regions and animate 8-stage electrochemical signal conduction across the neuron.",
            "accent": "#0EA5E9",
            "icon_bg": "#E0F2FE",
            "btn_label": "Open Neuron Explorer ▶",
            "target": "Neuron Explorer",
            "key": "launch_exp"
        },
        {
            "icon": "⚡",
            "title": "Action Potential Laboratory",
            "desc": "Run the continuous LIF differential solver with interactive sliders, time-scrubber, and phase telemetry.",
            "accent": "#2563EB",
            "icon_bg": "#EFF6FF",
            "btn_label": "Open Action Potential Lab ▶",
            "target": "Action Potential Lab",
            "key": "launch_ap"
        },
        {
            "icon": "⏱️",
            "title": "Refractory Period Laboratory",
            "desc": "Compare dual scenarios to isolate sodium channel inactivation ceilings and threshold recovery.",
            "accent": "#7C3AED",
            "icon_bg": "#F3E8FF",
            "btn_label": "Open Refractory Lab ▶",
            "target": "Refractory Period Lab",
            "key": "launch_ref"
        },
        {
            "icon": "🌉",
            "title": "Biological vs Artificial Neuron",
            "desc": "Side-by-side comparison of biological membrane integration and artificial perceptron activation.",
            "accent": "#16A34A",
            "icon_bg": "#DCFCE7",
            "btn_label": "Open Bio-AI Comparison ▶",
            "target": "Biological vs Artificial Neuron",
            "key": "launch_bioai"
        },
        {
            "icon": "🧪",
            "title": "Neuro Experiment Studio",
            "desc": "Execute 4 structured scientific missions: Rheobase Discovery, Refractory Limits, f-I Curves, Bio-AI.",
            "accent": "#D97706",
            "icon_bg": "#FEF3C7",
            "btn_label": "Open Experiment Studio ▶",
            "target": "Neuro Experiment Studio",
            "key": "launch_stu"
        },
        {
            "icon": "📊",
            "title": "Results Dashboard",
            "desc": "Analyze simulation history, compare historical parameters side-by-side, and export verified CSV data.",
            "accent": "#06B6D4",
            "icon_bg": "#CFFAFE",
            "btn_label": "Open Results Dashboard ▶",
            "target": "Results Dashboard",
            "key": "launch_dash"
        }
    ]

    # Row 1
    r1_cols = st.columns(3, gap="medium")
    for col, card in zip(r1_cols, lab_cards[:3]):
        with col:
            with st.container(border=True, height=235):
                render_portal_card_body(
                    icon=card["icon"],
                    title=card["title"],
                    description=card["desc"],
                    accent_color=card["accent"],
                    icon_bg=card["icon_bg"]
                )
                st.button(
                    card["btn_label"],
                    key=card["key"],
                    width="stretch",
                    on_click=navigate_to,
                    args=(card["target"],)
                )

    # Row 2
    r2_cols = st.columns(3, gap="medium")
    for col, card in zip(r2_cols, lab_cards[3:]):
        with col:
            with st.container(border=True, height=235):
                render_portal_card_body(
                    icon=card["icon"],
                    title=card["title"],
                    description=card["desc"],
                    accent_color=card["accent"],
                    icon_bg=card["icon_bg"]
                )
                st.button(
                    card["btn_label"],
                    key=card["key"],
                    width="stretch",
                    on_click=navigate_to,
                    args=(card["target"],)
                )

    # ------------------ VISUAL OVERVIEW BANNER & CONCEPTS ------------------
    render_section_header("Computational Neuroscience Architecture", icon="📐")

    col_core1, col_core2 = st.columns(2, gap="medium")
    with col_core1:
        with st.container(border=True, height=265):
            render_html(
                """
                <h3 style="color: #2563EB; margin: 0 0 12px 0; font-size: 1.08rem; font-weight: 700;">
                    🎯 Core Electrophysiological Principles
                </h3>
                <ul style="color: #334155; font-size: 0.87rem; line-height: 1.65; margin: 0; padding-left: 18px;">
                    <li><b>Neuron Morphology:</b> 9 anatomical structures from dendritic spines to synaptic cleft.</li>
                    <li><b>RC Membrane Dynamics:</b> Passive charging, leak conductances, and resting equilibrium (-70 mV).</li>
                    <li><b>Action Potentials:</b> Threshold crossing (-55 mV) driving all-or-none voltage spikes.</li>
                    <li><b>Refractory Ceilings:</b> Nav inactivation gates enforcing maximum biological spike rates.</li>
                    <li><b>Artificial Perceptrons:</b> Linear dot products (z = ∑ wᵢxᵢ + b) and non-linear activations.</li>
                </ul>
                """
            )
    with col_core2:
        with st.container(border=True, height=265):
            render_html(
                """
                <h3 style="color: #7C3AED; margin: 0 0 12px 0; font-size: 1.08rem; font-weight: 700;">
                    🧪 Scientific Integrity & Numerical Solver
                </h3>
                <ul style="color: #334155; font-size: 0.87rem; line-height: 1.65; margin: 0; padding-left: 18px;">
                    <li><b>Forward Euler Integration:</b> Continuous integration of τ_m · dV/dt = -(V - V_rest) + R_m · I_inj.</li>
                    <li><b>Exact Dimensional Scaling:</b> Megaohms (MΩ) × Nanoamperes (nA) = Millivolts (mV).</li>
                    <li><b>Zero Fabricated Metrics:</b> Every chart, spike count, and CSV trace derives from live computation.</li>
                    <li><b>100% Local Execution:</b> Runs cleanly offline without external APIs or wet-lab samples.</li>
                </ul>
                """
            )

    banner_path = os.path.join(os.path.dirname(__file__), "assets", "project_banner.svg")
    if os.path.exists(banner_path):
        st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
        render_svg_file(banner_path)

elif current_view == "Neuron Explorer":
    render_neuron_explorer()

elif current_view == "Action Potential Lab":
    render_action_potential_simulator()

elif current_view == "Refractory Period Lab":
    render_refractory_period_simulator()

elif current_view == "Biological vs Artificial Neuron":
    render_artificial_neuron_comparison()

elif current_view == "Neuro Experiment Studio":
    render_experiment_studio()

elif current_view == "Results Dashboard":
    render_results_dashboard()

elif current_view == "About NeuroBridge AI":
    render_page_header(
        title="About NeuroBridge AI",
        subtitle=(
            "Academic background, institutional context, engineering team attribution, "
            "and peer-reviewed computational neuroscience literature."
        ),
        badge="Academic Documentation",
        breadcrumb="About",
        status="DOCUMENTATION"
    )

    col_ab1, col_ab2 = st.columns(2, gap="large")

    with col_ab1:
        render_card(
            title="Academic Project Context",
            icon="🎓",
            accent_color="#2563EB",
            content_html=f"""
            <p style="color: #334155; font-size: 0.88rem; line-height: 1.65; margin: 0;">
                <b>Course Name:</b> {safe_text(ACADEMIC_COURSE)}<br>
                <b>Academic Session:</b> Semester 3 ({safe_text(ACADEMIC_YEAR)})<br>
                <b>Submission Deadline:</b> {safe_text(SUBMISSION_DEADLINE)}<br>
                <b>Platform Nature:</b> 100% Software-Based In-Silico Educational Simulation<br>
                <b>Target Audience:</b> Biomedical Engineering & Computational Neuroscience Students
            </p>
            """,
            class_name="neuro-card neuro-card-blue"
        )

        render_card(
            title="Student Engineering Team (4 Members)",
            icon="👥",
            accent_color="#0EA5E9",
            content_html="""
            <div style="color: #334155; font-size: 0.86rem; line-height: 1.65;">
                1. <b>[Student Author 1 Name]</b> (Reg: <code>[REGISTER-001]</code>) — LIF Numerical Engine & Physical Validation<br>
                2. <b>[Student Author 2 Name]</b> (Reg: <code>[REGISTER-002]</code>) — Streamlit Architecture & Plotly Waveforms<br>
                3. <b>[Student Author 3 Name]</b> (Reg: <code>[REGISTER-003]</code>) — Biological Morphology & Dynamic Vector Anatomy<br>
                4. <b>[Student Author 4 Name]</b> (Reg: <code>[REGISTER-004]</code>) — Artificial Perceptron Modeling, QA & Reporting<br><br>
                <b>Faculty Project Supervisor:</b> <code>[Faculty Mentor Name / Department of Biotechnology]</code>
            </div>
            """,
            class_name="neuro-card neuro-card-cyan"
        )

    with col_ab2:
        render_card(
            title="Peer-Reviewed Scientific References",
            icon="📚",
            accent_color="#7C3AED",
            content_html="""
            <div style="color: #334155; font-size: 0.84rem; line-height: 1.65;">
                1. <b>Gerstner, W., & Kistler, W. M.</b> (2002). <i>Spiking Neuron Models: Single Neurons, Populations, Plasticity</i>. Cambridge University Press.<br>
                2. <b>Dayan, P., & Abbott, L. F.</b> (2001). <i>Theoretical Neuroscience: Computational and Mathematical Modeling of Neural Systems</i>. MIT Press.<br>
                3. <b>Kandel, E. R., Schwartz, J. H., & Jessell, T. M.</b> (2013). <i>Principles of Neural Science</i> (5th ed.). McGraw-Hill.<br>
                4. <b>Hodgkin, A. L., & Huxley, A. F.</b> (1952). A quantitative description of membrane current. <i>The Journal of Physiology</i>, 117(4), 500–544.<br>
                5. <b>McCulloch, W. S., & Pitts, W.</b> (1943). A logical calculus of ideas immanent in nervous activity. <i>Bulletin of Mathematical Biophysics</i>, 5(4), 115–133.<br>
                6. <b>Rosenblatt, F.</b> (1958). The perceptron: a probabilistic model for information storage. <i>Psychological Review</i>, 65(6), 386–408.
            </div>
            """,
            class_name="neuro-card neuro-card-purple"
        )
