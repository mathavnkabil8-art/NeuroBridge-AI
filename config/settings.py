"""
NeuroBridge AI — Configuration and Settings Module
Defines global constants, color palettes, simulation defaults,
biological reference metadata, and user interface styling options.
"""

from typing import Dict, Any

# ==============================================================================
# APPLICATION METADATA
# ==============================================================================
APP_TITLE = "NeuroBridge AI"
APP_SUBTITLE = "The Virtual Neuroscience Laboratory — Biological Neuron Simulation & Artificial Neural Network Comparison"
APP_VERSION = "2.1.0"
ACADEMIC_COURSE = "Biology for Engineering"
ACADEMIC_YEAR = "2026-2027"
SUBMISSION_DEADLINE = "17 November 2026"
TEAM_SIZE = 4

# ==============================================================================
# UI COLOR PALETTE — SCIENTIFIC LIGHT THEME
# ==============================================================================
THEME_COLORS = {
    "bg_dark": "#F5F8FC",         # Main background
    "bg_secondary": "#EEF3F9",    # Secondary background
    "bg_card": "#FFFFFF",         # Card background
    "bg_card_border": "#E2E8F0",  # Card border
    "primary": "#2563EB",         # Primary blue
    "secondary": "#0EA5E9",       # Secondary blue
    "secondary_blue": "#0EA5E9",  # Secondary blue
    "cyan": "#06B6D4",            # Accent cyan
    "electric_blue": "#2563EB",   # Primary blue accent
    "violet": "#7C3AED",          # Violet accent
    "firing_gold": "#D97706",     # Warning / biological firing (amber)
    "recovery_purple": "#7C3AED", # Recovery state (violet)
    "accent_purple": "#7C3AED",   # Violet
    "accent_emerald": "#16A34A",  # Success green
    "accent_rose": "#DC2626",     # Error / danger red
    "accent_amber": "#D97706",    # Warning amber
    "text_main": "#17243A",       # Main text
    "text_muted": "#64748B",      # Secondary text
    "grid_color": "#E2E8F0",      # Chart grid lines
}

# ==============================================================================
# DEFAULT SIMULATION PARAMETERS (BIOLOGICALLY REASONABLE EDUCATIONAL VALUES)
# ==============================================================================
# Dimensional consistency rule:
# Membrane Resistance R_m in Megaohms [MΩ] (1e6 Ω)
# Injected Current I_inj in Nanoamperes [nA] (1e-9 A)
# Product: 10^6 Ω * 10^-9 A = 10^-3 V = 1 Millivolt [mV]
# Hence: R_m [MΩ] * I_inj [nA] = V [mV]
DEFAULT_SIMULATION_PARAMS: Dict[str, float] = {
    "V_rest": -70.0,       # Resting membrane potential (mV)
    "V_thresh": -55.0,     # Firing threshold (mV)
    "V_reset": -70.0,      # Membrane reset potential after spike (mV)
    "tau_m": 20.0,         # Membrane time constant (ms) [tau = R * C]
    "R_m": 10.0,           # Membrane resistance (MΩ)
    "I_inj": 2.0,          # Injected external current (nA)
    "t_ref": 3.0,          # Absolute refractory period (ms)
    "rel_ref_decay": 5.0,  # Relative refractory decay time constant (ms)
    "duration": 100.0,     # Total simulation duration (ms)
    "dt": 0.1,             # Simulation integration step (ms)
    "spike_peak": 30.0,    # Visual spike indicator peak (mV) for graph
}

# Allowed parameter boundaries for stability and numerical safety
PARAM_BOUNDS = {
    "V_rest": {"min": -90.0, "max": -50.0, "step": 1.0, "unit": "mV"},
    "V_thresh": {"min": -65.0, "max": -35.0, "step": 1.0, "unit": "mV"},
    "V_reset": {"min": -90.0, "max": -55.0, "step": 1.0, "unit": "mV"},
    "tau_m": {"min": 2.0, "max": 50.0, "step": 1.0, "unit": "ms"},
    "R_m": {"min": 1.0, "max": 50.0, "step": 0.5, "unit": "MΩ"},
    "I_inj": {"min": 0.0, "max": 10.0, "step": 0.1, "unit": "nA"},
    "t_ref": {"min": 0.5, "max": 15.0, "step": 0.5, "unit": "ms"},
    "duration": {"min": 20.0, "max": 500.0, "step": 10.0, "unit": "ms"},
    "dt": {"min": 0.01, "max": 1.0, "step": 0.05, "unit": "ms"},
}

