import streamlit as st
import os
import json
from pathlib import Path

from backend import (
    configure_ai,
    save_uploaded_file,
    extract_text_from_pdf,
    extract_text_from_url,
    analyze_content,
    load_history,
    load_reports,
    get_dashboard_stats,
    OPENAI_API_KEY,
)
from api_manager import api_manager


def generate_text_report(report: dict) -> str:
    trust_score = report.get("trust_score", 0)
    confidence = report.get("confidence", 0)
    risk_level = report.get("risk_level", "Medium").upper()
    verdict_label = report.get("verdict", "Needs Manual Verification")

    positive_factors = report.get("positive_factors", [])
    negative_factors = report.get("negative_factors", [])
    score_breakdown = report.get("score_breakdown", {})
    reasoning = report.get("reasoning", "")
    recommendations = report.get("recommendations", [])
    summary = report.get("summary", "Analysis completed.")

    border_thick = "=" * 60
    border_thin = "-" * 60

    lines = []
    lines.append(border_thick)
    lines.append("              TRUTHOS ANALYSIS REPORT".center(60))
    lines.append(border_thick)
    lines.append("")
    lines.append("Trust Score")
    lines.append(f"{trust_score} / 100")
    lines.append("")
    lines.append("Risk Level")
    lines.append(risk_level)
    lines.append("")
    lines.append("Verdict")
    lines.append(verdict_label)
    lines.append("")
    lines.append("Confidence")
    lines.append(f"{confidence}%")
    lines.append("")
    lines.append(border_thin)
    lines.append("")
    lines.append("Executive Summary")
    lines.append("")
    for sentence in summary.split(". "):
        sentence = sentence.strip()
        if sentence:
            if not sentence.endswith("."):
                sentence += "."
            lines.append(sentence)
    lines.append("")
    lines.append(border_thin)
    lines.append("")
    lines.append("Positive Evidence")
    if positive_factors:
        for f in positive_factors:
            clean = f
            if "(" in clean:
                clean = clean[:clean.index("(")].strip()
            lines.append(f"[+] {clean}")
    else:
        lines.append("[+] No positive evidence identified")
    lines.append("")
    lines.append(border_thin)
    lines.append("")
    lines.append("Negative Evidence")
    if negative_factors:
        for f in negative_factors:
            clean = f
            if "(" in clean:
                clean = clean[:clean.index("(")].strip()
            lines.append(f"[-] {clean}")
    else:
        lines.append("[-] No negative evidence identified")
    lines.append("")
    lines.append(border_thin)
    lines.append("")
    lines.append("Score Breakdown")
    lines.append("")
    if score_breakdown:
        for factor, points in score_breakdown.items():
            label = factor.replace("_", " ").title()
            pad = "." * max(1, 35 - len(label))
            sign = "+" if points > 0 else ""
            lines.append(f"{label} {pad} {sign}{points}")
    else:
        lines.append("No breakdown available")
    lines.append("")
    lines.append(border_thin)
    lines.append("")
    lines.append("AI Reasoning")
    lines.append("")
    if reasoning:
        for sentence in reasoning.replace("\n", " ").split(". "):
            sentence = sentence.strip()
            if sentence:
                if not sentence.endswith("."):
                    sentence += "."
                lines.append(f"  * {sentence}")
    else:
        lines.append("  * Reasoning data not available")
    lines.append("")
    lines.append(border_thin)
    lines.append("")
    lines.append("Recommendations")
    lines.append("")
    if recommendations:
        for rec in recommendations:
            lines.append(f"[+] {rec}")
    else:
        lines.append("[+] No specific recommendations")
    lines.append("")
    lines.append(border_thick)

    return "\n".join(lines)


from frontend import (
    inject_custom_css,
    render_header,
    render_metric_card,
    render_glass_card,
    render_risk_badge,
    render_agent_pipeline,
    render_history_item,
    render_report_full,
    render_dashboard,
)

st.set_page_config(
    page_title="TruthOS - Digital Trust Verification",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": "TruthOS: AI-Powered Digital Trust Verification System"
    }
)

inject_custom_css()

if "ai_configured" not in st.session_state:
    st.session_state.ai_configured = configure_ai()

