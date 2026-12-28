"""
NeuroBridge AI — Module 2: Action Potential Laboratory & Virtual Neural Electrophysiology
Features:
1. Real-Time Leaky Integrate-and-Fire (LIF) electrophysiological solver.
2. Central live action-potential graph showing the 7 biological phases (Resting, Depolarization, Threshold, Peak, Repolarization, Hyperpolarization/Reset, Refractory Recovery).
3. Dynamic Neuron Membrane Activity vector illustration synchronized with simulation state.
4. Comprehensive live telemetry panel, status badges, and boundary-safe progressive scrubber.
5. Parameter presets, CSV data export, Reset Defaults, and multi-run Comparative Experiment overlay.
6. Rigorous scientific interpretation distinguishing numerical calculations from educational theory.
"""

from typing import Optional, Dict, Any, List
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

from config.settings import DEFAULT_SIMULATION_PARAMS, PARAM_BOUNDS, SIMULATION_PRESETS, THEME_COLORS
from simulation.neuron_parameters import NeuronParameters, ParameterValidationError
from simulation.simulation_engine import simulate_lif, SimulationResult
from visualization.voltage_graph import create_voltage_trace_figure
from visualization.spike_graph import create_spike_raster_figure
from visualization.neuron_diagram import generate_membrane_activity_neuron_svg, render_svg_image
from utils.rendering import (
    render_page_header,
    render_section_header,
    render_card,
    render_callout,
    render_status_badge,
    render_html,
    safe_text
)