# Simulation Presets for educational exploration
SIMULATION_PRESETS = {
    "PRESET A — Subthreshold Input": {
        "V_rest": -70.0,
        "V_thresh": -55.0,
        "V_reset": -70.0,
        "tau_m": 20.0,
        "R_m": 10.0,
        "I_inj": 1.0,
        "t_ref": 3.0,
        "duration": 120.0,
        "dt": 0.1,
        "description": "Subthreshold excitation (1.0 nA < 1.5 nA rheobase). Membrane charges passively toward an asymptote of -60 mV without triggering any spikes."
    },
    "PRESET B — Threshold Reached": {
        "V_rest": -70.0,
        "V_thresh": -55.0,
        "V_reset": -70.0,
        "tau_m": 20.0,
        "R_m": 10.0,
        "I_inj": 2.2,
        "t_ref": 3.0,
        "duration": 150.0,
        "dt": 0.1,
        "description": "Suprathreshold excitation (2.2 nA > 1.5 nA rheobase). Produces regular rhythmic action potential firing with complete post-spike reset."
    },
    "PRESET C — Strong Input": {
        "V_rest": -70.0,
        "V_thresh": -55.0,
        "V_reset": -70.0,
        "tau_m": 20.0,
        "R_m": 10.0,
        "I_inj": 4.5,
        "t_ref": 3.0,
        "duration": 150.0,
        "dt": 0.1,
        "description": "High-intensity depolarizing drive (4.5 nA). Drives high-frequency firing bounded asymptotically by the 3 ms refractory ceiling."
    },
    "Fast-Spiking Interneuron": {
        "V_rest": -70.0,
        "V_thresh": -52.0,
        "V_reset": -65.0,
        "tau_m": 10.0,
        "R_m": 8.0,
        "I_inj": 3.5,
        "t_ref": 1.2,
        "duration": 120.0,
        "dt": 0.05,
        "description": "Short time constant (10 ms) and minimal refractory duration (1.2 ms) modeling rapid GABAergic cortical interneurons."
    },
    "Strong Refractory Suppression": {
        "V_rest": -70.0,
        "V_thresh": -55.0,
        "V_reset": -75.0,
        "tau_m": 25.0,
        "R_m": 10.0,
        "I_inj": 3.0,
        "t_ref": 8.0,
        "duration": 150.0,
        "dt": 0.1,
        "description": "Extended refractory period (8 ms) demonstrating strict capping of maximum firing frequency to 125 Hz."
    }
}

