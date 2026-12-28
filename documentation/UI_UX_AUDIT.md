# NeuroBridge AI — Comprehensive UI/UX, Architecture & Functional Audit

**Audit Date:** 8 November 2026  
**Target Submission:** 17 November 2026  
**Auditor:** Senior Software Architect, UI/UX Designer & Computational Neuroscientist  
**Application URL:** `http://localhost:8501`  

---

## 1. Executive Summary of Audit

An exhaustive audit of the NeuroBridge AI codebase (`app.py`, `modules/`, `simulation/`, `visualization/`, `assets/`, `config/`, and `tests/`) was conducted. The underlying Leaky Integrate-and-Fire (LIF) mathematical engine and unit tests are mathematically sound (14/14 Pytest passed). However, critical user-interface rendering defects, layout misalignments, horizontal overflow, and gaps in simulation interactivity severely degrade the user experience:

1. **Severe SVG Code Leakage**: Raw SVG XML tags (`<circle .../>`, `<text ...>`, `<line ...>`) appear directly as text/code blocks in the browser instead of rendering as vector graphics.
2. **Inline CSS & Uncontrolled Styling**: Custom CSS is scattered across multiple Python files inside `st.markdown()` blocks, creating styling conflicts and breaking Streamlit widget responsiveness.
3. **Column Cramping & Horizontal Overflow**: Multi-column layouts (such as 5-column metric strips) trigger horizontal scrollbars and truncation on standard laptop resolutions (1366×768 and 1440×900).
4. **Passive Rather Than Interactive Experience**: Several modules lack explicit "Run Simulation" and "Reset" triggers, executing automatically on slider change without user agency or step-by-step experiment guidance.
5. **Missing Guided Experimentation**: The platform lacks a structured, hypothesis-driven virtual laboratory suite where students can systematically discover thresholds and channel recovery dynamics.

---

## 2. Detailed Issue Registry & Remediation Matrix

