# 01. Project Overview — NeuroBridge AI

## Executive Summary

| Metadata Field | Project Specification |
| :--- | :--- |
| **Project Title** | **NeuroBridge AI — Interactive Biological Neuron Simulation & Artificial Neural Network Comparison** |
| **Sub-Title** | The Virtual Neuroscience Laboratory |
| **Academic Course** | Biology for Engineering (Experiential Learning Activity) |
| **Academic Semester** | Semester 3 (Academic Year 2026–2027) |
| **Submission Deadline** | 17 November 2026 |
| **Team Size** | 4 Members |
| **Software Version** | Version 2.1.0 (Scientific Light Theme Production Release) |
| **Primary Framework** | Python 3.13.5 / Streamlit 1.52.2 / Plotly 6.0.0 / NumPy 2.2.3 |
| **Repository Root** | `NeuroBridge-AI/` |
| **Local Application URL** | `http://localhost:8501` |

---

## 1. Academic Background and Purpose

Modern engineering education increasingly demands an understanding of biological systems to drive bio-inspired computing, brain-computer interfaces (BCIs), and neuromorphic hardware architectures. However, undergraduate engineering students frequently encounter a conceptual disconnect between two fundamental paradigms:

1. **Biological Neuroscience:** Real biological neurons are complex electrochemical dynamical systems operating in continuous physical time. Information is conveyed through millisecond-scale all-or-none action potentials (spikes) governed by ion channel conductances, membrane capacitances, resting potentials, and strict refractory limits.
2. **Artificial Neural Networks (ANNs):** Machine learning models abstract the neuron into a static, memoryless mathematical function—the Perceptron—where inputs are linearly summed and passed through a continuous scalar activation function (e.g., Sigmoid, ReLU).

**NeuroBridge AI** was designed and implemented as an interactive, web-based computational neuroscience laboratory to bridge this pedagogical and technical gap. Developed specifically for the *Biology for Engineering* Experiential Learning Activity, the software enables engineering students to interactively simulate, visualize, manipulate, and analyze both biological neurons and artificial computational units within a unified scientific dashboard.

---

## 2. Problem Statement

Traditional biological teaching tools often rely on static textbook diagrams or heavily simplified cartoon schematics that fail to convey:
- The dynamic time-course of the neuronal membrane potential ($V_m$) under varying current injections.
- The biological origin and mathematical necessity of the **Rheobase threshold** ($I_{\text{rheo}} = \frac{V_{\text{thresh}} - V_{\text{rest}}}{R_m}$).
- The physiological role of the **absolute and relative refractory periods** in preventing backward signal propagation and capping maximum firing frequency ($f_{\text{max}} = \frac{1000}{t_{\text{ref}}}$).
- The exact mathematical and conceptual correspondences—and critical divergences—between biological dendritic integration and artificial matrix dot products.

Existing research-grade simulators (such as NEURON, NEST, or Brian 2) possess steep learning curves, require complex script-based configurations, and lack immediate real-time visual feedback suitable for experiential classroom learning. **NeuroBridge AI** addresses this problem by delivering a zero-install, browser-based, mathematically rigorous simulator built with an accessible, high-performance Python technology stack.

---

## 3. Project Objectives and Scope

### Primary Pedagogical Objectives
1. **Biological Neuron Morphology:** Provide an interactive 9-region anatomical explorer and an 8-stage live electrochemical signal propagation animator.
2. **Action Potential Electrophysiology:** Implement a numerical Forward Euler differential equation solver for the Leaky Integrate-and-Fire (LIF) model with real-time parameter manipulation and instantaneous visual feedback.
3. **Refractory Dynamics:** Model both absolute refractory voltage clamping and dynamic exponential recovery of relative refractory thresholds, demonstrating firing frequency ceilings via dual-scenario comparative subplots.
4. **Bio-AI Comparative Matrix:** Implement an interactive Perceptron model alongside the biological LIF neuron, providing direct visual and analytical comparisons across 7 architectural domains.
5. **Experimental Inquiry:** Offer 4 structured scientific inquiry missions (Rheobase Identification, Refractory Frequency Caps, $f$-$I$ Curve Analysis, and Bio-AI Translation) with real-time mission verification and validated CSV data exports.

