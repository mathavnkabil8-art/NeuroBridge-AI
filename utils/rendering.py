"""
NeuroBridge AI — Centralized UI/UX Rendering Engine (Scientific Light Theme)
Provides bulletproof HTML rendering, sanitization, responsive layout helpers,
reusable card components, status indicators, and Digital Twin telemetry blocks.
"""

import html
import textwrap
from typing import Any, Dict, List, Optional
import streamlit as st


def safe_text(val: Any) -> str:
    """Escapes dynamic or user-supplied text to prevent HTML injection or parsing anomalies."""
    if val is None:
        return ""
    return html.escape(str(val))


def render_html(html_content: str, dedent: bool = True) -> None:
    """
    Renders trusted HTML content safely without triggering Markdown indentation bugs.
    Uses native st.html() in Streamlit, bypassing CommonMark parser quirks.
    """
    if not html_content:
        return
    
    cleaned = textwrap.dedent(html_content).strip() if dedent else html_content.strip()
    
    if hasattr(st, "html"):
        st.html(cleaned)
    else:
        st.markdown(cleaned, unsafe_allow_html=True)


def render_status_badge(status: str = "IDLE") -> str:
    """Generates a styled, high-contrast status pill badge for simulation status."""
    st_upper = status.upper()
    if "SPIKE" in st_upper or "FIRING" in st_upper:
        css_class = "status-badge status-badge-firing"
        icon = "⚡"
    elif "RUN" in st_upper or "ACTIVE" in st_upper or "CHARGE" in st_upper:
        css_class = "status-badge status-badge-active"
        icon = "🔄"
    elif "RECOV" in st_upper or "REFRACT" in st_upper:
        css_class = "status-badge status-badge-recovery"
        icon = "⏳"
    elif "COMPLETE" in st_upper or "DONE" in st_upper or "SUCCESS" in st_upper:
        css_class = "status-badge status-badge-success"
        icon = "✅"
    elif "ERROR" in st_upper or "FAIL" in st_upper:
        css_class = "status-badge status-badge-danger"
        icon = "⚠️"
    else:
        css_class = "status-badge status-badge-idle"
        icon = "⚪"
        
    return f'<span class="{css_class}">{icon} {safe_text(status)}</span>'


def render_page_header(
    title: str,
    subtitle: str,
    badge: Optional[str] = None,
    breadcrumb: str = "Virtual Neural Lab",
    status: Optional[str] = None
) -> None:
    """Renders a standardized, responsive page hero header with breadcrumbs and live status."""
    badge_html = f'<span class="highlight-pill" style="margin-left: 8px; font-size: 0.78rem; background: rgba(37, 99, 235, 0.08); color: #2563EB; border: 1px solid rgba(37, 99, 235, 0.25);">{safe_text(badge)}</span>' if badge else ""
    status_html = f'<div style="margin-left: auto;">{render_status_badge(status)}</div>' if status else ""
    
    header_html = f"""
    <div style="margin-bottom: 22px;">
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 4px;">
            <div style="font-size: 0.76rem; font-weight: 600; color: #2563EB; text-transform: uppercase; letter-spacing: 0.08em; display: flex; align-items: center; gap: 6px;">
                <span>🔬</span> <span>{safe_text(breadcrumb)}</span> <span>›</span> <span style="color: #64748B;">{safe_text(title)}</span>
            </div>
            {status_html}
        </div>
        <div class="page-title" style="display: flex; align-items: center; flex-wrap: wrap; margin-top: 2px;">
            <span>{safe_text(title)}</span>
            {badge_html}
        </div>
        <div class="page-subtitle" style="margin-top: 4px;">
            {subtitle}
        </div>
    </div>
    """
    render_html(header_html)


def render_section_header(title: str, icon: str = "") -> None:
    """Renders a clean section separator and title."""
    icon_str = f"{icon} " if icon else ""
    header_html = f"""
    <div class="section-header" style="margin-top: 22px; margin-bottom: 12px;">
        {icon_str}{safe_text(title)}
    </div>
    """
    render_html(header_html)