# ==============================================================================
# BIOLOGICAL NEURON ANATOMY METADATA (9 CORE REGIONS)
# ==============================================================================
NEURON_ANATOMY = {
    "dendrites": {
        "name": "Dendrites",
        "title": "Dendrites (Input Zone)",
        "biological_function": "Branch-like cytoplasmic projections that receive chemical signals (neurotransmitters) from upstream presynaptic neurons via synaptic junctions.",
        "transmission_role": "Convert chemical synaptic inputs into graded local electrical postsynaptic potentials (EPSPs and IPSPs) and conduct them passively towards the soma.",
        "student_explanation": "Think of dendrites as the antenna array of the cell. They collect incoming messages from thousands of neighboring cells simultaneously.",
        "educational_fact": "A single Purkinje cell in the human cerebellum can receive synaptic inputs from over 100,000 to 200,000 distinct presynaptic axons on its extensive dendritic arbor.",
        "order": 1,
        "color": "#38BDF8"
    },
    "soma": {
        "name": "Cell Body (Soma)",
        "title": "Cell Body / Soma (Integration Center)",
        "biological_function": "Contains the major cellular organelles, synthesizes proteins and neurotransmitters, and maintains metabolic homeostasis for the entire neuron.",
        "transmission_role": "Performs spatial and temporal summation of all excitatory and inhibitory postsynaptic electrical currents arriving from the dendrites.",
        "student_explanation": "The soma acts as the central processor or calculator. It sums up all the positive ('fire!') and negative ('don't fire!') incoming electrical signals.",
        "educational_fact": "Although the soma contains the cell nucleus and metabolic machinery, it typically occupies less than 10% of the neuron's total cellular surface area.",
        "order": 2,
        "color": "#818CF8"
    },
    "nucleus": {
        "name": "Nucleus",
        "title": "Cell Nucleus (Genetic Control)",
        "biological_function": "Houses the genomic DNA chromatin and directs gene transcription, RNA synthesis, and cellular replication/maintenance machinery.",
        "transmission_role": "Does not participate directly in millisecond-scale electrical signal propagation, but regulates long-term synaptic plasticity and receptor protein density.",
        "student_explanation": "The command center containing the blueprints (DNA). It doesn't conduct the electrical pulse, but produces the proteins needed for signal transmission.",
        "educational_fact": "Mature human central nervous system neurons are post-mitotic; their nuclei direct maintenance for up to a century without undergoing cell division.",
        "order": 3,
        "color": "#C084FC"
    },
    "axon_hillock": {
        "name": "Axon Hillock",
        "title": "Axon Hillock (Trigger Zone / Threshold Gate)",
        "biological_function": "Conical transition region connecting the soma to the initial segment of the axon, characterized by the highest localized density of voltage-gated sodium (Nav) channels.",
        "transmission_role": "The critical decision point. If net integrated membrane depolarization surpasses the firing threshold (~ -55 mV), an all-or-nothing action potential is initiated here.",
        "student_explanation": "The biological threshold trigger. If the summed voltage here reaches the magic number (threshold), it trips the wire and launches an action potential down the axon.",
        "educational_fact": "Nav channel density at the axon initial segment can exceed 1,000 to 2,000 channels per square micrometer—over 50 times denser than on the soma membrane.",
        "order": 4,
        "color": "#F43F5E"
    },
    "axon": {
        "name": "Axon",
        "title": "Axon (Transmission Cable)",
        "biological_function": "A long, slender cylindrical cytoplasmic extension (nerve fiber) that conducts action potentials over distances ranging from millimeters up to over a meter.",
        "transmission_role": "Propagates self-regenerating electrical action potentials away from the soma toward target effector cells or downstream neurons without signal decay.",
        "student_explanation": "The transmission cable. Like an insulated high-speed wire, it conveys the electrical impulse from the cell body to distant targets.",
        "educational_fact": "The longest axons in the human body belong to the sciatic nerve, running from the base of the spine to the big toe—reaching over 1 meter in length.",
        "order": 5,
        "color": "#F59E0B"
    },
    "myelin_sheath": {
        "name": "Myelin Sheath",
        "title": "Myelin Sheath (Electrical Insulator)",
        "biological_function": "Concentric lipid-rich membrane layers formed by supporting glial cells (Schwann cells in PNS, Oligodendrocytes in CNS) wrapped tightly around the axon.",
        "transmission_role": "Prevents transmembrane ionic current leakage, drastically increases membrane electrical resistance, and enables rapid saltatory signal conduction.",
        "student_explanation": "The plastic insulation wrapping an electrical cord. It keeps the current from leaking out and allows the signal to travel up to 100 times faster.",
        "educational_fact": "Myelination increases nerve conduction speed from ~1 m/s in unmyelinated fibers up to over 100-120 m/s (~430 km/h) in heavily myelinated motor axons.",
        "order": 6,
        "color": "#10B981"
    },
    "nodes_of_ranvier": {
        "name": "Nodes of Ranvier",
        "title": "Nodes of Ranvier (Regenerative Boosters)",
        "biological_function": "Microscopic periodic unmyelinated gaps (~1 μm) along the axon exposing the axolemma to extracellular fluid, densely packed with Nav and Kv ion channels.",
        "transmission_role": "Allows the action potential to rapidly jump from node to node (saltatory conduction), re-boosting the electrical impulse at each gap.",
        "student_explanation": "Recharging relay stations along the highway. Instead of crawling down the entire axon, the spike jumps from one node to the next at high speed.",
        "educational_fact": "Saltatory conduction (from the Latin 'saltare' meaning 'to leap') saves enormous metabolic energy because ion pumping is restricted solely to the tiny nodal gaps.",
        "order": 7,
        "color": "#06B6D4"
    },
    "axon_terminals": {
        "name": "Axon Terminals",
        "title": "Axon Terminals (Terminal Boutons / Output Zone)",
        "biological_function": "Specialized distal arborizations packed with synaptic vesicles loaded with neurotransmitters and voltage-gated calcium (Cav) channels.",
        "transmission_role": "Arrival of the electrical action potential triggers calcium influx, causing exocytosis of neurotransmitters into the synaptic cleft.",
        "student_explanation": "The broadcasting station. The electrical signal arrives here and triggers the release of chemical courier molecules to cross over to the next cell.",
        "educational_fact": "A single synaptic vesicle contains roughly 5,000 molecules of neurotransmitter (such as glutamate or acetylcholine), released within 0.2 milliseconds of calcium entry.",
        "order": 8,
        "color": "#EC4899"
    },
    "synapse": {
        "name": "Synapse",
        "title": "Synaptic Cleft (Communication Junction)",
        "biological_function": "Sub-microscopic (~20–40 nm) fluid-filled gap between the presynaptic axon terminal and postsynaptic target membrane containing neurotransmitter receptors.",
        "transmission_role": "Transforms the presynaptic electrical pulse into a chemical diffusion gradient, activating postsynaptic ligand-gated ion channels.",
        "student_explanation": "The bridge or ferry crossing. The signal transforms from electrical to chemical to bridge the tiny gap before continuing as an electrical signal in the next neuron.",
        "educational_fact": "Neurotransmitters diffuse across the 20 nm synaptic cleft in less than 50 microseconds, allowing rapid synaptic transmission across billions of junctions.",
        "order": 9,
        "color": "#A855F7"
    }
}

