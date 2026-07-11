import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime

def inject_custom_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    :root {
        --bg-primary: #0a0a0f;
        --bg-secondary: #12121a;
        --bg-card: rgba(255, 255, 255, 0.03);
        --bg-card-hover: rgba(255, 255, 255, 0.06);
        --border-color: rgba(255, 255, 255, 0.06);
        --text-primary: #e4e4e7;
        --text-secondary: #a1a1aa;
        --text-muted: #71717a;
        --accent-blue: #3b82f6;
        --accent-cyan: #06b6d4;
        --accent-green: #22c55e;
        --accent-yellow: #eab308;
        --accent-red: #ef4444;
        --accent-purple: #a855f7;
        --gradient-1: linear-gradient(135deg, #3b82f6, #06b6d4);
        --gradient-2: linear-gradient(135deg, #22c55e, #06b6d4);
        --gradient-3: linear-gradient(135deg, #ef4444, #f97316);
        --gradient-4: linear-gradient(135deg, #a855f7, #ec4899);
    }

    .stApp {
        font-family: 'Inter', sans-serif !important;
    }

    .block-container {
        padding-top: 1rem !important;
        max-width: 1200px !important;
    }

    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        padding: 1.5rem;
        backdrop-filter: blur(20px);
        margin-bottom: 1rem;
        transition: all 0.3s ease;
    }
    .glass-card:hover {
        background: rgba(255, 255, 255, 0.05);
        border-color: rgba(255, 255, 255, 0.1);
    }

    .metric-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        padding: 1.25rem;
        text-align: center;
        backdrop-filter: blur(20px);
        transition: all 0.3s ease;
    }
    .metric-card:hover {
        transform: translateY(-2px);
        border-color: rgba(59, 130, 246, 0.3);
    }
    .metric-card .metric-value {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #3b82f6, #06b6d4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0.25rem 0;
    }
    .metric-card .metric-label {
        font-size: 0.8rem;
        color: #a1a1aa;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    .trust-score-display {
        text-align: center;
        padding: 2rem;
        background: rgba(255, 255, 255, 0.02);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    .trust-score-big {
        font-size: 5rem;
        font-weight: 800;
        line-height: 1;
        margin: 0.5rem 0;
    }
    .trust-score-label {
        font-size: 1rem;
        color: #a1a1aa;
        text-transform: uppercase;
        letter-spacing: 0.1em;
    }

    .agent-pipeline {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin: 1rem 0;
    }
    .agent-step {
        background: rgba(59, 130, 246, 0.1);
        border: 1px solid rgba(59, 130, 246, 0.2);
        border-radius: 8px;
        padding: 0.4rem 0.8rem;
        font-size: 0.75rem;
        color: #3b82f6;
        display: inline-flex;
        align-items: center;
        gap: 0.3rem;
    }
    .agent-step.completed {
        background: rgba(34, 197, 94, 0.1);
        border-color: rgba(34, 197, 94, 0.2);
        color: #22c55e;
    }

    .section-header {
        font-size: 1.1rem;
        font-weight: 600;
        color: #e4e4e7;
        margin: 1.5rem 0 0.75rem;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    }

    .claim-card {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 1rem;
        margin-bottom: 0.5rem;
    }
    .claim-card .claim-text {
        font-size: 0.9rem;
        color: #e4e4e7;
        margin-bottom: 0.5rem;
    }
    .claim-card .claim-meta {
        display: flex;
        gap: 0.75rem;
        font-size: 0.75rem;
    }
    .claim-badge {
        padding: 0.2rem 0.5rem;
        border-radius: 6px;
        font-size: 0.7rem;
        font-weight: 500;
    }
    .badge-green { background: rgba(34, 197, 94, 0.15); color: #22c55e; }
    .badge-yellow { background: rgba(234, 179, 8, 0.15); color: #eab308; }
    .badge-red { background: rgba(239, 68, 68, 0.15); color: #ef4444; }
    .badge-blue { background: rgba(59, 130, 246, 0.15); color: #3b82f6; }
    .badge-purple { background: rgba(168, 85, 247, 0.15); color: #a855f7; }

    .risk-indicator {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        padding: 0.3rem 0.75rem;
        border-radius: 8px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    .risk-low { background: rgba(34, 197, 94, 0.15); color: #22c55e; }
    .risk-medium { background: rgba(234, 179, 8, 0.15); color: #eab308; }
    .risk-high { background: rgba(239, 68, 68, 0.15); color: #ef4444; }
    .risk-critical { background: rgba(220, 38, 38, 0.2); color: #dc2626; }

    .recommendation-item {
        background: rgba(59, 130, 246, 0.05);
        border-left: 3px solid #3b82f6;
        padding: 0.75rem 1rem;
        margin-bottom: 0.5rem;
        border-radius: 0 8px 8px 0;
        font-size: 0.85rem;
        color: #d4d4d8;
    }

    .history-row {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.04);
        border-radius: 12px;
        padding: 1rem;
        margin-bottom: 0.5rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    .footer {
        text-align: center;
        padding: 2rem 0 1rem;
        color: #52525b;
        font-size: 0.8rem;
        border-top: 1px solid rgba(255, 255, 255, 0.04);
        margin-top: 3rem;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 0.5rem 1rem;
    }

    div[data-testid="stSidebar"] {
        background: #0a0a0f;
        border-right: 1px solid rgba(255, 255, 255, 0.06);
    }

    .sidebar-brand {
        text-align: center;
        padding: 1.5rem 0;
        border-bottom: 1px solid rgba(255, 255, 255, 0.06);
        margin-bottom: 1rem;
    }
    .sidebar-brand h1 {
        font-size: 1.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #3b82f6, #06b6d4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    .sidebar-brand p {
        font-size: 0.75rem;
        color: #71717a;
        margin: 0.25rem 0 0;
    }

    [data-testid="stSidebarNav"] > div {
        border-radius: 8px;
        margin-bottom: 2px;
    }

    .step-indicator {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem 0;
        font-size: 0.85rem;
    }
    .step-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #3b82f6;
    }
    .step-dot.done { background: #22c55e; }
    .step-dot.active { background: #eab308; animation: pulse 1.5s infinite; }
    .step-dot.pending { background: #52525b; }

    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }

    .upload-zone {
        border: 2px dashed rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        background: rgba(255, 255, 255, 0.01);
        transition: all 0.3s ease;
    }
    .upload-zone:hover {
        border-color: rgba(59, 130, 246, 0.3);
        background: rgba(59, 130, 246, 0.02);
    }

    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #3b82f6, #06b6d4) !important;
    }
    </style>
    """, unsafe_allow_html=True)

def render_header(title: str, subtitle: str = ""):
    st.markdown(f"""
    <div style="margin-bottom: 1.5rem;">
        <h1 style="font-size: 1.8rem; font-weight: 700; color: #e4e4e7; margin: 0;">{title}</h1>
        {"<p style='color: #71717a; font-size: 0.9rem; margin: 0.25rem 0 0;'>" + subtitle + "</p>" if subtitle else ""}
    </div>
    """, unsafe_allow_html=True)

def render_metric_card(label: str, value, icon: str = ""):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{icon} {label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)

def render_glass_card(title: str, content: str, icon: str = ""):
    st.markdown(f"""
    <div class="glass-card">
        <h3 style="font-size: 1rem; font-weight: 600; color: #e4e4e7; margin: 0 0 0.75rem;">{icon} {title}</h3>
        <p style="color: #a1a1aa; font-size: 0.85rem; line-height: 1.6; margin: 0;">{content}</p>
    </div>
    """, unsafe_allow_html=True)

def render_trust_gauge(score: int):
    if score >= 80:
        color = "#22c55e"
        label = "TRUSTWORTHY"
    elif score >= 60:
        color = "#eab308"
        label = "MODERATE"
    elif score >= 40:
        color = "#f97316"
        label = "LOW TRUST"
    else:
        color = "#ef4444"
        label = "UNTRUSTWORTHY"

    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=score,
        number={"suffix": "", "font": {"size": 3.5, "color": color}},
        title={"text": label, "font": {"size": 1, "color": "#a1a1aa"}},
        gauge={
            "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#333"},
            "bar": {"color": color, "thickness": 0.3},
            "bgcolor": "rgba(255,255,255,0.03)",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 40], "color": "rgba(239,68,68,0.1)"},
                {"range": [40, 60], "color": "rgba(234,179,8,0.1)"},
                {"range": [60, 80], "color": "rgba(34,197,94,0.1)"},
                {"range": [80, 100], "color": "rgba(34,197,94,0.15)"},
            ],
            "threshold": {
                "line": {"color": color, "width": 2},
                "thickness": 0.8,
                "value": score
            }
        }
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#a1a1aa"},
        height=250,
        margin=dict(l=20, r=20, t=40, b=20)
    )
    return fig

def render_risk_badge(risk_level: str):
    level = risk_level.lower()
    css_class = f"risk-{level}" if level in ["low", "medium", "high", "critical"] else "risk-medium"
    icons = {"low": "🟢", "medium": "🟡", "high": "🟠", "critical": "🔴"}
    icon = icons.get(level, "⚪")
    return f'<span class="risk-indicator {css_class}">{icon} {risk_level.upper()}</span>'

def render_agent_pipeline(steps_done: list):
    all_agents = [
        "Input Understanding", "Content Analysis", "Claim Extraction",
        "Risk Analysis", "Reasoning", "Trust Score", "Recommendation", "Report"
    ]
    html = '<div class="agent-pipeline">'
    for agent in all_agents:
        cls = "completed" if agent in steps_done else ""
        html += f'<span class="agent-step {cls}">{"✓ " if cls else ""}{agent}</span>'
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)

def render_claim_card(claim: dict):
    text = claim.get("text", "N/A")
    ctype = claim.get("type", "unknown")
    verifiability = claim.get("verifiability", "unknown")
    confidence = claim.get("accuracy_confidence", 0)
    if confidence >= 0.7:
        badge_cls = "badge-green"
    elif confidence >= 0.4:
        badge_cls = "badge-yellow"
    else:
        badge_cls = "badge-red"
    st.markdown(f"""
    <div class="claim-card">
        <div class="claim-text">{text}</div>
        <div class="claim-meta">
            <span class="claim-badge badge-blue">{ctype}</span>
            <span class="claim-badge badge-purple">{verifiability}</span>
            <span class="claim-badge {badge_cls}">Confidence: {confidence:.0%}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_breakdown_chart(breakdown: dict):
    if not breakdown:
        return
    labels = [k.replace("_", " ").title() for k in breakdown.keys()]
    values = [v for v in breakdown.values()]
    colors = ["#3b82f6", "#06b6d4", "#22c55e", "#a855f7", "#eab308"][:len(values)]
    fig = go.Figure(go.Bar(
        x=values,
        y=labels,
        orientation="h",
        marker_color=colors,
        text=[f"{v}" for v in values],
        textposition="auto"
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#a1a1aa"},
        height=250,
        margin=dict(l=10, r=10, t=10, b=10),
        xaxis=dict(visible=False),
        yaxis=dict(visible=True, tickfont=dict(size=11))
    )
    st.plotly_chart(fig, use_container_width=True)

def render_history_item(entry: dict):
    ts = entry.get("timestamp", "")
    try:
        dt = datetime.fromisoformat(ts)
        time_str = dt.strftime("%b %d, %H:%M")
    except Exception:
        time_str = ts[:16]
    trust = entry.get("trust_score", 50)
    if trust >= 70:
        color = "#22c55e"
    elif trust >= 40:
        color = "#eab308"
    else:
        color = "#ef4444"
    risk = entry.get("risk_level", "Medium")
    verdict = entry.get("trust_label", "Needs Manual Verification")
    st.markdown(f"""
    <div class="history-row">
        <div>
            <div style="font-size: 0.9rem; color: #e4e4e7; font-weight: 500;">{entry.get('content_type', 'text').title()} — {verdict}</div>
            <div style="font-size: 0.75rem; color: #71717a;">{time_str} &bull; {entry.get('filename', 'N/A')}</div>
        </div>
        <div style="display: flex; align-items: center; gap: 1rem;">
            {render_risk_badge(risk)}
            <div style="font-size: 1.2rem; font-weight: 700; color: {color};">{trust}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_report_full(report: dict):
    trust_score = report.get("trust_score", 50)
    confidence = report.get("confidence", 50)
    risk_level = report.get("risk_level", "Medium")
    verdict = report.get("verdict", "Needs Manual Verification")

    if trust_score >= 80:
        score_color = "#22c55e"
        score_bg = "rgba(34,197,94,0.08)"
    elif trust_score >= 60:
        score_color = "#eab308"
        score_bg = "rgba(234,179,8,0.08)"
    elif trust_score >= 40:
        score_color = "#f97316"
        score_bg = "rgba(249,115,22,0.08)"
    else:
        score_color = "#ef4444"
        score_bg = "rgba(239,68,68,0.08)"

    risk_lower = risk_level.lower()
    if risk_lower == "critical":
        risk_color = "#dc2626"
        risk_bg = "rgba(220,38,38,0.12)"
        risk_icon = "🔴"
    elif risk_lower == "high":
        risk_color = "#ef4444"
        risk_bg = "rgba(239,68,68,0.12)"
        risk_icon = "🟠"
    elif risk_lower == "medium":
        risk_color = "#eab308"
        risk_bg = "rgba(234,179,8,0.12)"
        risk_icon = "🟡"
    else:
        risk_color = "#22c55e"
        risk_bg = "rgba(34,197,94,0.12)"
        risk_icon = "🟢"

    conf_color = "#3b82f6" if confidence >= 60 else "#eab308" if confidence >= 40 else "#ef4444"

    st.markdown(f"""
    <style>
    @keyframes countUp {{
        from {{ opacity: 0; transform: scale(0.5); }}
        to {{ opacity: 1; transform: scale(1); }}
    }}
    @keyframes fadeInUp {{
        from {{ opacity: 0; transform: translateY(20px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}
    @keyframes slideIn {{
        from {{ opacity: 0; transform: translateX(-10px); }}
        to {{ opacity: 1; transform: translateX(0); }}
    }}
    @keyframes progressFill {{
        from {{ width: 0%; }}
    }}
    @keyframes glow {{
        0%, 100% {{ box-shadow: 0 0 20px {score_color}22; }}
        50% {{ box-shadow: 0 0 40px {score_color}44; }}
    }}
    .report-hero {{
        text-align: center;
        padding: 2.5rem 2rem;
        background: {score_bg};
        border: 1px solid {score_color}33;
        border-radius: 24px;
        margin-bottom: 1.5rem;
        animation: fadeInUp 0.6s ease-out, glow 3s ease-in-out infinite;
    }}
    .report-hero-score {{
        font-size: 6rem;
        font-weight: 900;
        color: {score_color};
        line-height: 1;
        margin: 0.5rem 0;
        animation: countUp 0.8s ease-out;
        text-shadow: 0 0 40px {score_color}44;
    }}
    .report-hero-label {{
        font-size: 0.85rem;
        color: #71717a;
        text-transform: uppercase;
        letter-spacing: 0.15em;
        margin-bottom: 0.25rem;
    }}
    .report-hero-verdict {{
        font-size: 1.4rem;
        font-weight: 700;
        color: {score_color};
        margin-top: 0.75rem;
    }}
    .report-hero-verdict-sub {{
        font-size: 0.8rem;
        color: #a1a1aa;
        margin-top: 0.25rem;
    }}
    .report-section {{
        background: rgba(255,255,255,0.025);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        animation: fadeInUp 0.5s ease-out;
        backdrop-filter: blur(20px);
    }}
    .report-section-title {{
        font-size: 1rem;
        font-weight: 700;
        color: #e4e4e7;
        margin: 0 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid rgba(255,255,255,0.06);
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }}
    .report-section-icon {{
        font-size: 1.1rem;
    }}
    .report-metric-row {{
        display: flex;
        gap: 1rem;
        margin-bottom: 1rem;
        flex-wrap: wrap;
    }}
    .report-metric-box {{
        flex: 1;
        min-width: 180px;
        text-align: center;
        padding: 1.25rem;
        background: rgba(255,255,255,0.02);
        border: 1px solid rgba(255,255,255,0.05);
        border-radius: 14px;
    }}
    .report-metric-box .metric-top-label {{
        font-size: 0.7rem;
        color: #71717a;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-bottom: 0.4rem;
    }}
    .report-metric-box .metric-big-value {{
        font-size: 2.2rem;
        font-weight: 800;
        line-height: 1.1;
    }}
    .report-metric-box .metric-sub {{
        font-size: 0.75rem;
        color: #a1a1aa;
        margin-top: 0.3rem;
    }}
    .progress-track {{
        width: 100%;
        height: 8px;
        background: rgba(255,255,255,0.06);
        border-radius: 999px;
        overflow: hidden;
        margin-top: 0.5rem;
    }}
    .progress-fill {{
        height: 100%;
        border-radius: 999px;
        animation: progressFill 1.2s ease-out;
    }}
    .finding-item {{
        padding: 0.75rem 1rem;
        margin-bottom: 0.5rem;
        background: rgba(255,255,255,0.02);
        border-left: 3px solid {score_color};
        border-radius: 0 10px 10px 0;
        font-size: 0.85rem;
        color: #d4d4d8;
        line-height: 1.5;
        animation: slideIn 0.4s ease-out;
    }}
    .finding-bullet {{
        color: {score_color};
        font-weight: 700;
        margin-right: 0.5rem;
    }}
    .claim-report-card {{
        background: rgba(255,255,255,0.02);
        border: 1px solid rgba(255,255,255,0.05);
        border-radius: 12px;
        padding: 1rem 1.25rem;
        margin-bottom: 0.75rem;
        animation: slideIn 0.4s ease-out;
    }}
    .claim-report-header {{
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        margin-bottom: 0.5rem;
    }}
    .claim-report-num {{
        font-size: 0.7rem;
        color: #52525b;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }}
    .claim-report-text {{
        font-size: 0.9rem;
        color: #e4e4e7;
        font-weight: 500;
        margin-bottom: 0.5rem;
    }}
    .claim-status-badge {{
        display: inline-flex;
        align-items: center;
        gap: 0.3rem;
        padding: 0.2rem 0.6rem;
        border-radius: 6px;
        font-size: 0.7rem;
        font-weight: 600;
    }}
    .claim-status-verified {{ background: rgba(34,197,94,0.15); color: #22c55e; }}
    .claim-status-likely-true {{ background: rgba(34,197,94,0.1); color: #4ade80; }}
    .claim-status-unverified {{ background: rgba(234,179,8,0.15); color: #eab308; }}
    .claim-status-suspicious {{ background: rgba(249,115,22,0.15); color: #f97316; }}
    .claim-status-likely-false {{ background: rgba(239,68,68,0.1); color: #f87171; }}
    .claim-status-false {{ background: rgba(239,68,68,0.15); color: #ef4444; }}
    .claim-report-reason {{
        font-size: 0.8rem;
        color: #a1a1aa;
        line-height: 1.5;
        padding-left: 0.75rem;
        border-left: 2px solid rgba(255,255,255,0.06);
    }}
    .risk-check-item {{
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        padding: 0.35rem 0.75rem;
        margin: 0.2rem;
        border-radius: 8px;
        font-size: 0.8rem;
        font-weight: 500;
        background: rgba(239,68,68,0.08);
        border: 1px solid rgba(239,68,68,0.15);
        color: #f87171;
    }}
    .risk-check-icon {{
        color: #ef4444;
    }}
    .reasoning-text {{
        font-size: 0.88rem;
        color: #a1a1aa;
        line-height: 1.8;
        padding: 1rem 1.25rem;
        background: rgba(255,255,255,0.015);
        border-radius: 10px;
        border-left: 3px solid #3b82f6;
    }}
    .rec-item {{
        padding: 0.75rem 1rem;
        margin-bottom: 0.5rem;
        background: rgba(34,197,94,0.04);
        border-left: 3px solid #22c55e;
        border-radius: 0 10px 10px 0;
        font-size: 0.85rem;
        color: #d4d4d8;
        line-height: 1.5;
    }}
    .rec-bullet {{
        color: #22c55e;
        font-weight: 700;
        margin-right: 0.5rem;
    }}
    .disclaimer-box {{
        padding: 1rem 1.25rem;
        background: rgba(234,179,8,0.04);
        border: 1px solid rgba(234,179,8,0.12);
        border-radius: 10px;
        font-size: 0.8rem;
        color: #a1a1aa;
        line-height: 1.6;
        font-style: italic;
    }}
    .source-text {{
        font-size: 0.85rem;
        color: #a1a1aa;
        line-height: 1.7;
        padding: 0.75rem 1rem;
        background: rgba(255,255,255,0.015);
        border-radius: 8px;
    }}
    .content-analysis-text {{
        font-size: 0.88rem;
        color: #d4d4d8;
        line-height: 1.7;
    }}
    .report-meta {{
        text-align: center;
        padding: 1rem;
        color: #3f3f46;
        font-size: 0.7rem;
        border-top: 1px solid rgba(255,255,255,0.04);
        margin-top: 1.5rem;
    }}
    .conclusion-box {{
        padding: 1.25rem 1.5rem;
        border-radius: 14px;
        font-size: 0.92rem;
        line-height: 1.7;
        border: 2px solid {score_color}44;
        background: {score_bg};
    }}
    .conclusion-verdict {{
        font-size: 1.1rem;
        font-weight: 800;
        color: {score_color};
        margin-bottom: 0.5rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }}
    .conclusion-text {{
        color: #d4d4d8;
    }}
    .cred-factor {{
        padding: 0.75rem 1rem;
        margin-bottom: 0.5rem;
        background: rgba(255,255,255,0.02);
        border-radius: 10px;
        border-left: 3px solid #a855f7;
    }}
    .cred-factor-label {{
        font-size: 0.75rem;
        color: #a855f7;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        font-weight: 600;
        margin-bottom: 0.3rem;
    }}
    .cred-factor-value {{
        font-size: 0.85rem;
        color: #d4d4d8;
        line-height: 1.6;
    }}
    .score-explanation {{
        font-size: 0.9rem;
        color: #a1a1aa;
        line-height: 1.8;
        padding: 1rem 1.25rem;
        background: rgba(255,255,255,0.015);
        border-radius: 10px;
        border-left: 3px solid {score_color};
    }}
    </style>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="report-hero">
        <div class="report-hero-label">TRUST SCORE</div>
        <div class="report-hero-score">{trust_score}</div>
        <div class="report-hero-label" style="margin-top: 0.75rem;">FINAL VERDICT</div>
        <div class="report-hero-verdict">{verdict}</div>
        <div class="report-hero-verdict-sub">Confidence: {confidence}% &bull; Risk: {risk_level}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="report-metric-row">
        <div class="report-metric-box">
            <div class="metric-top-label">TRUST SCORE</div>
            <div class="metric-big-value" style="color: {score_color};">{trust_score}%</div>
            <div class="progress-track">
                <div class="progress-fill" style="width: {trust_score}%; background: {score_color};"></div>
            </div>
        </div>
        <div class="report-metric-box">
            <div class="metric-top-label">CONFIDENCE LEVEL</div>
            <div class="metric-big-value" style="color: {conf_color};">{confidence}%</div>
            <div class="progress-track">
                <div class="progress-fill" style="width: {confidence}%; background: {conf_color};"></div>
            </div>
        </div>
        <div class="report-metric-box">
            <div class="metric-top-label">RISK LEVEL</div>
            <div class="metric-big-value" style="color: {risk_color};">{risk_level}</div>
            <div class="metric-sub">{risk_icon} {risk_level.upper()} RISK</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    final_conclusion = report.get("final_conclusion", "")
    if final_conclusion:
        conclusion_parts = final_conclusion.split("\n", 1)
        verdict_line = conclusion_parts[0] if conclusion_parts else final_conclusion
        explanation_text = conclusion_parts[1].strip() if len(conclusion_parts) > 1 else ""
        st.markdown(f"""
        <div class="report-section" style="border-color: {score_color}33;">
            <div class="report-section-title"><span class="report-section-icon">🏁</span> FINAL CONCLUSION</div>
            <div class="conclusion-box">
                <div class="conclusion-verdict">{verdict_line}</div>
                <div class="conclusion-text">{explanation_text}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    summary = report.get("summary", "Analysis completed.")
    st.markdown(f"""
    <div class="report-section">
        <div class="report-section-title"><span class="report-section-icon">📋</span> SUMMARY</div>
        <p class="content-analysis-text">{summary}</p>
    </div>
    """, unsafe_allow_html=True)

    score_explanation = report.get("score_explanation", "")
    if score_explanation:
        st.markdown(f"""
        <div class="report-section">
            <div class="report-section-title"><span class="report-section-icon">📊</span> WHY THIS SCORE</div>
            <div class="score-explanation">{score_explanation}</div>
        </div>
        """, unsafe_allow_html=True)

    cred_factors = report.get("credibility_factors", {})
    if cred_factors:
        cred_html = ""
        cred_labels = {
            "source_credibility": "🏛️ Source Credibility",
            "content_quality": "📝 Content Quality",
            "evidence_available": "📚 Evidence Available",
            "manipulation_tactics": "🎭 Manipulation Tactics",
            "overall_credibility": "⚖️ Overall Credibility"
        }
        for key, label in cred_labels.items():
            val = cred_factors.get(key, "")
            if val:
                cred_html += f"""
                <div class="cred-factor">
                    <div class="cred-factor-label">{label}</div>
                    <div class="cred-factor-value">{val}</div>
                </div>
                """
        if cred_html:
            st.markdown(f"""
            <div class="report-section">
                <div class="report-section-title"><span class="report-section-icon">🔍</span> CREDIBILITY FACTORS</div>
                {cred_html}
            </div>
            """, unsafe_allow_html=True)

    key_findings = report.get("key_findings", [])
    if key_findings:
        findings_html = ""
        for f in key_findings:
            findings_html += f'<div class="finding-item"><span class="finding-bullet">•</span>{f}</div>'
        st.markdown(f"""
        <div class="report-section">
            <div class="report-section-title"><span class="report-section-icon">🔎</span> KEY FINDINGS</div>
            {findings_html}
        </div>
        """, unsafe_allow_html=True)

    VALID_CLAIM_STATUSES = {"verified", "likely-true", "unverified", "suspicious", "likely-false", "false"}
    claims = report.get("claims", [])
    if claims:
        claims_html = ""
        for c in claims:
            status_lower = c.get("status", "Unverified").lower().replace(" ", "-")
            if status_lower not in VALID_CLAIM_STATUSES:
                status_lower = "unverified"
            claims_html += f"""
            <div class="claim-report-card">
                <div class="claim-report-header">
                    <div>
                        <div class="claim-report-num">CLAIM {c.get('claim_number', '?')}</div>
                        <div class="claim-report-text">{c.get('text', 'N/A')}</div>
                    </div>
                    <span class="claim-status-badge claim-status-{status_lower}">{c.get('status', 'Unverified')}</span>
                </div>
                <div class="claim-report-reason">{c.get('reason', 'No reason provided')}</div>
            </div>
            """
        st.markdown(f"""
        <div class="report-section">
            <div class="report-section-title"><span class="report-section-icon">⚖️</span> CLAIMS IDENTIFIED ({len(claims)})</div>
            {claims_html}
        </div>
        """, unsafe_allow_html=True)

    risk_indicators = report.get("risk_indicators", [])
    if risk_indicators:
        indicators_html = ""
        for ri in risk_indicators:
            indicators_html += f'<span class="risk-check-item"><span class="risk-check-icon">✓</span>{ri}</span>'
        st.markdown(f"""
        <div class="report-section">
            <div class="report-section-title"><span class="report-section-icon">⚠️</span> RISK INDICATORS</div>
            <div style="display: flex; flex-wrap: wrap; gap: 0.25rem;">{indicators_html}</div>
        </div>
        """, unsafe_allow_html=True)

    source_analysis = report.get("source_analysis", "")
    if source_analysis:
        st.markdown(f"""
        <div class="report-section">
            <div class="report-section-title"><span class="report-section-icon">🌐</span> SOURCE ANALYSIS</div>
            <div class="source-text">{source_analysis}</div>
        </div>
        """, unsafe_allow_html=True)

    content_analysis_text = report.get("content_analysis", "")
    if content_analysis_text:
        st.markdown(f"""
        <div class="report-section">
            <div class="report-section-title"><span class="report-section-icon">📄</span> CONTENT ANALYSIS</div>
            <div class="content-analysis-text">{content_analysis_text}</div>
        </div>
        """, unsafe_allow_html=True)

    ai_reasoning = report.get("reasoning", "")
    if ai_reasoning:
        st.markdown(f"""
        <div class="report-section">
            <div class="report-section-title"><span class="report-section-icon">🤖</span> AI REASONING</div>
            <div class="reasoning-text">{ai_reasoning}</div>
        </div>
        """, unsafe_allow_html=True)

    recommendations = report.get("recommendations", [])
    if recommendations:
        recs_html = ""
        for rec in recommendations:
            recs_html += f'<div class="rec-item"><span class="rec-bullet">→</span>{rec}</div>'
        st.markdown(f"""
        <div class="report-section">
            <div class="report-section-title"><span class="report-section-icon">✅</span> RECOMMENDATIONS</div>
            {recs_html}
        </div>
        """, unsafe_allow_html=True)

    disclaimer = report.get("disclaimer", "")
    if disclaimer:
        st.markdown(f"""
        <div class="report-section">
            <div class="report-section-title"><span class="report-section-icon">ℹ️</span> DISCLAIMER</div>
            <div class="disclaimer-box">{disclaimer}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="report-meta">
        Report ID: {report.get('id', 'N/A')} &bull; Generated: {report.get('timestamp', 'N/A')[:19]} &bull; Content Type: {report.get('content_type', 'N/A')}
    </div>
    """, unsafe_allow_html=True)

def render_dashboard(stats: dict):
    render_header("Dashboard", "Analytics and overview of all content verifications")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_metric_card("Total Analyses", stats.get("total_analyses", 0), "📊")
    with c2:
        render_metric_card("Avg Trust Score", stats.get("avg_trust_score", 0), "🎯")
    with c3:
        render_metric_card("High Trust", stats.get("high_trust_count", 0), "✅")
    with c4:
        render_metric_card("Low Trust", stats.get("low_trust_count", 0), "⚠️")

    st.markdown('<div class="section-header">Risk Distribution</div>', unsafe_allow_html=True)
    risk_dist = stats.get("risk_distribution", {})
    if risk_dist:
        colors_map = {"low": "#22c55e", "medium": "#eab308", "high": "#ef4444", "critical": "#dc2626"}
        fig = go.Figure(go.Pie(
            labels=[k.title() for k in risk_dist.keys()],
            values=list(risk_dist.values()),
            marker=dict(colors=[colors_map.get(k, "#666") for k in risk_dist.keys()]),
            hole=0.6,
            textinfo="label+percent"
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={"color": "#a1a1aa"},
            height=300,
            margin=dict(l=20, r=20, t=20, b=20),
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section-header">Content Type Distribution</div>', unsafe_allow_html=True)
    type_dist = stats.get("type_distribution", {})
    if type_dist:
        fig = go.Figure(go.Bar(
            x=list(type_dist.keys()),
            y=list(type_dist.values()),
            marker_color=["#3b82f6", "#06b6d4", "#22c55e", "#a855f7", "#eab308"][:len(type_dist)],
            text=list(type_dist.values()),
            textposition="auto"
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={"color": "#a1a1aa"},
            height=250,
            margin=dict(l=20, r=20, t=20, b=20)
        )
        st.plotly_chart(fig, use_container_width=True)

    scores = stats.get("scores", [])
    if scores:
        st.markdown('<div class="section-header">Trust Score Distribution</div>', unsafe_allow_html=True)
        fig = go.Figure(go.Histogram(
            x=scores,
            nbinsx=10,
            marker_color="#3b82f6",
            opacity=0.7
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={"color": "#a1a1aa"},
            height=250,
            margin=dict(l=20, r=20, t=20, b=20),
            xaxis=dict(title="Trust Score"),
            yaxis=dict(title="Count")
        )
        st.plotly_chart(fig, use_container_width=True)

    if not risk_dist and not type_dist and not scores:
        st.markdown("""
        <div class="glass-card" style="text-align: center; padding: 3rem;">
            <div style="font-size: 3rem; margin-bottom: 1rem;">📊</div>
            <h3 style="color: #a1a1aa; font-weight: 500;">No Data Yet</h3>
            <p style="color: #71717a; font-size: 0.85rem;">Start analyzing content to see dashboard analytics.</p>
        </div>
        """, unsafe_allow_html=True)