def render_card(
    title: str = "",
    content_html: str = "",
    accent_color: str = "#2563EB",
    badge: Optional[str] = None,
    icon: str = "",
    class_name: str = "neuro-card",
    footer_html: Optional[str] = None
) -> None:
    """
    Renders a premium laboratory card component in modern Scientific Light Theme aesthetic.
    """
    title_section = ""
    if title or badge:
        icon_html = f'<span style="margin-right: 6px;">{icon}</span>' if icon else ""
        badge_html = (
            f'<span class="highlight-pill" style="background: rgba(37, 99, 235, 0.08); '
            f'color: {accent_color}; border: 1px solid {accent_color}; font-size: 0.76rem;">'
            f'{safe_text(badge)}</span>'
        ) if badge else ""
        
        title_section = f"""
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
            <h3 style="color: {accent_color}; margin: 0; font-size: 1.15rem; font-weight: 700; letter-spacing: -0.01em;">
                {icon_html}{safe_text(title)}
            </h3>
            {badge_html}
        </div>
        """
        
    footer_section = ""
    if footer_html:
        footer_section = f"""
        <div style="border-top: 1px solid #E2E8F0; margin-top: 14px; padding-top: 10px;">
            {footer_html}
        </div>
        """

    card_html = f"""
    <div class="{class_name}" style="border-left: 4px solid {accent_color};">
        {title_section}
        <div style="color: #17243A; font-size: 0.92rem; line-height: 1.6;">
            {content_html}
        </div>
        {footer_section}
    </div>
    """
    render_html(card_html)


def render_portal_card_body(
    icon: str,
    title: str,
    description: str,
    accent_color: str = "#2563EB",
    icon_bg: str = "#EFF6FF"
) -> None:
    """
    Renders the standardized upper content block (icon, title, concise description)
    for laboratory launch cards inside st.container(border=True, height=...).
    """
    body_html = f"""
    <div class="portal-card-top">
        <div class="portal-card-header">
            <div class="portal-card-icon" style="background: {icon_bg}; color: {accent_color}; border: 1px solid rgba(37, 99, 235, 0.12);">
                {icon}
            </div>
            <h3 class="portal-card-title">{safe_text(title)}</h3>
        </div>
        <p class="portal-card-desc">{safe_text(description)}</p>
    </div>
    """
    render_html(body_html)


def render_status_strip(engine_ready: bool = True, model_name: str = "LIF", env_name: str = "Local Simulation") -> None:
    """Renders a verified system status bar strip for the laboratory header."""
    eng_color = "#16A34A" if engine_ready else "#DC2626"
    eng_bg = "#DCFCE7" if engine_ready else "#FEE2E2"
    eng_label = "Ready" if engine_ready else "Error"
    strip_html = f"""
    <div class="status-strip">
        <div class="status-strip-item">
            <span style="font-weight: 600; color: #64748B;">Simulation Engine:</span>
            <span style="background: {eng_bg}; color: {eng_color}; padding: 2px 10px; border-radius: 12px; font-weight: 700; font-size: 0.78rem;">● {eng_label}</span>
        </div>
        <div class="status-strip-item" style="border-left: 1px solid #E2E8F0; padding-left: 16px;">
            <span style="font-weight: 600; color: #64748B;">Scientific Model:</span>
            <span style="color: #17243A; font-weight: 700;">{safe_text(model_name)}</span>
        </div>
        <div class="status-strip-item" style="border-left: 1px solid #E2E8F0; padding-left: 16px;">
            <span style="font-weight: 600; color: #64748B;">Environment:</span>
            <span style="color: #0EA5E9; font-weight: 700;">{safe_text(env_name)}</span>
        </div>
    </div>
    """
    render_html(strip_html)


