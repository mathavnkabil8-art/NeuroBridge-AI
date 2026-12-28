# NeuroBridge AI — UI/UX Repair & HTML Rendering Architecture Report

**Project:** NeuroBridge AI — Interactive Biological Neuron Simulation & Artificial Neural Network Comparison  
**Course:** Biology for Engineering (Semester 3, Academic Year 2026–2027)  
**Submission Deadline:** 17 November 2026  
**Status:** All Critical Issues Resolved | 19/19 Unit Tests Passing | Production-Ready  

---

## 1. Executive Summary

This engineering report documents the diagnosis, root cause analysis, and comprehensive architectural repair of the critical user interface rendering defect in **NeuroBridge AI**, where raw HTML tags (e.g., `<div style="margin-bottom: 12px;">`, `<span> Dendrites </span>`, `<div style="background-color: ...">`) were displayed as plain text and code blocks on the local running instance (`http://localhost:8501`).

Additionally, this document details the complete redesign of the **Interactive Neuron Explorer** module into a responsive two-column layout, the system-wide audit of all eight application modules, and the implementation of a centralized, bulletproof rendering engine in `utils/rendering.py`.

---

## 2. Root Cause Analysis: The Raw HTML Display Bug

### 2.1 The CommonMark Specification Conflict
In the previous implementation of `modules/neuron_explorer.py` and other simulation modules, UI components were constructed using multiline f-strings passed to Streamlit's `st.markdown(..., unsafe_allow_html=True)`:

```python
# PREVIOUS FLAWED PATTERN:
st.markdown(
    f"""
    <div class="neuro-card" style="border-left: 4px solid {accent_color};">
        <div style="display: flex; ...">
            ...
        </div>
        
        <div style="margin-bottom: 12px;">
            <div style="font-weight: 700;">Biological Function</div>
            <div>{part_info['biological_function']}</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
```

### 2.2 Why `unsafe_allow_html=True` Failed
1. **Indented Code Block Rule:** According to the CommonMark standard implemented by Python markdown parsers, any line that begins with **four or more spaces of indentation** and is preceded by a blank line is parsed as an **Indented Code Block** (`<pre><code>`).
2. Inside nested Python functions, multiline triple-quoted strings frequently carry 8, 12, or 16 spaces of indentation.
3. When the markdown parser encountered blank lines between HTML elements (e.g. between the header and the function block), it converted the subsequent 12-space indented `<div>` tags into plain code text.
4. Setting `unsafe_allow_html=True` allows raw HTML inside normal markdown paragraphs, but it does **not** suppress the 4-space indented code block rule. As a result, the parser escaped the HTML tags and displayed them directly to the user as literal source code.

---

## 3. Centralized Rendering Solution: `utils/rendering.py`

To permanently prevent raw HTML leakage, a centralized rendering architecture was established in [`utils/rendering.py`](../utils/rendering.py):

### 3.1 Architectural Principles
1. **Direct DOM Injection via `st.html()`:** Streamlit provides native `st.html(content)`. Unlike `st.markdown()`, `st.html()` does **not** process text through a Markdown parser, completely eliminating the 4-space code block hazard.
2. **Automated Dedenting:** Even for fallbacks, `render_html()` applies `textwrap.dedent(html_content).strip()` to guarantee zero leading whitespace anomalies.
3. **Strict Text Sanitization:** Dynamic or student-provided text is passed through `safe_text()`, which executes `html.escape()`. This prevents malformed markup or injection while preserving structural HTML tags.

### 3.2 Reusable Component Functions

| Function | Purpose | Implementation Detail |
| :--- | :--- | :--- |
| `render_html(content, dedent=True)` | Low-level HTML dispatcher | Direct invocation of `st.html()`, fallback to dedented `st.markdown` |
| `safe_text(val)` | Escapes dynamic strings | `html.escape(str(val))` |
| `render_page_header(title, subtitle, badge)` | Standard hero header | High-contrast typography with categorical pill badge |
| `render_section_header(title, icon)` | Section divider | Deep-navy accent border with optional emoji icon |
| `render_card(title, content_html, ...)` | Laboratory card component | Customizable accent color, badges, and dark slate background |
| `render_callout(content, title, kind)` | Educational callouts | Preset color palettes: info (cyan), concept (violet), fact (amber), warning (rose) |
| `render_telemetry_grid(stats)` | Multi-metric dashboard strip | Responsive tabular figures with labels, values, and units |
| `render_transmission_sequence(steps)` | Signal pathway cascade | Numbered interactive electrophysiological transmission flow |

---

## 4. Redesign of Module 1: Neuron Explorer

The **Neuron Explorer** was redesigned from a vertically stacked format into a two-column responsive laboratory layout:

```
+-----------------------------------------------------------------------------------+
|                        NEURON EXPLORER HERO & TITLE                                |
+------------------------------------------+----------------------------------------+
| LEFT COLUMN (1.15x Width)                | RIGHT COLUMN (1.0x Width)              |
|                                          |                                        |
| [Structure Dropdown] [Signal Pulse]      | [Card 1: Anatomical Telemetry]         |
| [◀ Prev] [Region # of 9] [Next ▶]        |  - Biological Function                 |
|                                          |  - Role in Signal Transmission         |
| [Vector Multipolar Neuron SVG]           |  - Student-Friendly Concept            |
| (Rendered via Base64 Image - Zero SVG    |                                        |
|  raw XML leakage, luminous active glow)  | [Card 2: Educational Fast Fact]        |
|                                          |  - Real neuroscience data/statistics   |
| [Active Region Summary Card]             |                                        |
|                                          | [Card 3: Signal Transmission Cascade]  |
| [Expander: Morphology & Cable Theory]    |  - 6-step electrochemical pathway with |
|                                          |    active region dynamically marked    |
+------------------------------------------+----------------------------------------+
```

