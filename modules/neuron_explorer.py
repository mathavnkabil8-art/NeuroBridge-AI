"""
NeuroBridge AI — Module 1: Interactive Neuron Explorer & Live Signal Propagation
Features:
1. 8-Stage Interactive Live Neural Signal Propagation with Play/Pause/Step/Reset controls.
2. 9-Region Anatomical Telemetry Inspector with dynamic vector illumination.
3. Neural Digital Twin Visual Sandbox with live state telemetry.
"""

import time
import streamlit as st
from config.settings import NEURON_ANATOMY, SIGNAL_TRANSMISSION_PATH, THEME_COLORS
from visualization.neuron_diagram import (
    generate_interactive_neuron_svg,
    generate_signal_propagation_svg,
    render_svg_image,
    get_anatomical_part_details
)
from visualization.digital_twin import generate_digital_twin_svg, render_digital_twin_image
from utils.rendering import (
    render_html,
    safe_text,
    render_page_header,
    render_section_header,
    render_card,
    render_callout,
    render_badge,
    render_digital_twin_panel
)


# 8-Stage Conduction Sequence Definitions
SIGNAL_STAGES_INFO = [
    ("Stage 0: Baseline Resting", "#2563EB", "Neuron at resting potential (-70 mV). Membrane is polarized, ready to receive incoming presynaptic neurotransmitter inputs."),
    ("Stage 1: Dendritic Chemical Reception", "#0284C7", "Presynaptic neurotransmitters bind ligand-gated ion channels on dendritic arbor, generating local graded Excitatory Postsynaptic Potentials (EPSPs)."),
    ("Stage 2: Soma Spatio-Temporal Summation", "#2563EB", "Graded depolarizations conduct passively into the soma, summing algebraically across spatial arborization and temporal arrival intervals."),
    ("Stage 3: Axon Hillock Threshold Gate", "#D97706", "Summated depolarization crosses the -55 mV firing threshold! Dense voltage-gated Nav channels open regeneratively to trigger an all-or-none spike."),
    ("Stage 4: Saltatory Axon Conduction (Node 1)", "#D97706", "The electrical spike depolarizes the first Node of Ranvier, leaping rapidly over the high-resistance, low-capacitance myelin sheath internode."),
    ("Stage 5: High-Speed Nodal Recharging", "#D97706", "Subsequent Nodes of Ranvier (2 & 3) recharge spike amplitude up to +30 mV via saltatory conduction at velocities up to ~100 m/s."),
    ("Stage 6: Axon Terminal Depolarization", "#DB2777", "Arrival of the action potential wave at the terminal boutons depolarizes the presynaptic membrane and opens voltage-gated Ca2+ channels."),
    ("Stage 7: Synaptic Vesicle Exocytosis", "#7C3AED", "Localized influx of intracellular Ca2+ activates synaptotagmin and SNARE complexes, causing rapid fusion of vesicles and release of neurotransmitter molecules."),
    ("Stage 8: Transmission Complete & Recovery", "#16A34A", "Neurotransmitter binds postsynaptic receptors. Presynaptic Nav channels inactivate, entering the absolute refractory period to reset for the next cycle.")
]


