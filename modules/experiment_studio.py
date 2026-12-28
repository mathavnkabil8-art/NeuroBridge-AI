"""
NeuroBridge AI — Module 5: Neuro Experiment Studio
Interactive Mission-Based Virtual Laboratory:
- Mission 01: Threshold Discovery (Rheobase Identification)
- Mission 02: Recovery Challenge (Refractory Period Ceilings)
- Mission 03: Signal Strength Investigation (f-I Frequency Scaling Curve)
- Mission 04: Bio-AI Comparison (Dynamical Trajectory vs Static Rate-Code)
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

from config.settings import THEME_COLORS
from simulation.neuron_parameters import NeuronParameters
from simulation.simulation_engine import simulate_lif, compare_refractory_scenarios
from simulation.artificial_model import ArtificialNeuron
from visualization.voltage_graph import create_voltage_trace_figure
from visualization.spike_graph import create_refractory_comparison_figure
from visualization.comparison_graph import create_activation_function_figure
from utils.rendering import (
    render_page_header,
    render_section_header,
    render_card,
    render_callout,
    render_html,
    render_status_badge,
    safe_text
)


def render_experiment_studio():
    """Renders the mission-based Neuro Experiment Studio."""
    render_page_header(
        title="Neuro Experiment Studio",
        subtitle=(
            "An interactive, hypothesis-driven virtual laboratory. "
            "Formulate scientific hypotheses, execute controlled in-silico experiments, "
            "inspect live electrophysiological waveforms, and verify core neurobiological principles."
        ),
        badge="Mission-Based Labs",
        breadcrumb="Virtual Neural Lab",
        status="ACTIVE"
    )

    # Initialize mission progress tracker in session state
    if "missions_completed" not in st.session_state:
        st.session_state["missions_completed"] = {
            "exp1": False,
            "exp2": False,
            "exp3": False,
            "exp4": False
        }
    if "missions_executed" not in st.session_state:
        st.session_state["missions_executed"] = {
            "exp1": False,
            "exp2": False,
            "exp3": False,
            "exp4": False
        }

    # Mission Progress HUD
    completed_count = sum(1 for v in st.session_state["missions_completed"].values() if v)
    progress_pct = int((completed_count / 4.0) * 100)

    st.markdown(
        f"""
        <div style="background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 12px; padding: 14px 18px; margin-bottom: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.03);">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                <span style="font-size: 0.82rem; font-weight: 700; color: #64748B; text-transform: uppercase; letter-spacing: 0.05em;">
                    ACADEMIC MISSION COMPLETION TRACKER
                </span>
                <span style="font-size: 0.88rem; font-weight: 800; color: #2563EB;">
                    {completed_count} OF 4 MISSIONS VERIFIED ({progress_pct}%)
                </span>
            </div>
            <div style="background: #EEF3F9; height: 8px; border-radius: 4px; overflow: hidden; border: 1px solid #E2E8F0;">
                <div style="background: linear-gradient(90deg, #2563EB 0%, #06B6D4 100%); width: {progress_pct}%; height: 100%; transition: width 0.4s ease;"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    exp_tabs = st.tabs([
        "🔬 Mission 01: Threshold Discovery",
        "⏱️ Mission 02: Recovery Challenge",
        "📈 Mission 03: Signal Strength (f-I Curve)",
        "🌉 Mission 04: Bio-AI Comparison"
    ])

    # =========================================================================
    # MISSION 01: THRESHOLD DISCOVERY (RHEOBASE IDENTIFICATION)
    # =========================================================================
    with exp_tabs[0]:
        render_section_header("MISSION 01 — Threshold Discovery & Rheobase Identification", icon="🔬")

        render_card(
            title="Scientific Question & Objective",
            accent_color="#2563EB",
            content_html="""
            <b>Scientific Question:</b> What exact continuous depolarizing current is required to transition 
            a biological membrane from passive subthreshold charging to all-or-none action potential generation?<br>
            <b>Target Principle:</b> Rheobase Current: <code>I_rheo = (V_thresh - V_rest) / R_m = (-55 - (-70)) / 10 = 1.50 nA</code>.
            """,
            class_name="neuro-card neuro-card-blue"
        )

        col_proc1, col_param1 = st.columns([1.5, 1.0], gap="medium")
        with col_proc1:
            st.markdown(
                """
                **Experimental Procedure:**
                1. Observe standard membrane parameters: $V_{\\text{rest}} = -70$ mV, $V_{\\text{thresh}} = -55$ mV, $R_m = 10\\text{ M}\\Omega$.
                2. Test with a subthreshold stimulus ($I_{\\text{inj}} < 1.5$ nA) to observe passive exponential charging.
                3. Increase the current drive to $\\ge 1.5$ nA and click **Run Experiment**.
                4. Verify that spike generation only commences once $I_{\\text{inj}} \\ge I_{\\text{rheo}}$.
                """
            )
        with col_param1:
            render_card(
                title="",
                accent_color="#64748B",
                content_html="""
                <div style="font-size: 0.76rem; color: #64748B; text-transform: uppercase; font-weight: 700;">Standard Initial Parameters</div>
                <div style="font-size: 0.85rem; color: #17243A; margin-top: 4px; line-height: 1.55;">
                    • V_rest: <b>-70.0 mV</b><br>
                    • V_thresh: <b>-55.0 mV</b><br>
                    • R_m: <b>10.0 MΩ</b><br>
                    • Analytical Rheobase: <b>1.50 nA</b>
                </div>
                """
            )

        col_sl1, col_b1a, col_b1b = st.columns([2.0, 1.0, 1.0], vertical_alignment="bottom")
        with col_sl1:
            exp1_i = st.slider("Injected Current I_inj (nA):", 0.5, 3.5, 1.2, 0.1, key="exp1_current")
        with col_b1a:
            run_exp1 = st.button("▶ Run Mission 01", key="btn_exp1_run", width="stretch")
        with col_b1b:
            reset_exp1 = st.button("↺ Reset", key="btn_exp1_reset", width="stretch")

        if reset_exp1:
            st.session_state["exp1_current"] = 1.2
            st.rerun()

        if run_exp1:
            st.session_state["missions_executed"]["exp1"] = True

        exp1_params = NeuronParameters(
            V_rest=-70.0,
            V_thresh=-55.0,
            V_reset=-70.0,
            tau_m=20.0,
            R_m=10.0,
            I_inj=exp1_i,
            duration=120.0,
            dt=0.1
        )
        exp1_res = simulate_lif(params=exp1_params)
        has_spiked = exp1_res.spike_count > 0

        # Telemetry Row
        col_t1, col_t2, col_t3 = st.columns(3)
        with col_t1:
            st.metric("Injected Current", f"{exp1_i:.2f} nA")
        with col_t2:
            st.metric("Total Spikes", f"{exp1_res.spike_count}")
        with col_t3:
            st.metric("Biophysical Regime", "Suprathreshold" if has_spiked else "Subthreshold")

        # Waveform Plot
        fig_exp1 = create_voltage_trace_figure(
            exp1_res,
            title=f"Mission 01 Trajectory: I_inj = {exp1_i:.2f} nA (Spikes: {exp1_res.spike_count})"
        )
        st.plotly_chart(fig_exp1, width="stretch")

        # Observations & Explanation
        col_obs1, col_exp_sci1 = st.columns(2, gap="medium")
        with col_obs1:
            spike_status_text = (
                "<b>Action Potential Triggered!</b> Depolarization exceeded -55.0 mV and fired regenerative spikes."
                if has_spiked else
                "<b>Zero Spikes.</b> The membrane depolarized passively but stabilized strictly below -55.0 mV."
            )
            obs1_html = f"""
            <p style="color: #334155; font-size: 0.9rem; line-height: 1.6; margin: 0;">
                • At <b>{exp1_i:.2f} nA</b>, membrane voltage stabilized / peaked at <b>{exp1_res.max_voltage_mv:.1f} mV</b>.<br>
                • {spike_status_text}<br>
                • Rheobase comparison: Injected current is <b>{abs(exp1_i - 1.5):.2f} nA {'above' if exp1_i >= 1.5 else 'below'}</b> the threshold.
            </p>
            """
            render_card(
                title="📝 Experimental Observation",
                accent_color="#2563EB",
                content_html=obs1_html,
                class_name="neuro-card neuro-card-blue"
            )

        with col_exp_sci1:
            render_card(
                title="🔬 Scientific Explanation",
                accent_color="#0284C7",
                content_html="""
                <p style="color: #334155; font-size: 0.9rem; line-height: 1.6; margin: 0;">
                    Steady-state voltage deflection is governed by Ohm's Law: <code>ΔV = R_m × I_inj</code>. 
                    To climb from V_rest (-70 mV) to V_thresh (-55 mV), the required deflection is exactly 15 mV. 
                    Given R_m = 10 MΩ, the required minimum stimulus is:
                    <b>I_rheo = 15 mV / 10 MΩ = 1.50 nA</b>. Any current strictly below 1.50 nA can never 
                    fire an action potential regardless of simulation duration.
                </p>
                """,
                class_name="neuro-card neuro-card-cyan"
            )

        # Action Row: Export CSV & Mark Completed
        c1_dl, c1_done = st.columns(2, gap="medium")
        with c1_dl:
            st.download_button(
                label="📥 Export Mission 01 CSV",
                data=exp1_res.to_dataframe().to_csv(index=False).encode("utf-8"),
                file_name=f"mission01_rheobase_{exp1_i:.1f}nA.csv",
                mime="text/csv",
                key="dl_m1_csv",
                width="stretch"
            )
        with c1_done:
            if st.session_state["missions_executed"]["exp1"]:
                if not st.session_state["missions_completed"]["exp1"]:
                    if st.button("✅ Mark Mission 01 as Completed", key="mark_m1", width="stretch"):
                        st.session_state["missions_completed"]["exp1"] = True
                        st.rerun()
                else:
                    st.success("✓ Mission 01 Completed & Verified")

    # =========================================================================
    # MISSION 02: RECOVERY CHALLENGE (REFRACTORY PERIOD CEILINGS)
    # =========================================================================
    with exp_tabs[1]:
        render_section_header("MISSION 02 — Recovery Challenge & Refractory Ceilings", icon="⏱️")

        render_card(
            title="Scientific Question & Objective",
            accent_color="#7C3AED",
            content_html="""
            <b>Scientific Question:</b> How does voltage-gated Nav channel inactivation enforce a strict physical ceiling 
            on the maximum sustained firing frequency of a neuron?<br>
            <b>Target Principle:</b> Theoretical Frequency Ceiling: <code>f_max = 1000 / t_ref</code> (Hz).
            """,
            class_name="neuro-card neuro-card-purple"
        )

        col_sl2, col_b2a, col_b2b = st.columns([2.0, 1.0, 1.0], vertical_alignment="bottom")
        with col_sl2:
            exp2_inj = st.slider("Shared Suprathreshold Current (nA):", 2.0, 6.0, 4.0, 0.2, key="exp2_inj")
        with col_b2a:
            run_exp2 = st.button("▶ Run Mission 02", key="btn_exp2_run", width="stretch")
        with col_b2b:
            reset_exp2 = st.button("↺ Reset", key="btn_exp2_reset", width="stretch")

        if reset_exp2:
            st.session_state["exp2_inj"] = 4.0
            st.rerun()

        if run_exp2:
            st.session_state["missions_executed"]["exp2"] = True

        base_exp2 = NeuronParameters(
            V_rest=-70.0,
            V_thresh=-55.0,
            V_reset=-70.0,
            tau_m=15.0,
            R_m=10.0,
            I_inj=exp2_inj,
            duration=150.0,
            dt=0.1
        )
        res2_a, res2_b = compare_refractory_scenarios(base_exp2, t_ref_scenario_a=1.5, t_ref_scenario_b=7.0)

        fig_exp2 = create_refractory_comparison_figure(
            res2_a, res2_b,
            label_a="Condition A (Short Refractory: 1.5 ms)",
            label_b="Condition B (Long Refractory: 7.0 ms)"
        )
        st.plotly_chart(fig_exp2, width="stretch")

        col_obs2, col_exp_sci2 = st.columns(2, gap="medium")
        with col_obs2:
            obs2_html = f"""
            <p style="color: #334155; font-size: 0.9rem; line-height: 1.6; margin: 0;">
                • <b>Condition A (1.5 ms):</b> Produced <b>{res2_a.spike_count} spikes</b> at <b>{res2_a.firing_rate_hz:.1f} Hz</b> (Ceiling: 667 Hz).<br>
                • <b>Condition B (7.0 ms):</b> Produced <b>{res2_b.spike_count} spikes</b> at <b>{res2_b.firing_rate_hz:.1f} Hz</b> (Ceiling: 143 Hz).<br>
                • Suppressed firing: <b>{res2_a.spike_count - res2_b.spike_count} fewer spikes</b> due solely to extended channel recovery.
            </p>
            """
            render_card(
                title="📝 Comparative Findings",
                accent_color="#7C3AED",
                content_html=obs2_html,
                class_name="neuro-card neuro-card-purple"
            )

        with col_exp_sci2:
            render_card(
                title="🔬 Biophysical Mechanism",
                accent_color="#DC2626",
                content_html="""
                <p style="color: #334155; font-size: 0.9rem; line-height: 1.6; margin: 0;">
                    During the absolute refractory period, intracellular globular peptide loops 
                    (the <b>inactivation h-gate</b>) physically plug the open Na+ channel pore. 
                    Consequently, no incoming current can evoke a second spike until the membrane repolarizes. 
                    This enforces an inviolable speed limit: <b>f_max = 1000 / t_ref</b>.
                </p>
                """,
                class_name="neuro-card neuro-card-rose"
            )

        c2_dl, c2_done = st.columns(2, gap="medium")
        with c2_dl:
            df_m2 = pd.DataFrame({
                "time_ms": res2_a.time,
                "voltage_condA_1.5ms_mv": res2_a.voltage,
                "voltage_condB_7.0ms_mv": res2_b.voltage
            })
            st.download_button(
                label="📥 Export Mission 02 CSV",
                data=df_m2.to_csv(index=False).encode("utf-8"),
                file_name=f"mission02_refractory_{exp2_inj:.1f}nA.csv",
                mime="text/csv",
                key="dl_m2_csv",
                width="stretch"
            )
        with c2_done:
            if st.session_state["missions_executed"]["exp2"]:
                if not st.session_state["missions_completed"]["exp2"]:
                    if st.button("✅ Mark Mission 02 as Completed", key="mark_m2", width="stretch"):
                        st.session_state["missions_completed"]["exp2"] = True
                        st.rerun()
                else:
                    st.success("✓ Mission 02 Completed & Verified")

    # =========================================================================
    # MISSION 03: SIGNAL STRENGTH INVESTIGATION (f-I FREQUENCY SCALING CURVE)
    # =========================================================================
    with exp_tabs[2]:
        render_section_header("MISSION 03 — Signal Strength Investigation & f-I Curve", icon="📈")

        render_card(
            title="Scientific Question & Objective",
            accent_color="#D97706",
            content_html="""
            <b>Scientific Question:</b> How does increasing the depolarizing input current drive scale firing frequency, 
            and why does frequency exhibit logarithmic non-linear saturation rather than a linear increase?<br>
            <b>Target Principle:</b> Non-linear frequency-current relationship (f-I curve) bounded by RC charging and t_ref.
            """,
            class_name="neuro-card neuro-card-firing"
        )

        col_fi_ctrl1, col_fi_ctrl2 = st.columns([1.5, 1.0], vertical_alignment="bottom")
        with col_fi_ctrl1:
            fi_max_current = st.slider("Max Injected Current for Sweep (nA):", 3.0, 8.0, 5.0, 0.5, key="fi_max_i")
        with col_fi_ctrl2:
            run_exp3 = st.button("▶ Compute f-I Curve", key="btn_exp3_run", width="stretch")

        if run_exp3:
            st.session_state["missions_executed"]["exp3"] = True

        # Compute empirical f-I curve
        current_sweep = np.linspace(0.5, fi_max_current, 15)
        freq_results = []
        spike_results = []

        for curr in current_sweep:
            sweep_p = NeuronParameters(
                V_rest=-70.0, V_thresh=-55.0, V_reset=-70.0,
                tau_m=20.0, R_m=10.0, I_inj=float(curr),
                t_ref=3.0, duration=150.0, dt=0.1
            )
            sweep_res = simulate_lif(params=sweep_p)
            freq_results.append(sweep_res.firing_rate_hz)
            spike_results.append(sweep_res.spike_count)

        # Plot f-I curve using Plotly
        fig_fi = go.Figure()
        fig_fi.add_trace(go.Scatter(
            x=current_sweep,
            y=freq_results,
            mode="lines+markers",
            name="Firing Frequency (Hz)",
            line=dict(color="#D97706", width=3),
            marker=dict(size=8, color="#2563EB", line=dict(color="#FFFFFF", width=1.5)),
            hovertemplate="Current: %{x:.2f} nA<br>Frequency: %{y:.1f} Hz<extra></extra>"
        ))
        fig_fi.add_vline(
            x=1.50,
            line=dict(color="#2563EB", width=1.8, dash="dash"),
            annotation_text="Rheobase (1.50 nA)",
            annotation_position="top left",
            annotation_font=dict(color="#2563EB", size=11)
        )
        fig_fi.add_hline(
            y=1000.0 / 3.0,
            line=dict(color="#DC2626", width=1.5, dash="dot"),
            annotation_text="Refractory Ceiling (333.3 Hz)",
            annotation_position="bottom right",
            annotation_font=dict(color="#DC2626", size=11)
        )
        fig_fi.update_layout(
            title=dict(
                text="Empirical Frequency-Current (f-I) Response Curve",
                font=dict(color="#17243A", size=15)
            ),
            xaxis=dict(
                title="Injected Current I_inj (nA)",
                gridcolor="#E2E8F0",
                color="#17243A"
            ),
            yaxis=dict(
                title="Firing Frequency (Hz)",
                gridcolor="#E2E8F0",
                color="#17243A"
            ),
            plot_bgcolor="#FFFFFF",
            paper_bgcolor="#FFFFFF",
            height=380,
            margin=dict(l=50, r=30, t=50, b=40)
        )
        st.plotly_chart(fig_fi, width="stretch")

        col_obs3, col_sci3 = st.columns(2, gap="medium")
        with col_obs3:
            render_card(
                title="📝 Observation: Non-Linear Saturation",
                accent_color="#D97706",
                content_html="""
                <p style="color: #334155; font-size: 0.9rem; line-height: 1.6; margin: 0;">
                    • <b>Below 1.50 nA:</b> Frequency is identically <b>0 Hz</b> (subthreshold regime).<br>
                    • <b>Above 1.50 nA:</b> Firing begins and rises rapidly with high slope.<br>
                    • <b>High Currents (>4 nA):</b> The curve begins to flatten asymptotically toward the 
                    <b>333.3 Hz ceiling</b> enforced by t_ref = 3.0 ms.
                </p>
                """,
                class_name="neuro-card neuro-card-firing"
            )

        with col_sci3:
            render_card(
                title="🔬 Theoretical Foundation",
                accent_color="#2563EB",
                content_html="""
                <p style="color: #334155; font-size: 0.9rem; line-height: 1.6; margin: 0;">
                    The analytical LIF inter-spike interval equation is:<br>
                    <code>T_isi = t_ref + τ_m × ln( (R*I) / (R*I - (V_thresh - V_rest)) )</code>.<br>
                    As <code>I → ∞</code>, the logarithmic charging duration approaches 0, and 
                    <code>T_isi → t_ref</code>. Thus, biological neurons cannot fire arbitrarily fast.
                </p>
                """,
                class_name="neuro-card neuro-card-blue"
            )

        c3_dl, c3_done = st.columns(2, gap="medium")
        with c3_dl:
            df_m3 = pd.DataFrame({
                "injected_current_na": np.round(current_sweep, 3),
                "spike_count": spike_results,
                "firing_rate_hz": np.round(freq_results, 2)
            })
            st.download_button(
                label="📥 Export Mission 03 f-I CSV",
                data=df_m3.to_csv(index=False).encode("utf-8"),
                file_name=f"mission03_fi_curve_max{fi_max_current:.1f}nA.csv",
                mime="text/csv",
                key="dl_m3_csv",
                width="stretch"
            )
        with c3_done:
            if st.session_state["missions_executed"]["exp3"]:
                if not st.session_state["missions_completed"]["exp3"]:
                    if st.button("✅ Mark Mission 03 as Completed", key="mark_m3", width="stretch"):
                        st.session_state["missions_completed"]["exp3"] = True
                        st.rerun()
                else:
                    st.success("✓ Mission 03 Completed & Verified")

    # =========================================================================
    # MISSION 04: BIO-AI COMPARISON
    # =========================================================================
    with exp_tabs[3]:
        render_section_header("MISSION 04 — Bio-AI Signal Processing Dynamics", icon="🌉")

        render_card(
            title="Scientific Question & Objective",
            accent_color="#16A34A",
            content_html="""
            <b>Scientific Question:</b> How does continuous temporal dynamical integration in biological membranes differ from 
            static scalar dot-product activation in an artificial neural network node?<br>
            <b>Target Principle:</b> Event-driven temporal spikes vs synchronous rate-coded abstractions.
            """,
            class_name="neuro-card neuro-card-emerald"
        )

        col_c4_bio, col_c4_art = st.columns(2, gap="medium")
        with col_c4_bio:
            exp4_i = st.slider("Continuous Injected Current I (nA):", 0.5, 5.0, 2.5, 0.5, key="exp4_bio_i")
        with col_c4_art:
            exp4_w = st.slider("Synaptic Weight w₁:", -2.0, 2.0, 1.2, 0.2, key="exp4_w")
            exp4_b = st.slider("Artificial Bias b:", -2.0, 2.0, 0.2, 0.2, key="exp4_b")

        run_exp4 = st.button("▶ Run Mission 04", key="btn_exp4_run", width="stretch")
        if run_exp4:
            st.session_state["missions_executed"]["exp4"] = True

        # Computations
        exp4_bparams = NeuronParameters(V_rest=-70.0, V_thresh=-55.0, V_reset=-70.0, tau_m=20.0, R_m=10.0, I_inj=exp4_i, duration=100.0, dt=0.1)
        exp4_bres = simulate_lif(params=exp4_bparams)

        exp4_neuron = ArtificialNeuron(weights=[exp4_w], bias=exp4_b, activation_name="Sigmoid (Logistic)")
        exp4_z = exp4_neuron.compute_weighted_sum([exp4_i])
        exp4_y = exp4_neuron.forward([exp4_i])

        col_p_bio, col_p_art = st.columns(2, gap="medium")
        with col_p_bio:
            fig_p_b = create_voltage_trace_figure(exp4_bres, title=f"Biological LIF: {exp4_bres.spike_count} Spikes ({exp4_bres.firing_rate_hz:.1f} Hz)")
            fig_p_b.update_layout(height=300)
            st.plotly_chart(fig_p_b, width="stretch")
        with col_p_art:
            fig_p_a = create_activation_function_figure(exp4_neuron, [exp4_i])
            fig_p_a.update_layout(height=300)
            st.plotly_chart(fig_p_a, width="stretch")

        comp4_html = f"""
        <div style="color: #334155; font-size: 0.92rem; line-height: 1.6;">
            • <b>Biological Computation:</b> Input {exp4_i:.1f} nA is integrated continuously across time. 
            The cell emitted <b>{exp4_bres.spike_count} discrete electrical action potentials</b>.<br>
            • <b>Artificial Computation:</b> The Perceptron calculated an instantaneous scalar sum 
            z = ({exp4_w:.2f} × {exp4_i:.1f}) + {exp4_b:.2f} = <b>{exp4_z:.2f}</b>, evaluating to: 
            y = σ({exp4_z:.2f}) = <b>{exp4_y:.4f}</b>.<br>
            • <b>Key Insight:</b> Biological neurons use sparse, temporal spike-timing codes; artificial neurons 
            use synchronous scalar rate-codes without time dimension.
        </div>
        """
        render_card(
            title="Comparative Analysis & Educational Finding",
            accent_color="#2563EB",
            content_html=comp4_html,
            class_name="neuro-card neuro-card-blue"
        )

        c4_dl, c4_done = st.columns(2, gap="medium")
        with c4_dl:
            df_m4 = exp4_bres.to_dataframe()
            df_m4["ann_weighted_sum_z"] = round(exp4_z, 4)
            df_m4["ann_sigmoid_output_y"] = round(exp4_y, 6)
            st.download_button(
                label="📥 Export Mission 04 CSV",
                data=df_m4.to_csv(index=False).encode("utf-8"),
                file_name=f"mission04_bio_ai_{exp4_i:.1f}nA.csv",
                mime="text/csv",
                key="dl_m4_csv",
                width="stretch"
            )
        with c4_done:
            if st.session_state["missions_executed"]["exp4"]:
                if not st.session_state["missions_completed"]["exp4"]:
                    if st.button("✅ Mark Mission 04 as Completed", key="mark_m4", width="stretch"):
                        st.session_state["missions_completed"]["exp4"] = True
                        st.rerun()
                else:
                    st.success("✓ Mission 04 Completed & Verified")
