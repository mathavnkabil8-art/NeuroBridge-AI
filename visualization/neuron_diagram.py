"""
NeuroBridge AI — Biological Neuron Anatomy Visualization Module
Provides safe Base64 vector SVG rendering, dynamic anatomical region highlighting,
and frame-by-frame live signal propagation sequence demonstrations.
"""

from typing import Dict, Any, Optional
import os
import base64
import streamlit as st

from config.settings import NEURON_ANATOMY, SIGNAL_TRANSMISSION_PATH, THEME_COLORS


def svg_to_base64_data_uri(svg_content: str) -> str:
    """Converts raw SVG XML markup into a browser-safe Base64 Data URI."""
    encoded = base64.b64encode(svg_content.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{encoded}"


def render_svg_image(svg_content: str, caption: Optional[str] = None):
    """
    Renders an SVG string safely in Streamlit as a native browser image
    using a Base64 Data URI. This strictly prevents any Markdown parser
    from leaking raw XML tags into the UI.
    """
    data_uri = svg_to_base64_data_uri(svg_content)
    st.image(data_uri, caption=caption, width="stretch")


def render_svg_file(filepath: str, caption: Optional[str] = None):
    """Reads an SVG file from disk using UTF-8 and renders it safely via Base64."""
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        render_svg_image(content, caption=caption)
    else:
        st.warning(f"Vector asset not found: {filepath}")


def get_anatomical_part_details(part_key: str) -> Dict[str, Any]:
    """Retrieves full educational details for a specified biological neuron anatomical region."""
    return NEURON_ANATOMY.get(part_key, {
        "name": "Unknown",
        "title": "Select a neuron part",
        "biological_function": "N/A",
        "transmission_role": "N/A",
        "student_explanation": "Please select a valid neuron part from the list.",
        "educational_fact": "No educational fact available.",
        "color": THEME_COLORS["primary"],
        "order": 1
    })


def generate_interactive_neuron_svg(selected_part: str = "dendrites", show_pulse: bool = True) -> str:
    """
    Generates a high-contrast SVG diagram of a biological multipolar neuron,
    dynamically illuminating the selected anatomical region with a luminous glow
    in Midnight Neural Lab colors.
    """
    highlight_color = NEURON_ANATOMY.get(selected_part, {}).get("color", "#27D9FF")

    def get_style(part_id: str, base_color: str, normal_stroke: float = 3.0):
        if selected_part == part_id:
            return f'stroke="{highlight_color}" stroke-width="{normal_stroke + 2.5}" filter="url(#activeGlow)" opacity="1.0"'
        else:
            return f'stroke="{base_color}" stroke-width="{normal_stroke}" opacity="0.65"'

    def get_fill_style(part_id: str, base_fill: str):
        if selected_part == part_id:
            return f'fill="{highlight_color}" filter="url(#activeGlow)" opacity="1.0"'
        else:
            return f'fill="{base_fill}" opacity="0.65"'

    dendrite_style = get_style("dendrites", "#27D9FF", 3.5)
    soma_style = get_fill_style("soma", "url(#somaGrad)")
    soma_border = get_style("soma", "#438BFF", 2.5)
    nucleus_style = get_fill_style("nucleus", "#9B72FF")
    hillock_style = get_fill_style("axon_hillock", "#F43F5E")
    axon_style = get_style("axon", "#FFB547", 6.0)
    myelin_style = get_fill_style("myelin_sheath", "url(#myelinGrad)")
    ranvier_style = get_style("nodes_of_ranvier", "#27D9FF", 3.0)
    terminals_style = get_style("axon_terminals", "#EC4899", 3.5)
    synapse_style = get_style("synapse", "#9B72FF", 4.0)

    part_meta = NEURON_ANATOMY.get(selected_part, {"title": "Multipolar Neuron", "order": 1})
    badge_text = f"ACTIVE REGION: #{part_meta.get('order', 1)} — {part_meta.get('name', selected_part).upper()}"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 520" width="100%" height="100%">
  <defs>
    <linearGradient id="bgCanvas" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#F8FAFC"/>
    </linearGradient>
    <linearGradient id="somaGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#60A5FA"/>
      <stop offset="100%" stop-color="#2563EB"/>
    </linearGradient>
    <linearGradient id="myelinGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#4ADE80"/>
      <stop offset="100%" stop-color="#16A34A"/>
    </linearGradient>
    <filter id="activeGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <rect width="1000" height="520" fill="url(#bgCanvas)" rx="16" stroke="#E2E8F0" stroke-width="2"/>

  <!-- Signal Transmission Header Strip -->
  <g transform="translate(40, 25)">
    <rect x="0" y="0" width="920" height="42" rx="8" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
    <text x="20" y="26" font-family="'Segoe UI', Roboto, sans-serif" font-size="12" font-weight="700" fill="#2563EB">SIGNAL FLOW:</text>
    <text x="120" y="26" font-family="'Segoe UI', Roboto, sans-serif" font-size="12" font-weight="600" fill="#17243A">
      Dendrites <tspan fill="#2563EB">→</tspan> Soma <tspan fill="#2563EB">→</tspan> Axon Hillock <tspan fill="#DC2626">→</tspan> Axon (Myelinated) <tspan fill="#2563EB">→</tspan> Axon Terminals <tspan fill="#2563EB">→</tspan> Synapse
    </text>
    <rect x="680" y="8" width="225" height="26" rx="6" fill="{highlight_color}" opacity="0.15"/>
    <rect x="680" y="8" width="225" height="26" rx="6" fill="none" stroke="{highlight_color}" stroke-width="1.2"/>
    <text x="792" y="25" font-family="'Segoe UI', Roboto, sans-serif" font-size="10.5" font-weight="700" fill="{highlight_color}" text-anchor="middle">{badge_text}</text>
  </g>

  <!-- 1. DENDRITES -->
  <g id="dendrites-layer" {dendrite_style} stroke-linecap="round" stroke-linejoin="round">
    <path d="M 180 230 C 130 180, 100 150, 60 120"/>
    <path d="M 120 165 C 90 140, 70 90, 50 60"/>
    <path d="M 140 185 C 110 200, 80 230, 45 220"/>
    <path d="M 160 270 C 110 270, 80 280, 40 275"/>
    <path d="M 100 273 C 80 310, 55 330, 35 345"/>
    <path d="M 180 310 C 130 350, 100 380, 65 425"/>
    <path d="M 130 365 C 105 400, 80 435, 60 470"/>
    <path d="M 155 330 C 120 310, 80 340, 50 375"/>
    <circle cx="60" cy="120" r="5" fill="{highlight_color if selected_part == 'dendrites' else '#27D9FF'}"/>
    <circle cx="50" cy="60" r="5" fill="{highlight_color if selected_part == 'dendrites' else '#27D9FF'}"/>
    <circle cx="45" cy="220" r="5" fill="{highlight_color if selected_part == 'dendrites' else '#27D9FF'}"/>
    <circle cx="40" cy="275" r="5" fill="{highlight_color if selected_part == 'dendrites' else '#27D9FF'}"/>
    <circle cx="35" cy="345" r="5" fill="{highlight_color if selected_part == 'dendrites' else '#27D9FF'}"/>
    <circle cx="65" cy="425" r="5" fill="{highlight_color if selected_part == 'dendrites' else '#27D9FF'}"/>
    <circle cx="60" cy="470" r="5" fill="{highlight_color if selected_part == 'dendrites' else '#27D9FF'}"/>
  </g>

  <!-- 2. SOMA / CELL BODY -->
  <g id="soma-layer">
    <path d="M 180 230 C 200 210, 240 215, 260 240 C 275 255, 275 285, 260 300 C 240 325, 200 330, 180 310 C 160 290, 160 250, 180 230 Z" 
          {soma_style}/>
    <path d="M 180 230 C 200 210, 240 215, 260 240 C 275 255, 275 285, 260 300 C 240 325, 200 330, 180 310 C 160 290, 160 250, 180 230 Z" 
          fill="none" {soma_border}/>
  </g>

  <!-- 3. NUCLEUS -->
  <g id="nucleus-layer">
    <circle cx="215" cy="270" r="26" fill="#EFF6FF" stroke="{highlight_color if selected_part == 'nucleus' else '#7C3AED'}" stroke-width="{ '5' if selected_part == 'nucleus' else '3' }" {'filter="url(#activeGlow)"' if selected_part == 'nucleus' else ''}/>
    <circle cx="215" cy="270" r="12" {nucleus_style}/>
  </g>

  <!-- 4. AXON HILLOCK -->
  <g id="hillock-layer">
    <path d="M 260 255 Q 290 263 310 266 L 310 274 Q 290 277 260 285 Z" {hillock_style} stroke="#DC2626" stroke-width="1.5"/>
  </g>

  <!-- 5. AXON CORE -->
  <g id="axon-layer">
    <line x1="310" y1="270" x2="780" y2="270" {axon_style} stroke-linecap="round"/>
  </g>

  <!-- 6. MYELIN SHEATHS & 7. NODES OF RANVIER -->
  <rect x="325" y="248" width="90" height="44" rx="10" {myelin_style} stroke="#16A34A" stroke-width="{ '3' if selected_part == 'myelin_sheath' else '1.8' }"/>
  <rect x="430" y="248" width="90" height="44" rx="10" {myelin_style} stroke="#16A34A" stroke-width="{ '3' if selected_part == 'myelin_sheath' else '1.8' }"/>
  <rect x="535" y="248" width="90" height="44" rx="10" {myelin_style} stroke="#16A34A" stroke-width="{ '3' if selected_part == 'myelin_sheath' else '1.8' }"/>
  <rect x="640" y="248" width="90" height="44" rx="10" {myelin_style} stroke="#16A34A" stroke-width="{ '3' if selected_part == 'myelin_sheath' else '1.8' }"/>

  <!-- Saltatory conduction nodes -->
  <g id="nodes-layer" {ranvier_style}>
    <line x1="422" y1="240" x2="422" y2="300"/>
    <line x1="527" y1="240" x2="527" y2="300"/>
    <line x1="632" y1="240" x2="632" y2="300"/>
    <path d="M 422 244 Q 475 210 527 244" fill="none" stroke="{highlight_color if selected_part == 'nodes_of_ranvier' else '#F59E0B'}" stroke-width="{ '3.5' if selected_part == 'nodes_of_ranvier' else '2' }" stroke-dasharray="4,4"/>
    <path d="M 527 244 Q 580 210 632 244" fill="none" stroke="{highlight_color if selected_part == 'nodes_of_ranvier' else '#F59E0B'}" stroke-width="{ '3.5' if selected_part == 'nodes_of_ranvier' else '2' }" stroke-dasharray="4,4"/>
  </g>

  <!-- 8. AXON TERMINALS -->
  <g id="terminals-layer" {terminals_style} stroke-linecap="round">
    <path d="M 760 270 C 790 270, 815 225, 850 200"/>
    <path d="M 810 240 C 835 230, 860 250, 885 245"/>
    <path d="M 760 270 C 790 270, 820 305, 855 325"/>
    <path d="M 810 295 C 835 320, 865 345, 885 365"/>
    <circle cx="850" cy="200" r="7" fill="{highlight_color if selected_part == 'axon_terminals' else '#DC2626'}"/>
    <circle cx="885" cy="245" r="7" fill="{highlight_color if selected_part == 'axon_terminals' else '#DC2626'}"/>
    <circle cx="855" cy="325" r="7" fill="{highlight_color if selected_part == 'axon_terminals' else '#DC2626'}"/>
    <circle cx="885" cy="365" r="7" fill="{highlight_color if selected_part == 'axon_terminals' else '#DC2626'}"/>
  </g>

  <!-- 9. SYNAPSE -->
  <g id="synapse-layer" transform="translate(865, 195)">
    <rect x="0" y="0" width="115" height="95" rx="8" fill="#FFFFFF" stroke="{highlight_color if selected_part == 'synapse' else '#E2E8F0'}" stroke-width="{ '2.5' if selected_part == 'synapse' else '1.5' }"/>
    <text x="57" y="16" font-family="'Segoe UI', Roboto, sans-serif" font-size="9" font-weight="700" fill="{highlight_color if selected_part == 'synapse' else '#7C3AED'}" text-anchor="middle">SYNAPSE INSET</text>
    <path d="M 75 35 C 85 45, 85 65, 75 75" {synapse_style} fill="none"/>
    <circle cx="45" cy="50" r="5" fill="#DC2626"/>
    <circle cx="56" cy="46" r="2.5" fill="#2563EB"/>
    <circle cx="62" cy="54" r="2.5" fill="#2563EB"/>
    <circle cx="68" cy="48" r="2.5" fill="#2563EB"/>
  </g>

  <!-- Anatomical Labels -->
  <g font-family="'Segoe UI', Roboto, sans-serif" font-size="11" font-weight="700">
    <text x="90" y="105" fill="#0284C7">1. Dendrites</text>
    <text x="180" y="195" fill="#2563EB">2. Soma</text>
    <text x="215" y="325" fill="#7C3AED" text-anchor="middle">3. Nucleus</text>
    <text x="290" y="240" fill="#DC2626">4. Hillock</text>
    <text x="315" y="315" fill="#D97706">5. Axon</text>
    <text x="475" y="315" fill="#16A34A" text-anchor="middle">6. Myelin Sheaths</text>
    <text x="528" y="195" fill="#0284C7" text-anchor="middle">7. Nodes of Ranvier</text>
    <text x="800" y="180" fill="#DB2777">8. Terminals</text>
    <text x="922" y="305" fill="#7C3AED" text-anchor="middle">9. Synapse</text>
  </g>
</svg>"""
    return svg


def generate_signal_propagation_svg(stage: int = 0) -> str:
    """
    Renders the 8-stage interactive biological signal propagation sequence.
    Stage 0: Ready / Baseline
    Stage 1: Dendrites Active (Chemical input reception)
    Stage 2: Soma Summation (Spatio-temporal electrical summation)
    Stage 3: Axon Hillock (Threshold crossing ~ -55 mV & spike trigger)
    Stage 4: Saltatory Axon (Node 1)
    Stage 5: Saltatory Axon (Nodes 2 & 3)
    Stage 6: Axon Terminals (Depolarization & Calcium influx)
    Stage 7: Synapse (Neurotransmitter exocytosis)
    Stage 8: Transmission Complete (Postsynaptic activation confirmed)
    """
    stage_data = [
        {"title": "BASELINE STATE", "color": "#438BFF", "desc": "Neuron at resting potential (-70 mV). Ready for synaptic transmission."},
        {"title": "1. DENDRITIC RECEPTION", "color": "#27D9FF", "desc": "Neurotransmitters bind ligand-gated receptors, inducing graded EPSPs."},
        {"title": "2. SOMA INTEGRATION", "color": "#438BFF", "desc": "Local dendritic currents converge into the soma and summate toward threshold."},
        {"title": "3. AXON HILLOCK TRIGGER", "color": "#FFB547", "desc": "Threshold reached (~ -55 mV)! Voltage-gated Nav channels open regeneratively."},
        {"title": "4. SALTATORY PROPAGATION (NODE 1)", "color": "#FFB547", "desc": "Action potential leaps across first myelinated internode to Node of Ranvier 1."},
        {"title": "5. HIGH-SPEED NODAL RECHARGING", "color": "#FFB547", "desc": "Nav channels at Nodes 2 and 3 regenerate spike amplitude up to +30 mV."},
        {"title": "6. AXON TERMINAL DEPOLARIZATION", "color": "#EC4899", "desc": "Arrival of spike depolarizes terminal boutons, opening voltage-gated Ca2+ channels."},
        {"title": "7. SYNAPTIC VESICLE EXOCYTOSIS", "color": "#9B72FF", "desc": "Ca2+ influx triggers SNARE-mediated fusion of vesicles, releasing neurotransmitters."},
        {"title": "8. TRANSMISSION COMPLETE", "color": "#10B981", "desc": "Postsynaptic receptor activation achieved. Axon enters absolute refractory recovery."}
    ]
    
    stage = max(0, min(8, stage))
    info = stage_data[stage]
    color = info["color"]

    # Highlights per stage
    dendrite_active = (stage == 1)
    soma_active = (stage == 2)
    hillock_active = (stage == 3)
    axon_node1_active = (stage == 4)
    axon_nodes_active = (stage == 5)
    terminals_active = (stage == 6)
    synapse_active = (stage == 7)
    complete_active = (stage == 8)

    # Signal pulse coordinate along axon
    pulse_x = 310
    if stage == 3:
        pulse_x = 310
    elif stage == 4:
        pulse_x = 422
    elif stage == 5:
        pulse_x = 632
    elif stage >= 6:
        pulse_x = 760

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 520" width="100%" height="100%">
  <defs>
    <linearGradient id="bgCanvas2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#F8FAFC"/>
    </linearGradient>
    <filter id="sigGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <rect width="1000" height="520" fill="url(#bgCanvas2)" rx="16" stroke="#E2E8F0" stroke-width="2"/>

  <!-- Live Transmission HUD Banner -->
  <g transform="translate(40, 22)">
    <rect width="920" height="48" rx="10" fill="#FFFFFF" stroke="{color}" stroke-width="1.8"/>
    <circle cx="28" cy="24" r="8" fill="{color}" filter="url(#sigGlow)"/>
    <circle cx="28" cy="24" r="4" fill="#FFFFFF"/>
    
    <text x="48" y="20" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="700" fill="#64748B">STAGE {stage} OF 8</text>
    <text x="48" y="37" font-family="'Segoe UI', Roboto, sans-serif" font-size="13.5" font-weight="800" fill="{color}" letter-spacing="0.03em">{info['title']}</text>
    
    <text x="420" y="29" font-family="'Segoe UI', Roboto, sans-serif" font-size="11.5" font-weight="600" fill="#17243A">{info['desc']}</text>
  </g>

  <!-- Dendrites Layer -->
  <g id="dendrites-sig" stroke="{ '#0284C7' if dendrite_active else 'rgba(2, 132, 199, 0.4)' }" stroke-width="{ '6' if dendrite_active else '3' }" stroke-linecap="round" { 'filter="url(#sigGlow)"' if dendrite_active else '' }>
    <path d="M 180 230 C 130 180, 100 150, 60 120"/>
    <path d="M 120 165 C 90 140, 70 90, 50 60"/>
    <path d="M 140 185 C 110 200, 80 230, 45 220"/>
    <path d="M 160 270 C 110 270, 80 280, 40 275"/>
    <path d="M 100 273 C 80 310, 55 330, 35 345"/>
    <path d="M 180 310 C 130 350, 100 380, 65 425"/>
    <circle cx="60" cy="120" r="{ '7' if dendrite_active else '4' }" fill="{ '#0284C7' if dendrite_active else '#2563EB' }"/>
    <circle cx="50" cy="60" r="{ '7' if dendrite_active else '4' }" fill="{ '#0284C7' if dendrite_active else '#2563EB' }"/>
    <circle cx="45" cy="220" r="{ '7' if dendrite_active else '4' }" fill="{ '#0284C7' if dendrite_active else '#2563EB' }"/>
    <circle cx="40" cy="275" r="{ '7' if dendrite_active else '4' }" fill="{ '#0284C7' if dendrite_active else '#2563EB' }"/>
    <circle cx="35" cy="345" r="{ '7' if dendrite_active else '4' }" fill="{ '#0284C7' if dendrite_active else '#2563EB' }"/>
    <circle cx="65" cy="425" r="{ '7' if dendrite_active else '4' }" fill="{ '#0284C7' if dendrite_active else '#2563EB' }"/>
  </g>

  <!-- Soma Layer -->
  <g id="soma-sig">
    <path d="M 180 230 C 200 210, 240 215, 260 240 C 275 255, 275 285, 260 300 C 240 325, 200 330, 180 310 C 160 290, 160 250, 180 230 Z" 
          fill="{ '#DBEAFE' if soma_active else '#EFF6FF' }" stroke="{ '#2563EB' if soma_active else '#93C5FD' }" stroke-width="{ '5' if soma_active else '2.5' }" { 'filter="url(#sigGlow)"' if soma_active else '' }/>
    <circle cx="215" cy="270" r="16" fill="{ '#2563EB' if soma_active else '#7C3AED' }" { 'filter="url(#sigGlow)"' if soma_active else '' }/>
  </g>

  <!-- Axon Hillock Gate -->
  <g id="hillock-sig">
    <path d="M 260 255 Q 290 263 310 266 L 310 274 Q 290 277 260 285 Z" 
          fill="{ '#F59E0B' if hillock_active else '#DC2626' }" stroke="#FFFFFF" stroke-width="{ '3' if hillock_active else '1' }" { 'filter="url(#sigGlow)"' if hillock_active else '' }/>
  </g>

  <!-- Axon Core & Myelin Internodes -->
  <line x1="310" y1="270" x2="780" y2="270" stroke="{ '#F59E0B' if stage in [3,4,5] else '#2563EB' }" stroke-width="6" stroke-linecap="round"/>

  <!-- Myelin segments -->
  <rect x="325" y="248" width="90" height="44" rx="10" fill="rgba(22, 163, 74, 0.15)" stroke="#16A34A" stroke-width="2"/>
  <rect x="430" y="248" width="90" height="44" rx="10" fill="rgba(22, 163, 74, 0.15)" stroke="#16A34A" stroke-width="2"/>
  <rect x="535" y="248" width="90" height="44" rx="10" fill="rgba(22, 163, 74, 0.15)" stroke="#16A34A" stroke-width="2"/>
  <rect x="640" y="248" width="90" height="44" rx="10" fill="rgba(22, 163, 74, 0.15)" stroke="#16A34A" stroke-width="2"/>

  <!-- Saltatory Conduction Arcs -->
  <g id="arcs-sig">
    <line x1="422" y1="240" x2="422" y2="300" stroke="{ '#F59E0B' if stage == 4 else '#0284C7' }" stroke-width="{ '4' if stage == 4 else '2' }"/>
    <line x1="527" y1="240" x2="527" y2="300" stroke="{ '#F59E0B' if stage == 5 else '#0284C7' }" stroke-width="{ '4' if stage == 5 else '2' }"/>
    <line x1="632" y1="240" x2="632" y2="300" stroke="{ '#F59E0B' if stage == 5 else '#0284C7' }" stroke-width="{ '4' if stage == 5 else '2' }"/>

    <path d="M 422 244 Q 475 200 527 244" fill="none" stroke="{ '#F59E0B' if stage in [4,5] else 'rgba(245, 158, 11, 0.35)' }" stroke-width="{ '4' if stage in [4,5] else '2' }" stroke-dasharray="5,5" { 'filter="url(#sigGlow)"' if stage in [4,5] else '' }/>
    <path d="M 527 244 Q 580 200 632 244" fill="none" stroke="{ '#F59E0B' if stage == 5 else 'rgba(245, 158, 11, 0.35)' }" stroke-width="{ '4' if stage == 5 else '2' }" stroke-dasharray="5,5" { 'filter="url(#sigGlow)"' if stage == 5 else '' }/>
  </g>

  <!-- Axon Terminals -->
  <g id="terminals-sig" stroke="{ '#DB2777' if terminals_active else 'rgba(219, 39, 119, 0.4)' }" stroke-width="{ '6' if terminals_active else '3' }" stroke-linecap="round" { 'filter="url(#sigGlow)"' if terminals_active else '' }>
    <path d="M 760 270 C 790 270, 815 225, 850 200"/>
    <path d="M 810 240 C 835 230, 860 250, 885 245"/>
    <path d="M 760 270 C 790 270, 820 305, 855 325"/>
    <path d="M 810 295 C 835 320, 865 345, 885 365"/>
    <circle cx="850" cy="200" r="{ '9' if terminals_active else '6' }" fill="#DB2777"/>
    <circle cx="885" cy="245" r="{ '9' if terminals_active else '6' }" fill="#DB2777"/>
    <circle cx="855" cy="325" r="{ '9' if terminals_active else '6' }" fill="#DB2777"/>
    <circle cx="885" cy="365" r="{ '9' if terminals_active else '6' }" fill="#DB2777"/>
  </g>

  <!-- Synapse Inset & Neurotransmitter Vesicle Release -->
  <g id="synapse-sig" transform="translate(865, 195)">
    <rect width="115" height="95" rx="8" fill="#FFFFFF" stroke="{ '#7C3AED' if synapse_active else '#E2E8F0' }" stroke-width="{ '3' if synapse_active else '1.5' }" { 'filter="url(#sigGlow)"' if synapse_active else '' }/>
    <text x="57" y="16" font-family="'Segoe UI', Roboto, sans-serif" font-size="9" font-weight="700" fill="{ '#7C3AED' if synapse_active else '#64748B' }" text-anchor="middle">SYNAPSE INSET</text>
    <path d="M 75 35 C 85 45, 85 65, 75 75" stroke="#7C3AED" stroke-width="3" fill="none"/>
    <circle cx="45" cy="50" r="6" fill="#DC2626"/>
    <!-- Vesicles -->
    <circle cx="56" cy="46" r="3" fill="{ '#0284C7' if synapse_active else '#94A3B8' }"/>
    <circle cx="62" cy="54" r="3" fill="{ '#0284C7' if synapse_active else '#94A3B8' }"/>
    <circle cx="68" cy="48" r="3" fill="{ '#0284C7' if synapse_active else '#94A3B8' }"/>
  </g>

  <!-- Traveling Action Potential Wavefront Indicator -->
  { f'<circle cx="{pulse_x}" cy="270" r="10" fill="#FFFFFF" stroke="#F59E0B" stroke-width="3.5" filter="url(#sigGlow)"/>' if stage in [3,4,5,6] else '' }

  <!-- Completion Banner -->
  { f'''
  <g transform="translate(300, 455)">
    <rect width="400" height="42" rx="10" fill="#DCFCE7" stroke="#16A34A" stroke-width="1.8"/>
    <text x="200" y="26" font-family="'Segoe UI', Roboto, sans-serif" font-size="13" font-weight="800" fill="#16A34A" text-anchor="middle">
      ✓ SIGNAL CONDUCTION CYCLE COMPLETED
    </text>
  </g>
  ''' if complete_active else '' }
</svg>"""
    return svg


def generate_membrane_activity_neuron_svg(
    voltage: float = -70.0,
    is_spike: bool = False,
    is_refractory: bool = False,
    time_ms: float = 0.0,
    v_thresh: float = -55.0,
    v_rest: float = -70.0,
    i_inj: float = 2.0
) -> str:
    """
    Renders an interactive biological multipolar neuron diagram with membrane state illumination
    dynamically synchronized with simulated electrophysiological membrane potential V_m(t).

    Biological components illustrated:
    1. Dendrites (Current injection reception)
    2. Cell Body / Soma (Spatio-temporal electrical summation)
    3. Axon Hillock (Regenerative Nav threshold trigger gate)
    4. Axon & Myelin Sheath with Nodes of Ranvier (Saltatory propagation)
    5. Axon Terminals (Presynaptic calcium entry and neurotransmitter release)
    """
    # 1. Determine electrophysiological state and dynamic color
    if is_spike:
        state_label = "ACTION POTENTIAL (SPIKE PEAK)"
        accent_color = "#FFB547"
        soma_fill = "#F59E0B"
        glow_filter = 'filter="url(#fireGlow)"'
        pulse_x = 520
        hillock_open = True
    elif is_refractory:
        state_label = "ABSOLUTE REFRACTORY RECOVERY"
        accent_color = "#A78BFA"
        soma_fill = "#8B5CF6"
        glow_filter = 'filter="url(#calmGlow)"'
        pulse_x = 720
        hillock_open = False
    elif voltage >= v_thresh - 2.5:
        state_label = "THRESHOLD CROSSING / DEPOLARIZATION"
        accent_color = "#FFB547"
        soma_fill = "#D97706"
        glow_filter = 'filter="url(#fireGlow)"'
        pulse_x = 310
        hillock_open = True
    elif voltage > v_rest + 1.0:
        state_label = "PASSIVE RC DEPOLARIZING"
        accent_color = "#27D9FF"
        soma_fill = "#0284C7"
        glow_filter = 'filter="url(#calmGlow)"'
        pulse_x = 230
        hillock_open = False
    else:
        state_label = "RESTING EQUILIBRIUM"
        accent_color = "#438BFF"
        soma_fill = "#1E40AF"
        glow_filter = ""
        pulse_x = 180
        hillock_open = False

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 440" width="100%" height="100%">
  <defs>
    <linearGradient id="actBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#F8FAFC"/>
    </linearGradient>
    <filter id="fireGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="6" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="calmGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <linearGradient id="myelinShade" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#4ADE80"/>
      <stop offset="100%" stop-color="#16A34A"/>
    </linearGradient>
  </defs>

  <!-- Container Box -->
  <rect width="1000" height="440" fill="url(#actBg)" rx="14" stroke="#E2E8F0" stroke-width="1.8"/>

  <!-- Live Simulation Telemetry HUD Header -->
  <g transform="translate(30, 18)">
    <rect width="940" height="44" rx="8" fill="#FFFFFF" stroke="{accent_color}" stroke-width="1.5"/>
    <circle cx="22" cy="22" r="7" fill="{accent_color}" {glow_filter}/>
    <circle cx="22" cy="22" r="3.5" fill="#FFFFFF"/>
    <text x="38" y="18" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="700" fill="#64748B">MEMBRANE ACTIVITY MONITOR</text>
    <text x="38" y="34" font-family="'Segoe UI', Roboto, sans-serif" font-size="12.5" font-weight="800" fill="{accent_color}">{state_label}</text>
    
    <text x="560" y="27" font-family="'Segoe UI', Roboto, sans-serif" font-size="11.5" font-weight="600" fill="#64748B">TIME: <tspan fill="#17243A" font-weight="800">{time_ms:.1f} ms</tspan></text>
    <text x="690" y="27" font-family="'Segoe UI', Roboto, sans-serif" font-size="11.5" font-weight="600" fill="#64748B">V_m: <tspan fill="{accent_color}" font-weight="800">{voltage:.1f} mV</tspan></text>
    <text x="820" y="27" font-family="'Segoe UI', Roboto, sans-serif" font-size="11.5" font-weight="600" fill="#64748B">GATE: <tspan fill="{ '#F59E0B' if hillock_open else '#64748B' }" font-weight="800">{ 'OPEN (Na+ IN)' if hillock_open else 'CLOSED' }</tspan></text>
  </g>

  <!-- 1. Dendritic Arbor (Inputs) -->
  <g stroke="#0284C7" stroke-width="3" stroke-linecap="round" opacity="0.9">
    <path d="M 80 120 C 120 150, 150 180, 190 220"/>
    <path d="M 50 200 C 100 210, 140 215, 180 225"/>
    <path d="M 80 320 C 120 290, 150 260, 190 235"/>
    <path d="M 50 150 C 90 170, 120 190, 160 210"/>
    <path d="M 50 270 C 90 250, 130 240, 170 230"/>
    <!-- Synaptic current arrows -->
    <circle cx="50" cy="150" r="5" fill="#0284C7" filter="url(#calmGlow)"/>
    <circle cx="50" cy="200" r="5" fill="#0284C7" filter="url(#calmGlow)"/>
    <circle cx="50" cy="270" r="5" fill="#0284C7" filter="url(#calmGlow)"/>
  </g>

  <!-- Injected Current Indicator -->
  <g transform="translate(45, 95)">
    <rect width="115" height="26" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.2"/>
    <text x="57" y="17" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="700" fill="#2563EB" text-anchor="middle">I_inj = {i_inj:.1f} nA →</text>
  </g>

  <!-- 2. Cell Body / Soma (Dynamically Colored) -->
  <g {glow_filter}>
    <circle cx="215" cy="225" r="52" fill="{soma_fill}" stroke="{accent_color}" stroke-width="3.5"/>
    <!-- Nucleus -->
    <circle cx="215" cy="225" r="22" fill="#EFF6FF" stroke="rgba(37,99,235,0.4)" stroke-width="1.5"/>
    <text x="215" y="229" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="800" fill="#FFFFFF" text-anchor="middle">SOMA</text>
  </g>

  <!-- 3. Axon Hillock (Trigger Gate) -->
  <path d="M 265 210 L 315 221 L 315 229 L 265 240 Z" fill="{accent_color}" stroke="{ '#F59E0B' if hillock_open else '#2563EB' }" stroke-width="2" {glow_filter}/>
  <text x="290" y="202" font-family="'Segoe UI', Roboto, sans-serif" font-size="9.5" font-weight="700" fill="{accent_color}" text-anchor="middle">AXON HILLOCK</text>

  <!-- 4. Axon Core -->
  <line x1="315" y1="225" x2="760" y2="225" stroke="{ '#F59E0B' if (is_spike or hillock_open) else '#38BDF8' }" stroke-width="5" stroke-linecap="round"/>

  <!-- 5. Myelin Sheaths (3 segments) -->
  <!-- Internode 1 -->
  <rect x="330" y="210" width="110" height="30" rx="8" fill="url(#myelinShade)" stroke="#16A34A" stroke-width="1.6" opacity="0.95"/>
  <!-- Node of Ranvier 1 -->
  <circle cx="452" cy="225" r="5" fill="{ '#F59E0B' if is_spike else '#0284C7' }" {glow_filter}/>
  <text x="452" y="196" font-family="'Segoe UI', Roboto, sans-serif" font-size="8.5" font-weight="700" fill="#0284C7" text-anchor="middle">NODE 1</text>
  
  <!-- Internode 2 -->
  <rect x="464" y="210" width="110" height="30" rx="8" fill="url(#myelinShade)" stroke="#16A34A" stroke-width="1.6" opacity="0.95"/>
  <!-- Node of Ranvier 2 -->
  <circle cx="586" cy="225" r="5" fill="{ '#F59E0B' if is_spike else '#0284C7' }" {glow_filter}/>
  <text x="586" y="196" font-family="'Segoe UI', Roboto, sans-serif" font-size="8.5" font-weight="700" fill="#0284C7" text-anchor="middle">NODE 2</text>

  <!-- Internode 3 -->
  <rect x="598" y="210" width="110" height="30" rx="8" fill="url(#myelinShade)" stroke="#16A34A" stroke-width="1.6" opacity="0.95"/>
  <!-- Node of Ranvier 3 -->
  <circle cx="720" cy="225" r="5" fill="{ '#F59E0B' if is_spike else '#0284C7' }" {glow_filter}/>
  <text x="720" y="196" font-family="'Segoe UI', Roboto, sans-serif" font-size="8.5" font-weight="700" fill="#0284C7" text-anchor="middle">NODE 3</text>

  <!-- 6. Axon Terminals -->
  <g stroke="{ '#DB2777' if is_spike else '#64748B' }" stroke-width="3" stroke-linecap="round">
    <path d="M 760 225 C 790 225, 820 180, 850 160"/>
    <path d="M 800 200 C 825 190, 855 210, 880 200"/>
    <path d="M 760 225 C 790 225, 820 265, 850 280"/>
    <path d="M 800 250 C 825 270, 855 295, 880 315"/>
    <circle cx="850" cy="160" r="7" fill="#DB2777" { 'filter="url(#fireGlow)"' if is_spike else '' }/>
    <circle cx="880" cy="200" r="7" fill="#DB2777" { 'filter="url(#fireGlow)"' if is_spike else '' }/>
    <circle cx="850" cy="280" r="7" fill="#DB2777" { 'filter="url(#fireGlow)"' if is_spike else '' }/>
    <circle cx="880" cy="315" r="7" fill="#DB2777" { 'filter="url(#fireGlow)"' if is_spike else '' }/>
  </g>
  <text x="860" y="138" font-family="'Segoe UI', Roboto, sans-serif" font-size="9.5" font-weight="700" fill="#DB2777" text-anchor="middle">AXON TERMINALS</text>

  <!-- Traveling Wave Indicator (Synchronized with simulation) -->
  <circle cx="{pulse_x}" cy="225" r="9" fill="#FFFFFF" stroke="{accent_color}" stroke-width="3" {glow_filter}/>

  <!-- Anatomical Region Labels Footer -->
  <g font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="600" fill="#64748B" text-anchor="middle">
    <text x="80" y="375" fill="#0284C7">Dendritic Arbor</text>
    <text x="215" y="375" fill="#2563EB">Soma (RC Cable)</text>
    <text x="290" y="375" fill="{accent_color}">Trigger Gate</text>
    <text x="525" y="375" fill="#16A34A">Saltatory Axon (Myelin)</text>
    <text x="860" y="375" fill="#DB2777">Synaptic Terminals</text>
  </g>
</svg>"""
    return svg
