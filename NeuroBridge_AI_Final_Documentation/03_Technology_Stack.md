# 03. Technology Stack — NeuroBridge AI

## Technology Stack Overview

**NeuroBridge AI** is engineered entirely in modern **Python 3.13**, leveraging high-performance scientific libraries, a reactive web application framework, and interactive vector graphics rendering. The architecture prioritizes zero-configuration deployment, rapid execution speed, mathematical determinism, and high visual polish.

```
+-----------------------------------------------------------------------------------+
|                                  USER BROWSER                                     |
|           Google Chrome / Mozilla Firefox / Microsoft Edge / Apple Safari         |
+-----------------------------------------------------------------------------------+
                                         ^
                                         | HTTP / WebSocket (Port 8501)
                                         v
+-----------------------------------------------------------------------------------+
|                        APPLICATION RUNTIME & PRESENTATION                         |
|  - Python 3.13.5 (Core 64-bit Interpreter)                                        |
|  - Streamlit 1.52.2 (Reactive Web Framework & Headless AppTest Harness)           |
|  - Custom CSS3 Design System (assets/styles.css — Scientific Light Theme)         |
+-----------------------------------------------------------------------------------+
                                         |
     +-----------------------------------+-----------------------------------+
     |                                   |                                   |
     v                                   v                                   v
+-----------------------+   +-------------------------+   +-------------------------+
| NUMERICAL & DATA      |   | SCIENTIFIC VISUALIZATION|   | TESTING & VERIFICATION  |
| - NumPy 2.2.3         |   | - Plotly 6.0.0          |   | - Pytest 8.3.4          |
| - Pandas 2.2.3        |   | - Matplotlib 3.10.0     |   | - streamlit.testing     |
| - Standard Math/CMath |   | - Base64 Vector SVG 1.1 |   | - AnyIO 4.13.0          |
+-----------------------+   +-------------------------+   +-------------------------+
```

---

## 1. Core Languages and Runtime Environment

| Technology | Version | Purpose in NeuroBridge AI | Justification & Technical Benefit |
| :--- | :--- | :--- | :--- |
| **Python** | `3.13.5` (64-bit) | Primary programming language across all tiers. | Delivers modern typing features (`typing.Dict`, `Optional`, `List`), native `@dataclass` performance, enhanced traceback reporting, and seamless integration with C-accelerated scientific libraries. |
| **Standard Library** | Built-in | System operations, encoding, and data safety. | • `dataclasses`: Strongly typed model containers (`NeuronParameters`, `SimulationResult`).<br>• `html`: Safe entity escaping (`html.escape`) preventing injection bugs.<br>• `base64`: Dynamic in-memory SVG image generation without disk I/O bottlenecks.<br>• `io.StringIO`: In-memory CSV byte streaming for reliable user downloads. |

---

## 2. Web Application Framework

| Technology | Version | Purpose in NeuroBridge AI | Justification & Technical Benefit |
| :--- | :--- | :--- | :--- |
| **Streamlit** | `1.52.2` | Interactive user interface, reactive state management, and parameter controls. | Provides a pure-Python reactive event loop. Automatically recomputes simulation states when sliders are adjusted. Fully modern implementation eliminates deprecated container widths in favor of responsive `width="stretch"` layouts. |
| **Streamlit AppTest** | `1.52.2` (`streamlit.testing.v1`) | Automated headless integration testing. | Enables programmatic simulation of browser button clicks, slider inputs, and session state inspection without launching a physical browser or binding real network sockets. |

---

## 3. Numerical Computation and Data Processing

| Technology | Version | Purpose in NeuroBridge AI | Justification & Technical Benefit |
| :--- | :--- | :--- | :--- |
| **NumPy** | `2.2.3` | Vectorized numerical operations, time grids, and array discretization. | Enables C-speed execution of the Forward Euler integration loop. Memory-contiguous `np.ndarray` structures hold millisecond-resolution membrane potentials ($V_m(t)$), current waveforms ($I(t)$), and spike event indices. |
| **Pandas** | `2.2.3` | Dataframe serialization, parameter tables, and CSV exports. | Converts raw simulation arrays into structured tabular datasets with labeled columns (`Time_ms`, `Membrane_Potential_mV`, `Injected_Current_nA`, `Is_Spike`, `Is_Refractory`) for verifiable academic record keeping. |

