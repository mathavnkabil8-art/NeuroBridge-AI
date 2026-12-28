# NeuroBridge AI — Architectural and Workflow Diagrams

This directory contains standalone SVG vector diagrams and GitHub Flavored Mermaid definitions representing the system architecture, application lifecycle, biological learning pipeline, and computational simulation engine of **NeuroBridge AI**.

---

## 1. Multi-Tier System Architecture

**File:** [`system_architecture.svg`](system_architecture.svg)

```mermaid
graph TD
    subgraph Layer1["1. Presentation & UI Layer (Streamlit 1.52.2)"]
        UI_Main["app.py (Main Orchestrator)"]
        UI_Style["assets/styles.css (Scientific Light Theme #F5F8FC)"]
        UI_Nav["Sidebar Navigation & Telemetry Counter"]
        UI_Views["Modular Views: Overview | Explorer | Action Potential | Refractory | Bio vs ANN | Studio | Results"]
    end

    subgraph Layer2["2. Controller & Scientific Routing (modules/)"]
        Mod_Exp["neuron_explorer.py (8-Stage Signal & 9 Anatomical Regions)"]
        Mod_AP["action_potential.py (LIF Interactive Solver & Metric Cards)"]
        Mod_Ref["refractory_period.py (Dual-Scenario Subplots & Recovery)"]
        Mod_ANN["artificial_neuron.py (Bio-AI Comparison & Matrix)"]
        Mod_Stu["experiment_studio.py (4 Scientific Research Missions)"]
        Mod_Res["results_dashboard.py (Multi-Run Overlays & CSV Export)"]
    end

    subgraph Layer3A["3A. Biological Simulation Engine (simulation/)"]
        Sim_Param["neuron_parameters.py (NeuronParameters Dataclass & Validation)"]
        Sim_LIF["lif_model.py (Forward Euler ODE Integrator)"]
        Sim_Engine["simulation_engine.py (SimulationResult Class & Telemetry)"]
    end

    subgraph Layer3B["3B. Artificial ANN Engine (simulation/)"]
        ANN_Model["artificial_model.py (Perceptron z = w·x + b)"]
        ANN_Acts["Activation Functions (Sigmoid, Step, ReLU, Tanh)"]
    end

    subgraph Layer4["4. Visualization & Export Subsystem (visualization/ & utils/)"]
        Vis_Plotly["Plotly Express/Graph Objects (Interactive Charts, V(t), Subplots)"]
        Vis_SVG["Dynamic Base64 SVG (Neuron Anatomy, Signal, Digital Twin)"]
        Vis_Export["CSV Engine & Dataframe Telemetry Exporter"]
    end

    UI_Main --> UI_Nav
    UI_Nav --> Layer2
    Layer2 --> Sim_Param
    Sim_Param --> Sim_LIF
    Sim_LIF --> Sim_Engine
    Layer2 --> ANN_Model
    ANN_Model --> ANN_Acts
    Sim_Engine --> Vis_Plotly
    Sim_Engine --> Vis_Export
    Mod_Exp --> Vis_SVG
    Vis_Plotly --> UI_Views
    Vis_SVG --> UI_Views
```

---

## 2. Application Execution Workflow

**File:** [`application_workflow.svg`](application_workflow.svg)

```mermaid
sequenceDiagram
    autonumber
    actor User as Biomedical Student / Researcher
    participant App as Streamlit App (app.py)
    participant State as st.session_state
    participant Controller as Module Controller (modules/)
    participant LIF as Simulation Engine (simulation/lif_model.py)
    participant Vis as Plotly / SVG Engine

    User->>App: Launch via `streamlit run app.py`
    App->>State: Initialize session state (`current_nav`, `simulation_history`, `missions_completed`)
    App->>LIF: Compute default baseline simulation (I_inj=2.0 nA, V_rest=-70 mV)
    LIF-->>State: Cache baseline `SimulationResult`
    App->>User: Render Scientific Light Theme Interface (#F5F8FC)
    User->>App: Select module (e.g., Action Potential Lab)
    App->>Controller: Dispatch `render_action_potential_simulator()`
    User->>Controller: Adjust input current I_inj slider (e.g., 3.5 nA)
    Controller->>LIF: Invoke `simulate_lif(NeuronParameters)`
    Note over LIF: Forward Euler loop: tau_m dV/dt = -(V - V_rest) + R_m·I
    LIF-->>Controller: Return `SimulationResult` (V(t), spike_indices, firing_rate_hz)
    Controller->>Vis: Generate Plotly V_m(t) trace with 7 biological annotations
    Vis-->>User: Render interactive waveform, 8 KPI cards, and CSV export button
```