with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <h1>🛡️ TruthOS</h1>
        <p>Digital Trust Verification</p>
    </div>
    """, unsafe_allow_html=True)

    if not st.session_state.ai_configured:
        st.warning("⚠ Configure API keys in `.env` to enable AI analysis.")
        st.code("GEMINI_API_KEY=your_key_here\nOPENAI_API_KEY=your_key_here", language="bash")
        st.markdown("---")

    page = st.radio(
        "Navigation",
        ["🏠 Home", "📂 Analyze Content", "📜 History", "📊 Dashboard", "ℹ️ About"],
        index=0,
        label_visibility="collapsed"
    )

    st.markdown("---")

    with st.expander("⚙️ Settings"):
        st.markdown("<h4 style='color: #e4e4e7; margin: 0 0 0.5rem; font-size: 0.85rem;'>API Fallback Stack</h4>", unsafe_allow_html=True)
        for name, config in api_manager.providers.items():
            disp_name = config["display_name"]
            key = config["key"]
            status = config["status"]
            last_err = config["last_error"]
            
            # Mask key
            masked_key = "Not Set"
            if key:
                masked_key = key[:8] + "..." if len(key) > 8 else "Set"
            
            # Icon and status text
            if status == "Active" or api_manager.active_provider == name:
                status_html = f"<span style='color: #22c55e; font-weight: bold; font-size: 0.75rem;'>● Active</span>"
            elif status == "Configured":
                status_html = f"<span style='color: #3b82f6; font-size: 0.75rem;'>● Configured</span>"
            elif status == "Failed":
                err_title = last_err or "Error"
                status_html = f"<span style='color: #ef4444; font-size: 0.75rem;' title='{err_title}'>● Failed</span>"
            else:
                status_html = f"<span style='color: #71717a; font-size: 0.75rem;'>○ Not Set</span>"
                
            st.markdown(f"""
            <div style='margin-bottom: 0.5rem; padding: 0.4rem; border-radius: 6px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.05);'>
                <div style='display: flex; justify-content: space-between; align-items: center;'>
                    <span style='color: #e4e4e7; font-weight: 500; font-size: 0.8rem;'>{disp_name}</span>
                    {status_html}
                </div>
                <div style='font-size: 0.7rem; color: #71717a; margin-top: 0.1rem;'>Key: {masked_key}</div>
            </div>
            """, unsafe_allow_html=True)
            
        st.caption("Edit `.env` file to update keys.")
        st.markdown("---")
        st.markdown(f"""
        <div style="text-align: center; color: #52525b; font-size: 0.7rem; padding: 0.5rem;">
            TruthOS v1.0<br>
            Agentic AI Trust Verification
        </div>
        """, unsafe_allow_html=True)


def page_home():
    render_header("Welcome to TruthOS", "AI-Powered Digital Trust Verification System")

    st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 2rem;">
        <div style="font-size: 4rem; margin-bottom: 1rem;">🛡️</div>
        <h2 style="color: #e4e4e7; font-weight: 600; margin-bottom: 0.5rem;">Verify Digital Content with AI</h2>
        <p style="color: #a1a1aa; font-size: 0.95rem; max-width: 600px; margin: 0 auto;">
            TruthOS uses an 8-agent AI pipeline powered by Google Gemini to analyze text, URLs, images,
            PDFs, and screenshots. Get explainable Trust Reports with scores, claims, and recommendations.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">How It Works</div>', unsafe_allow_html=True)

    cols = st.columns(4)
    steps = [
        ("📥", "1. Input", "Provide text, URL, image, PDF, or screenshot"),
        ("🤖", "2. AI Analysis", "8 specialized agents process your content"),
        ("📊", "3. Trust Score", "Get a 0-100 score with confidence level"),
        ("📋", "4. Report", "Receive a professional verification report"),
    ]
    for col, (icon, title, desc) in zip(cols, steps):
        with col:
            st.markdown(f"""
            <div class="glass-card" style="text-align: center; height: 160px;">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">{icon}</div>
                <h4 style="color: #e4e4e7; font-size: 0.9rem; margin: 0;">{title}</h4>
                <p style="color: #71717a; font-size: 0.75rem; margin: 0.5rem 0 0;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">AI Agent Pipeline</div>', unsafe_allow_html=True)
    render_agent_pipeline([
        "Input Understanding", "Content Analysis", "Claim Extraction",
        "Risk Analysis", "Reasoning", "Trust Score", "Recommendation", "Report"
    ])

    st.markdown('<div class="section-header">Supported Content Types</div>', unsafe_allow_html=True)
    c1, c2, c3, c4, c5 = st.columns(5)
    for col, (icon, label) in zip([c1, c2, c3, c4, c5], [
        ("📝", "Text"), ("🔗", "URL"), ("🖼️", "Image"), ("📄", "PDF"), ("📸", "Screenshot")
    ]):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size: 1.5rem; margin-bottom: 0.3rem;">{icon}</div>
                <div style="color: #a1a1aa; font-size: 0.8rem;">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("""
    <div class="footer">
        TruthOS v1.0 &bull; Agentic AI Digital Trust Verification System<br>
        Powered by OpenAI &bull; Built with Streamlit
    </div>
    """, unsafe_allow_html=True)