def render_callout(
    content: str,
    title: str = "",
    callout_type: str = "info",
    accent_color: Optional[str] = None
) -> None:
    """
    Renders an educational or scientific callout block.
    Types: 'info' (cyan), 'concept' (violet), 'fact' (amber/gold), 'warning' (red), 'recovery' (soft violet), 'success' (green).
    """
    color_map = {
        "info": ("#06B6D4", "#F0FDFA", "ℹ️"),
        "concept": ("#7C3AED", "#FAF5FF", "💡"),
        "fact": ("#F59E0B", "#FFFBEB", "⚡"),
        "recovery": ("#7C3AED", "#F5F3FF", "⏳"),
        "warning": ("#DC2626", "#FEF2F2", "⚠️"),
        "success": ("#16A34A", "#F0FDF4", "✅")
    }
    def_color, bg_color, default_icon = color_map.get(callout_type, color_map["info"])
    color = accent_color if accent_color else def_color
    title_text = title if title else callout_type.capitalize()
    
    html_block = f"""
    <div style="background-color: {bg_color}; border-left: 4px solid {color}; padding: 12px 14px; border-radius: 8px; margin: 10px 0; border: 1px solid #E2E8F0; box-shadow: 0 1px 3px rgba(0,0,0,0.03);">
        <div style="font-weight: 700; font-size: 0.8rem; color: {color}; text-transform: uppercase; margin-bottom: 4px; display: flex; align-items: center; gap: 6px;">
            <span>{default_icon}</span> <span>{safe_text(title_text)}</span>
        </div>
        <div style="color: #17243A; font-size: 0.9rem; line-height: 1.55;">
            {content}
        </div>
    </div>
    """
    render_html(html_block)


def render_badge(label: str, color: str = "#2563EB", bg: str = "rgba(37, 99, 235, 0.08)") -> str:
    """Generates an HTML badge pill string."""
    return (
        f'<span class="highlight-pill" style="background: {bg}; color: {color}; '
        f'border: 1px solid {color};">{safe_text(label)}</span>'
    )


def render_digital_twin_panel(
    state_name: str,
    color: str,
    v_m: float,
    v_thresh: float,
    i_inj: float,
    spike_count: int,
    status_desc: str
) -> None:
    """Renders the telemetry dashboard panel for the Neural Digital Twin in Scientific Light Theme."""
    panel_html = f"""
    <div class="neuro-card" style="border-left: 4px solid {color}; background: #FFFFFF; box-shadow: 0 1px 3px rgba(0,0,0,0.05), 0 4px 12px rgba(0,0,0,0.03);">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px;">
            <div style="display: flex; align-items: center; gap: 8px;">
                <span style="font-size: 1.25rem;">🤖</span>
                <span style="font-size: 1.05rem; font-weight: 800; color: #17243A;">DIGITAL TWIN STATE:</span>
                <span style="font-size: 1.05rem; font-weight: 800; color: {color};">{safe_text(state_name)}</span>
            </div>
            {render_status_badge(state_name)}
        </div>
        <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-bottom: 12px;">
            <div style="background: #F8FAFC; padding: 10px; border-radius: 8px; border: 1px solid #E2E8F0;">
                <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 600;">MEMBRANE (V_m)</div>
                <div style="font-size: 1.25rem; font-weight: 800; color: {color}; font-variant-numeric: tabular-nums;">{v_m:.1f} mV</div>
            </div>
            <div style="background: #F8FAFC; padding: 10px; border-radius: 8px; border: 1px solid #E2E8F0;">
                <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 600;">THRESHOLD</div>
                <div style="font-size: 1.25rem; font-weight: 800; color: #F59E0B; font-variant-numeric: tabular-nums;">{v_thresh:.1f} mV</div>
            </div>
            <div style="background: #F8FAFC; padding: 10px; border-radius: 8px; border: 1px solid #E2E8F0;">
                <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 600;">INPUT CURRENT</div>
                <div style="font-size: 1.25rem; font-weight: 800; color: #06B6D4; font-variant-numeric: tabular-nums;">{i_inj:.2f} nA</div>
            </div>
            <div style="background: #F8FAFC; padding: 10px; border-radius: 8px; border: 1px solid #E2E8F0;">
                <div style="font-size: 0.72rem; color: #64748B; text-transform: uppercase; font-weight: 600;">TOTAL SPIKES</div>
                <div style="font-size: 1.25rem; font-weight: 800; color: #16A34A; font-variant-numeric: tabular-nums;">{spike_count}</div>
            </div>
        </div>
        <div style="font-size: 0.88rem; color: #475569; line-height: 1.5; padding: 10px 14px; background: #EEF3F9; border-radius: 6px;">
            <b>Biophysical Phase:</b> {safe_text(status_desc)}
        </div>
    </div>
    """
    render_html(panel_html)
