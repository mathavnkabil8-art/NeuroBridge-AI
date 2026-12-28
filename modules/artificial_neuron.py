"""
NeuroBridge AI — Module 4: Bio-AI Comparison Arena
Interactive side-by-side comparison of biological temporal dynamical systems (LIF)
and artificial neural network Perceptron computation: z = ∑(w_i * x_i) + b, y = activation(z).
"""

import streamlit as st
import numpy as np

from config.settings import BIO_VS_ARTIFICIAL_COMPARISON, THEME_COLORS
from simulation.neuron_parameters import NeuronParameters
from simulation.simulation_engine import simulate_lif
from simulation.artificial_model import ArtificialNeuron, ACTIVATION_FUNCTIONS
from visualization.voltage_graph import create_voltage_trace_figure
from visualization.comparison_graph import create_activation_function_figure, create_input_contributions_figure
from utils.rendering import (
    render_page_header,
    render_section_header,
    render_card,
    render_html,
    render_status_badge,
    safe_text
)


def render_artificial_neuron_comparison():
    """Renders the Bio-AI Comparison Arena interface."""
    render_page_header(
        title="Bio-AI Comparison Arena",
        subtitle=(
            "Directly contrast biological continuous electrophysiology with the foundational computational unit "
            "of Deep Learning: the <b>Artificial Neuron (Perceptron)</b>. Manipulate parameters simultaneously on both sides "
            "to explore the profound differences between temporal dynamical integration and static non-linear mapping."
        ),
        badge="Neuroscience vs Artificial Intelligence",
        breadcrumb="Virtual Neural Lab",
        status="ACTIVE"
    )

    # 1. TRIGGER ACTION TOOLBAR
    col_tb1, col_tb2 = st.columns([1.5, 3.5], vertical_alignment="center")
    with col_tb1:
        compare_clicked = st.button("⚡ Compare in Real Time", width="stretch")
    with col_tb2:
        st.caption("Click **Compare in Real Time** to execute both the continuous biological solver and the artificial forward pass synchronously.")

    # 2. DUAL-PANEL SPLIT-SCREEN ARENA
    col_bio, col_art = st.columns([1, 1], gap="large")

    # =========================================================================
    # LEFT PANEL: BIOLOGICAL NEURON (LIF MODEL)
    # =========================================================================
    with col_bio:
        render_html(
            """
            <div style="border-bottom: 2px solid #2563EB; padding-bottom: 6px; margin-bottom: 12px; display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h3 style="color: #2563EB; margin: 0; font-size: 1.25rem; font-weight: 800;">🧬 BIOLOGICAL NEURON (LIF)</h3>
                    <span style="font-size: 0.8rem; color: #64748B;">Continuous Temporal Dynamical System</span>
                </div>
                <span class="highlight-pill" style="background: #EFF6FF; color: #2563EB; border: 1px solid #2563EB; font-weight: 700; padding: 3px 8px; border-radius: 6px; font-size: 0.78rem;">IN-SILICO CELL</span>
            </div>
            """
        )

        # Biological Sliders
        b_inj = st.slider("Continuous Injected Current I_inj (nA):", 0.0, 6.0, 2.4, 0.2, key="bio_comp_inj")
        b_thresh = st.slider("Firing Threshold V_thresh (mV):", -65.0, -45.0, -55.0, 1.0, key="bio_comp_thresh")
        b_tref = st.slider("Absolute Refractory t_ref (ms):", 1.0, 8.0, 3.0, 0.5, key="bio_comp_tref")

        # Run Biological Simulation
        b_params = NeuronParameters(
            V_rest=-70.0,
            V_thresh=b_thresh,
            V_reset=-70.0,
            tau_m=20.0,
            R_m=10.0,
            I_inj=b_inj,
            t_ref=b_tref,
            duration=120.0,
            dt=0.1
        )
        b_res = simulate_lif(params=b_params)

        # Biological Telemetry KPI Card
        render_card(
            title="",
            accent_color="#2563EB",
            content_html=f"""
            <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px;">
                <div>
                    <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 700;">INPUT CURRENT</div>
                    <div style="font-size: 1.25rem; font-weight: 800; color: #2563EB;">{b_inj:.1f} nA</div>
                </div>
                <div>
                    <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 700;">TOTAL SPIKES</div>
                    <div style="font-size: 1.25rem; font-weight: 800; color: #16A34A;">{b_res.spike_count} spikes</div>
                </div>
                <div>
                    <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 700;">FIRING RATE</div>
                    <div style="font-size: 1.25rem; font-weight: 800; color: #F59E0B;">{b_res.firing_rate_hz:.1f} Hz</div>
                </div>
            </div>
            """,
            class_name="neuro-card neuro-card-blue"
        )

        # Biological Plotly Waveform
        fig_bio = create_voltage_trace_figure(
            b_res,
            title=f"Biological Membrane Potential V_m(t) — {b_res.spike_count} Spikes"
        )
        fig_bio.update_layout(height=340)
        st.plotly_chart(fig_bio, width="stretch")

        st.caption(
            f"**Biological Electrophysiology:** Dendritic tree collects current; soma integrates V_m toward threshold {b_thresh:.0f} mV. "
            f"Spikes trigger full +30 mV all-or-none excursions; membrane resets to -70 mV for {b_tref:.1f} ms."
        )

    # =========================================================================
    # RIGHT PANEL: ARTIFICIAL NEURON (PERCEPTRON)
    # =========================================================================
    with col_art:
        render_html(
            """
            <div style="border-bottom: 2px solid #7C3AED; padding-bottom: 6px; margin-bottom: 12px; display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h3 style="color: #7C3AED; margin: 0; font-size: 1.25rem; font-weight: 800;">🤖 ARTIFICIAL NEURON (PERCEPTRON)</h3>
                    <span style="font-size: 0.8rem; color: #64748B;">Static Mathematical Rate-Based Function</span>
                </div>
                <span class="highlight-pill" style="background: #F3E8FF; color: #7C3AED; border: 1px solid #7C3AED; font-weight: 700; padding: 3px 8px; border-radius: 6px; font-size: 0.78rem;">AI NODE</span>
            </div>
            """
        )

        # Artificial Controls
        col_act, col_bias = st.columns([1.5, 1.0])
        with col_act:
            supported_acts = ["Sigmoid (Logistic)", "Step (Binary Threshold)", "ReLU (Rectified Linear)", "Tanh (Hyperbolic Tangent)"]
            selected_act = st.selectbox("Activation Function f(z):", supported_acts, index=0, key="art_comp_act")
        with col_bias:
            bias_val = st.number_input("Neuron Bias b:", -3.0, 3.0, 0.5, 0.2, key="art_comp_bias")

        # 3 Synaptic Inputs and Weights
        col_in1, col_wt1 = st.columns(2)
        with col_in1:
            x1 = st.number_input("Input x₁:", -3.0, 3.0, 1.2, 0.2, key="art_x1")
            x2 = st.number_input("Input x₂:", -3.0, 3.0, -0.8, 0.2, key="art_x2")
            x3 = st.number_input("Input x₃:", -3.0, 3.0, 2.0, 0.2, key="art_x3")
        with col_wt1:
            w1 = st.number_input("Weight w₁:", -3.0, 3.0, 0.8, 0.2, key="art_w1")
            w2 = st.number_input("Weight w₂:", -3.0, 3.0, 1.5, 0.2, key="art_w2")
            w3 = st.number_input("Weight w₃:", -3.0, 3.0, -0.5, 0.2, key="art_w3")

        # Compute Artificial Forward Pass
        neuron = ArtificialNeuron(weights=[w1, w2, w3], bias=bias_val, activation_name=selected_act)
        inputs_list = [x1, x2, x3]
        net_z = neuron.compute_weighted_sum(inputs_list)
        out_y = neuron.forward(inputs_list)

        # Artificial Telemetry Card
        render_card(
            title="",
            accent_color="#7C3AED",
            content_html=f"""
            <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px;">
                <div>
                    <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 700;">LINEAR SUM (z)</div>
                    <div style="font-size: 1.25rem; font-weight: 800; color: #17243A;">{net_z:.3f}</div>
                </div>
                <div>
                    <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 700;">ACTIVATION f(z)</div>
                    <div style="font-size: 1.25rem; font-weight: 800; color: #7C3AED;">{safe_text(selected_act.split()[0])}</div>
                </div>
                <div>
                    <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 700;">OUTPUT (y)</div>
                    <div style="font-size: 1.25rem; font-weight: 800; color: #16A34A;">{out_y:.4f}</div>
                </div>
            </div>
            """,
            class_name="neuro-card neuro-card-purple"
        )

        # Artificial Plotly Activation Curve
        fig_art = create_activation_function_figure(neuron, inputs_list)
        fig_art.update_layout(height=340)
        st.plotly_chart(fig_art, width="stretch")

        st.caption(
            f"**Artificial Perceptron Computation:** Calculates linear dot product z = ({w1:.1f}×{x1:.1f}) + ({w2:.1f}×{x2:.1f}) + ({w3:.1f}×{x3:.1f}) + {bias_val:.1f} = "
            f"**{net_z:.2f}**, then evaluates non-linear activation: y = {selected_act.split()[0]}({net_z:.2f}) ➔ **{out_y:.4f}**."
        )

    # Synaptic component contributions bar chart
    fig_contrib = create_input_contributions_figure(neuron, inputs_list)
    st.plotly_chart(fig_contrib, width="stretch")

    st.markdown("---")

    # 3. SYSTEMATIC COMPARISON MATRIX ACROSS 7 DOMAINS
    render_section_header("Rigorous Conceptual Analogy Matrix", icon="📋")
    st.markdown(
        "Modern deep learning was historically inspired by Warren McCulloch & Walter Pitts (1943) and Frank Rosenblatt (1958). "
        "However, equating artificial neurons to biological cells is an oversimplification. Below is an academically rigorous breakdown:"
    )

    for item in BIO_VS_ARTIFICIAL_COMPARISON:
        with st.expander(f"🔹 {item['feature']}: Biological vs Artificial Analogy", expanded=False):
            c_b, c_a = st.columns(2, gap="medium")
            with c_b:
                render_html(
                    f"""
                    <div style="background-color: #FFFFFF; padding: 14px 16px; border-radius: 8px; border: 1px solid #E2E8F0; border-left: 3px solid #2563EB; box-shadow: 0 1px 3px rgba(0,0,0,0.03);">
                        <b style="color: #2563EB; font-size: 0.88rem;">Biological Neuron (Brain):</b><br>
                        <span style="color: #334155; font-size: 0.88rem; line-height: 1.55;">{safe_text(item['biological'])}</span>
                    </div>
                    """
                )
            with c_a:
                render_html(
                    f"""
                    <div style="background-color: #FFFFFF; padding: 14px 16px; border-radius: 8px; border: 1px solid #E2E8F0; border-left: 3px solid #7C3AED; box-shadow: 0 1px 3px rgba(0,0,0,0.03);">
                        <b style="color: #7C3AED; font-size: 0.88rem;">Artificial Neuron (ANN):</b><br>
                        <span style="color: #334155; font-size: 0.88rem; line-height: 1.55;">{safe_text(item['artificial'])}</span>
                    </div>
                    """
                )
            render_html(
                f"<div style='margin-top: 8px; font-size: 0.82rem; color: #64748B;'><b>Analogy Rigor:</b> {safe_text(item['analogy_quality'])}</div>"
            )

    st.markdown("---")

    # 4. SCIENTIFIC INTEGRITY STATEMENT
    st.warning(
        """
        **Scientific Integrity & Non-Equivalence Statement:**
        - **Metaphor vs Mechanism**: Artificial neurons are **rate-coded static mathematical abstractions**, not biophysical replicas. A real neuron features complex 3D dendritic trees with active voltage-gated ion channels, dendritic spikes, metabolic ATP budgets, and stochastic neurotransmitter diffusion.
        - **Spike Timing Dynamics**: Biological brains encode information across millisecond inter-spike intervals and phase-locked oscillatory rhythms, whereas standard feed-forward ANNs represent synchronous floating-point matrices.
        - **Energy Efficiency**: The human brain computes with ~86 billion neurons and ~100 trillion synapses on an astonishing **~20-Watt metabolic budget**, whereas modern LLM training clusters consume megawatts performing dense matrix multiplications.
        """,
        icon="⚠️"
    )