def page_analyze():
    render_header("Analyze Content", "Submit digital content for AI-powered trust verification")

    if not st.session_state.ai_configured:
        st.error("⚠️ Please configure your OpenAI API key in `.env` to use the analysis feature.")
        return

    input_type = st.selectbox(
        "Select Content Type",
        ["Text", "Website URL", "Image (PNG/JPG)", "PDF Document", "Screenshot"],
        index=0,
        label_visibility="collapsed"
    )

    content_to_analyze = ""
    filename = "N/A"
    preview_data = None

    if input_type == "Text":
        content_to_analyze = st.text_area(
            "Enter content to analyze",
            height=200,
            placeholder="Paste any text, news article, social media post, or claim here..."
        )
        filename = "text_input"

    elif input_type == "Website URL":
        url = st.text_input("Enter URL", placeholder="https://example.com/article")
        if url:
            with st.spinner("Fetching URL content..."):
                content_to_analyze = extract_text_from_url(url)
            if content_to_analyze and not content_to_analyze.startswith("Error"):
                st.success(f"✓ Fetched {len(content_to_analyze)} characters")
                with st.expander("Preview fetched content"):
                    st.text(content_to_analyze[:2000])
            else:
                st.error(content_to_analyze)
        filename = url if url else "url_input"

    elif input_type == "Image (PNG/JPG)":
        uploaded = st.file_uploader("Upload image", type=["png", "jpg", "jpeg", "gif", "webp"])
        if uploaded:
            file_path = save_uploaded_file(uploaded)
            filename = uploaded.name
            preview_data = ("image", file_path)
            st.image(uploaded, caption="Uploaded Image", use_container_width=True)
            content_to_analyze = f"[Image uploaded: {uploaded.name}, Size: {uploaded.size} bytes]"

    elif input_type == "PDF Document":
        uploaded = st.file_uploader("Upload PDF", type=["pdf"])
        if uploaded:
            file_path = save_uploaded_file(uploaded)
            filename = uploaded.name
            preview_data = ("pdf", file_path)
            content_to_analyze = extract_text_from_pdf(file_path)
            if content_to_analyze and not content_to_analyze.startswith("Error"):
                st.success(f"✓ Extracted {len(content_to_analyze)} characters from PDF")
                with st.expander("Preview extracted text"):
                    st.text(content_to_analyze[:2000])
            else:
                st.error(content_to_analyze)

    elif input_type == "Screenshot":
        uploaded = st.file_uploader("Upload screenshot", type=["png", "jpg", "jpeg"])
        if uploaded:
            file_path = save_uploaded_file(uploaded)
            filename = uploaded.name
            preview_data = ("image", file_path)
            st.image(uploaded, caption="Uploaded Screenshot", use_container_width=True)
            content_to_analyze = f"[Screenshot uploaded: {uploaded.name}, Size: {uploaded.size} bytes]"

    if content_to_analyze and content_to_analyze.strip():
        st.markdown("---")
        if st.button("🔍 Analyze Content", type="primary", use_container_width=True):
            run_analysis(content_to_analyze, input_type, filename, preview_data)


def run_analysis(content: str, content_type: str, filename: str, preview_data):
    st.markdown('<div class="section-header">Analysis Progress</div>', unsafe_allow_html=True)

    progress = st.progress(0, text="Initializing AI analysis...")
    status_container = st.container()

    try:
        with status_container:
            st.markdown("""
            <div class="step-indicator">
                <div class="step-dot running"></div>
                <span style="color: #eab308; font-size: 0.8rem;">Running AI analysis pipeline...</span>
            </div>
            """, unsafe_allow_html=True)
        
        progress.progress(0.1, text="Running AI agents...")
        result = analyze_content(content, content_type, filename)
        progress.progress(1.0, text="Analysis complete!")

        with status_container:
            st.markdown(f"""
            <div class="step-indicator">
                <div class="step-dot done"></div>
                <span style="color: #22c55e; font-size: 0.8rem; font-weight: 600;">✓ All agents completed — Report generated</span>
            </div>
            """, unsafe_allow_html=True)

        st.success("✓ Analysis complete!")
        st.markdown("---")

        report = result["report"]
        render_report_full(report)

        st.markdown("---")
        st.markdown('<div class="section-header">Text Report Output</div>', unsafe_allow_html=True)
        text_report = generate_text_report(report)
        st.code(text_report, language=None)

        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="📥 Download Report (JSON)",
                data=json.dumps(report, indent=2, ensure_ascii=False),
                file_name=f"truthos_report_{report['id']}.json",
                mime="application/json"
            )
        with col2:
            st.download_button(
                label="📥 Download Report (Text)",
                data=text_report,
                file_name=f"truthos_report_{report['id']}.txt",
                mime="text/plain"
            )

    except Exception as e:
        progress.progress(0, text=f"Error: {str(e)}")
        st.error(f"Analysis failed: {str(e)}")
        st.info("Make sure your Gemini API key is valid and try again.")


