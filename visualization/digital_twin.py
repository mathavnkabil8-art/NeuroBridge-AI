"""
NeuroBridge AI — Neural Digital Twin Visualization Module
Generates a dynamic scientific Digital Twin vector diagram reflecting genuine
electrophysiological simulation states (Resting, Depolarizing, Threshold, Firing, Refractory).
"""

import base64
from typing import Dict, Any, Optional
import streamlit as st


def generate_digital_twin_svg(
    state: str = "RESTING",
    v_m: float = -70.0,
    v_thresh: float = -55.0,
    v_rest: float = -70.0,
    i_inj: float = 2.0,
    spike_count: int = 0
) -> str:
    """
    Renders the Neural Digital Twin vector model in the Midnight Neural Lab theme.
    
    States:
      - 'RESTING': Cool electric blue (#438BFF)
      - 'RECEIVING_INPUT': Depolarizing cyan (#27D9FF)
      - 'APPROACHING_THRESHOLD': Pre-spike violet (#9B72FF)
      - 'FIRING': Explosive action potential gold (#FFB547)
      - 'REFRACTORY_RECOVERY': Post-spike hyperpolarized purple (#A78BFA)
    """
    state_upper = state.upper()
    
    # State color mapping
    if "FIRE" in state_upper or "SPIKE" in state_upper:
        theme_accent = "#F59E0B"   # Firing amber
        glow_radius = "8"
        core_state_label = "ACTION POTENTIAL (FIRING)"
        state_code = "SPIKE BURST"
        energy_pct = 95
        subtext = "Membrane threshold surpassed (~ -55 mV). Voltage-gated Nav channels open regeneratively."
    elif "APPROACH" in state_upper or "THRESHOLD" in state_upper:
        theme_accent = "#7C3AED"   # Violet
        glow_radius = "6"
        core_state_label = "APPROACHING THRESHOLD"
        state_code = "PRE-SPIKE DEPOLARIZATION"
        energy_pct = 75
        subtext = f"Membrane potential ({v_m:.1f} mV) approaching critical firing threshold ({v_thresh:.1f} mV)."
    elif "INPUT" in state_upper or "CHARGE" in state_upper:
        theme_accent = "#0284C7"   # Cyan / Sky blue
        glow_radius = "5"
        core_state_label = "RECEIVING INPUT / DEPOLARIZING"
        state_code = "SUBLIMINAL CHARGING"
        energy_pct = 45
        subtext = f"Injected intracellular current ({i_inj:.2f} nA) charging lipid bilayer capacitance."
    elif "RECOV" in state_upper or "REFRACT" in state_upper:
        theme_accent = "#A78BFA"   # Recovery purple
        glow_radius = "5"
        core_state_label = "REFRACTORY RECOVERY"
        state_code = "CHANNEL INACTIVATION"
        energy_pct = 20
        subtext = "Nav inactivation h-gate closed. Cell temporarily inexcitable (Absolute/Relative Refractory)."
    else:  # RESTING
        theme_accent = "#2563EB"   # Electric blue
        glow_radius = "4"
        core_state_label = "RESTING EQUILIBRIUM"
        state_code = "STEADY STATE"
        energy_pct = 10
        subtext = f"Membrane at rest (V_rest = {v_rest:.1f} mV). Na+/K+ ATPase pump maintains baseline."

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 560" width="100%" height="100%">
  <defs>
    <!-- Background Gradient -->
    <linearGradient id="twinBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="50%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#EEF3F9"/>
    </linearGradient>

    <!-- State Glow Gradient -->
    <linearGradient id="stateGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{theme_accent}"/>
      <stop offset="100%" stop-color="#2563EB"/>
    </linearGradient>

    <!-- Dynamic Glow Filter -->
    <filter id="twinGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="{glow_radius}" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <pattern id="gridPattern" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="rgba(37, 99, 235, 0.06)" stroke-width="1"/>
    </pattern>
  </defs>

  <!-- Background Base Canvas -->
  <rect width="1000" height="560" rx="16" fill="url(#twinBg)" stroke="#E2E8F0" stroke-width="1.8"/>
  <rect width="1000" height="560" rx="16" fill="url(#gridPattern)"/>

  <!-- Top Telemetry HUD Strip -->
  <g transform="translate(35, 24)">
    <rect width="930" height="50" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Status Indicator Pill -->
    <circle cx="28" cy="25" r="8" fill="{theme_accent}" filter="url(#twinGlow)"/>
    <circle cx="28" cy="25" r="4" fill="#FFFFFF"/>
    
    <text x="48" y="22" font-family="'Segoe UI', Roboto, sans-serif" font-size="11" font-weight="700" fill="#64748B">DIGITAL TWIN STATUS</text>
    <text x="48" y="38" font-family="'Segoe UI', Roboto, sans-serif" font-size="14" font-weight="800" fill="{theme_accent}" letter-spacing="0.04em">{core_state_label}</text>

    <!-- Numerical Telemetry Readouts -->
    <text x="480" y="22" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="600" fill="#64748B">MEMBRANE V_m</text>
    <text x="480" y="39" font-family="'Segoe UI', Roboto, sans-serif" font-size="15" font-weight="800" fill="{theme_accent}">{v_m:.1f} mV</text>

    <text x="630" y="22" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="600" fill="#64748B">THRESHOLD V_th</text>
    <text x="630" y="39" font-family="'Segoe UI', Roboto, sans-serif" font-size="15" font-weight="800" fill="#F59E0B">{v_thresh:.1f} mV</text>

    <text x="780" y="22" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="600" fill="#64748B">TOTAL SPIKES</text>
    <text x="780" y="39" font-family="'Segoe UI', Roboto, sans-serif" font-size="15" font-weight="800" fill="#16A34A">{spike_count}</text>
  </g>

  <!-- Central Digital Twin Holographic Neuron Anatomy -->
  <g transform="translate(40, 100)">
    
    <!-- 1. Dendritic Sensor Array (Inputs) -->
    <g id="twin-dendrites" stroke="{theme_accent}" stroke-width="3" stroke-linecap="round" filter="url(#twinGlow)" opacity="0.9">
      <path d="M 160 170 C 120 120, 80 80, 30 50"/>
      <path d="M 100 100 C 70 80, 50 40, 30 15"/>
      <path d="M 120 125 C 85 140, 50 160, 20 155"/>
      <path d="M 140 210 C 90 210, 60 220, 20 215"/>
      <path d="M 85 212 C 65 250, 40 270, 15 285"/>
      <path d="M 160 250 C 110 290, 80 320, 45 365"/>
      <path d="M 110 305 C 85 340, 60 375, 40 410"/>
      <!-- Input receptors -->
      <circle cx="30" cy="50" r="5" fill="{theme_accent}"/>
      <circle cx="30" cy="15" r="4" fill="{theme_accent}"/>
      <circle cx="20" cy="155" r="5" fill="{theme_accent}"/>
      <circle cx="20" cy="215" r="5" fill="{theme_accent}"/>
      <circle cx="15" cy="285" r="4" fill="{theme_accent}"/>
      <circle cx="45" cy="365" r="5" fill="{theme_accent}"/>
      <circle cx="40" cy="410" r="4" fill="{theme_accent}"/>
    </g>

    <!-- 2. Soma Integration Chamber -->
    <g id="twin-soma">
      <!-- Outer aura -->
      <circle cx="200" cy="210" r="62" fill="none" stroke="{theme_accent}" stroke-width="2.5" stroke-dasharray="6,4" filter="url(#twinGlow)" opacity="0.8"/>
      <!-- Lipid bilayer body -->
      <path d="M 160 170 C 180 145, 230 150, 250 180 C 265 198, 265 225, 250 242 C 230 268, 180 272, 160 250 C 140 228, 140 190, 160 170 Z" 
            fill="#EFF6FF" stroke="{theme_accent}" stroke-width="4" filter="url(#twinGlow)"/>
      
      <!-- Energy Core (Nucleus) -->
      <circle cx="205" cy="210" r="28" fill="#DBEAFE" stroke="{theme_accent}" stroke-width="2"/>
      <circle cx="205" cy="210" r="14" fill="{theme_accent}" filter="url(#twinGlow)"/>
    </g>

    <!-- 3. Axon Hillock (Threshold Trigger Gate) -->
    <g id="twin-hillock">
      <path d="M 250 196 Q 285 204 310 207 L 310 213 Q 285 216 250 224 Z" 
            fill="{ '#F59E0B' if 'FIRE' in state_upper else theme_accent }" 
            stroke="#FFFFFF" stroke-width="1.5" filter="url(#twinGlow)"/>
    </g>

    <!-- 4. Axon Transmission Fiber Core -->
    <g id="twin-axon">
      <line x1="310" y1="210" x2="750" y2="210" stroke="{theme_accent}" stroke-width="6" stroke-linecap="round" filter="url(#twinGlow)"/>
      <!-- Traveling Action Potential Energy Packet -->
      <circle cx="{ '600' if 'FIRE' in state_upper else ('420' if 'APPROACH' in state_upper else '315') }" 
              cy="210" r="{ '12' if 'FIRE' in state_upper else '6' }" 
              fill="#FFFFFF" stroke="{theme_accent}" stroke-width="3" filter="url(#twinGlow)"/>
    </g>

    <!-- 5. Myelin Sheaths & Glial Nodes -->
    <rect x="325" y="188" width="85" height="44" rx="10" fill="rgba(22, 163, 74, 0.15)" stroke="#16A34A" stroke-width="2"/>
    <rect x="425" y="188" width="85" height="44" rx="10" fill="rgba(22, 163, 74, 0.15)" stroke="#16A34A" stroke-width="2"/>
    <rect x="525" y="188" width="85" height="44" rx="10" fill="rgba(22, 163, 74, 0.15)" stroke="#16A34A" stroke-width="2"/>
    <rect x="625" y="188" width="85" height="44" rx="10" fill="rgba(22, 163, 74, 0.15)" stroke="#16A34A" stroke-width="2"/>

    <!-- Nodes of Ranvier Gaps -->
    <line x1="417" y1="180" x2="417" y2="240" stroke="{theme_accent}" stroke-width="3"/>
    <line x1="517" y1="180" x2="517" y2="240" stroke="{theme_accent}" stroke-width="3"/>
    <line x1="617" y1="180" x2="617" y2="240" stroke="{theme_accent}" stroke-width="3"/>

    <!-- 6. Axon Terminals & Boutons -->
    <g id="twin-terminals" stroke="{theme_accent}" stroke-width="3.5" stroke-linecap="round" filter="url(#twinGlow)">
      <path d="M 730 210 C 760 210, 785 165, 825 140"/>
      <path d="M 780 180 C 805 170, 830 190, 855 185"/>
      <path d="M 730 210 C 760 210, 790 250, 830 275"/>
      <path d="M 780 240 C 805 265, 835 290, 860 310"/>
      
      <circle cx="825" cy="140" r="7" fill="{theme_accent}"/>
      <circle cx="855" cy="185" r="7" fill="{theme_accent}"/>
      <circle cx="830" cy="275" r="7" fill="{theme_accent}"/>
      <circle cx="860" cy="310" r="7" fill="{theme_accent}"/>
    </g>

    <!-- Neurotransmitter Vesicles in Action -->
    <g transform="translate(865, 170)">
      <circle cx="10" cy="0" r="3" fill="#0284C7"/>
      <circle cx="18" cy="8" r="3" fill="#0284C7"/>
      <circle cx="12" cy="18" r="3" fill="#0284C7"/>
      <circle cx="20" cy="25" r="3" fill="#0284C7"/>
      <circle cx="14" cy="95" r="3" fill="#7C3AED"/>
      <circle cx="22" cy="105" r="3" fill="#7C3AED"/>
      <circle cx="16" cy="115" r="3" fill="#7C3AED"/>
    </g>
  </g>

  <!-- Bottom Informational Footnote -->
  <g transform="translate(35, 510)">
    <rect width="930" height="34" rx="8" fill="#EEF3F9" stroke="#E2E8F0" stroke-width="1"/>
    <text x="20" y="21" font-family="'Segoe UI', Roboto, sans-serif" font-size="11.5" font-weight="600" fill="#64748B">
      🔬 <tspan fill="#17243A" font-weight="700">Scientific Clarification:</tspan> {subtext}
    </text>
  </g>
</svg>"""
    return svg


def render_digital_twin_image(svg_content: str, caption: Optional[str] = None):
    """Encodes the Digital Twin SVG safely into a Base64 Data URI."""
    encoded = base64.b64encode(svg_content.encode("utf-8")).decode("utf-8")
    data_uri = f"data:image/svg+xml;base64,{encoded}"
    st.image(data_uri, caption=caption, width="stretch")