SIGNAL_TRANSMISSION_PATH = [
    "dendrites",
    "soma",
    "axon_hillock",
    "axon",
    "axon_terminals",
    "synapse"
]

# ==============================================================================
# BIOLOGICAL VS ARTIFICIAL COMPARISON MATRIX
# ==============================================================================
BIO_VS_ARTIFICIAL_COMPARISON = [
    {
        "feature": "Input Reception",
        "biological": "Dendrites receive chemical inputs via neurotransmitters at thousands of synaptic sites.",
        "artificial": "Input vector [x1, x2, ..., xn] takes continuous or discrete numerical values.",
        "analogy_quality": "Moderate: Biological inputs are dynamic, stochastic, and spatially distributed; artificial inputs are synchronized floating-point scalars."
    },
    {
        "feature": "Signal Integration",
        "biological": "Soma integrates continuous post-synaptic voltages non-linearly across continuous space and time (spatio-temporal summation).",
        "artificial": "Scalar weighted summation: z = ∑(wi * xi) + b (instantaneous linear dot product).",
        "analogy_quality": "High conceptual analogy, but biological integration is governed by non-linear cable equations and passive leak currents."
    },
    {
        "feature": "Thresholding & Firing",
        "biological": "Axon hillock triggers an all-or-none ~100 mV action potential when V_m exceeds V_thresh (~ -55 mV).",
        "artificial": "Activation function f(z) maps the scalar sum to a non-linear continuous or binary output.",
        "analogy_quality": "High: Both convert graded subthreshold inputs into decisive activation outputs."
    },
    {
        "feature": "Signal Output",
        "biological": "Discrete binary all-or-nothing electrical voltage spikes (frequency/timing coded).",
        "artificial": "Continuous rate-based scalar output y = f(z) ∈ [0, 1] or ℝ (e.g., Sigmoid, ReLU).",
        "analogy_quality": "Moderate: Artificial activation models average firing rate, abstracting away millisecond temporal spike timing."
    },
    {
        "feature": "Connection Strength",
        "biological": "Synaptic efficacy determined by vesicle count, receptor density, and dendritic spine morphology.",
        "artificial": "Numerical scalar weight parameters (w_i) stored in memory matrices.",
        "analogy_quality": "Strong analogy: Hebbian plasticity ('fire together, wire together') inspired backpropagation and gradient descent."
    },
    {
        "feature": "Adaptation & Learning",
        "biological": "Long-Term Potentiation (LTP), Long-Term Depression (LTD), homeostatic plasticity, and neuromodulation.",
        "artificial": "Optimization via Loss gradients, Backpropagation, and SGD/Adam weight adjustments.",
        "analogy_quality": "Low-to-moderate: Real brains do not compute non-local global backpropagation derivatives across biological tissue."
    },
    {
        "feature": "Temporal Dynamics & Refractoriness",
        "biological": "Strict refractory periods enforce a refractory ceiling (~200–500 Hz max) and history dependence.",
        "artificial": "Standard feed-forward artificial neurons have zero refractory memory (static memoryless evaluation).",
        "analogy_quality": "Critical divergence: Biological neurons are intrinsically dynamical systems; feedforward ANNs are static functions."
    }
]