def page_history():
    render_header("Analysis History", "View all previous content verification analyses")

    history = load_history()
    if not history:
        st.markdown("""
        <div class="glass-card" style="text-align: center; padding: 3rem;">
            <div style="font-size: 3rem; margin-bottom: 1rem;">📜</div>
            <h3 style="color: #a1a1aa; font-weight: 500;">No History Yet</h3>
            <p style="color: #71717a; font-size: 0.85rem;">Your analysis history will appear here.</p>
        </div>
        """, unsafe_allow_html=True)
        return

    c1, c2, c3 = st.columns(3)
    with c1:
        render_metric_card("Total Analyses", len(history), "📊")
    with c2:
        scores = [h.get("trust_score", 50) for h in history]
        render_metric_card("Avg Score", f"{sum(scores)/len(scores):.0f}", "🎯")
    with c3:
        risk_counts = {}
        for h in history:
            r = h.get("risk_level", "medium")
            risk_counts[r] = risk_counts.get(r, 0) + 1
        top_risk = max(risk_counts, key=risk_counts.get) if risk_counts else "N/A"
        render_metric_card("Top Risk", top_risk.upper(), "⚠️")

    st.markdown('<div class="section-header">Recent Analyses</div>', unsafe_allow_html=True)
    for entry in history[:20]:
        render_history_item(entry)


def page_dashboard():
    stats = get_dashboard_stats()
    render_dashboard(stats)


def page_about():
    render_header("About TruthOS", "AI-Powered Digital Trust Verification System")

    st.markdown("""
    <div class="glass-card">
        <h3 style="color: #e4e4e7; margin: 0 0 1rem;">What is TruthOS?</h3>
        <p style="color: #a1a1aa; line-height: 1.8; font-size: 0.9rem;">
            TruthOS is an advanced AI-powered Digital Trust Verification System that analyzes digital content
            and generates explainable Trust Reports. Unlike simple fact-checkers, TruthOS uses an 8-agent
            AI pipeline to provide deep analysis, claim extraction, risk assessment, and actionable recommendations.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">Technology Stack</div>', unsafe_allow_html=True)
    stack = [
        ("🎨", "Frontend", "Streamlit with custom dark theme"),
        ("⚙️", "Backend", "Python with modular architecture"),
        ("🤖", "AI Engine", "OpenAI GPT-4o-mini"),
        ("💾", "Storage", "JSON-based persistence"),
        ("🔐", "Security", "Environment-based API key management"),
    ]
    for icon, name, desc in stack:
        st.markdown(f"""
        <div class="recommendation-item">
            <strong>{icon} {name}:</strong> {desc}
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">AI Agent Architecture</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="glass-card">
        <p style="color: #a1a1aa; line-height: 1.8; font-size: 0.85rem;">
            TruthOS employs 8 specialized AI agents that execute sequentially:
        </p>
    </div>
    """, unsafe_allow_html=True)
    agents = [
        ("1. Input Understanding", "Categorizes content, detects language, identifies topics"),
        ("2. Content Analysis", "Evaluates writing quality, bias, factual claims"),
        ("3. Claim Extraction", "Identifies and categorizes all claims"),
        ("4. Risk Analysis", "Assesses misinformation and manipulation risks"),
        ("5. Reasoning", "Provides trustworthiness reasoning and key factors"),
        ("6. Trust Score", "Calculates 0-100 trust score with confidence"),
        ("7. Recommendation", "Generates actionable verification steps"),
        ("8. Report Generation", "Creates comprehensive trust report"),
    ]
    for name, desc in agents:
        st.markdown(f"""
        <div class="recommendation-item">
            <strong>{name}:</strong> {desc}
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="footer">
        TruthOS v1.0 &bull; Built with ❤️ using Streamlit and OpenAI<br>
        © 2026 TruthOS — Digital Trust Verification System
    </div>
    """, unsafe_allow_html=True)


if page == "🏠 Home":
    page_home()
elif page == "📂 Analyze Content":
    page_analyze()
elif page == "📜 History":
    page_history()
elif page == "📊 Dashboard":
    page_dashboard()
elif page == "ℹ️ About":
    page_about()