---

## 3. Biological Learning & Signal Transduction Workflow

**File:** [`biological_learning_workflow.svg`](biological_learning_workflow.svg)

```mermaid
flowchart LR
    subgraph Stage1["1. Input Reception"]
        SynapseIn["Chemical Synapse"] -->|Neurotransmitter Diffusion| Dendrites["Dendritic Spines"]
        Dendrites -->|Ligand-gated ion channels| EPSP["Graded Potentials (EPSP/IPSP)"]
    end

    subgraph Stage2["2. Somatic Summation"]
        EPSP -->|Passive Electrotonic Spread| Soma["Cell Body (Soma)"]
        Soma -->|Spatial & Temporal Summation| V_hillock["Depolarizing Membrane Drive"]
    end

    subgraph Stage3["3. Trigger Gate"]
        V_hillock --> AxonHillock{"Axon Hillock Gate: V >= -55 mV?"}
        AxonHillock -- No --> PassiveDecay["Passive Subthreshold Leak to V_rest"]
        AxonHillock -- Yes --> AP["All-or-None Action Potential (+30 mV)"]
    end

    subgraph Stage4["4. Axonal Propagation"]
        AP --> Nodes["Saltatory Conduction via Nodes of Ranvier"]
        Nodes --> AxonTerminals["Axon Terminals"]
        AxonTerminals --> Vesicles["Cav Influx & Neurotransmitter Exocytosis"]
    end

    subgraph Stage5["5. Refractory Recovery"]
        AP --> AbsRef["Absolute Refractory (Nav inactivate, 3 ms)"]
        AbsRef --> RelRef["Relative Refractory (Kv open, elevated threshold)"]
        RelRef --> RestState["Resting Potential Equilibrium (-70 mV)"]
    end
```

---

## 4. Computational Simulation Flowchart (Numerical Integration)

**File:** [`computational_simulation_flowchart.svg`](computational_simulation_flowchart.svg)

```mermaid
flowchart TD
    Start(["Start LIF Simulation"]) --> Init["Initialize Parameters: V_rest=-70, V_thresh=-55, V_reset=-70, tau_m=20, R_m=10, I_inj"]
    Init --> Discretize["Discretize Time: t = [0, dt, 2dt, ..., duration], N = duration / dt"]
    Discretize --> LoopStart["For step i from 1 to N-1:"]
    
    LoopStart --> CheckRef{"In Absolute Refractory? (t[i] - t_last_spike &lt; t_ref)"}
    
    CheckRef -- Yes --> Clamp["Clamp Membrane: V[i] = V_reset<br>Mark is_refractory[i] = True"]
    Clamp --> NextStep["Advance to Next Step (i = i + 1)"]
    
    CheckRef -- No --> CalcThreshold["Calculate Dynamic Threshold:<br>V_th_eff = V_thresh + dV_rel * exp(-dt_since_ref / tau_rel)"]
    CalcThreshold --> Euler["Forward Euler Step:<br>dV = (dt / tau_m) * [-(V[i-1] - V_rest) + R_m * I[i]]<br>V[i] = V[i-1] + dV"]
    
    Euler --> CheckSpike{"Threshold Crossed?<br>V[i] &gt;= V_th_eff"}
    
    CheckSpike -- No --> NextStep
    CheckSpike -- Yes --> RecordSpike["Record Spike:<br>Record index i & spike time t[i]<br>Reset V[i] = V_reset<br>t_last_spike = t[i]"]
    RecordSpike --> NextStep
    
    NextStep --> CheckDone{"i &gt;= N?"}
    CheckDone -- No --> LoopStart
    CheckDone -- Yes --> ComputeMetrics["Compute Summary Telemetry:<br>Firing Rate = (count / duration) * 1000 Hz<br>Rheobase = (V_thresh - V_rest) / R_m<br>Maximum Frequency Ceiling = 1000 / t_ref Hz"]
    ComputeMetrics --> OutputResult(["Return SimulationResult Object"])
```