| Issue ID | Existing Issue Description | File Responsible | Root Cause Analysis | Proposed Architectural Fix | Priority | Verification Method |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **ISSUE-01** | Raw SVG source code (`<circle>`, `<line>`, `<text>`) displayed as text in interface | `app.py`, `modules/neuron_explorer.py`, `visualization/neuron_diagram.py` | Multi-line SVG strings containing blank lines and 4-space indents passed to `st.markdown(svg, unsafe_allow_html=True)`. Python-Markdown treats blank lines as block boundaries and subsequent indented tags as indented code blocks (`<pre><code>`). | Replace raw Markdown SVG injection with base64 data-URI `st.image()` or `st.html()` / `components.v1.html` with explicit responsive container sizing and clean minification. | **CRITICAL** | Visual verification on Overview and Neuron Explorer pages. No visible XML strings. |
| **ISSUE-02** | Horizontal overflow and layout clipping on 1366×768 laptop screens | `app.py`, `modules/action_potential.py`, `modules/results_dashboard.py` | 5 fixed-width `st.columns(5)` for telemetry metrics squeeze cards below minimum content width (~180px), forcing browser horizontal scrolling and text truncation. | Refactor into responsive 2x2 or 4-column fluid cards with CSS `flex-wrap`, percent-based max-widths, and media query breakpoints. | **HIGH** | Browser viewport inspection at 1366×768, 1440×900, and 1920×1080 without scrollbars. |
| **ISSUE-03** | Scattered inline CSS and conflicting global styles | `app.py`, `modules/*.py` | CSS definitions duplicated inside raw Python strings in multiple modules, polluting the global DOM and interfering with Streamlit widgets. | Centralize all styles into a single, scoped `assets/styles.css` file structured into 10 semantic sections. Load once in `app.py`. | **HIGH** | Verify clean stylesheet loading, uniform padding, and consistent color tokens across all pages. |
| **ISSUE-04** | Missing Run & Reset interaction triggers in Action Potential Lab | `modules/action_potential.py` | Simulation runs automatically on every individual slider micro-adjustment, creating UI lag and depriving the user of deliberate experimental control. | Add explicit **Run Simulation** and **Reset to Default** buttons. Provide 3 clearly labeled presets: PRESET A (Subthreshold), PRESET B (Threshold Reached), and PRESET C (Strong Input). | **HIGH** | Click Presets and Run button; observe synchronous chart updates and explanatory feedback. |
| **ISSUE-05** | Biological vs Artificial comparison lacks side-by-side interactive coupling | `modules/artificial_neuron.py` | The page displays only an isolated artificial neuron calculator followed by static text expanders, rather than a side-by-side responsive comparative laboratory. | Redesign into an active dual-panel workspace: LEFT panel for Biological Neuron (LIF state, Vm, threshold, spike raster) vs RIGHT panel for Artificial Neuron (inputs, weights, bias, activation). | **HIGH** | Verify live slider adjustments update both panels and comparison graphs simultaneously. |
| **ISSUE-06** | Neuron Explorer lacks dynamic anatomical component highlighting | `modules/neuron_explorer.py`, `visualization/neuron_diagram.py` | Selecting an anatomical part updates text cards, but the diagram remains completely static without visual region illumination. | Implement dynamic anatomical highlighting: selecting any of the 9 regions highlights that component with neon glow/border while subtly dimming other regions, with an animated signal transmission indicator. | **MEDIUM** | Select each of the 9 parts; confirm visual highlighting on diagram and synchronized card update. |
| **ISSUE-07** | Results Dashboard shows single run without session history or comparison | `modules/results_dashboard.py` | Session state only holds a single `latest_simulation` instance. Users cannot compare past simulation runs or clear history. | Store a structured `simulation_history` list in `st.session_state`. Allow selecting runs from history, comparing parameters, and clearing history. | **MEDIUM** | Run 3 simulations, switch to Results Dashboard, inspect run history selector and CSV download. |
| **ISSUE-08** | Absence of guided hypothesis-driven experimentation | *New Feature Required* | Platform functions as a parameter sandbox rather than a university-level virtual teaching laboratory. | Implement **Neuro Experiment Studio** featuring 3 guided experiments: Experiment 01 (Threshold Discovery), Experiment 02 (Recovery Challenge), and Experiment 03 (Biological vs Artificial Response). | **HIGH** | Complete all 3 guided experiments; verify procedures, observations, and explanations. |
| **ISSUE-09** | Typography hierarchy and metric card inconsistency | All modules | Inconsistent font sizes, arbitrary inline `<h3>` and `<h4>` tags, mismatched button paddings, and inconsistent card borders. | Establish a unified typography scale and component design system in `assets/styles.css` with consistent line-heights, card radii, and color accents. | **MEDIUM** | Visual inspection across all pages to ensure design consistency and polished aesthetics. |
| **ISSUE-10** | Plotly charts have inconsistent heights and dark-theme contrast issues | `visualization/voltage_graph.py`, `visualization/spike_graph.py` | Chart heights vary between 180px and 520px without uniform margin rules, causing layout shifts. | Standardize chart container heights, responsive Plotly configurations, and unified dark navy color palettes (`#0B1120`, `#1E293B`). | **MEDIUM** | Inspect charts on various screen sizes for smooth responsiveness and zero clipping. |

---

## 3. Action Plan & Phased Implementation Timeline

1. **Step 1: Centralized CSS Architecture**: Create `assets/styles.css` with all 10 required sections.
2. **Step 2: Safe SVG & Vector Rendering**: Implement clean vector rendering helpers in `visualization/neuron_diagram.py` and `app.py`.
3. **Step 3: Neuron Explorer Upgrade**: Add dynamic SVG region highlighting and animated signal propagation.
4. **Step 4: Action Potential Lab Refactor**: Add Run/Reset controls, experiment presets (A, B, C), and post-simulation explanations.
5. **Step 5: Refractory Lab Polish**: Enhance dual-scenario comparison with synchronized metrics and relative refractory documentation.
6. **Step 6: Biological vs Artificial Lab Redesign**: Create dual-panel live comparison with interactive parameter tuning.
7. **Step 7: Neuro Experiment Studio Implementation**: Build the 3 guided virtual experiments.
8. **Step 8: Results Dashboard Expansion**: Add simulation session history, scenario comparison, and CSV export.
9. **Step 9: Testing & Verification**: Expand Pytest suite to 18+ tests covering new features; generate test report.
10. **Step 10: Deliverables & Documentation Synchronization**: Update reports, README, and verification checklists.