@st.fragment
def render_signal_propagation_player():
    """
    Renders the deterministic 8-stage live electrochemical signal propagation player.
    Supports READY, PLAYING, PAUSED, and COMPLETED states with non-blocking fragment reruns.
    """
    if "signal_stage" not in st.session_state:
        st.session_state["signal_stage"] = 0
    if "signal_status" not in st.session_state:
        st.session_state["signal_status"] = "READY"

    # Enforce stage bounds
    st.session_state["signal_stage"] = max(0, min(8, int(st.session_state["signal_stage"])))
    cur_stage = st.session_state["signal_stage"]
    cur_status = st.session_state["signal_status"]
    is_playing = (cur_status == "PLAYING")

    # -------------------------------------------------------------------------
    # 1. PLAYBACK CONTROLS (Row of 5 Dedicated, Unclipped Buttons)
    # -------------------------------------------------------------------------
    col_c1, col_c2, col_c3, col_c4, col_c5 = st.columns(5, gap="small")

    with col_c1:
        if st.button("⏮ Previous Step", width="stretch", disabled=(cur_stage <= 0 or is_playing), key="btn_sig_prev"):
            st.session_state["signal_status"] = "PAUSED"
            st.session_state["signal_stage"] = max(0, cur_stage - 1)
            st.rerun(scope="fragment")

    with col_c2:
        if st.button("Next Step ⏭", width="stretch", disabled=(cur_stage >= 8 or is_playing), key="btn_sig_next"):
            st.session_state["signal_status"] = "PAUSED"
            st.session_state["signal_stage"] = min(8, cur_stage + 1)
            if st.session_state["signal_stage"] == 8:
                st.session_state["signal_status"] = "COMPLETED"
            st.rerun(scope="fragment")

    with col_c3:
        if st.button("▶ Run Full Sequence", width="stretch", disabled=is_playing, key="btn_sig_play"):
            if cur_stage >= 8:
                st.session_state["signal_stage"] = 0
            st.session_state["signal_status"] = "PLAYING"
            st.rerun(scope="fragment")

    with col_c4:
        if st.button("⏸ Pause Sequence", width="stretch", disabled=(not is_playing), key="btn_sig_pause"):
            st.session_state["signal_status"] = "PAUSED"
            st.rerun(scope="fragment")

    with col_c5:
        if st.button("↺ Reset Simulation", width="stretch", key="btn_sig_reset"):
            st.session_state["signal_stage"] = 0
            st.session_state["signal_status"] = "READY"
            st.rerun(scope="fragment")

    # -------------------------------------------------------------------------
    # 2. CONDUCTION PHASE SCRUBBER & STATUS ROW
    # -------------------------------------------------------------------------
    col_slider, col_status = st.columns([3.4, 1.4], gap="medium", vertical_alignment="center")
    with col_slider:
        scrub_val = st.slider(
            "Conduction Phase Scrubber (Stage 0 to 8):",
            min_value=0,
            max_value=8,
            value=cur_stage,
            step=1,
            key=f"sig_scrub_slider_{cur_stage}",
            help="Manually scrub through each phase of neural signal conduction."
        )
        if scrub_val != cur_stage:
            st.session_state["signal_stage"] = scrub_val
            st.session_state["signal_status"] = "PAUSED" if scrub_val < 8 else "COMPLETED"
            st.rerun(scope="fragment")

    with col_status:
        status_map = {
            "READY": ("#2563EB", "#EFF6FF", "● READY"),
            "PLAYING": ("#F59E0B", "#FEF3C7", "▶ PLAYING"),
            "PAUSED": ("#7C3AED", "#F3E8FF", "⏸ PAUSED"),
            "COMPLETED": ("#16A34A", "#DCFCE7", "✓ COMPLETED")
        }
        status_color, status_bg, status_label = status_map.get(cur_status, ("#64748B", "#EEF3F9", cur_status))
        st.markdown(
            f"""
            <div style="margin-top: 14px; padding: 10px 14px; background: {status_bg}; border: 1px solid {status_color}; border-radius: 8px; text-align: center;">
                <div style="font-size: 0.68rem; color: #64748B; text-transform: uppercase; font-weight: 700; letter-spacing: 0.05em;">Simulation Status</div>
                <div style="font-size: 1.02rem; font-weight: 800; color: {status_color}; margin-top: 2px;">{status_label}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # -------------------------------------------------------------------------
    # 3. VISUALIZATION AND BIOPHYSICAL TELEMETRY
    # -------------------------------------------------------------------------
    active_stage = st.session_state["signal_stage"]
    stage_title, stage_color, stage_desc = SIGNAL_STAGES_INFO[active_stage]

    col_sig_svg, col_sig_info = st.columns([1.35, 1.0], gap="large")

    with col_sig_svg:
        sig_svg = generate_signal_propagation_svg(stage=active_stage)
        render_svg_image(
            sig_svg,
            caption=f"Figure 1: Neural Signal Conduction Model — {stage_title}"
        )

    with col_sig_info:
        sig_card_html = f"""
        <div style="margin-bottom: 12px;">
            <span class="highlight-pill" style="background: #EFF6FF; color: {stage_color}; border: 1px solid {stage_color}; font-size: 0.8rem; font-weight: 700; padding: 3px 8px; border-radius: 6px;">
                PHASE {active_stage} OF 8
            </span>
            <h3 style="color: {stage_color}; margin: 8px 0 4px 0; font-size: 1.18rem; font-weight: 800;">
                {stage_title}
            </h3>
        </div>
        <div style="font-size: 0.92rem; color: #17243A; line-height: 1.6; margin-bottom: 14px;">
            {stage_desc}
        </div>
        """
        render_card(
            title="⚡ Biophysical Event Telemetry",
            content_html=sig_card_html,
            accent_color=stage_color,
            class_name="neuro-card"
        )

        # Signal Path Indicator
        render_html(
            """
            <div style="background: #EEF3F9; border: 1px solid #E2E8F0; border-radius: 8px; padding: 12px; margin-top: 10px;">
                <div style="font-size: 0.76rem; font-weight: 700; color: #64748B; text-transform: uppercase; margin-bottom: 8px;">
                    Sequential Conduction Pathway:
                </div>
                <div style="font-size: 0.84rem; color: #334155; line-height: 1.7;">
                    1. <b>Dendritic Input:</b> Chemical ligand binding ➔ Graded potentials<br>
                    2. <b>Soma Integration:</b> Passive RC cable summation<br>
                    3. <b>Axon Hillock:</b> Voltage gate threshold crossing (~ -55 mV)<br>
                    4. <b>Saltatory Axon:</b> High-speed myelin internode conduction<br>
                    5. <b>Nodes of Ranvier:</b> Periodic regenerative Nav boosting<br>
                    6. <b>Axon Terminals:</b> Voltage-dependent Ca2+ influx<br>
                    7. <b>Synaptic Exocytosis:</b> Neurotransmitter release into cleft<br>
                    8. <b>Postsynaptic Reset:</b> Sodium channel recovery & refractory state
                </div>
            </div>
            """
        )

    # -------------------------------------------------------------------------
    # 4. DETERMINISTIC PLAYBACK PROGRESSION HANDLER
    # -------------------------------------------------------------------------
    if st.session_state["signal_status"] == "PLAYING":
        if st.session_state["signal_stage"] < 8:
            time.sleep(0.7)
            st.session_state["signal_stage"] += 1
            st.rerun(scope="fragment")
        else:
            st.session_state["signal_status"] = "COMPLETED"
            st.rerun(scope="fragment")


def render_neuron_explorer():
    """Renders the Next-Generation Biological Neuron Explorer & Signal Lab."""
    render_page_header(
        title="Interactive Biological Neuron Explorer",
        subtitle=(
            "Explore the 9 morphological regions of a multipolar neuron, run the <b>8-Stage Live Signal Propagation</b> "
            "demonstration, and inspect the <b>Neural Digital Twin</b> state model."
        ),
        badge="Anatomy & Signal Conduction",
        breadcrumb="Virtual Neural Lab",
        status="READY"
    )

    tab_signal, tab_anatomy, tab_twin = st.tabs([
        "⚡ Live Signal Propagation Sequence",
        "🔬 Anatomical Region Inspector",
        "🤖 Neural Digital Twin Sandbox"
    ])

    # =========================================================================
    # TAB 1: SIGNATURE FEATURE — LIVE NEURAL SIGNAL PROPAGATION
    # =========================================================================
    with tab_signal:
        render_section_header("Live Electrochemical Signal Transmission Sequence", icon="⚡")
        st.markdown(
            "Observe the step-by-step transmission of an action potential from dendritic chemical reception "
            "through saltatory axonal conduction to synaptic vesicle exocytosis. Use the playback controls below to step through each phase."
        )
        render_signal_propagation_player()

    # =========================================================================
    # TAB 2: ANATOMICAL REGION INSPECTOR
    # =========================================================================
    with tab_anatomy:
        render_section_header("Morphological Anatomy & Structural Telemetry", icon="🔬")
        
        part_keys = list(NEURON_ANATOMY.keys())
        part_titles = [NEURON_ANATOMY[k]["title"] for k in part_keys]

        if "explorer_selected_key" not in st.session_state:
            st.session_state["explorer_selected_key"] = "dendrites"

        current_key = st.session_state["explorer_selected_key"]
        if current_key not in part_keys:
            current_key = part_keys[0]
            st.session_state["explorer_selected_key"] = current_key

        current_index = part_keys.index(current_key)

        col_anat_left, col_anat_right = st.columns([1.18, 1.0], gap="large")

        with col_anat_left:
            c_sel, c_pulse = st.columns([2.2, 1.2])
            with c_sel:
                selected_title = st.selectbox(
                    "Select Anatomical Region to Inspect:",
                    options=part_titles,
                    index=current_index,
                    key="anat_sel_box",
                    help="Select any of the 9 regions to illuminate on the illustration."
                )
                selected_key = next(k for k in part_keys if NEURON_ANATOMY[k]["title"] == selected_title)
                if selected_key != st.session_state["explorer_selected_key"]:
                    st.session_state["explorer_selected_key"] = selected_key
                    current_key = selected_key

            with c_pulse:
                show_pathway = st.toggle("Glow Effect", value=True, key="anat_pulse_toggle")

            # Quick nav buttons
            col_prev, col_nav_info, col_next = st.columns([1, 2, 1], vertical_alignment="center")
            cur_idx = part_keys.index(current_key)
            with col_prev:
                if st.button("◀ Prev Region", width="stretch", disabled=(cur_idx == 0), key="btn_prev_anat"):
                    st.session_state["explorer_selected_key"] = part_keys[cur_idx - 1]
                    st.rerun()
            with col_nav_info:
                nav_badge = f'<div style="text-align: center; font-size: 0.84rem; color: #64748B; font-weight: 600;">Region {cur_idx + 1} of {len(part_keys)}</div>'
                render_html(nav_badge)
            with col_next:
                if st.button("Next Region ▶", width="stretch", disabled=(cur_idx == len(part_keys) - 1), key="btn_next_anat"):
                    st.session_state["explorer_selected_key"] = part_keys[cur_idx + 1]
                    st.rerun()

            highlighted_svg = generate_interactive_neuron_svg(selected_part=current_key, show_pulse=show_pathway)
            render_svg_image(highlighted_svg, caption=f"Figure 2: Illuminating {NEURON_ANATOMY[current_key]['name']}.")

        with col_anat_right:
            part_info = get_anatomical_part_details(current_key)
            accent_color = part_info.get("color", "#2563EB")

            details_body = f"""
            <div style="margin-bottom: 14px;">
                <div style="font-weight: 700; font-size: 0.78rem; color: #64748B; text-transform: uppercase; letter-spacing: 0.04em;">
                    Biological Function
                </div>
                <div style="color: #17243A; font-size: 0.92rem; line-height: 1.55; margin-top: 4px;">
                    {safe_text(part_info['biological_function'])}
                </div>
            </div>

            <div style="margin-bottom: 14px;">
                <div style="font-weight: 700; font-size: 0.78rem; color: #64748B; text-transform: uppercase; letter-spacing: 0.04em;">
                    Role in Signal Transmission
                </div>
                <div style="color: #17243A; font-size: 0.92rem; line-height: 1.55; margin-top: 4px;">
                    {safe_text(part_info['transmission_role'])}
                </div>
            </div>

            <div style="background-color: #F8FAFC; padding: 12px 14px; border-radius: 8px; border: 1px solid #E2E8F0; border-left: 3px solid {accent_color};">
                <div style="font-weight: 700; font-size: 0.76rem; color: {accent_color}; text-transform: uppercase;">
                    Student-Friendly Analogy
                </div>
                <div style="color: #334155; font-size: 0.88rem; line-height: 1.5; margin-top: 3px;">
                    {safe_text(part_info['student_explanation'])}
                </div>
            </div>
            """

            render_card(
                title=f"🔬 Anatomical Telemetry: {part_info['title']}",
                content_html=details_body,
                accent_color=accent_color,
                badge=f"Region #{part_info['order']} of 9",
                class_name="neuro-card"
            )

            # Fast fact
            fact_body = f"""
            <div style="color: #17243A; font-size: 0.91rem; line-height: 1.55;">
                {safe_text(part_info.get('educational_fact', 'No educational fact available.'))}
            </div>
            """
            render_card(
                title="💡 Educational Fast Fact",
                content_html=fact_body,
                accent_color="#F59E0B",
                class_name="neuro-card neuro-card-firing"
            )

    # =========================================================================
    # TAB 3: SIGNATURE FEATURE — NEURAL DIGITAL TWIN SANDBOX
    # =========================================================================
    with tab_twin:
        render_section_header("Neural Digital Twin — Electrophysiological State Emulator", icon="🤖")
        st.markdown(
            "The **Neural Digital Twin** visually mirrors the instantaneous biophysical state of a neuron governed by "
            "the Leaky Integrate-and-Fire dynamical model. Select a state or adjust parameters to see the digital twin respond."
        )

        twin_state_choice = st.radio(
            "Select Digital Twin Biophysical State:",
            options=["Resting Equilibrium", "Receiving Input (Depolarizing)", "Approaching Threshold", "Action Potential Firing", "Refractory Recovery"],
            horizontal=True,
            index=3,
            key="twin_radio_state"
        )

        state_map = {
            "Resting Equilibrium": ("RESTING", -70.0, -55.0, 0.0, 0, "Membrane potential clamped at -70 mV baseline. Zero inward ionic drive."),
            "Receiving Input (Depolarizing)": ("RECEIVING_INPUT", -63.0, -55.0, 1.2, 0, "Continuous depolarizing current entering dendrites. Voltage charging passively."),
            "Approaching Threshold": ("APPROACHING_THRESHOLD", -56.5, -55.0, 2.0, 0, "Membrane potential within 1.5 mV of firing threshold. Voltage-gated Nav activation imminent."),
            "Action Potential Firing": ("FIRING", 30.0, -55.0, 2.8, 6, "Spike burst active! All-or-none spike emitted (+30 mV) via rapid Nav channel opening."),
            "Refractory Recovery": ("REFRACTORY_RECOVERY", -72.0, -55.0, 2.8, 6, "Absolute refractory window: Nav h-gates inactivated; lingering Kv conductance.")
        }

        s_code, s_vm, s_vth, s_inj, s_spikes, s_desc = state_map[twin_state_choice]

        twin_svg = generate_digital_twin_svg(
            state=s_code,
            v_m=s_vm,
            v_thresh=s_vth,
            v_rest=-70.0,
            i_inj=s_inj,
            spike_count=s_spikes
        )
        render_digital_twin_image(twin_svg, caption=f"Neural Digital Twin: {twin_state_choice}")

        color_code = "#D97706" if "FIRING" in s_code else ("#7C3AED" if "APPROACH" in s_code else ("#0284C7" if "INPUT" in s_code else ("#7C3AED" if "RECOV" in s_code else "#2563EB")))
        render_digital_twin_panel(
            state_name=twin_state_choice,
            color=color_code,
            v_m=s_vm,
            v_thresh=s_vth,
            i_inj=s_inj,
            spike_count=s_spikes,
            status_desc=s_desc
        )

        st.caption(
            "ℹ️ **Scientific Disclaimer:** The Neural Digital Twin is an in-silico educational model of a multipolar neuron, "
            "synthesized from numerical Leaky Integrate-and-Fire equations. It does not model a clinical patient's brain cell."
        )
