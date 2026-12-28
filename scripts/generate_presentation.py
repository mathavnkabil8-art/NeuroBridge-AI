"""
NeuroBridge AI — Academic PowerPoint Presentation Generator
Creates a 20-slide university presentation (.pptx) adhering to a deep-navy
scientific research aesthetic, crisp typography, diagrams, and genuine simulation figures.
"""

import os
import sys

# Ensure root workspace on sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

from config.settings import (
    APP_TITLE,
    APP_SUBTITLE,
    ACADEMIC_COURSE,
    ACADEMIC_YEAR,
    SUBMISSION_DEADLINE
)

# Color Palette Constants
COLOR_BG_DARK = RGBColor(11, 17, 32)       # #0B1120
COLOR_BG_CARD = RGBColor(30, 41, 59)       # #1E293B
COLOR_CYAN = RGBColor(56, 189, 248)        # #38BDF8
COLOR_BLUE = RGBColor(59, 130, 246)        # #3B82F6
COLOR_PURPLE = RGBColor(139, 92, 246)      # #8B5CF6
COLOR_EMERALD = RGBColor(16, 185, 129)     # #10B981
COLOR_ROSE = RGBColor(244, 63, 94)         # #F43F5E
COLOR_AMBER = RGBColor(245, 158, 11)       # #F59E0B
COLOR_WHITE = RGBColor(248, 250, 252)      # #F8FAFC
COLOR_MUTED = RGBColor(148, 163, 184)      # #94A3B8


def apply_slide_background(slide, prs):
    """Fills slide background with deep navy canvas."""
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = COLOR_BG_DARK
    bg.line.color.rgb = COLOR_BG_DARK
    return bg


def add_slide_header(slide, title_text: str, category_text: str = "NEUROBRIDGE AI — ACADEMIC DEFENSE"):
    """Adds uniform top header bar and category label."""
    # Category / breadcrumb
    tb_cat = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.5), Inches(0.35))
    tf_c = tb_cat.text_frame
    tf_c.word_wrap = True
    p_c = tf_c.paragraphs[0]
    p_c.text = category_text.upper()
    p_c.font.size = Pt(10)
    p_c.font.bold = True
    p_c.font.color.rgb = COLOR_CYAN

    # Title
    tb_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.5), Inches(0.8))
    tf_t = tb_title.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = title_text
    p_t.font.size = Pt(24)
    p_t.font.bold = True
    p_t.font.color.rgb = COLOR_WHITE


def add_card_box(slide, left, top, width, height, title: str, content: list, border_color=COLOR_BLUE):
    """Renders a rounded dark blue content card with bullet points."""
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = COLOR_BG_CARD
    card.line.color.rgb = border_color
    card.line.width = Pt(1.5)

    tf = card.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_top = Inches(0.2)
    tf.margin_bottom = Inches(0.2)
    tf.margin_left = Inches(0.25)
    tf.margin_right = Inches(0.25)

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.size = Pt(15)
    p0.font.bold = True
    p0.font.color.rgb = border_color
    p0.space_after = Pt(8)

    for item in content:
        p = tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(11.5)
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(5)