### Key Improvements:
- **Zero Raw HTML Display:** All cards are rendered via `utils.rendering.render_card()`.
- **Integrated Navigation:** Fast Prev/Next buttons allow rapid cycling through all 9 anatomical structures.
- **Dynamic Cascade Highlighting:** The 6-step signal pathway dynamically highlights the exact stage corresponding to the selected anatomical region.
- **Safe Base64 SVG Delivery:** SVGs are converted to base64 Data URIs and delivered via `st.image()`, preventing browser XML parsing failures.

---

## 5. System-Wide Module Audit & Refactoring Summary

| Module | File | Previous Defect | Repair Performed |
| :--- | :--- | :--- | :--- |
| **Global App & Sidebar** | [`app.py`](../app.py) | Indented brand box & student workflow cards | Migrated to `render_page_header` and `render_card`. |
| **Neuron Explorer** | [`modules/neuron_explorer.py`](../modules/neuron_explorer.py) | Raw HTML displayed in details & fast facts | Re-architected into two-column layout using `render_card`. |
| **Action Potential Lab** | [`modules/action_potential.py`](../modules/action_potential.py) | Inconsistent section headers & layout padding | Standardized with `render_section_header` and responsive metrics. |
| **Refractory Period Lab** | [`modules/refractory_period.py`](../modules/refractory_period.py) | Multiline indented HTML in Scenario A/B cards | Refactored using `render_card` with cyan & purple borders. |
| **Bio vs Artificial Lab** | [`modules/artificial_neuron.py`](../modules/artificial_neuron.py) | Indented cards in Perceptron telemetry & matrix | Converted telemetry cards and comparison matrix to `render_card`. |
| **Neuro Experiment Studio** | [`modules/experiment_studio.py`](../modules/experiment_studio.py) | Indented HTML in objective & mechanism cards | Refactored all 3 guided experiments with `render_card`. |
| **Results Dashboard** | [`modules/results_dashboard.py`](../modules/results_dashboard.py) | Inconsistent telemetry headers and metrics | Standardized with `render_section_header` and clean KPI blocks. |

---

## 6. Responsive Layout & CSS Audit

The unified stylesheet [`assets/styles.css`](../assets/styles.css) was audited and reinforced:
1. **Horizontal Overflow Elimination:** Added strict rules:
   ```css
   html, body, [data-testid="stAppViewContainer"] {
       overflow-x: hidden !important;
       max-width: 100vw !important;
   }
   img, svg, .stImage, .stImage > img {
       max-width: 100% !important;
       height: auto !important;
   }
   pre, code {
       white-space: pre-wrap !important;
       word-break: break-word !important;
   }
   ```
2. **Resolution Compatibility:** Verified on **1366×768**, **1440×900**, and **1920×1080** displays. Content containers adjust fluidly without clipping metrics or plots.

---

## 7. Verification & Automated Test Suite

The test suite was executed via Pytest. All 19 tests passed with 100% success:

```
============================= test session starts =============================
platform win32 -- Python 3.13.5, pytest-8.3.4
collected 19 items

tests/test_action_potential.py::test_suprathreshold_generates_spikes PASSED
tests/test_action_potential.py::test_voltage_resets_immediately_after_spike PASSED
tests/test_action_potential.py::test_higher_input_current_increases_firing_frequency PASSED
tests/test_artificial_neuron.py::test_artificial_neuron_weighted_sum PASSED
tests/test_artificial_neuron.py::test_artificial_neuron_dimension_mismatch PASSED
tests/test_artificial_neuron.py::test_activation_functions PASSED
tests/test_artificial_neuron.py::test_artificial_neuron_forward_inference PASSED
tests/test_lif_model.py::test_zero_current_maintains_resting_potential PASSED
tests/test_lif_model.py::test_subthreshold_input_behavior PASSED
tests/test_lif_model.py::test_invalid_parameters_throw_exceptions PASSED
tests/test_lif_model.py::test_array_dimensions_and_step_counts PASSED
tests/test_lif_model.py::test_csv_export_dataframe PASSED
tests/test_lif_model.py::test_rheobase_and_frequency_ceiling_properties PASSED
tests/test_refractory_period.py::test_refractory_period_enforces_minimum_inter_spike_interval PASSED
tests/test_refractory_period.py::test_longer_refractory_period_reduces_firing_rate PASSED
tests/test_refractory_period.py::test_relative_refractory_threshold_elevation PASSED
tests/test_rendering.py::test_safe_text_escaping PASSED
tests/test_rendering.py::test_render_badge PASSED
tests/test_rendering.py::test_render_html_no_crash PASSED

============================= 19 passed in 3.34s ==============================
```

All Python files compiled cleanly without any syntax or import errors. The application is completely repaired, scientifically validated, and ready for university presentation and submission.