### Implementation Scope and Boundaries
To maintain rigorous academic honesty, the scope of **NeuroBridge AI** is strictly defined as follows:

| Classification | Functional Scope | Repository Implementation Evidence |
| :--- | :--- | :--- |
| **Fully Implemented** | • Leaky Integrate-and-Fire (LIF) ODE numerical solver<br>• Dynamic relative refractory threshold recovery<br>• 9-region anatomy inspector with biological metadata<br>• 8-stage deterministic signal propagation player<br>• Perceptron forward-pass inference (4 activations)<br>• 4 structured scientific experiment missions<br>• Telemetry logging and verified CSV exports<br>• Full automated test suite (46 passed tests) | `simulation/lif_model.py`<br>`simulation/neuron_parameters.py`<br>`simulation/artificial_model.py`<br>`modules/neuron_explorer.py`<br>`modules/action_potential.py`<br>`modules/refractory_period.py`<br>`modules/experiment_studio.py`<br>`tests/` (100% pass) |
| **Partially Implemented / Abstracted** | • Biophysical ion channel conductance dynamics ($m, h, n$ gating variables from Hodgkin-Huxley) are phenomenologically abstracted using the hybrid point-neuron LIF model with exponential threshold elevation.<br>• Dendritic trees are modeled as single-compartment lumped point-integrators rather than multi-compartment spatial cable equations. | Documented explicitly in `simulation/lif_model.py` and `06_Computational_Models.md` |
| **Planned / Future Scope** | • Multi-compartment dendritic arborization with cable theory.<br>• Continuous Spiking Neural Network (SNN) multi-layer architectures.<br>• Spike-Timing-Dependent Plasticity (STDP) Hebbian synaptic learning rules in multi-neuron recurrent networks. | Documented explicitly in `09_Limitations_and_Future_Scope.md` |

---

## 4. Team Structure and Contributions

The project was executed by a collaborative team of 4 engineering students:

| Student Name / Role | Core Responsibilities and Delivered Work |
| :--- | :--- |
| **Lead Developer & System Architect** | Architecture design, Streamlit integration, session-state management, layout refactoring, CSS styling (`assets/styles.css`), and deployment orchestration. |
| **Computational Modeling Specialist** | Mathematical derivation of LIF differential equations, Forward Euler numerical solver implementation (`simulation/lif_model.py`), parameter bounds checking (`simulation/neuron_parameters.py`), and artificial perceptron mathematics (`simulation/artificial_model.py`). |
| **Scientific Visualization & UI/UX Specialist** | Plotly voltage graphs with 7 biological phase annotations (`visualization/voltage_graph.py`), dual-scenario refractory subplots (`visualization/spike_graph.py`), dynamic SVG signal propagation generators (`visualization/neuron_diagram.py`), and light-theme aesthetic calibration. |
| **Quality Assurance & Academic Documentation** | Automated test suite development (`tests/`, 46 unit/integration tests), boundary condition stress testing, academic report authoring, and experimental mission design (`modules/experiment_studio.py`). |

---

## 5. Deliverables Summary

The final deliverable package comprises:
1. **Source Code Repository:** Complete Python codebase with zero circular dependencies and clean execution across all modules.
2. **Automated Test Suite:** 46 automated Pytest test cases covering numerical stability, parameter bounds, SVG generation, UI navigation, and mission verification.
3. **Scientific Documentation Suite:** 11 comprehensive markdown technical reports (`NeuroBridge_AI_Final_Documentation/`), vector SVG diagrams (`diagrams/`), and high-resolution interface captures (`screenshots/`).
4. **Academic Project Report:** Formal Word document (`deliverables/NeuroBridge_AI_Project_Report.docx`) structured for university evaluation.
5. **Presentation Slides:** High-impact technical slide deck (`deliverables/NeuroBridge_AI_Presentation.pptx`) for the project defense.
