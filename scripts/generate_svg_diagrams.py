"""
Script to generate clean scientific vector SVG diagrams for NeuroBridge AI Documentation
1. system_architecture.svg
2. application_workflow.svg
3. biological_learning_workflow.svg
4. computational_simulation_flowchart.svg
"""

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
diagrams_dir = os.path.join(BASE_DIR, "NeuroBridge_AI_Final_Documentation", "diagrams")
os.makedirs(diagrams_dir, exist_ok=True)

# 1. System Architecture SVG
svg_architecture = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 650" width="100%" height="100%" style="background:#F8FAFC; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.06"/>
    </filter>
    <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563EB"/>
    </marker>
  </defs>

  <!-- Title Header -->
  <rect x="30" y="25" width="940" height="60" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" filter="url(#shadow)"/>
  <text x="60" y="62" font-size="20" font-weight="800" fill="#17243A">NEUROBRIDGE AI — MULTI-TIER SYSTEM ARCHITECTURE</text>
  <text x="690" y="61" font-size="12" font-weight="600" fill="#64748B">Course: Biology for Engineering | Streamlit 1.52.2</text>

  <!-- LAYER 1: Presentation & Web UI Layer -->
  <g transform="translate(30, 110)">
    <rect width="940" height="105" rx="10" fill="#FFFFFF" stroke="#BFDBFE" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="0" y="0" width="12" height="105" rx="3" fill="#2563EB"/>
    <text x="30" y="32" font-size="15" font-weight="700" fill="#1E3A8A">1. PRESENTATION &amp; USER INTERFACE LAYER (app.py &amp; assets/styles.css)</text>
    <text x="30" y="52" font-size="12" fill="#64748B">Single-page application orchestrator with centralized session telemetry, sidebar routing, and scientific light design system.</text>
    
    <!-- Badges / Components -->
    <rect x="30" y="65" width="135" height="28" rx="6" fill="#EFF6FF" stroke="#DBEAFE"/>
    <text x="40" y="84" font-size="11" font-weight="600" fill="#1E40AF">Overview Dashboard</text>

    <rect x="175" y="65" width="135" height="28" rx="6" fill="#EFF6FF" stroke="#DBEAFE"/>
    <text x="187" y="84" font-size="11" font-weight="600" fill="#1E40AF">Neuron Explorer</text>

    <rect x="320" y="65" width="145" height="28" rx="6" fill="#EFF6FF" stroke="#DBEAFE"/>
    <text x="330" y="84" font-size="11" font-weight="600" fill="#1E40AF">Action Potential Lab</text>

    <rect x="475" y="65" width="145" height="28" rx="6" fill="#EFF6FF" stroke="#DBEAFE"/>
    <text x="483" y="84" font-size="11" font-weight="600" fill="#1E40AF">Refractory Period Lab</text>

    <rect x="630" y="65" width="145" height="28" rx="6" fill="#EFF6FF" stroke="#DBEAFE"/>
    <text x="637" y="84" font-size="11" font-weight="600" fill="#1E40AF">Bio vs Artificial ANN</text>

    <rect x="785" y="65" width="170" height="28" rx="6" fill="#EFF6FF" stroke="#DBEAFE"/>
    <text x="793" y="84" font-size="11" font-weight="600" fill="#1E40AF">Experiment &amp; Dashboard</text>
  </g>

  <!-- Connectors Layer 1 to Layer 2 -->
  <line x1="500" y1="215" x2="500" y2="245" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- LAYER 2: Application Controller & Module Logic -->
  <g transform="translate(30, 245)">
    <rect width="940" height="110" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="0" y="0" width="12" height="110" rx="3" fill="#0EA5E9"/>
    <text x="30" y="32" font-size="15" font-weight="700" fill="#0369A1">2. CONTROLLER &amp; SCIENTIFIC MODULE ROUTING (modules/)</text>
    <text x="30" y="52" font-size="12" fill="#64748B">Modular view controllers managing parameter validations, callback event loops, preset injection, and telemetry dispatch.</text>

    <rect x="30" y="68" width="205" height="30" rx="6" fill="#F0F9FF" stroke="#BAE6FD"/>
    <text x="42" y="88" font-size="11" font-weight="600" fill="#0369A1">neuron_explorer.py (8 Stages)</text>

    <rect x="245" y="68" width="225" height="30" rx="6" fill="#F0F9FF" stroke="#BAE6FD"/>
    <text x="257" y="88" font-size="11" font-weight="600" fill="#0369A1">action_potential.py (LIF Solver)</text>

    <rect x="480" y="68" width="225" height="30" rx="6" fill="#F0F9FF" stroke="#BAE6FD"/>
    <text x="490" y="88" font-size="11" font-weight="600" fill="#0369A1">refractory_period.py (Subplots)</text>

    <rect x="715" y="68" width="240" height="30" rx="6" fill="#F0F9FF" stroke="#BAE6FD"/>
    <text x="725" y="88" font-size="11" font-weight="600" fill="#0369A1">experiment_studio.py (Missions)</text>
  </g>

  <!-- Connectors Layer 2 to Layer 3 -->
  <line x1="300" y1="355" x2="300" y2="385" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="700" y1="355" x2="700" y2="385" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- LAYER 3: Core Simulation Engine & Modeling -->
  <g transform="translate(30, 385)">
    <rect width="455" height="130" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="0" y="0" width="12" height="130" rx="3" fill="#16A34A"/>
    <text x="30" y="32" font-size="15" font-weight="700" fill="#15803D">3A. BIOLOGICAL SIMULATION (simulation/)</text>
    <text x="30" y="52" font-size="11.5" fill="#64748B">Forward Euler numerical ODE integrator for Leaky Integrate-and-Fire.</text>

    <rect x="30" y="68" width="400" height="24" rx="4" fill="#F0FDF4" stroke="#DCFCE7"/>
    <text x="40" y="85" font-size="11" font-weight="600" fill="#166534">lif_model.py: tau_m dV/dt = -(V - V_rest) + R_m * I_inj</text>

    <rect x="30" y="96" width="400" height="24" rx="4" fill="#F0FDF4" stroke="#DCFCE7"/>
    <text x="40" y="113" font-size="11" font-weight="600" fill="#166534">neuron_parameters.py &amp; simulation_engine.py: Boundaries &amp; Results</text>
  </g>

  <!-- LAYER 3B: Artificial Neural Network Engine -->
  <g transform="translate(515, 385)">
    <rect width="455" height="130" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="0" y="0" width="12" height="130" rx="3" fill="#7C3AED"/>
    <text x="30" y="32" font-size="15" font-weight="700" fill="#6D28D9">3B. ARTIFICIAL COMPUTATION (simulation/)</text>
    <text x="30" y="52" font-size="11.5" fill="#64748B">Vectorized scalar dot-product perceptron and activation transforms.</text>

    <rect x="30" y="68" width="400" height="24" rx="4" fill="#FAF5FF" stroke="#F3E8FF"/>
    <text x="40" y="85" font-size="11" font-weight="600" fill="#581C87">artificial_model.py: z = sum(w_i * x_i) + b | y = f(z)</text>

    <rect x="30" y="96" width="400" height="24" rx="4" fill="#FAF5FF" stroke="#F3E8FF"/>
    <text x="40" y="113" font-size="11" font-weight="600" fill="#581C87">Activations: Sigmoid, Step (McCulloch-Pitts), ReLU, Tanh</text>
  </g>

  <!-- Connectors to Visualization Layer -->
  <line x1="500" y1="515" x2="500" y2="540" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- LAYER 4: Visualization & Rendering Subsystem -->
  <g transform="translate(30, 540)">
    <rect width="940" height="85" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="0" y="0" width="12" height="85" rx="3" fill="#D97706"/>
    <text x="30" y="28" font-size="14" font-weight="700" fill="#B45309">4. VISUALIZATION &amp; SCIENTIFIC PLOTTING SUBSYSTEM (visualization/ &amp; utils/)</text>
    
    <text x="30" y="52" font-size="11.5" fill="#64748B">• Plotly Express/Graph Objects: Interactive membrane voltage traces V_m(t), dual-scenario subplots, f-I frequency curves, raster plots.</text>
    <text x="30" y="70" font-size="11.5" fill="#64748B">• Base64 Dynamic SVG: 9-region anatomy explorer, 8-stage live electrochemical signal animator, and real-time neural digital twin.</text>
  </g>
</svg>"""

with open(os.path.join(diagrams_dir, "system_architecture.svg"), "w", encoding="utf-8") as f:
    f.write(svg_architecture)

# 2. Application Workflow SVG
svg_app_workflow = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 650" width="100%" height="100%" style="background:#F8FAFC; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.06"/>
    </filter>
    <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563EB"/>
    </marker>
  </defs>

  <rect x="30" y="25" width="940" height="60" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" filter="url(#shadow)"/>
  <text x="60" y="62" font-size="20" font-weight="800" fill="#17243A">NEUROBRIDGE AI — APPLICATION EXECUTION WORKFLOW</text>
  <text x="690" y="61" font-size="12" font-weight="600" fill="#64748B">Event-Driven State Engine | Streamlit Runtime</text>

  <!-- Step 1: User Launch / Entry -->
  <g transform="translate(40, 120)">
    <rect width="180" height="130" rx="8" fill="#FFFFFF" stroke="#2563EB" stroke-width="2" filter="url(#shadow)"/>
    <circle cx="90" cy="35" r="18" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.5"/>
    <text x="90" y="41" font-size="14" font-weight="800" fill="#2563EB" text-anchor="middle">1</text>
    <text x="90" y="75" font-size="13" font-weight="700" fill="#17243A" text-anchor="middle">User Launches App</text>
    <text x="90" y="95" font-size="11" fill="#64748B" text-anchor="middle">streamlit run app.py</text>
    <text x="90" y="112" font-size="10" fill="#16A34A" text-anchor="middle">Default sim computed</text>
  </g>

  <line x1="220" y1="185" x2="265" y2="185" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Step 2: Session State Initialization -->
  <g transform="translate(270, 120)">
    <rect width="200" height="130" rx="8" fill="#FFFFFF" stroke="#0EA5E9" stroke-width="1.5" filter="url(#shadow)"/>
    <circle cx="100" cy="35" r="18" fill="#F0F9FF" stroke="#0EA5E9" stroke-width="1.5"/>
    <text x="100" y="41" font-size="14" font-weight="800" fill="#0EA5E9" text-anchor="middle">2</text>
    <text x="100" y="75" font-size="13" font-weight="700" fill="#17243A" text-anchor="middle">Session State Bootstrap</text>
    <text x="100" y="95" font-size="11" fill="#64748B" text-anchor="middle">Init simulation_history</text>
    <text x="100" y="112" font-size="11" fill="#64748B" text-anchor="middle">Init missions_completed</text>
  </g>

  <line x1="470" y1="185" x2="515" y2="185" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Step 3: Sidebar Router & Selection -->
  <g transform="translate(520, 120)">
    <rect width="200" height="130" rx="8" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.5" filter="url(#shadow)"/>
    <circle cx="100" cy="35" r="18" fill="#FAF5FF" stroke="#7C3AED" stroke-width="1.5"/>
    <text x="100" y="41" font-size="14" font-weight="800" fill="#7C3AED" text-anchor="middle">3</text>
    <text x="100" y="75" font-size="13" font-weight="700" fill="#17243A" text-anchor="middle">Module Router</text>
    <text x="100" y="95" font-size="11" fill="#64748B" text-anchor="middle">User selects active view</text>
    <text x="100" y="112" font-size="10" fill="#7C3AED" text-anchor="middle">navigate_to() synced</text>
  </g>

  <line x1="720" y1="185" x2="765" y2="185" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Step 4: Active Module Dispatch -->
  <g transform="translate(770, 120)">
    <rect width="190" height="130" rx="8" fill="#FFFFFF" stroke="#D97706" stroke-width="1.5" filter="url(#shadow)"/>
    <circle cx="95" cy="35" r="18" fill="#FEF3C7" stroke="#D97706" stroke-width="1.5"/>
    <text x="95" y="41" font-size="14" font-weight="800" fill="#D97706" text-anchor="middle">4</text>
    <text x="95" y="75" font-size="13" font-weight="700" fill="#17243A" text-anchor="middle">Render Target View</text>
    <text x="95" y="95" font-size="11" fill="#64748B" text-anchor="middle">Action Potential /</text>
    <text x="95" y="112" font-size="11" fill="#64748B" text-anchor="middle">Explorer / Comparison</text>
  </g>

  <!-- Branch down from Step 4 -->
  <line x1="865" y1="250" x2="865" y2="300" stroke="#2563EB" stroke-width="2"/>
  <line x1="865" y1="300" x2="500" y2="300" stroke="#2563EB" stroke-width="2"/>
  <line x1="500" y1="300" x2="500" y2="330" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Step 5: Parameter Adjustment & Validation -->
  <g transform="translate(340, 335)">
    <rect width="320" height="120" rx="8" fill="#FFFFFF" stroke="#2563EB" stroke-width="2" filter="url(#shadow)"/>
    <circle cx="160" cy="30" r="16" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.5"/>
    <text x="160" y="35" font-size="13" font-weight="800" fill="#2563EB" text-anchor="middle">5</text>
    <text x="160" y="65" font-size="13" font-weight="700" fill="#17243A" text-anchor="middle">User Interaction &amp; Validation</text>
    <text x="160" y="85" font-size="11" fill="#64748B" text-anchor="middle">Sliders / Presets / Mission Controls updated</text>
    <text x="160" y="102" font-size="11" fill="#16A34A" text-anchor="middle">NeuronParameters bounds validation pass</text>
  </g>

  <line x1="340" y1="395" x2="245" y2="395" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Step 6: Simulation Execution & Telemetry -->
  <g transform="translate(40, 335)">
    <rect width="200" height="120" rx="8" fill="#FFFFFF" stroke="#16A34A" stroke-width="1.5" filter="url(#shadow)"/>
    <circle cx="100" cy="30" r="16" fill="#F0FDF4" stroke="#16A34A" stroke-width="1.5"/>
    <text x="100" y="35" font-size="13" font-weight="800" fill="#16A34A" text-anchor="middle">6</text>
    <text x="100" y="65" font-size="13" font-weight="700" fill="#17243A" text-anchor="middle">Forward Euler Solver</text>
    <text x="100" y="85" font-size="11" fill="#64748B" text-anchor="middle">simulate_lif() computes</text>
    <text x="100" y="102" font-size="11" fill="#64748B" text-anchor="middle">V(t), spikes, frequencies</text>
  </g>

  <line x1="140" y1="455" x2="140" y2="505" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Step 7: Reactive UI Render & Export -->
  <g transform="translate(40, 510)">
    <rect width="920" height="100" rx="8" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="0" y="0" width="10" height="100" rx="2" fill="#2563EB"/>
    <text x="30" y="30" font-size="14" font-weight="700" fill="#17243A">7. REACTIVE VISUALIZATION RENDERING &amp; EVIDENCE EXPORT</text>
    <text x="30" y="52" font-size="11.5" fill="#64748B">• KPI Metric Cards: Resting (-70 mV), Peak (30 mV), Firing Rate (Hz), Rheobase, Current (nA), and Refractory State.</text>
    <text x="30" y="70" font-size="11.5" fill="#64748B">• Interactive Plotly Canvas: Membrane trace V(t) with 7 phase annotations, multi-run comparison overlays, and time-series scrubber.</text>
    <text x="30" y="88" font-size="11.5" fill="#16A34A">• Data Persistence &amp; CSV Export: Verified CSV file download with timestamp, full V(t) arrays, and current step telemetry.</text>
  </g>
</svg>"""

with open(os.path.join(diagrams_dir, "application_workflow.svg"), "w", encoding="utf-8") as f:
    f.write(svg_app_workflow)

# 3. Biological Learning Workflow SVG
svg_bio_workflow = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 650" width="100%" height="100%" style="background:#F8FAFC; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.06"/>
    </filter>
    <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563EB"/>
    </marker>
  </defs>

  <rect x="30" y="25" width="940" height="60" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" filter="url(#shadow)"/>
  <text x="60" y="62" font-size="20" font-weight="800" fill="#17243A">BIOLOGICAL NEURON LEARNING &amp; SIGNAL TRANSDUCTION WORKFLOW</text>
  <text x="730" y="61" font-size="12" font-weight="600" fill="#64748B">8-Stage Signal Propagation Pipeline</text>

  <!-- 4 Core Functional Stages -->
  <!-- Stage A: Reception -->
  <g transform="translate(40, 115)">
    <rect width="210" height="230" rx="8" fill="#FFFFFF" stroke="#38BDF8" stroke-width="2" filter="url(#shadow)"/>
    <rect x="0" y="0" width="210" height="38" rx="8" fill="#F0F9FF"/>
    <text x="105" y="25" font-size="13" font-weight="800" fill="#0369A1" text-anchor="middle">PHASE 1: RECEPTION</text>
    
    <text x="15" y="65" font-size="12" font-weight="700" fill="#17243A">Dendritic Synapses</text>
    <text x="15" y="85" font-size="11" fill="#64748B">• Presynaptic neurotransmitters diffuse across 20-40 nm synaptic cleft.</text>
    <text x="15" y="120" font-size="11" fill="#64748B">• Ligand-gated channels open; Na+ or Cl- ions permeate.</text>
    <text x="15" y="160" font-size="11" fill="#64748B">• Graded postsynaptic potentials (EPSP / IPSP) generated.</text>
    <rect x="15" y="190" width="180" height="26" rx="4" fill="#E0F2FE"/>
    <text x="25" y="207" font-size="10.5" font-weight="700" fill="#0369A1">Continuous &amp; Graded Signal</text>
  </g>

  <line x1="250" y1="230" x2="275" y2="230" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Stage B: Integration -->
  <g transform="translate(280, 115)">
    <rect width="210" height="230" rx="8" fill="#FFFFFF" stroke="#818CF8" stroke-width="2" filter="url(#shadow)"/>
    <rect x="0" y="0" width="210" height="38" rx="8" fill="#EEF2FF"/>
    <text x="105" y="25" font-size="13" font-weight="800" fill="#4338CA" text-anchor="middle">PHASE 2: INTEGRATION</text>
    
    <text x="15" y="65" font-size="12" font-weight="700" fill="#17243A">Soma Summation</text>
    <text x="15" y="85" font-size="11" fill="#64748B">• Spatial summation combines inputs from multiple dendrites.</text>
    <text x="15" y="120" font-size="11" fill="#64748B">• Temporal summation combines rapid successive inputs.</text>
    <text x="15" y="160" font-size="11" fill="#64748B">• Net depolarizing current flows toward axon hillock.</text>
    <rect x="15" y="190" width="180" height="26" rx="4" fill="#E0E7FF"/>
    <text x="25" y="207" font-size="10.5" font-weight="700" fill="#4338CA">Passive Electrotonic Current</text>
  </g>

  <line x1="490" y1="230" x2="515" y2="230" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Stage C: Triggering -->
  <g transform="translate(520, 115)">
    <rect width="210" height="230" rx="8" fill="#FFFFFF" stroke="#F43F5E" stroke-width="2" filter="url(#shadow)"/>
    <rect x="0" y="0" width="210" height="38" rx="8" fill="#FFF1F2"/>
    <text x="105" y="25" font-size="13" font-weight="800" fill="#BE123C" text-anchor="middle">PHASE 3: THRESHOLDING</text>
    
    <text x="15" y="65" font-size="12" font-weight="700" fill="#17243A">Axon Hillock Gate</text>
    <text x="15" y="85" font-size="11" fill="#64748B">• High density of voltage-gated Nav channels (~1000/μm²).</text>
    <text x="15" y="120" font-size="11" fill="#64748B">• V_m crosses ~ -55 mV threshold: massive Na+ influx.</text>
    <text x="15" y="160" font-size="11" fill="#64748B">• All-or-none ~100 mV action potential spike triggered.</text>
    <rect x="15" y="190" width="180" height="26" rx="4" fill="#FFE4E6"/>
    <text x="25" y="207" font-size="10.5" font-weight="700" fill="#BE123C">All-or-None Decision Gate</text>
  </g>

  <line x1="730" y1="230" x2="755" y2="230" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Stage D: Transmission -->
  <g transform="translate(760, 115)">
    <rect width="200" height="230" rx="8" fill="#FFFFFF" stroke="#10B981" stroke-width="2" filter="url(#shadow)"/>
    <rect x="0" y="0" width="200" height="38" rx="8" fill="#ECFDF5"/>
    <text x="100" y="25" font-size="13" font-weight="800" fill="#047857" text-anchor="middle">PHASE 4: TRANSMISSION</text>
    
    <text x="15" y="65" font-size="12" font-weight="700" fill="#17243A">Axon &amp; Terminals</text>
    <text x="15" y="85" font-size="11" fill="#64748B">• Saltatory conduction jumps node to node (100 m/s).</text>
    <text x="15" y="120" font-size="11" fill="#64748B">• Action potential arrives at axon terminals.</text>
    <text x="15" y="160" font-size="11" fill="#64748B">• Cav channels open; synaptic vesicles exocytose.</text>
    <rect x="15" y="190" width="170" height="26" rx="4" fill="#D1FAE5"/>
    <text x="25" y="207" font-size="10.5" font-weight="700" fill="#047857">Chemical Exocytosis</text>
  </g>

  <!-- Biological vs Artificial Learning Bridge Table -->
  <g transform="translate(40, 375)">
    <rect width="920" height="240" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="0" y="0" width="920" height="40" rx="10" fill="#EEF2FF"/>
    <text x="30" y="26" font-size="14" font-weight="800" fill="#1E3A8A">BIOLOGICAL VS ARTIFICIAL NEURONAL COMPUTATION MATRIX</text>

    <!-- Column Headers -->
    <text x="30" y="65" font-size="12" font-weight="700" fill="#64748B">COMPUTATIONAL STAGE</text>
    <text x="250" y="65" font-size="12" font-weight="700" fill="#2563EB">BIOLOGICAL NEURON (LIF MODEL)</text>
    <text x="610" y="65" font-size="12" font-weight="700" fill="#7C3AED">ARTIFICIAL NEURON (PERCEPTRON)</text>

    <line x1="20" y1="75" x2="900" y2="75" stroke="#E2E8F0" stroke-width="1"/>

    <!-- Row 1 -->
    <text x="30" y="98" font-size="11.5" font-weight="600" fill="#17243A">1. Input Transduction</text>
    <text x="250" y="98" font-size="11" fill="#334155">Neurotransmitter binding across thousands of dendritic spines</text>
    <text x="610" y="98" font-size="11" fill="#334155">Scalar floating-point feature vector x = [x1, x2, ..., xn]</text>

    <!-- Row 2 -->
    <text x="30" y="128" font-size="11.5" font-weight="600" fill="#17243A">2. Signal Integration</text>
    <text x="250" y="128" font-size="11" fill="#334155">Continuous spatio-temporal summation &amp; leak: tau_m dV/dt</text>
    <text x="610" y="128" font-size="11" fill="#334155">Linear matrix dot-product plus bias: z = w·x + b</text>

    <!-- Row 3 -->
    <text x="30" y="158" font-size="11.5" font-weight="600" fill="#17243A">3. Firing &amp; Threshold</text>
    <text x="250" y="158" font-size="11" fill="#334155">All-or-none action potential triggered when V_m &gt;= -55 mV</text>
    <text x="610" y="158" font-size="11" fill="#334155">Activation function non-linearity: y = Sigmoid / ReLU / Step</text>

    <!-- Row 4 -->
    <text x="30" y="188" font-size="11.5" font-weight="600" fill="#17243A">4. Temporal Dynamics</text>
    <text x="250" y="188" font-size="11" fill="#334155">Strict absolute &amp; relative refractory periods limit f_max</text>
    <text x="610" y="188" font-size="11" fill="#334155">Memoryless feedforward operation; no refractory ceiling</text>

    <!-- Row 5 -->
    <text x="30" y="218" font-size="11.5" font-weight="600" fill="#17243A">5. Learning Paradigm</text>
    <text x="250" y="218" font-size="11" fill="#334155">Hebbian STDP: "Neurons that fire together, wire together"</text>
    <text x="610" y="218" font-size="11" fill="#334155">Backpropagation &amp; gradient descent with global loss function</text>
  </g>
</svg>"""

with open(os.path.join(diagrams_dir, "biological_learning_workflow.svg"), "w", encoding="utf-8") as f:
    f.write(svg_bio_workflow)

# 4. Computational Simulation Flowchart SVG
svg_sim_flowchart = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 650" width="100%" height="100%" style="background:#F8FAFC; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.06"/>
    </filter>
    <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563EB"/>
    </marker>
  </defs>

  <rect x="30" y="25" width="940" height="60" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" filter="url(#shadow)"/>
  <text x="60" y="62" font-size="20" font-weight="800" fill="#17243A">COMPUTATIONAL SIMULATION ENGINE — NUMERICAL INTEGRATION FLOWCHART</text>
  <text x="710" y="61" font-size="12" font-weight="600" fill="#64748B">Forward Euler Differential Solver (dt = 0.1 ms)</text>

  <!-- Flowchart Stages -->
  <!-- Box 1: Start & Parameters -->
  <g transform="translate(60, 115)">
    <rect width="250" height="85" rx="8" fill="#FFFFFF" stroke="#2563EB" stroke-width="2" filter="url(#shadow)"/>
    <text x="125" y="32" font-size="13" font-weight="800" fill="#2563EB" text-anchor="middle">1. INITIALIZE PARAMETERS</text>
    <text x="125" y="52" font-size="11" fill="#64748B" text-anchor="middle">V_rest = -70 mV, V_thresh = -55 mV</text>
    <text x="125" y="68" font-size="11" fill="#64748B" text-anchor="middle">tau_m = 20 ms, R_m = 10 MΩ, I_inj = 2 nA</text>
  </g>

  <line x1="310" y1="157" x2="365" y2="157" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Box 2: Time Discretization -->
  <g transform="translate(370, 115)">
    <rect width="260" height="85" rx="8" fill="#FFFFFF" stroke="#0EA5E9" stroke-width="1.5" filter="url(#shadow)"/>
    <text x="130" y="32" font-size="13" font-weight="800" fill="#0EA5E9" text-anchor="middle">2. DISCRETIZE TIME GRID</text>
    <text x="130" y="52" font-size="11" fill="#64748B" text-anchor="middle">t = [0.0, 0.1, 0.2, ..., duration] ms</text>
    <text x="130" y="68" font-size="11" fill="#64748B" text-anchor="middle">N_steps = int(duration / dt) + 1</text>
  </g>

  <line x1="630" y1="157" x2="685" y2="157" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Box 3: Loop Start -->
  <g transform="translate(690, 115)">
    <rect width="250" height="85" rx="8" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.5" filter="url(#shadow)"/>
    <text x="125" y="32" font-size="13" font-weight="800" fill="#7C3AED" text-anchor="middle">3. BEGIN TIME STEP LOOP</text>
    <text x="125" y="52" font-size="11" fill="#64748B" text-anchor="middle">for step i in range(1, N_steps):</text>
    <text x="125" y="68" font-size="11" fill="#64748B" text-anchor="middle">current_time = i * dt</text>
  </g>

  <!-- Connect Box 3 down to Decision Diamond -->
  <line x1="815" y1="200" x2="815" y2="245" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Box 4: Refractory Check -->
  <g transform="translate(680, 245)">
    <polygon points="135,0 270,55 135,110 0,55" fill="#FFFFFF" stroke="#D97706" stroke-width="2" filter="url(#shadow)"/>
    <text x="135" y="50" font-size="12" font-weight="800" fill="#D97706" text-anchor="middle">In Absolute</text>
    <text x="135" y="68" font-size="12" font-weight="800" fill="#D97706" text-anchor="middle">Refractory Period?</text>
  </g>

  <!-- If YES -> Clamped -->
  <line x1="680" y1="300" x2="520" y2="300" stroke="#DC2626" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="590" y="290" font-size="12" font-weight="700" fill="#DC2626">YES</text>

  <g transform="translate(300, 260)">
    <rect width="210" height="80" rx="8" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.5"/>
    <text x="105" y="32" font-size="12" font-weight="700" fill="#991B1B" text-anchor="middle">Clamp Potential</text>
    <text x="105" y="52" font-size="11" fill="#991B1B" text-anchor="middle">V[i] = V_reset (-70 mV)</text>
    <text x="105" y="68" font-size="10" fill="#64748B" text-anchor="middle">is_refractory[i] = True</text>
  </g>

  <!-- If NO -> Integrate -->
  <line x1="815" y1="355" x2="815" y2="395" stroke="#16A34A" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="825" y="380" font-size="12" font-weight="700" fill="#16A34A">NO</text>

  <!-- Box 5: Euler Step -->
  <g transform="translate(680, 395)">
    <rect width="270" height="90" rx="8" fill="#F0FDF4" stroke="#16A34A" stroke-width="2" filter="url(#shadow)"/>
    <text x="135" y="28" font-size="12" font-weight="800" fill="#15803D" text-anchor="middle">LEAKY INTEGRATOR STEP</text>
    <text x="135" y="48" font-size="11" font-weight="600" fill="#166534" text-anchor="middle">dV = (dt / tau_m) * [-(V - V_rest) + R_m * I]</text>
    <text x="135" y="68" font-size="11" fill="#166534" text-anchor="middle">V[i] = V[i-1] + dV</text>
  </g>

  <!-- Connector from Euler Step to Spike Threshold Check -->
  <line x1="680" y1="440" x2="560" y2="440" stroke="#2563EB" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Box 6: Threshold Crossing Decision Diamond -->
  <g transform="translate(310, 385)">
    <polygon points="120,0 240,55 120,110 0,55" fill="#FFFFFF" stroke="#7C3AED" stroke-width="2" filter="url(#shadow)"/>
    <text x="120" y="50" font-size="12" font-weight="800" fill="#7C3AED" text-anchor="middle">V[i] &gt;=</text>
    <text x="120" y="68" font-size="12" font-weight="800" fill="#7C3AED" text-anchor="middle">V_threshold?</text>
  </g>

  <!-- If YES -> Trigger Spike -->
  <line x1="310" y1="440" x2="230" y2="440" stroke="#16A34A" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="260" y="430" font-size="12" font-weight="700" fill="#16A34A">YES</text>

  <g transform="translate(40, 390)">
    <rect width="180" height="100" rx="8" fill="#FFFBEB" stroke="#D97706" stroke-width="2"/>
    <text x="90" y="28" font-size="12" font-weight="800" fill="#B45309" text-anchor="middle">ACTION POTENTIAL</text>
    <text x="90" y="48" font-size="10.5" fill="#92400E" text-anchor="middle">• Record spike_times[k]</text>
    <text x="90" y="65" font-size="10.5" fill="#92400E" text-anchor="middle">• Set last_spike_time</text>
    <text x="90" y="82" font-size="10.5" fill="#92400E" text-anchor="middle">• V[i] = V_reset</text>
  </g>

  <!-- Loop back and finish bar -->
  <g transform="translate(40, 530)">
    <rect width="920" height="85" rx="8" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="0" y="0" width="10" height="85" rx="2" fill="#16A34A"/>
    <text x="30" y="28" font-size="13.5" font-weight="700" fill="#17243A">4. POST-SIMULATION TELEMETRY CALCULATION &amp; METRICS</text>
    <text x="30" y="50" font-size="11.5" fill="#64748B">• Firing Rate: f = (spike_count / duration_ms) * 1000 [Hz] | Analytical Ceiling: f_max = 1000 / t_ref [Hz]</text>
    <text x="30" y="68" font-size="11.5" fill="#64748B">• Rheobase: I_rheo = (V_thresh - V_rest) / R_m = 1.5 nA | Inter-Spike Intervals (ISI): mean, std dev, CV</text>
  </g>
</svg>"""

with open(os.path.join(diagrams_dir, "computational_simulation_flowchart.svg"), "w", encoding="utf-8") as f:
    f.write(svg_sim_flowchart)

print("Successfully generated all 4 SVG diagrams in:", diagrams_dir)
