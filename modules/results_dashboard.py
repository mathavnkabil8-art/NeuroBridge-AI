"""
NeuroBridge AI — Module 6: Advanced Results & Analytics Dashboard
Aggregates session telemetry, displays multi-chart electrophysiological trajectories,
provides historical comparison tools, formatted experiment history tables, and CSV exports.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime

from simulation.simulation_engine import SimulationResult, simulate_lif
from simulation.neuron_parameters import NeuronParameters
from visualization.voltage_graph import create_voltage_trace_figure
from visualization.spike_graph import create_spike_raster_figure, create_refractory_comparison_figure
from utils.rendering import (
    render_page_header,
    render_section_header,
    render_card,
    render_html,
    render_status_badge,
    safe_text
)


def render_results_dashboard():
    """Renders the Advanced Results & Analytics Dashboard."""
    render_page_header(
        title="Simulation Results & Analytics Dashboard",
        subtitle=(
            "Review session-wide electrophysiological telemetry, inspect time-series waveforms, "
            "compare historical simulation scenarios side by side, and export verified CSV research datasets."
        ),
        badge="Analytics & Telemetry",
        breadcrumb="Virtual Neural Lab",
        status="ACTIVE"
    )

    # 1. Retrieve simulation history and active simulation from session state
    history = st.session_state.get("simulation_history", [])
    active_result: SimulationResult = st.session_state.get("latest_simulation")

    if not history and active_result is None:
        st.info(
            "👋 **No simulations have been executed yet during this session.**  \n\n"
            "Please navigate to **Action Potential Lab**, **Refractory Period Lab**, or **Neuro Experiment Studio** "
            "in the sidebar to run a simulation. The analytics dashboard will then automatically populate with genuine numerical data.",
            icon="ℹ️"
        )
        return

    # Session-wide aggregate metrics
    total_runs = len(history) if history else 1
    total_spikes_session = sum(h.get("spikes", 0) for h in history) if history else (active_result.spike_count if active_result else 0)
    avg_freq_session = np.mean([h.get("freq", 0) for h in history]) if history else (active_result.firing_rate_hz if active_result else 0.0)

    # 2. Executive Session Telemetry Bar
    render_section_header("Session Executive Analytics", icon="📊")
    col_s1, col_s2, col_s3, col_s4 = st.columns(4)

    with col_s1:
        st.metric(
            label="Total Simulations Run",
            value=f"{total_runs}",
            delta="Active Session"
        )
    with col_s2:
        st.metric(
            label="Total Spikes Generated",
            value=f"{total_spikes_session}",
            delta="Cumulative"
        )
    with col_s3:
        st.metric(
            label="Avg Firing Frequency",
            value=f"{avg_freq_session:.1f} Hz",
            delta="Across All Runs"
        )
    with col_s4:
        last_spikes = history[-1].get("spikes", 0) if history else active_result.spike_count
        status_txt = "Spikes Detected" if last_spikes > 0 else "Subthreshold"
        st.metric(
            label="Latest Run Status",
            value=status_txt,
            delta="Completed"
        )

    st.markdown("---")

    # 3. Session History Toolbar & Clear Confirmation
    col_hist_select, col_hist_clear = st.columns([3, 1], vertical_alignment="bottom")

    with col_hist_select:
        if history:
            history_labels = [
                f"Run #{i+1}: {h['name']} ({h.get('spikes', 0)} spikes, {h.get('freq', 0)} Hz)"
                for i, h in enumerate(history)
            ]
            selected_run_idx = st.selectbox(
                "Select Simulation Run to Inspect:",
                options=list(range(len(history))),
                format_func=lambda i: history_labels[i],
                index=len(history) - 1,
                help="Switch between different simulation runs executed during your current browser session."
            )
            sim_result = history[selected_run_idx]["result"]
            run_name = history[selected_run_idx]["name"]
        else:
            sim_result = active_result
            run_name = "Default Reference Run"

    with col_hist_clear:
        if st.button("🗑️ Clear Session History", width="stretch", key="btn_req_clear"):
            st.session_state["confirm_clear_history"] = True

    if st.session_state.get("confirm_clear_history", False):
        st.warning("⚠️ **Confirm Session Reset:** Are you sure you want to clear all simulation runs and reset session telemetry?")
        col_c_yes, col_c_no, _ = st.columns([1, 1, 3], gap="small")
        with col_c_yes:
            if st.button("✓ Confirm Clear", key="btn_confirm_clear", width="stretch"):
                st.session_state["simulation_history"] = []
                st.session_state["latest_simulation"] = None
                st.session_state["confirm_clear_history"] = False
                st.rerun()
        with col_c_no:
            if st.button("✕ Cancel", key="btn_cancel_clear", width="stretch", type="secondary"):
                st.session_state["confirm_clear_history"] = False
                st.rerun()

    params = sim_result.parameters
    df_export = sim_result.to_dataframe()

    # 4. Waveform Trajectory & Spike Raster
    render_section_header(f"Membrane Voltage Trajectory: {run_name}", icon="📈")
    fig_v = create_voltage_trace_figure(sim_result, title=f"Voltage Dynamics: {run_name}")
    st.plotly_chart(fig_v, width="stretch")

    fig_r = create_spike_raster_figure(sim_result)
    st.plotly_chart(fig_r, width="stretch")

    # 5. Simulation Parameter Configuration Summary
    render_section_header("Active Simulation Parameters", icon="⚙️")
    col_p1, col_p2 = st.columns(2, gap="large")

    with col_p1:
        st.markdown(
            f"""
            | Parameter | Symbol | Configured Value | Unit |
            | :--- | :--- | :--- | :--- |
            | **Resting Potential** | $V_{{\\text{{rest}}}}$ | `{params.V_rest:.1f}` | mV |
            | **Firing Threshold** | $V_{{\\text{{thresh}}}}$ | `{params.V_thresh:.1f}` | mV |
            | **Reset Potential** | $V_{{\\text{{reset}}}}$ | `{params.V_reset:.1f}` | mV |
            | **Membrane Resistance** | $R_m$ | `{params.R_m:.1f}` | MΩ |
            | **Time Constant** | $\\tau_m$ | `{params.tau_m:.1f}` | ms |
            """
        )

    with col_p2:
        st.markdown(
            f"""
            | Parameter | Symbol | Configured Value | Unit |
            | :--- | :--- | :--- | :--- |
            | **Injected Current** | $I_{{\\text{{inj}}}}$ | `{params.I_inj:.2f}` | nA |
            | **Refractory Period** | $t_{{\\text{{ref}}}}$ | `{params.t_ref:.1f}` | ms |
            | **Simulation Duration** | $T$ | `{params.duration:.1f}` | ms |
            | **Integration Step** | $dt$ | `{params.dt}` | ms |
            | **Rheobase Current** | $I_{{\\text{{rheo}}}}$ | `{params.rheobase_current:.2f}` | nA |
            """
        )

    # 6. Session History Table & Firing-Rate / Spike-Count Chart
    if history:
        st.markdown("---")
        render_section_header("Session Experiment History & Firing Summary", icon="📋")
        history_rows = []
        run_labels = []
        run_freqs = []
        run_spikes = []
        for i, h in enumerate(history):
            p = h["result"].parameters
            run_labels.append(f"Run #{i+1}")
            run_freqs.append(float(h.get("freq", 0.0)))
            run_spikes.append(int(h.get("spikes", 0)))
            history_rows.append({
                "Run #": i + 1,
                "Run Name": h["name"],
                "Injected I (nA)": f"{p.I_inj:.2f}",
                "V_thresh (mV)": f"{p.V_thresh:.1f}",
                "t_ref (ms)": f"{p.t_ref:.1f}",
                "Total Spikes": h.get("spikes", 0),
                "Firing Rate (Hz)": f"{h.get('freq', 0):.1f}"
            })

        col_chart1, col_chart2 = st.columns(2, gap="medium")
        with col_chart1:
            fig_freq_bar = go.Figure(go.Bar(
                x=run_labels, y=run_freqs,
                marker_color="#2563EB",
                text=[f"{f:.1f} Hz" for f in run_freqs],
                textposition="auto"
            ))
            fig_freq_bar.update_layout(
                title=dict(text="Firing Rate Across Session Runs (Hz)", font=dict(color="#17243A", size=14)),
                xaxis=dict(title="Simulation Run", gridcolor="#E2E8F0", tickfont=dict(color="#64748B")),
                yaxis=dict(title="Firing Frequency (Hz)", gridcolor="#E2E8F0", tickfont=dict(color="#64748B")),
                plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF", height=300,
                margin=dict(l=45, r=20, t=45, b=40)
            )
            st.plotly_chart(fig_freq_bar, width="stretch")

        with col_chart2:
            fig_spk_bar = go.Figure(go.Bar(
                x=run_labels, y=run_spikes,
                marker_color="#0EA5E9",
                text=[f"{s}" for s in run_spikes],
                textposition="auto"
            ))
            fig_spk_bar.update_layout(
                title=dict(text="Action Potentials Generated per Run", font=dict(color="#17243A", size=14)),
                xaxis=dict(title="Simulation Run", gridcolor="#E2E8F0", tickfont=dict(color="#64748B")),
                yaxis=dict(title="Action Potential Count", gridcolor="#E2E8F0", tickfont=dict(color="#64748B")),
                plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF", height=300,
                margin=dict(l=45, r=20, t=45, b=40)
            )
            st.plotly_chart(fig_spk_bar, width="stretch")

        st.dataframe(pd.DataFrame(history_rows), width="stretch")

    # 7. Scenario Comparison Section (If >= 2 runs exist in history)
    if len(history) >= 2:
        st.markdown("---")
        render_section_header("Historical Scenario Comparison", icon="⚖️")
        st.markdown("Select two distinct runs from your current session history to perform a side-by-side comparative inspection:")
        
        c_sc1, c_sc2 = st.columns(2)
        with c_sc1:
            idx_a = st.selectbox("Scenario A:", range(len(history)), format_func=lambda i: history_labels[i], index=0, key="cmp_a")
        with c_sc2:
            idx_b = st.selectbox("Scenario B:", range(len(history)), format_func=lambda i: history_labels[i], index=len(history)-1, key="cmp_b")

        res_a = history[idx_a]["result"]
        res_b = history[idx_b]["result"]

        fig_compare = create_refractory_comparison_figure(
            res_a, res_b,
            label_a=history[idx_a]["name"],
            label_b=history[idx_b]["name"]
        )
        st.plotly_chart(fig_compare, width="stretch")

    st.markdown("---")

    # 8. Verified CSV Dataset Export Section
    render_section_header("Export Verified Time-Series Dataset (CSV)", icon="💾")
    st.markdown(
        f"Download authentic time-series numerical data directly calculated by the forward Euler solver. "
        f"Contains **{len(df_export):,} discrete time steps**."
    )

    csv_data = df_export.to_csv(index=False).encode("utf-8")
    timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"neurobridge_simulation_{timestamp_str}.csv"

    col_btn_dl, col_preview_dl = st.columns([1.2, 2.8], gap="medium", vertical_alignment="center")
    with col_btn_dl:
        st.download_button(
            label="📥 Download CSV Dataset",
            data=csv_data,
            file_name=filename,
            mime="text/csv",
            width="stretch"
        )
        st.caption("Fields: `time_ms`, `voltage_mv`, `is_spike`, `is_refractory`, `effective_threshold_mv`, `input_current_na`.")

    with col_preview_dl:
        with st.expander("👁️ Preview First 8 Discretized Steps", expanded=False):
            st.dataframe(df_export.head(8), width="stretch")