def render_action_potential_simulator():
    """Renders the Next-Generation Action Potential Laboratory interface."""
    render_page_header(
        title="Action Potential Laboratory",
        subtitle=(
            "Direct the in-silico electrophysiology of a biological neuron governed by the "
            "<b>Leaky Integrate-and-Fire (LIF)</b> differential equation: "
            "<code>τ_m · (dV/dt) = -(V - V_rest) + R_m · I_inj</code>. Observe all-or-none spike generation, "
            "threshold crossings, and refractory channel kinetics in real time."
        ),
        badge="LIF Electrophysiology",
        breadcrumb="Virtual Neural Lab",
        status="ACTIVE"
    )

    # =========================================================================
    # TWO-COLUMN WORKSPACE: LEFT = CONTROLS, RIGHT = VISUALIZATION & TELEMETRY
    # =========================================================================
    col_ctrl, col_viz = st.columns([1.05, 1.95], gap="large")

    # -------------------------------------------------------------------------
    # LEFT PANEL: SIMULATION PARAMETER & EXPERIMENT CONTROL PANEL
    # -------------------------------------------------------------------------
    with col_ctrl:
        render_section_header("Electrophysiology Controls", icon="🎛️")

        # Guided Educational Presets
        preset_names = list(SIMULATION_PRESETS.keys())
        preset_choice = st.selectbox(
            "Guided Demonstration Preset:",
            options=["Custom Configuration"] + preset_names,
            index=0,
            key="ap_preset_choice",
            help="Select a calibrated electrophysiological regime to auto-populate simulation parameters."
        )

        if st.session_state.get("ap_last_preset") != preset_choice:
            st.session_state["ap_last_preset"] = preset_choice
            if preset_choice != "Custom Configuration":
                active_preset = SIMULATION_PRESETS[preset_choice]
                st.session_state["ap_i_inj"] = float(active_preset.get("I_inj", DEFAULT_SIMULATION_PARAMS["I_inj"]))
                st.session_state["ap_r_m"] = float(active_preset.get("R_m", DEFAULT_SIMULATION_PARAMS["R_m"]))
                st.session_state["ap_tau_m"] = float(active_preset.get("tau_m", DEFAULT_SIMULATION_PARAMS["tau_m"]))
                st.session_state["ap_v_rest"] = float(active_preset.get("V_rest", DEFAULT_SIMULATION_PARAMS["V_rest"]))
                st.session_state["ap_v_thresh"] = float(active_preset.get("V_thresh", DEFAULT_SIMULATION_PARAMS["V_thresh"]))
                st.session_state["ap_v_reset"] = float(active_preset.get("V_reset", DEFAULT_SIMULATION_PARAMS["V_reset"]))
                st.session_state["ap_t_ref"] = float(active_preset.get("t_ref", DEFAULT_SIMULATION_PARAMS["t_ref"]))
                st.session_state["ap_duration"] = float(active_preset.get("duration", 150.0))

        if preset_choice != "Custom Configuration":
            active_preset = SIMULATION_PRESETS[preset_choice]
            st.info(f"**{preset_choice}:** {active_preset.get('description', '')}")
            default_p = active_preset
        else:
            default_p = DEFAULT_SIMULATION_PARAMS

        # 1. Stimulus & Passive Membrane Properties
        st.markdown("##### 🔌 Stimulus & Passive Membrane")
        i_inj = st.slider(
            "Injected Current I_inj (nA):",
            min_value=float(PARAM_BOUNDS["I_inj"]["min"]),
            max_value=float(PARAM_BOUNDS["I_inj"]["max"]),
            value=float(st.session_state.get("ap_i_inj", default_p.get("I_inj", 2.2))),
            step=float(PARAM_BOUNDS["I_inj"]["step"]),
            key="ap_i_inj",
            help="Sustained depolarizing intracellular current. Rheobase is typically ~1.5 nA."
        )
        r_m = st.slider(
            "Membrane Resistance R_m (MΩ):",
            min_value=float(PARAM_BOUNDS["R_m"]["min"]),
            max_value=float(PARAM_BOUNDS["R_m"]["max"]),
            value=float(st.session_state.get("ap_r_m", default_p.get("R_m", 10.0))),
            step=float(PARAM_BOUNDS["R_m"]["step"]),
            key="ap_r_m",
            help="Total transmembrane electrical resistance. Governs steady-state Ohm's Law deflection: ΔV = R_m · I_inj."
        )
        tau_m = st.slider(
            "Membrane Time Constant τ_m (ms):",
            min_value=float(PARAM_BOUNDS["tau_m"]["min"]),
            max_value=float(PARAM_BOUNDS["tau_m"]["max"]),
            value=float(st.session_state.get("ap_tau_m", default_p.get("tau_m", 20.0))),
            step=float(PARAM_BOUNDS["tau_m"]["step"]),
            key="ap_tau_m",
            help="RC membrane time constant (τ = R_m · C_m). Governs exponential passive charging rate."
        )

        # 2. Voltage Boundaries & Thresholds
        st.markdown("##### ⚡ Potential Boundaries")
        v_rest = st.slider(
            "Resting Potential V_rest (mV):",
            min_value=float(PARAM_BOUNDS["V_rest"]["min"]),
            max_value=float(PARAM_BOUNDS["V_rest"]["max"]),
            value=float(st.session_state.get("ap_v_rest", default_p.get("V_rest", -70.0))),
            step=float(PARAM_BOUNDS["V_rest"]["step"]),
            key="ap_v_rest",
            help="Resting electrochemical equilibrium potential maintained by Na+/K+ ATPase and leak channels."
        )
        v_thresh = st.slider(
            "Firing Threshold V_thresh (mV):",
            min_value=float(PARAM_BOUNDS["V_thresh"]["min"]),
            max_value=float(PARAM_BOUNDS["V_thresh"]["max"]),
            value=float(st.session_state.get("ap_v_thresh", default_p.get("V_thresh", -55.0))),
            step=float(PARAM_BOUNDS["V_thresh"]["step"]),
            key="ap_v_thresh",
            help="Critical depolarization threshold triggering regenerative Nav channel opening."
        )
        v_reset = st.slider(
            "Reset Potential V_reset (mV):",
            min_value=float(PARAM_BOUNDS["V_reset"]["min"]),
            max_value=float(PARAM_BOUNDS["V_reset"]["max"]),
            value=float(st.session_state.get("ap_v_reset", default_p.get("V_reset", -70.0))),
            step=float(PARAM_BOUNDS["V_reset"]["step"]),
            key="ap_v_reset",
            help="Post-spike hyperpolarization clamp level."
        )

        # 3. Refractory & Numerical Integration
        st.markdown("##### ⏱️ Refractory & Temporal Horizon")
        t_ref = st.slider(
            "Refractory Period t_ref (ms):",
            min_value=float(PARAM_BOUNDS["t_ref"]["min"]),
            max_value=float(PARAM_BOUNDS["t_ref"]["max"]),
            value=float(st.session_state.get("ap_t_ref", default_p.get("t_ref", 3.0))),
            step=float(PARAM_BOUNDS["t_ref"]["step"]),
            key="ap_t_ref",
            help="Absolute refractory window (voltage-gated Nav inactivation) enforcing firing rate ceiling."
        )
        duration = st.slider(
            "Simulation Epoch (ms):",
            min_value=float(PARAM_BOUNDS["duration"]["min"]),
            max_value=float(PARAM_BOUNDS["duration"]["max"]),
            value=float(st.session_state.get("ap_duration", default_p.get("duration", 150.0))),
            step=float(PARAM_BOUNDS["duration"]["step"]),
            key="ap_duration",
            help="Total temporal window for forward numerical integration."
        )
        dt = st.selectbox(
            "Integration Step dt (ms):",
            options=[0.05, 0.1, 0.2, 0.5],
            index=1,
            key="ap_dt",
            help="Forward Euler numerical discretization step. 0.1 ms provides optimal balance of stability and speed."
        )

        # Primary Trigger Buttons
        col_run_b, col_reset_b = st.columns(2, gap="small")
        with col_run_b:
            run_clicked = st.button("▶ Run Simulation", width="stretch")
        with col_reset_b:
            reset_clicked = st.button("↺ Reset Defaults", width="stretch")

        if reset_clicked:
            st.session_state["ap_preset_choice"] = "Custom Configuration"
            st.session_state["ap_last_preset"] = "Custom Configuration"
            st.session_state["ap_i_inj"] = DEFAULT_SIMULATION_PARAMS["I_inj"]
            st.session_state["ap_r_m"] = DEFAULT_SIMULATION_PARAMS["R_m"]
            st.session_state["ap_tau_m"] = DEFAULT_SIMULATION_PARAMS["tau_m"]
            st.session_state["ap_v_rest"] = DEFAULT_SIMULATION_PARAMS["V_rest"]
            st.session_state["ap_v_thresh"] = DEFAULT_SIMULATION_PARAMS["V_thresh"]
            st.session_state["ap_v_reset"] = DEFAULT_SIMULATION_PARAMS["V_reset"]
            st.session_state["ap_t_ref"] = DEFAULT_SIMULATION_PARAMS["t_ref"]
            st.session_state["ap_duration"] = 150.0
            st.session_state["ap_dt"] = 0.1
            st.session_state["latest_simulation"] = None
            st.rerun()

        # Compact Experiment Information Card
        render_card(
            title="📐 Mathematical Model Reference",
            accent_color="#2563EB",
            content_html="""
            <div style="font-size: 0.82rem; color: #334155; line-height: 1.6;">
                <b>LIF Differential Law:</b><br>
                <code>τ_m · (dV/dt) = -(V - V_rest) + R_m · I_inj</code><br><br>
                <b>Rheobase Current:</b><br>
                <code>I_rheo = (V_thresh - V_rest) / R_m</code><br><br>
                <b>Theoretical Frequency Ceiling:</b><br>
                <code>f_max = 1000 / t_ref (Hz)</code>
            </div>
            """,
            class_name="neuro-card"
        )

    # -------------------------------------------------------------------------
    # PARAMETER VALIDATION & SOLVER EXECUTION
    # -------------------------------------------------------------------------
    try:
        current_params = NeuronParameters(
            V_rest=float(v_rest),
            V_thresh=float(v_thresh),
            V_reset=float(v_reset),
            tau_m=float(tau_m),
            R_m=float(r_m),
            I_inj=float(i_inj),
            t_ref=float(t_ref),
            duration=float(duration),
            dt=float(dt)
        )
    except ParameterValidationError as e:
        with col_viz:
            st.error(f"❌ Electrophysiological Parameter Error: {e}")
        return

    # Execute simulation reactively if parameters changed or Run Simulation was clicked
    prev_sim = st.session_state.get("latest_simulation")
    params_changed = (prev_sim is None) or (prev_sim.parameters.to_dict() != current_params.to_dict())

    if run_clicked or params_changed:
        with st.spinner("Integrating membrane potential dynamics..."):
            sim_result = simulate_lif(params=current_params)
            st.session_state["latest_simulation"] = sim_result

        if run_clicked or prev_sim is None:
            if "simulation_history" not in st.session_state:
                st.session_state["simulation_history"] = []
            history_entry = {
                "name": f"Run #{len(st.session_state['simulation_history']) + 1} (I={i_inj:.1f}nA, t_ref={t_ref:.1f}ms)",
                "result": sim_result,
                "params": current_params,
                "spikes": sim_result.spike_count,
                "freq": round(sim_result.firing_rate_hz, 1),
                "peak_v": round(sim_result.peak_voltage_mv, 1)
            }
            st.session_state["simulation_history"].append(history_entry)
            if len(st.session_state["simulation_history"]) > 15:
                st.session_state["simulation_history"].pop(0)
    else:
        sim_result = prev_sim

    # -------------------------------------------------------------------------
    # RIGHT PANEL: VISUALIZATION, METRICS & EXPERIMENTAL ANALYSIS
    # -------------------------------------------------------------------------
    with col_viz:
        rheobase = current_params.rheobase_current
        is_supra = i_inj >= rheobase
        has_spikes = sim_result.spike_detected

        # Header Status Strip
        status_label = "SPIKE DETECTED (SUPRATHRESHOLD)" if has_spikes else "SUBTHRESHOLD (PASSIVE CHARGING)"
        status_color = "#10B981" if has_spikes else "#FFB547"

        st.markdown(
            f"""
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; padding: 10px 16px; background: #FFFFFF; border-radius: 10px; border: 1px solid #E2E8F0; box-shadow: 0 1px 3px rgba(0,0,0,0.03);">
                <span style="font-weight: 700; font-size: 0.85rem; color: #64748B; letter-spacing: 0.04em;">SIMULATION REGIME:</span>
                <div>{render_status_badge(status_label)}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # ---------------------------------------------------------------------
        # 1. LIVE EXPERIMENT METRICS PANEL (8 KPI CARDS)
        # ---------------------------------------------------------------------
        col_m1, col_m2, col_m3, col_m4 = st.columns(4)
        with col_m1:
            st.metric(
                label="Spike Count",
                value=f"{sim_result.spike_count}",
                delta=f"Rheobase: {rheobase:.2f} nA",
                delta_color="normal" if is_supra else "inverse"
            )
        with col_m2:
            st.metric(
                label="Firing Frequency",
                value=f"{sim_result.firing_rate_hz:.1f} Hz",
                delta=f"Max Ceiling: {current_params.max_theoretical_frequency:.0f} Hz"
            )
        with col_m3:
            st.metric(
                label="Peak Potential",
                value=f"{sim_result.peak_voltage_mv:.1f} mV",
                delta=f"V_rest: {current_params.V_rest:.0f} mV"
            )
        with col_m4:
            t_peak_disp = f"{sim_result.time_to_peak_ms:.1f} ms" if sim_result.time_to_peak_ms is not None else "N/A"
            st.metric(
                label="Time to Peak",
                value=t_peak_disp,
                delta=f"dt: {current_params.dt:.2f} ms"
            )

        col_m5, col_m6, col_m7, col_m8 = st.columns(4)
        with col_m5:
            st.metric(
                label="Resting Potential",
                value=f"{current_params.V_rest:.1f} mV"
            )
        with col_m6:
            st.metric(
                label="Mean Membrane V_m",
                value=f"{sim_result.mean_voltage_mv:.1f} mV"
            )
        with col_m7:
            st.metric(
                label="Mean ISI",
                value=f"{sim_result.mean_isi_ms:.2f} ms" if sim_result.mean_isi_ms > 0 else "N/A",
                delta=f"t_ref: {current_params.t_ref:.1f} ms"
            )
        with col_m8:
            st.metric(
                label="Epoch Duration",
                value=f"{current_params.duration:.0f} ms",
                delta=f"Steps: {len(sim_result.time)}"
            )

        # ---------------------------------------------------------------------
        # 2. PROGRESSIVE SIMULATION TIME SCRUBBER & INSTANTANEOUS STATE
        # ---------------------------------------------------------------------
        st.markdown("---")
        render_section_header("Progressive Waveform Trajectory & Instantaneous Scrubber", icon="⏱️")

        scrub_t = st.slider(
            "Playback Time Cursor (ms):",
            min_value=0.0,
            max_value=float(current_params.duration),
            value=float(min(current_params.duration / 2.0, current_params.duration)),
            step=float(current_params.dt),
            key="ap_time_scrubber_slider",
            help="Scrub through the simulation time-series to inspect the instantaneous membrane potential and biological phase."
        )

        # Boundary-safe lookup into simulation arrays
        if len(sim_result.time) == 0:
            idx = 0
            inst_v = current_params.V_rest
            inst_is_spike = False
            inst_is_refractory = False
        else:
            idx = int(np.clip(round(scrub_t / current_params.dt), 0, len(sim_result.time) - 1))
            inst_v = float(sim_result.voltage[idx])
            inst_is_spike = bool(sim_result.is_spike[idx])
            inst_is_refractory = bool(sim_result.is_refractory[idx])

        # Scientific Biological Phase Classification
        if inst_is_spike:
            phase_label = "⚡ ACTION POTENTIAL (SPIKE PEAK +30 mV)"
            phase_color = "#D97706"
        elif inst_is_refractory:
            phase_label = "⏳ ABSOLUTE REFRACTORY RECOVERY (Nav INACTIVATED)"
            phase_color = "#7C3AED"
        elif inst_v >= current_params.V_thresh - 2.5:
            phase_label = "🔥 CRITICAL DEPOLARIZATION (CROSSING THRESHOLD)"
            phase_color = "#D97706"
        elif inst_v > current_params.V_rest + 1.0:
            phase_label = "📈 PASSIVE RC CHARGING DEPOLARIZATION"
            phase_color = "#0284C7"
        else:
            phase_label = "⚪ RESTING EQUILIBRIUM (-70 mV)"
            phase_color = "#2563EB"

        # Instantaneous Telemetry Ribbon
        st.markdown(
            f"""
            <div style="display: flex; flex-wrap: wrap; gap: 14px; align-items: center; justify-content: space-between; padding: 12px 18px; background: #FFFFFF; border-radius: 10px; border: 1px solid #E2E8F0; box-shadow: 0 1px 3px rgba(0,0,0,0.03); margin-bottom: 14px;">
                <div>
                    <span style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 700;">Cursor Time:</span>
                    <b style="color: #17243A; font-size: 0.98rem; margin-left: 6px;">{scrub_t:.2f} ms</b>
                </div>
                <div>
                    <span style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 700;">Instantaneous V_m:</span>
                    <b style="color: {phase_color}; font-size: 1.08rem; margin-left: 6px;">{inst_v:.2f} mV</b>
                </div>
                <div>
                    <span style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 700;">Biological Phase:</span>
                    <b style="color: {phase_color}; font-size: 0.88rem; margin-left: 6px;">{phase_label}</b>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # ---------------------------------------------------------------------
        # 3. NEURON MEMBRANE ACTIVITY VECTOR ILLUSTRATION
        # ---------------------------------------------------------------------
        neuron_svg = generate_membrane_activity_neuron_svg(
            voltage=inst_v,
            is_spike=inst_is_spike,
            is_refractory=inst_is_refractory,
            time_ms=scrub_t,
            v_thresh=current_params.V_thresh,
            v_rest=current_params.V_rest,
            i_inj=current_params.I_inj
        )
        render_svg_image(
            neuron_svg,
            caption="Figure 1: Multipolar Biological Neuron — Instantaneous Membrane Activity State"
        )

        # ---------------------------------------------------------------------
        # 4. CENTRAL LIVE ACTION POTENTIAL GRAPH WITH 7 BIOLOGICAL PHASES
        # ---------------------------------------------------------------------
        col_fig_opts1, col_fig_opts2 = st.columns([2, 1])
        with col_fig_opts1:
            show_phase_ann = st.checkbox("Show 7 Biological Phase Annotations on Waveform", value=True)
        with col_fig_opts2:
            show_ref_zones = st.checkbox("Highlight Refractory Zones", value=True)

        fig_voltage = create_voltage_trace_figure(
            sim_result,
            show_spikes=True,
            show_threshold=True,
            show_rest=True,
            show_refractory_zones=show_ref_zones,
            time_cursor=scrub_t,
            title=f"Membrane Potential Waveform V_m(t) — Cursor at {scrub_t:.1f} ms",
            annotate_phases=show_phase_ann
        )
        st.plotly_chart(fig_voltage, width="stretch")

        # Spike Raster Plot
        fig_raster = create_spike_raster_figure(sim_result)
        st.plotly_chart(fig_raster, width="stretch")

        # ---------------------------------------------------------------------
        # 5. INNOVATIVE EXPERIMENT CONTROLS: CSV EXPORT & COMPARATIVE OVERLAY
        # ---------------------------------------------------------------------
        col_exp1, col_exp2 = st.columns(2, gap="medium", vertical_alignment="center")
        with col_exp1:
            csv_str = sim_result.to_dataframe().to_csv(index=False)
            st.download_button(
                label="📥 Download Numerical Traces (CSV)",
                data=csv_str,
                file_name=f"neurobridge_lif_simulation_{current_params.duration:.0f}ms.csv",
                mime="text/csv",
                width="stretch"
            )

        with col_exp2:
            st.caption(
                f"Data export includes {len(sim_result.time)} timesteps (`time_ms`, `voltage_mv`, `is_spike`, `is_refractory`, `effective_threshold_mv`, `input_current_na`)."
            )

        # Comparative Experiments Expander
        history = st.session_state.get("simulation_history", [])
        if len(history) >= 2:
            with st.expander("⚖️ Compare Experiments (Multi-Run Comparative Overlay)"):
                st.markdown("Compare the active simulation with a previous run stored in this session:")
                prev_options = [h["name"] for h in history[:-1]]
                selected_prev_name = st.selectbox("Select Benchmark Run to Compare:", options=prev_options, index=len(prev_options) - 1)
                
                selected_prev = next((h for h in history if h["name"] == selected_prev_name), None)
                if selected_prev:
                    res_prev: SimulationResult = selected_prev["result"]
                    
                    # Side-by-Side Comparison Metrics
                    col_cmp1, col_cmp2, col_cmp3 = st.columns(3)
                    with col_cmp1:
                        spk_diff = sim_result.spike_count - res_prev.spike_count
                        st.metric("Δ Spike Count", f"{sim_result.spike_count} vs {res_prev.spike_count}", delta=f"{spk_diff:+d} spikes")
                    with col_cmp2:
                        freq_diff = sim_result.firing_rate_hz - res_prev.firing_rate_hz
                        st.metric("Δ Firing Rate", f"{sim_result.firing_rate_hz:.1f} vs {res_prev.firing_rate_hz:.1f} Hz", delta=f"{freq_diff:+.1f} Hz")
                    with col_cmp3:
                        v_diff = sim_result.peak_voltage_mv - res_prev.peak_voltage_mv
                        st.metric("Δ Peak Voltage", f"{sim_result.peak_voltage_mv:.1f} vs {res_prev.peak_voltage_mv:.1f} mV", delta=f"{v_diff:+.1f} mV")

                    # Overlay Plotly Figure
                    fig_overlay = go.Figure()
                    fig_overlay.add_trace(go.Scatter(
                        x=sim_result.time, y=sim_result.voltage,
                        mode="lines", name="Current Active Run",
                        line=dict(color=THEME_COLORS["primary"], width=2.2)
                    ))
                    fig_overlay.add_trace(go.Scatter(
                        x=res_prev.time, y=res_prev.voltage,
                        mode="lines", name=f"Benchmark: {selected_prev_name}",
                        line=dict(color=THEME_COLORS["violet"], width=2.0, dash="dot")
                    ))
                    fig_overlay.update_layout(
                        title=dict(text="Comparative Voltage Waveform Overlay", font=dict(color=THEME_COLORS["text_main"], size=14)),
                        xaxis=dict(title="Time (ms)", gridcolor=THEME_COLORS["grid_color"], tickfont=dict(color=THEME_COLORS["text_muted"])),
                        yaxis=dict(title="Membrane Potential (mV)", gridcolor=THEME_COLORS["grid_color"], tickfont=dict(color=THEME_COLORS["text_muted"])),
                        plot_bgcolor="#FFFFFF",
                        paper_bgcolor="#FFFFFF",
                        legend=dict(font=dict(color=THEME_COLORS["text_main"], size=11)),
                        height=350
                    )
                    st.plotly_chart(fig_overlay, width="stretch")

        # ---------------------------------------------------------------------
        # 6. EXPERIMENT INTERPRETATION: OBSERVATIONS VS BIOPHYSICAL THEORY
        # ---------------------------------------------------------------------
        st.markdown("---")
        render_section_header("Scientific Experiment Interpretation", icon="🔬")

        col_obs1, col_obs2 = st.columns(2, gap="medium")

        with col_obs1:
            if sim_result.spike_count == 0:
                obs_html = f"""
                <div style="font-size: 0.88rem; color: #334155; line-height: 1.65;">
                    <b style="color: #F59E0B;">1. Spike Detection:</b> None (Subthreshold Passive Regime)<br>
                    <b style="color: #17243A;">2. Peak Membrane Voltage:</b> {sim_result.peak_voltage_mv:.2f} mV<br>
                    <b style="color: #17243A;">3. Injected vs Rheobase:</b> I_inj ({i_inj:.2f} nA) &lt; I_rheo ({rheobase:.2f} nA)<br>
                    <b style="color: #17243A;">4. Asymptotic Potential:</b> V_inf = {current_params.asymptotic_potential:.2f} mV<br>
                    <b style="color: #17243A;">5. Observed Phases:</b> Resting Equilibrium → Passive Depolarizing Charging → Steady-State Asymptote.
                </div>
                """
            else:
                obs_html = f"""
                <div style="font-size: 0.88rem; color: #334155; line-height: 1.65;">
                    <b style="color: #16A34A;">1. Spike Detection:</b> Confirmed ({sim_result.spike_count} Spikes)<br>
                    <b style="color: #17243A;">2. Peak Voltage:</b> {sim_result.peak_voltage_mv:.1f} mV (+30 mV Action Potential Peak)<br>
                    <b style="color: #17243A;">3. Sustained Firing Frequency:</b> {sim_result.firing_rate_hz:.1f} Hz (Mean ISI: {sim_result.mean_isi_ms:.2f} ms)<br>
                    <b style="color: #17243A;">4. Theoretical Ceiling:</b> {current_params.max_theoretical_frequency:.0f} Hz (Enforced by t_ref = {current_params.t_ref:.1f} ms)<br>
                    <b style="color: #17243A;">5. Observed Phases:</b> Resting → Depolarization → Threshold Crossing → Peak Spike → Repolarization / Reset → Refractory Clamp.
                </div>
                """
            render_card(
                title="📊 Calculated Numerical Observations",
                accent_color="#2563EB",
                content_html=obs_html,
                class_name="neuro-card"
            )

        with col_obs2:
            if sim_result.spike_count == 0:
                theory_html = f"""
                <div style="font-size: 0.88rem; color: #334155; line-height: 1.65;">
                    The steady-state Ohm's Law potential deflection <code>ΔV = R_m · I_inj = {r_m * i_inj:.1f} mV</code> is insufficient 
                    to overcome the resting threshold barrier of <code>ΔV_crit = V_thresh - V_rest = {v_thresh - v_rest:.1f} mV</code>. 
                    Consequently, voltage-gated Nav channels never activate, and no all-or-none action potential can be triggered. 
                    The membrane behaves purely as a leaky passive capacitor.
                </div>
                """
            else:
                theory_html = f"""
                <div style="font-size: 0.88rem; color: #334155; line-height: 1.65;">
                    The sustained inward depolarizing current exceeds the rheobase barrier by <code>{i_inj - rheobase:.2f} nA</code>. 
                    Upon crossing the -55 mV threshold, rapid sodium influx depolarizes the membrane to the +30 mV overshoot peak. 
                    Following each spike, absolute refractory clamping to <code>{current_params.V_reset:.1f} mV</code> mimics the physical 
                    inactivation of Nav channels by the globular peptide ball-and-chain mechanism.
                </div>
                """
            render_card(
                title="🧠 Educational Biophysical Explanation",
                accent_color="#7C3AED",
                content_html=theory_html,
                class_name="neuro-card"
            )

        st.caption(
            "ℹ️ **Scientific Limitation Notice:** The Leaky Integrate-and-Fire model is a hybrid point-neuron differential equation. "
            "It captures subthreshold RC integration and threshold firing thresholds with exact analytical consistency, "
            "while abstracting away continuous multi-variable Hodgkin-Huxley conductance gate kinetics (m, h, n variables)."
        )