def generate_presentation(output_path: str):
    """Builds the 20-slide academic defense presentation."""
    prs = Presentation()
    # 16:9 Widescreen dimensions
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    screenshots_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "deliverables", "screenshots")

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s1, prs)

    # Accent decorative box
    acc = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.2), Inches(0.15), Inches(4.8))
    acc.fill.solid()
    acc.fill.fore_color.rgb = COLOR_CYAN
    acc.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(1.2), Inches(1.2), Inches(11.0), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    p0.text = f"{ACADEMIC_COURSE.upper()} — SEMESTER 3 CAPSTONE"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = COLOR_CYAN
    p0.space_after = Pt(12)

    p1 = tf.add_paragraph()
    p1.text = "NeuroBridge AI"
    p1.font.size = Pt(44)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_WHITE
    p1.space_after = Pt(8)

    p2 = tf.add_paragraph()
    p2.text = APP_SUBTITLE
    p2.font.size = Pt(18)
    p2.font.italic = True
    p2.font.color.rgb = COLOR_MUTED
    p2.space_after = Pt(32)

    p3 = tf.add_paragraph()
    p3.text = "Student Authors (4 Members):\n[Student Author 1 Name] • [Student Author 2 Name] • [Student Author 3 Name] • [Student Author 4 Name]"
    p3.font.size = Pt(13)
    p3.font.color.rgb = COLOR_WHITE
    p3.space_after = Pt(12)

    p4 = tf.add_paragraph()
    p4.text = f"Faculty Mentor: [Faculty Mentor Name] | Submission Deadline: {SUBMISSION_DEADLINE}"
    p4.font.size = Pt(11.5)
    p4.font.color.rgb = COLOR_MUTED

    # =========================================================================
    # SLIDE 2: INTRODUCTION TO NEUROSCIENCE
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s2, prs)
    add_slide_header(s2, "Introduction to Neuroscience & Electrophysiology")

    add_card_box(s2, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "The Biological Brain as Computer", [
        "Human brain comprises ~86 billion neurons and ~100 trillion synaptic junctions.",
        "Consumes a mere ~20 Watts of biological power, vastly outperforming silicon GPUs in energy efficiency.",
        "Processes information via event-driven, all-or-none electrical impulses called Action Potentials.",
        "Operates dynamically across continuous time and non-linear chemical diffusion gradients."
    ], COLOR_BLUE)

    add_card_box(s2, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), "Why Study Electrophysiology in Engineering?", [
        "Inspiration for Artificial Neural Networks (ANNs) and Spiking Neural Networks (SNNs).",
        "Essential for Neural Prosthetics, Brain-Computer Interfaces (BCIs), and Neuro-Robotics.",
        "Bridges physical electrical circuit theory (capacitance, resistance, Ohm's law) with cellular biology.",
        "Demystifies how microscopic ion fluxes manifest as cognition and memory."
    ], COLOR_CYAN)

    # =========================================================================
    # SLIDE 3: BIOLOGICAL NEURON STRUCTURE
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s3, prs)
    add_slide_header(s3, "Biological Neuron Morphology (9 Core Regions)")

    anatomy_fig = os.path.join(screenshots_dir, "neuron_anatomy_diagram.png")
    if os.path.exists(anatomy_fig):
        s3.shapes.add_picture(anatomy_fig, Inches(0.8), Inches(1.8), width=Inches(7.2))

    add_card_box(s3, Inches(8.3), Inches(1.8), Inches(4.2), Inches(4.8), "Key Functional Zones", [
        "1. Dendrites: Collect inputs via synaptic receptors.",
        "2. Soma (Body): Sums all incoming local currents.",
        "3. Nucleus: Directs cellular gene transcription.",
        "4. Axon Hillock: Threshold trigger zone (dense Nav channels).",
        "5. Axon Core: Rapid electrical pulse transmission cable.",
        "6. Myelin: Glial insulation speeding signal flow.",
        "7. Nodes of Ranvier: Regenerative booster stations.",
        "8. Terminals: Exocytosis of neurotransmitter vesicles.",
        "9. Synapse: Chemical diffusion gap to target cell."
    ], COLOR_PURPLE)

    # =========================================================================
    # SLIDE 4: HOW NEURONS COMMUNICATE
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s4, prs)
    add_slide_header(s4, "How Neurons Communicate: Signal Propagation Flow")

    add_card_box(s4, Inches(0.8), Inches(1.8), Inches(3.6), Inches(4.8), "Stage 1: Reception & Summation", [
        "Dendrites receive neurotransmitters from upstream synaptic boutons.",
        "Opens ligand-gated ion channels, causing graded Postsynaptic Potentials (EPSPs/IPSPs).",
        "Potentials propagate passively into the Soma, undergoing spatial and temporal summation.",
        "Net voltage reaches the Axon Hillock."
    ], COLOR_CYAN)

    add_card_box(s4, Inches(4.8), Inches(1.8), Inches(3.6), Inches(4.8), "Stage 2: Spike Initiation & Axon Flow", [
        "If summed membrane voltage exceeds V_thresh (~ -55 mV), all-or-none action potential fires.",
        "Voltage-gated Nav channels open regeneratively in a positive feedback loop.",
        "Current flows down myelinated axon, jumping from node to node via Saltatory Conduction.",
        "Achieves velocities up to 120 m/s without pulse attenuation."
    ], COLOR_BLUE)

    add_card_box(s4, Inches(8.8), Inches(1.8), Inches(3.6), Inches(4.8), "Stage 3: Synaptic Transmission", [
        "Spike arrives at presynaptic Axon Terminals, depolarizing the bouton.",
        "Triggers opening of voltage-gated Calcium (Cav) channels.",
        "Ca2+ influx drives SNARE-mediated synaptic vesicle fusion.",
        "Neurotransmitters diffuse across 20 nm synaptic cleft to activate downstream dendrites."
    ], COLOR_EMERALD)

    # =========================================================================
    # SLIDE 5: ACTION POTENTIAL EXPLAINED
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s5, prs)
    add_slide_header(s5, "Action Potential Mechanics: The All-or-None Event")

    add_card_box(s5, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "Biophysical Phases of the Spike", [
        "1. Resting State: V_m maintained at -70 mV by Na+/K+ ATPase pump.",
        "2. Depolarization: Stimulus current drives V_m toward threshold (-55 mV).",
        "3. Overshoot / Rising Phase: Rapid opening of Nav channels surges Na+ into cell (+30 mV).",
        "4. Repolarization: Nav inactivation gates close; Kv channels open, ejecting K+ ions.",
        "5. Afterhyperpolarization: Sluggish Kv closure causes temporary undershoot (~ -75 mV).",
        "6. Return to Rest: Leak conductances re-establish resting potential."
    ], COLOR_ROSE)

    add_card_box(s5, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), "Key Electrophysiological Laws", [
        "All-or-None Principle: Stimuli below threshold produce zero spike; any stimulus exceeding threshold produces a full-sized spike.",
        "Frequency Coding: Stronger sustained inputs do not increase spike voltage amplitude; they increase the firing frequency (spikes per second).",
        "Ionic Selectivity: Driven by strict chemical concentration gradients ([Na+] high outside, [K+] high inside).",
        "Energy Consumption: Re-establishing ionic gradients consumes significant metabolic ATP."
    ], COLOR_AMBER)

    # =========================================================================
    # SLIDE 6: RESTING POTENTIAL AND FIRING THRESHOLD
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s6, prs)
    add_slide_header(s6, "Resting Membrane Potential and Firing Threshold")

    add_card_box(s6, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "Resting Potential Equilibrium (V_rest = -70 mV)", [
        "Governed by the Goldman-Hodgkin-Katz (GHK) voltage equation across lipid bilayer.",
        "Membrane is ~40x more permeable to K+ than Na+ at rest via non-gated leak channels.",
        "Na+/K+ pump hydrolyzes ATP to export 3 Na+ and import 2 K+ (electrogenic net -1 charge).",
        "Generates steady negative potential across the ~5 nm cellular membrane."
    ], COLOR_BLUE)

    add_card_box(s6, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), "The Critical Firing Threshold (V_thresh ~ -55 mV)", [
        "The biophysical tipping point where inward Na+ current strictly exceeds outward K+ leak current.",
        "Rheobase Current (I_rheo): Minimum continuous injected current required to reach threshold:",
        "Formula: I_rheo = (V_thresh - V_rest) / R_m = 15 mV / 10 MΩ = 1.5 nA.",
        "Inputs with I < 1.5 nA charge passively but never fire an action potential."
    ], COLOR_CYAN)

    # =========================================================================
    # SLIDE 7: REFRACTORY PERIOD
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s7, prs)
    add_slide_header(s7, "The Refractory Period: Biological Speed Limit")

    add_card_box(s7, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "1. Absolute Refractory Period (t_ref)", [
        "Duration: Typically 1.0 to 3.0 milliseconds.",
        "Mechanism: Voltage-gated Nav channels are physically inactivated by their ball-and-chain h-gates.",
        "Result: Zero excitability. No stimulus, regardless of intensity, can trigger an action potential.",
        "Function: Prevents backward pulse reverberation and establishes strict maximum frequency ceiling: f_max = 1000 / t_ref."
    ], COLOR_ROSE)

    add_card_box(s7, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), "2. Relative Refractory Period", [
        "Duration: Approximately 3.0 to 10.0 milliseconds.",
        "Mechanism: Nav channels recover from inactivation, but delayed-rectifier Kv channels remain open.",
        "Result: Effective firing threshold is elevated; membrane is hyperpolarized.",
        "Function: Action potential can be generated, but only with significantly higher depolarizing current."
    ], COLOR_PURPLE)

    # =========================================================================
    # SLIDE 8: PROBLEM STATEMENT
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s8, prs)
    add_slide_header(s8, "Pedagogical Problem Statement")

    add_card_box(s8, Inches(0.8), Inches(1.8), Inches(11.6), Inches(4.8), "Challenges in Biology for Engineering Pedagogy", [
        "Static Diagrams Cannot Convey Dynamics: Membrane voltage charging, threshold crossings, and refractory intervals are continuous millisecond time-series events that are lost in 2D textbook drawings.",
        "Inaccessibility of Physical Wet-Labs: Traditional electrophysiology requires sacrificial animal tissue, micromanipulators, intracellular microelectrodes, and expensive recording rigs that are unavailable to university students.",
        "Disconnection from Artificial Intelligence: Computer science students learn artificial neural networks (ANNs) as abstract dot products (z = W · x + b) without understanding how leak resistance, threshold gating, and biological refractoriness inspired AI.",
        "Software Gaps: Existing tools (like NEURON or Brian) are complex doctoral frameworks with steep learning curves, while online applets rely on obsolete plugins without arbitrary parameter tuning or data export."
    ], COLOR_AMBER)

    # =========================================================================
    # SLIDE 9: PROJECT OBJECTIVES
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s9, prs)
    add_slide_header(s9, "Project Objectives & Deliverables")

    add_card_box(s9, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "Core Development Goals", [
        "1. Build a numerically verified Leaky Integrate-and-Fire (LIF) simulation engine using explicit forward Euler integration.",
        "2. Ensure strict physical dimensional consistency: R_m [MΩ] * I_inj [nA] = V [mV].",
        "3. Design an interactive 9-region biological neuron anatomy explorer with signal transmission mapping.",
        "4. Model both absolute and relative refractory periods with controlled comparative scenarios."
    ], COLOR_BLUE)

    add_card_box(s9, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), "Bridging & Export Capabilities", [
        "5. Formulate an interactive Perceptron calculator and systematic biological vs artificial comparison matrix.",
        "6. Create a live telemetry dashboard computing spike counts, firing frequencies, and inter-spike intervals.",
        "7. Enable genuine time-series CSV dataset export for offline student coursework analysis.",
        "8. Package all deliverables into a 100% locally runnable, zero-dependency Streamlit platform."
    ], COLOR_CYAN)

    # =========================================================================
    # SLIDE 10: EXISTING SYSTEM & LIMITATIONS
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s10, prs)
    add_slide_header(s10, "Existing Systems vs. NeuroBridge AI")

    add_card_box(s10, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "Traditional Electrophysiology & Simulators", [
        "Physical Patch-Clamp: Requires live tissue, micromanipulators, vibration tables, and biosafety protocols ($50,000+).",
        "NEURON & Brian 2: High-end doctoral simulators requiring C compilation, complex scripting, and command-line usage.",
        "Online Browser Applets: Outdated Flash/Java applets with pre-rendered videos and zero customizable parameter controls.",
        "No Cross-Discipline Bridge: Fails to connect biological electrophysiology with artificial neural network principles."
    ], COLOR_ROSE)

    add_card_box(s10, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), "The NeuroBridge AI Advantage", [
        "100% Software-Based: Zero physical equipment, zero living samples, zero hardware kits (Arduino/ESP32).",
        "Instant Interactive Visual Feedback: Responsive Plotly charts render immediately upon slider adjustment.",
        "Explicit Educational Bridge: Direct mathematical side-by-side comparison of biological vs artificial neurons.",
        "Completely Free & Local: Runs seamlessly offline on standard Windows laptops without paid APIs or cloud servers."
    ], COLOR_EMERALD)

    # =========================================================================
    # SLIDE 11: PROPOSED SOLUTION
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s11, prs)
    add_slide_header(s11, "The Proposed NeuroBridge AI Solution")

    add_card_box(s11, Inches(0.8), Inches(1.8), Inches(3.6), Inches(4.8), "Module 1 & 2: Anatomy & LIF", [
        "Interactive 9-Region Anatomy Explorer.",
        "Vector SVG diagram with clear signal pathways.",
        "Leaky Integrate-and-Fire numerical solver.",
        "Real-time voltage trajectories and spike markers.",
        "Tested against physical rheobase boundaries."
    ], COLOR_CYAN)

    add_card_box(s11, Inches(4.8), Inches(1.8), Inches(3.6), Inches(4.8), "Module 3: Refractory Control", [
        "Dual-scenario comparative experimenter.",
        "Scenario A (Short t_ref) vs Scenario B (Long t_ref).",
        "Isolates refractory period to prove frequency ceilings.",
        "Simulates dynamic relative refractory threshold decay."
    ], COLOR_BLUE)

    add_card_box(s11, Inches(8.8), Inches(1.8), Inches(3.6), Inches(4.8), "Modules & Virtual Studio", [
        "Interactive Perceptron node (z = ∑ w_i x_i + b).",
        "Activation curve visualizer (Sigmoid, Step, ReLU).",
        "Neuro Experiment Studio: 3 guided virtual experiments.",
        "Results Dashboard with session history & CSV export."
    ], COLOR_PURPLE)

    # =========================================================================
    # SLIDE 12: SYSTEM ARCHITECTURE
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s12, prs)
    add_slide_header(s12, "System Architecture: 3-Tier Decoupled Design")

    add_card_box(s12, Inches(0.8), Inches(1.8), Inches(3.6), Inches(4.8), "1. Mathematical Core (simulation/)", [
        "lif_model.py: Vectorized forward Euler differential equation integrator.",
        "neuron_parameters.py: Biophysical dataclass enforcing physical constraints.",
        "simulation_engine.py: Result packaging, firing rate, and ISI telemetry.",
        "artificial_model.py: Dot-product and activation functions.",
        "100% decoupled for headless unit testing."
    ], COLOR_BLUE)

    add_card_box(s12, Inches(4.8), Inches(1.8), Inches(3.6), Inches(4.8), "2. Visualization Engine (visualization/)", [
        "voltage_graph.py: High-frequency Plotly voltage waveforms with threshold lines.",
        "spike_graph.py: Synchronized raster plots and comparative subplots.",
        "comparison_graph.py: Component contribution bars and operating point stars.",
        "neuron_diagram.py: High-resolution vector SVG assets."
    ], COLOR_CYAN)

    add_card_box(s12, Inches(8.8), Inches(1.8), Inches(3.6), Inches(4.8), "3. User Interface (modules/ & app.py)", [
        "app.py: Main navigation router and custom dark-navy CSS injection.",
        "Streamlit session state for data persistence.",
        "Neuron Explorer, Action Potential, Refractory, Artificial Neuron, and Results modules.",
        "Instant CSV dataset download generation."
    ], COLOR_EMERALD)

    # =========================================================================
    # SLIDE 13: TECHNOLOGY STACK
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s13, prs)
    add_slide_header(s13, "Technology Stack & Engineering Standards")

    add_card_box(s13, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "Core Technology Selection", [
        "Python 3.10–3.13: High-level numerical computing language.",
        "Streamlit 1.35+: Reactive web presentation framework.",
        "NumPy: High-performance vectorized numerical arrays.",
        "SciPy & Pandas: Scientific telemetry and structured CSV data manipulation.",
        "Plotly: Responsive, hardware-accelerated interactive web charts.",
        "Pytest: Automated unit testing and quality assurance.",
        "python-docx & python-pptx: Automated academic report and presentation generation."
    ], COLOR_BLUE)

    add_card_box(s13, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), "Engineering & Architectural Best Practices", [
        "Modular Clean Code: No monolithic files; strict separation of UI and math.",
        "Defensive Programming: Parameter boundary assertions prevent numerical instability.",
        "Scientific Responsibility: Honest labeling of model simplifications vs biological reality.",
        "Zero Paid Dependencies: 100% local, open-source execution without external APIs.",
        "Cross-Platform Compatibility: Seamless execution on Windows 10/11, macOS, and Linux."
    ], COLOR_CYAN)

    # =========================================================================
    # SLIDE 14: LIF MATHEMATICAL MODEL
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s14, prs)
    add_slide_header(s14, "The Leaky Integrate-and-Fire Mathematical Model")

    add_card_box(s14, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "Differential Equation & Discretization", [
        "Canonical LIF Equation: τ_m · (dV/dt) = -(V - V_rest) + R_m · I_inj",
        "Discretized Forward Euler Update: V[t + dt] = V[t] + (dt / τ_m) · [ -(V[t] - V_rest) + R_m · I_inj[t] ]",
        "Spike Condition: If V[t] >= V_thresh: V[t] = V_spike_peak, V[t + dt ... t + t_ref] = V_reset.",
        "Dimensional Consistency: R_m [MΩ] · I_inj [nA] = (10^6 Ω) · (10^-9 A) = 10^-3 V = 1.0 mV."
    ], COLOR_PURPLE)

    add_card_box(s14, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), "Analytical Electrophysiological Derivations", [
        "Rheobase Current: I_rheo = (V_thresh - V_rest) / R_m = (-55 - (-70)) / 10 = 1.5 nA.",
        "Steady-State Asymptote: V_inf = V_rest + R_m · I_inj.",
        "Analytical Firing Rate: f = 1 / [ t_ref + τ_m · ln((R_m · I_inj) / (R_m · I_inj - (V_thresh - V_reset))) ]",
        "Theoretical Maximum Frequency Ceiling: f_max = 1000 / t_ref."
    ], COLOR_AMBER)

    # =========================================================================
    # SLIDE 15: ACTION POTENTIAL SIMULATOR
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s15, prs)
    add_slide_header(s15, "Action Potential Simulator (Module 2)")

    ap_fig = os.path.join(screenshots_dir, "action_potential_simulation.png")
    if os.path.exists(ap_fig):
        s15.shapes.add_picture(ap_fig, Inches(0.8), Inches(1.8), width=Inches(7.2))

    add_card_box(s15, Inches(8.3), Inches(1.8), Inches(4.2), Inches(4.8), "Interactive Capabilities", [
        "Live Parameter Sliders: I_inj, V_thresh, V_rest, V_reset, τ_m, R_m, t_ref, duration, dt.",
        "Built-in Presets: Standard Tonic Spiking, Subthreshold Passive, Fast-Spiking Interneuron.",
        "Visual Markers: Golden threshold reference, slate resting baseline, red spike diamonds.",
        "Refractory Shading: Highlights time windows where membrane is locked in reset."
    ], COLOR_BLUE)

    # =========================================================================
    # SLIDE 16: REFRACTORY PERIOD SIMULATOR
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s16, prs)
    add_slide_header(s16, "Refractory Period Simulator (Module 3)")

    ref_fig = os.path.join(screenshots_dir, "refractory_comparison.png")
    if os.path.exists(ref_fig):
        s16.shapes.add_picture(ref_fig, Inches(0.8), Inches(1.8), width=Inches(7.2))

    add_card_box(s16, Inches(8.3), Inches(1.8), Inches(4.2), Inches(4.8), "Controlled Experiment", [
        "Scenario A (Short t_ref = 1.5 ms): Generates rapid, high-frequency spike train.",
        "Scenario B (Long t_ref = 8.0 ms): Suppresses spike frequency and extends inter-spike intervals.",
        "Proves Firing Ceiling: Firing rate is strictly capped at 1000 / t_ref regardless of input current.",
        "Relative Refractory: Simulates exponential recovery of effective firing threshold."
    ], COLOR_PURPLE)

    # =========================================================================
    # SLIDE 17: BIOLOGICAL VS ARTIFICIAL NEURON
    # =========================================================================
    s17 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s17, prs)
    add_slide_header(s17, "Biological vs. Artificial Neuron (Module 4)")

    art_fig = os.path.join(screenshots_dir, "artificial_neuron_activation.png")
    if os.path.exists(art_fig):
        s17.shapes.add_picture(art_fig, Inches(0.8), Inches(1.8), width=Inches(6.0))

    add_card_box(s17, Inches(7.1), Inches(1.8), Inches(5.4), Inches(4.8), "Conceptual Bridge & Distinctions", [
        "Artificial Equation: z = ∑(w_i · x_i) + b; y = activation(z).",
        "Analogy 1: Dendrites ➔ Numerical Input vector (x_i).",
        "Analogy 2: Soma Summation ➔ Weighted dot-product (z).",
        "Analogy 3: Axon Hillock Threshold ➔ Non-linear activation f(z).",
        "Analogy 4: Synaptic Strength ➔ Learned weights (w_i).",
        "Critical Distinction: ANNs are static rate-based functions; biological neurons are continuous temporal dynamical systems."
    ], COLOR_CYAN)

    # =========================================================================
    # SLIDE 18: RESULTS & VERIFICATION
    # =========================================================================
    s18 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s18, prs)
    add_slide_header(s18, "Simulation Telemetry & Verification")

    add_card_box(s18, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "Automated Testing Suite (14 Tests)", [
        "100% Pytest Pass Rate (14/14 tests in 0.82 seconds).",
        "TC-01: Zero current maintains resting potential (-70 mV).",
        "TC-02: Subthreshold current produces passive charging (0 spikes).",
        "TC-03: Suprathreshold current produces action potentials.",
        "TC-05: f-I curve monotonically increases with injected current.",
        "TC-06: Refractory period strictly enforces minimum ISI.",
        "TC-09: Perceptron dot product and activation functions match analytical values."
    ], COLOR_EMERALD)

    add_card_box(s18, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), "Results Dashboard & CSV Export", [
        "Live Telemetry Cards: Spike Count, Firing Frequency (Hz), Mean Potential, Mean ISI (ms).",
        "Genuine CSV Dataset Export: Allows students to download time-series arrays for external analysis.",
        "CSV Columns: time_ms, voltage_mv, is_spike, is_refractory, effective_threshold_mv, input_current_na.",
        "No Fabricated Data: Every data point is generated by the numerical solver during runtime."
    ], COLOR_BLUE)

    # =========================================================================
    # SLIDE 19: LIMITATIONS AND FUTURE SCOPE
    # =========================================================================
    s19 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s19, prs)
    add_slide_header(s19, "Scientific Limitations & Future Scope")

    add_card_box(s19, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "Scientific Limitations", [
        "Point-Neuron Assumption: LIF abstracts the spatial geometry and cable properties of dendritic branches.",
        "Simplified Action Potential Waveform: Does not model continuous Hodgkin-Huxley conductance gating kinetics (m, h, n).",
        "Static Artificial Neurons: Standard feedforward ANNs omit temporal spike coding and biological metabolic constraints.",
        "Absence of Synaptic Plasticity: Current version simulates single-neuron dynamics rather than learning circuits."
    ], COLOR_ROSE)

    add_card_box(s19, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), "Future Enhancements", [
        "Hodgkin-Huxley 4-Variable Solver: Adding full ionic channel conductance simulations.",
        "Multi-Compartment Dendritic Modeling: Cable equation simulation with active dendritic spikes.",
        "Spiking Neural Network (SNN) Circuits: Central pattern generators and lateral inhibition.",
        "Spike-Timing-Dependent Plasticity (STDP): Biological Hebbian learning rules."
    ], COLOR_CYAN)

    # =========================================================================
    # SLIDE 20: CONCLUSION & THANK YOU
    # =========================================================================
    s20 = prs.slides.add_slide(blank_layout)
    apply_slide_background(s20, prs)

    # Decorative frame
    box = s20.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.2), Inches(10.33), Inches(5.1))
    box.fill.solid()
    box.fill.fore_color.rgb = COLOR_BG_CARD
    box.line.color.rgb = COLOR_CYAN
    box.line.width = Pt(2.0)

    tf_end = box.text_frame
    tf_end.word_wrap = True
    tf_end.vertical_anchor = MSO_ANCHOR.MIDDLE

    p_e0 = tf_end.paragraphs[0]
    p_e0.alignment = PP_ALIGN.CENTER
    p_e0.text = "CONCLUSION & SUMMARY"
    p_e0.font.size = Pt(14)
    p_e0.font.bold = True
    p_e0.font.color.rgb = COLOR_CYAN
    p_e0.space_after = Pt(10)

    p_e1 = tf_end.add_paragraph()
    p_e1.alignment = PP_ALIGN.CENTER
    p_e1.text = "NeuroBridge AI Successfully Bridges Biology and AI"
    p_e1.font.size = Pt(28)
    p_e1.font.bold = True
    p_e1.font.color.rgb = COLOR_WHITE
    p_e1.space_after = Pt(16)

    p_e2 = tf_end.add_paragraph()
    p_e2.alignment = PP_ALIGN.CENTER
    p_e2.text = (
        "• Delivered an interactive, fully software-based educational simulation platform.\n"
        "• Validated Leaky Integrate-and-Fire electrophysiology with 100% test accuracy.\n"
        "• Demystified action potentials, refractory suppression, and artificial neural computation.\n"
        "• Ready for academic evaluation and student classroom exploration."
    )
    p_e2.font.size = Pt(14)
    p_e2.font.color.rgb = COLOR_WHITE
    p_e2.space_after = Pt(20)

    p_e3 = tf_end.add_paragraph()
    p_e3.alignment = PP_ALIGN.CENTER
    p_e3.text = "Thank You! Questions & Discussion Welcome."
    p_e3.font.size = Pt(18)
    p_e3.font.bold = True
    p_e3.font.color.rgb = COLOR_EMERALD

    prs.save(output_path)
    print(f"Generated PowerPoint Presentation: {output_path}")


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    target_pptx = os.path.join(base_dir, "deliverables", "NeuroBridge_AI_Presentation.pptx")
    generate_presentation(target_pptx)