---

## 4. Scientific Visualization and Graphics

| Technology | Version | Purpose in NeuroBridge AI | Justification & Technical Benefit |
| :--- | :--- | :--- | :--- |
| **Plotly** | `6.0.0` (`plotly.graph_objects`, `plotly.express`) | Interactive electrophysiological charts and subplots. | Renders GPU-accelerated HTML5/WebGL interactive charts. Supports hover tooltips, zoom/pan navigation, 7 physiological phase boundary annotations, and dual-scenario comparative subplots. |
| **Matplotlib** | `3.10.0` | Headless static figure generation and testing. | Used in automated headless test pipelines (`Agg` backend) to verify chart generation pipelines without window manager dependencies. |
| **Scalable Vector Graphics (SVG)** | 1.1 (Base64 UTF-8) | Anatomical neuron illustrations and dynamic signal propagation. | Resolution-independent, responsive vector diagrams embedded directly into HTML using data URIs (`data:image/svg+xml;base64,...`). Guarantees crisp rendering on high-DPI displays with zero external image asset dependencies. |

---

## 5. Automated Testing and Quality Assurance

| Technology | Version | Purpose in NeuroBridge AI | Justification & Technical Benefit |
| :--- | :--- | :--- | :--- |
| **Pytest** | `8.3.4` | Automated test discovery, execution, and reporting. | Runs 46 comprehensive unit, integration, and UI tests across 9 test modules with parameterized test cases and microsecond-level timing analysis. |
| **pytest-timeout** | `2.4.0` | Numerical infinite-loop and hang prevention. | Enforces execution timeouts on numerical differential equation solvers, preventing runaway Euler loops during edge-case parameter combinations. |
| **AnyIO** | `4.13.0` | Asynchronous test harness support. | Handles concurrency testing and underlying event loops in modern scientific frameworks. |

---

## 6. Frontend Styling and Design System

The visual design is governed by a unified custom CSS stylesheet located at `assets/styles.css`:

```css
/* Core Scientific Light Theme Palette */
:root {
  --bg-canvas: #F5F8FC;       /* Soft lab canvas background */
  --bg-surface: #FFFFFF;      /* Clean card surface */
  --border-subtle: #E2E8F0;   /* High-definition border */
  --brand-primary: #2563EB;   /* Royal blue (primary action) */
  --brand-secondary: #0EA5E9; /* Cyan accent (electrical flow) */
  --accent-amber: #D97706;    /* Amber warning / spike highlight */
  --accent-emerald: #16A34A;  /* Success / resting equilibrium */
  --text-main: #17243A;       /* High-contrast deep slate text */
  --text-muted: #64748B;      /* Secondary technical metadata */
}
```

Key UI Features:
- **Zero Horizontal Clipping:** Fully responsive grid layouts utilizing CSS flexbox and auto-fit grids.
- **Glassmorphism Accents:** Subtle multi-layer box shadows (`box-shadow: 0 1px 3px rgba(0,0,0,0.05), 0 4px 6px rgba(0,0,0,0.02)`) providing a tactile, laboratory-grade software interface.
- **Typography:** System font stacks optimized for cross-platform legibility (`-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif`).

---

## 7. Complete Dependency Manifest (`requirements.txt`)

The exact pinned dependencies ensuring 100% reproducible execution across all environments:

```
streamlit>=1.42.0,<=1.52.2
numpy>=2.0.0,<=2.2.3
pandas>=2.2.0,<=2.2.3
plotly>=5.24.0,<=6.0.0
matplotlib>=3.9.0,<=3.10.0
pytest>=8.3.0,<=8.3.4
pytest-timeout>=2.3.1,<=2.4.0
anyio>=4.8.0,<=4.13.0
```
