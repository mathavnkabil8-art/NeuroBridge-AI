"""
NeuroBridge AI — Module 3: Refractory Period Laboratory
Investigates absolute and relative refractory periods, channel inactivation mechanisms,
firing frequency ceilings, and controlled comparative electrophysiological experiments.
"""

import streamlit as st
import numpy as np

from config.settings import DEFAULT_SIMULATION_PARAMS, PARAM_BOUNDS, THEME_COLORS
from simulation.neuron_parameters import NeuronParameters, ParameterValidationError
from simulation.simulation_engine import simulate_lif, compare_refractory_scenarios
from visualization.voltage_graph import create_voltage_trace_figure
from visualization.spike_graph import create_refractory_comparison_figure
from utils.rendering import (
    render_page_header,
    render_section_header,
    render_card,
    render_html,
    safe_text
)


def render_refractory_period_simulator():
    """Renders the Refractory Period Laboratory interface."""
    render_page_header(
        title="Refractory Period Laboratory",
        subtitle=(
            "Investigate the biophysical mechanisms enforcing biological firing rate limits: "
            "the <b>Absolute Refractory Period</b> (voltage-gated Nav channel inactivation) and the "
            "<b>Relative Refractory Period</b> (delayed-rectifier Kv channel conductances)."
        ),
        badge="Biophysical Dynamics"
    )

    tab_compare, tab_relative = st.tabs([
        "⚖️ Comparative Experiment: Scenario A vs Scenario B",
        "🔬 Relative Refractory & Threshold Recovery"
    ])

    # =========================================================================
    # TAB 1: COMPARATIVE EXPERIMENT (SCENARIO A vs SCENARIO B)
    # =========================================================================
    with tab_compare:
        render_section_header("Controlled Refractory Duration Experiment", icon="⚖️")
        st.markdown(
            "This experiment isolates the refractory period ($t_{\\text{ref}}$) as the sole independent variable while "
            "holding all other membrane parameters and injected current constant. Observe how extending $t_{\\text{ref}}$ "
            "strictly suppresses spike production and widens the inter-spike interval."
        )

        col_c1, col_c2, col_c3 = st.columns(3, gap="medium")
        with col_c1:
            shared_current = st.slider(
                "Shared Injected Current I_inj (nA):",
                min_value=2.0, max_value=8.0, value=3.5, step=0.2,
                key="ref_shared_i",
                help="Suprathreshold current drive applied identically to both scenarios."
            )
        with col_c2:
            t_ref_a = st.slider(
                "Scenario A: Short Refractory t_ref (ms):",
                min_value=0.5, max_value=5.0, value=1.5, step=0.5,
                key="ref_t_a",
                help="Short refractory window typical of cortical fast-spiking interneurons."
            )
        with col_c3:
            t_ref_b = st.slider(
                "Scenario B: Long Refractory t_ref (ms):",
                min_value=4.0, max_value=15.0, value=8.0, step=0.5,
                key="ref_t_b",
                help="Extended refractory window typical of adapting pyramidal neurons."
            )

        duration = st.slider("Simulation Epoch (ms):", 80.0, 300.0, 150.0, 10.0, key="ref_dur")

        base_params = NeuronParameters(
            V_rest=-70.0,
            V_thresh=-55.0,
            V_reset=-70.0,
            tau_m=15.0,
            R_m=10.0,
            I_inj=shared_current,
            duration=duration,
            dt=0.1
        )

        res_a, res_b = compare_refractory_scenarios(
            base_params=base_params,
            t_ref_scenario_a=t_ref_a,
            t_ref_scenario_b=t_ref_b
        )

        # Comparative Telemetry Cards (Side-by-Side)
        col_m1, col_m2 = st.columns(2, gap="medium")
        
        ceiling_a = 1000.0 / t_ref_a
        ceiling_b = 1000.0 / t_ref_b

        with col_m1:
            render_card(
                title=f"Scenario A — Short Refractory ({t_ref_a:.1f} ms)",
                accent_color="#0EA5E9",
                content_html=f"""
                <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 4px;">
                    <div>
                        <div style="font-size: 0.74rem; color: #64748B; text-transform: uppercase; font-weight: 700;">Total Spikes</div>
                        <div style="font-size: 1.4rem; font-weight: 800; color: #17243A;">{res_a.spike_count}</div>
                    </div>
                    <div>
                        <div style="font-size: 0.74rem; color: #64748B; text-transform: uppercase; font-weight: 700;">Firing Rate</div>
                        <div style="font-size: 1.4rem; font-weight: 800; color: #0EA5E9;">{res_a.firing_rate_hz:.1f} Hz</div>
                    </div>
                    <div>
                        <div style="font-size: 0.74rem; color: #64748B; text-transform: uppercase; font-weight: 700;">Max Ceiling</div>
                        <div style="font-size: 1.4rem; font-weight: 800; color: #16A34A;">{ceiling_a:.0f} Hz</div>
                    </div>
                </div>
                """,
                class_name="neuro-card neuro-card-cyan"
            )

        with col_m2:
            render_card(
                title=f"Scenario B — Long Refractory ({t_ref_b:.1f} ms)",
                accent_color="#7C3AED",
                content_html=f"""
                <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 4px;">
                    <div>
                        <div style="font-size: 0.74rem; color: #64748B; text-transform: uppercase; font-weight: 700;">Total Spikes</div>
                        <div style="font-size: 1.4rem; font-weight: 800; color: #17243A;">{res_b.spike_count}</div>
                    </div>
                    <div>
                        <div style="font-size: 0.74rem; color: #64748B; text-transform: uppercase; font-weight: 700;">Firing Rate</div>
                        <div style="font-size: 1.4rem; font-weight: 800; color: #7C3AED;">{res_b.firing_rate_hz:.1f} Hz</div>
                    </div>
                    <div>
                        <div style="font-size: 0.74rem; color: #64748B; text-transform: uppercase; font-weight: 700;">Max Ceiling</div>
                        <div style="font-size: 1.4rem; font-weight: 800; color: #16A34A;">{ceiling_b:.0f} Hz</div>
                    </div>
                </div>
                """,
                class_name="neuro-card neuro-card-purple"
            )

        # Comparative Visualization
        fig_comp = create_refractory_comparison_figure(res_a, res_b)
        st.plotly_chart(fig_comp, width="stretch")

        # Quantitative Observation Summary
        spike_diff = res_a.spike_count - res_b.spike_count
        freq_diff = res_a.firing_rate_hz - res_b.firing_rate_hz
        pct_reduction = abs(freq_diff)/res_a.firing_rate_hz*100 if res_a.firing_rate_hz > 0 else 0
        st.success(
            f"**Quantitative Experimental Finding:** Increasing the absolute refractory period from {t_ref_a:.1f} ms to "
            f"{t_ref_b:.1f} ms reduced total spike production by **{spike_diff} spikes** and decreased sustained firing "
            f"frequency by **{freq_diff:.1f} Hz** (a {pct_reduction:.1f}% reduction). "
            f"Even under infinitely large input drive, Scenario B can never exceed its theoretical ceiling of **{ceiling_b:.0f} Hz**."
        )

    # =========================================================================
    # TAB 2: RELATIVE REFRACTORY PERIOD & THRESHOLD RECOVERY
    # =========================================================================
    with tab_relative:
        render_section_header("Dynamic Relative Refractory Period Explorer", icon="🔬")
        st.markdown(
            "Following the absolute refractory period, voltage-gated Nav channels recover from inactivation, but "
            "lingering Kv channel conductances keep the membrane hyperpolarized. During this window, an action potential "
            "can only be evoked if the incoming stimulus is significantly stronger than the resting threshold."
        )

        col_r1, col_r2, col_r3 = st.columns(3, gap="medium")
        with col_r1:
            rel_i = st.slider("Input Current (nA):", 1.0, 7.0, 3.2, 0.2, key="rel_i")
        with col_r2:
            rel_tau = st.slider("Relative Recovery Time Constant τ_rel (ms):", 2.0, 15.0, 6.0, 0.5, key="rel_tau")
        with col_r3:
            rel_elevation = st.slider("Threshold Elevation ΔV (mV):", 5.0, 30.0, 15.0, 1.0, key="rel_elev")

        p_rel = NeuronParameters(
            V_rest=-70.0,
            V_thresh=-55.0,
            V_reset=-70.0,
            tau_m=20.0,
            R_m=10.0,
            I_inj=rel_i,
            t_ref=2.5,
            duration=120.0,
            dt=0.1
        )
        res_rel = simulate_lif(
            params=p_rel,
            enable_relative_refractory=True,
            rel_ref_decay=rel_tau,
            rel_ref_elevation=rel_elevation
        )

        # Dynamic Refractory Telemetry Row
        col_m1, col_m2, col_m3 = st.columns(3, gap="medium")
        with col_m1:
            render_card(
                title="Spike Output & Firing Rate",
                accent_color="#2563EB",
                content_html=f"""
                <div style="display: flex; justify-content: space-between; align-items: baseline; margin-top: 4px;">
                    <div>
                        <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase;">Spike Count</div>
                        <div style="font-size: 1.35rem; font-weight: 800; color: #17243A;">{res_rel.spike_count}</div>
                    </div>
                    <div>
                        <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase;">Firing Rate</div>
                        <div style="font-size: 1.35rem; font-weight: 800; color: #2563EB;">{res_rel.firing_rate_hz:.1f} Hz</div>
                    </div>
                </div>
                """,
                class_name="neuro-card"
            )

        with col_m2:
            peak_thresh = -55.0 + rel_elevation
            render_card(
                title="Threshold Dynamics",
                accent_color="#F59E0B",
                content_html=f"""
                <div style="display: flex; justify-content: space-between; align-items: baseline; margin-top: 4px;">
                    <div>
                        <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase;">Baseline Threshold</div>
                        <div style="font-size: 1.35rem; font-weight: 800; color: #64748B;">-55.0 mV</div>
                    </div>
                    <div>
                        <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase;">Peak Threshold</div>
                        <div style="font-size: 1.35rem; font-weight: 800; color: #F59E0B;">{peak_thresh:.1f} mV</div>
                    </div>
                </div>
                """,
                class_name="neuro-card"
            )

        with col_m3:
            isi_display = f"{res_rel.mean_isi_ms:.1f} ms" if res_rel.mean_isi_ms > 0 else "N/A (< 2 spikes)"
            render_card(
                title="Recovery Kinetics",
                accent_color="#7C3AED",
                content_html=f"""
                <div style="display: flex; justify-content: space-between; align-items: baseline; margin-top: 4px;">
                    <div>
                        <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase;">Time Constant τ_rel</div>
                        <div style="font-size: 1.35rem; font-weight: 800; color: #7C3AED;">{rel_tau:.1f} ms</div>
                    </div>
                    <div>
                        <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase;">Mean ISI</div>
                        <div style="font-size: 1.35rem; font-weight: 800; color: #17243A;">{isi_display}</div>
                    </div>
                </div>
                """,
                class_name="neuro-card"
            )

        fig_rel = create_voltage_trace_figure(
            res_rel,
            show_refractory_zones=True,
            title=f"Membrane Potential with Dynamic Relative Refractory Threshold (Spikes: {res_rel.spike_count})"
        )
        st.plotly_chart(fig_rel, width="stretch")

        st.caption(
            "Note: In this educational simulation, the relative refractory threshold is modeled via phenomenological exponential decay: "
            "V_thresh_eff(t) = V_thresh + ΔV_rel · exp(-(t - t_spike - t_ref) / τ_rel). This captures the difficulty of initiating a "
            "subsequent spike without simulating full multi-variable Hodgkin-Huxley potassium conductances."
        )

    st.markdown("---")

    # 3. Biophysical Mechanism Breakdown
    col_bio1, col_bio2 = st.columns(2, gap="medium")
    with col_bio1:
        render_card(
            title="1. Voltage-Gated Na+ Inactivation (Absolute Refractory)",
            accent_color="#DC2626",
            content_html="""
            <p style="color: #334155; font-size: 0.9rem; line-height: 1.55; margin: 0;">
                During the action potential peak, intracellular cytoplasmic globular peptide loops 
                (the <b>ball-and-chain inactivation h-gate</b>) physically block the open Na+ channel pore. 
                No matter how strong an inward depolarizing current is applied, <b>no inward Na+ current can flow</b>. 
                The membrane must repolarize below ~ -60 mV before the h-gate swings open into the closed resting state.
            </p>
            """,
            class_name="neuro-card neuro-card-rose"
        )

    with col_bio2:
        render_card(
            title="2. Delayed-Rectifier K+ Conductance (Relative Refractory)",
            accent_color="#7C3AED",
            content_html="""
            <p style="color: #334155; font-size: 0.9rem; line-height: 1.55; margin: 0;">
                Voltage-gated potassium (Kv) channels open slowly but close with a significant time lag. 
                Even after Na+ channels recover, lingering outward K+ current hyperpolarizes the membrane toward 
                the potassium equilibrium potential (<b>E_K ≈ -90 mV</b>). Consequently, an incoming depolarizing input 
                must overcome this ongoing outward leak to reach threshold.
            </p>
            """,
            class_name="neuro-card neuro-card-purple"
        )
