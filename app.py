import streamlit as st
import time
from pipeline import run_research_pipeline

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Mono:wght@300;400;500&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Root palette ── */
:root {
    --bg:          #0b0f14;
    --surface:     #131920;
    --border:      #1e2a35;
    --accent:      #00c6a2;
    --accent-dim:  #00c6a220;
    --accent2:     #4f8ef7;
    --accent2-dim: #4f8ef715;
    --text:        #e8edf2;
    --muted:       #6b7f91;
    --danger:      #ff5c6a;
}

/* ── Global reset ── */
html, body, [class*="css"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }
.block-container { padding: 2.5rem 3rem 4rem !important; max-width: 1200px; }

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3.5rem 0 2rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 2.5rem;
}
.hero-title {
    font-family: 'DM Serif Display', serif;
    font-size: clamp(2.2rem, 5vw, 3.6rem);
    font-weight: 400;
    letter-spacing: -0.02em;
    line-height: 1.1;
    background: linear-gradient(135deg, var(--accent) 0%, var(--accent2) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.6rem;
}
.hero-sub {
    color: var(--muted);
    font-size: 1.05rem;
    font-weight: 300;
    letter-spacing: 0.03em;
}

/* ── Search card ── */
.search-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
}

/* ── Text input ── */
.stTextInput > div > div > input {
    background: var(--bg) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1.05rem !important;
    padding: 0.75rem 1.1rem !important;
    transition: border-color 0.2s;
}
.stTextInput > div > div > input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px var(--accent-dim) !important;
    outline: none !important;
}
.stTextInput label {
    color: var(--muted) !important;
    font-size: 0.82rem !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    font-weight: 500 !important;
}

/* ── Primary button ── */
.stButton > button {
    background: linear-gradient(135deg, var(--accent), #00a88a) !important;
    color: #000 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.04em !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.72rem 2.2rem !important;
    cursor: pointer !important;
    transition: opacity 0.2s, transform 0.15s !important;
    width: 100%;
}
.stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── Pipeline progress strip ── */
.pipeline-steps {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0;
    margin: 2rem 0 2.5rem;
    flex-wrap: wrap;
}
.step-pill {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    padding: 0.5rem 1.1rem;
    border-radius: 30px;
    font-size: 0.82rem;
    font-weight: 500;
    letter-spacing: 0.02em;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--muted);
    transition: all 0.4s;
    position: relative;
}
.step-pill.active {
    border-color: var(--accent);
    color: var(--accent);
    background: var(--accent-dim);
    box-shadow: 0 0 18px var(--accent-dim);
}
.step-pill.done {
    border-color: #2a3d30;
    color: #3ecf8e;
    background: #0f2a1e;
}
.step-arrow {
    color: var(--border);
    font-size: 1.1rem;
    padding: 0 0.3rem;
}
.step-icon { font-size: 1rem; }

/* ── Section heading ── */
.section-heading {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin: 2rem 0 0.9rem;
}
.section-heading-icon {
    width: 34px; height: 34px;
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1rem;
    flex-shrink: 0;
}
.icon-search  { background: #0d2033; color: var(--accent2); }
.icon-scrape  { background: #1a2a0d; color: #7dcf52; }
.icon-report  { background: #2a1a0d; color: #f5a623; }
.icon-critic  { background: #2a0d1a; color: var(--danger); }

.section-heading-text h3 {
    font-family: 'DM Serif Display', serif !important;
    font-size: 1.25rem !important;
    font-weight: 400 !important;
    margin: 0 !important;
    color: var(--text) !important;
}
.section-heading-text p {
    margin: 0 !important;
    font-size: 0.78rem !important;
    color: var(--muted) !important;
    letter-spacing: 0.04em !important;
}

/* ── Output cards ── */
.output-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.5rem 1.75rem;
    margin-bottom: 1.5rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.84rem;
    line-height: 1.7;
    color: #c5d5e4;
    white-space: pre-wrap;
    word-break: break-word;
    max-height: 380px;
    overflow-y: auto;
}
.output-card::-webkit-scrollbar { width: 5px; }
.output-card::-webkit-scrollbar-track { background: transparent; }
.output-card::-webkit-scrollbar-thumb { background: var(--border); border-radius: 10px; }

/* ── Report card (special) ── */
.report-card {
    background: #0d1f18;
    border: 1px solid #1e3d2a;
    border-radius: 12px;
    padding: 1.75rem 2rem;
    margin-bottom: 1.5rem;
    font-family: 'DM Sans', sans-serif;
    font-size: 0.92rem;
    line-height: 1.8;
    color: #d6edd8;
    white-space: pre-wrap;
    word-break: break-word;
    max-height: 480px;
    overflow-y: auto;
}

/* ── Critic card ── */
.critic-card {
    background: #1f0d12;
    border: 1px solid #3d1e26;
    border-radius: 12px;
    padding: 1.75rem 2rem;
    margin-bottom: 1.5rem;
    font-family: 'DM Sans', sans-serif;
    font-size: 0.92rem;
    line-height: 1.8;
    color: #edd6da;
    white-space: pre-wrap;
    word-break: break-word;
    max-height: 380px;
    overflow-y: auto;
}

/* ── Spinner override ── */
.stSpinner > div {
    border-top-color: var(--accent) !important;
}

/* ── Status chip ── */
.status-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.28rem 0.85rem;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}
.chip-running { background: var(--accent-dim); color: var(--accent); border: 1px solid var(--accent); }
.chip-done    { background: #0f2a1e; color: #3ecf8e; border: 1px solid #1e4a30; }
.chip-error   { background: #2a0d10; color: var(--danger); border: 1px solid #4a1e22; }

/* ── Divider ── */
hr { border-color: var(--border) !important; margin: 2rem 0 !important; }

/* ── Column gap ── */
[data-testid="column"] { gap: 1rem; }
</style>
""", unsafe_allow_html=True)

# ── Session state init ──────────────────────────────────────────────────────────
for k in ("results", "running", "error", "step"):
    if k not in st.session_state:
        st.session_state[k] = None if k in ("results", "error") else False if k == "running" else 0


# ── Helper: pipeline step strip ───────────────────────────────────────────────
STEPS = [
    ("🔍", "Search"),
    ("📄", "Reader"),
    ("✍️", "Writer"),
    ("🧠", "Critic"),
]

def render_pipeline_steps(active: int, done: bool):
    pills = ""
    for i, (icon, label) in enumerate(STEPS):
        if done or i < active:
            cls = "done"
            ico = "✓"
        elif i == active:
            cls = "active"
            ico = icon
        else:
            cls = ""
            ico = icon
        pills += f'<div class="step-pill {cls}"><span class="step-icon">{ico}</span>{label}</div>'
        if i < len(STEPS) - 1:
            pills += '<span class="step-arrow">→</span>'
    st.markdown(f'<div class="pipeline-steps">{pills}</div>', unsafe_allow_html=True)


def section_head(icon, icon_class, title, subtitle):
    st.markdown(f"""
    <div class="section-heading">
        <div class="section-heading-icon {icon_class}">{icon}</div>
        <div class="section-heading-text">
            <h3>{title}</h3>
            <p>{subtitle}</p>
        </div>
    </div>""", unsafe_allow_html=True)


# ── Hero ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-title">Multi-Agent Research System</div>
    <div class="hero-sub">Search · Scrape · Write · Critique — autonomously</div>
</div>
""", unsafe_allow_html=True)


# ── Input card ─────────────────────────────────────────────────────────────────
st.markdown('<div class="search-card">', unsafe_allow_html=True)
col1, col2 = st.columns([5, 1], gap="medium")
with col1:
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Quantum computing breakthroughs in 2025",
        label_visibility="visible",
    )
with col2:
    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
    run_btn = st.button("Run Pipeline", use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)


# ── Run pipeline ───────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.session_state.running = True
        st.session_state.results = None
        st.session_state.error = None

if st.session_state.running and st.session_state.results is None and st.session_state.error is None:
    render_pipeline_steps(0, False)

    step_ph  = st.empty()
    spin_ph  = st.empty()

    step_labels = [
        (0, "🔍 Search Agent — finding recent information…"),
        (1, "📄 Reader Agent — scraping top resources…"),
        (2, "✍️  Writer Chain — drafting the report…"),
        (3, "🧠 Critic Chain — evaluating quality…"),
    ]

    # We can't intercept mid-pipeline steps easily, so show a single spinner
    with spin_ph.container():
        with st.spinner("Pipeline running — this may take a minute…"):
            try:
                results = run_research_pipeline(topic.strip())
                st.session_state.results = results
                st.session_state.running = False
            except Exception as e:
                st.session_state.error = str(e)
                st.session_state.running = False

    step_ph.empty()
    spin_ph.empty()
    st.rerun()


# ── Error state ────────────────────────────────────────────────────────────────
if st.session_state.error:
    render_pipeline_steps(0, False)
    st.markdown(
        f'<div class="status-chip chip-error">⚠ Pipeline failed</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="output-card" style="border-color:#4a1e22;color:#ff8e95;">'
        f'{st.session_state.error}</div>',
        unsafe_allow_html=True,
    )
    if st.button("Reset"):
        st.session_state.error = None
        st.rerun()


# ── Results ────────────────────────────────────────────────────────────────────
if st.session_state.results:
    res = st.session_state.results

    render_pipeline_steps(4, True)
    st.markdown(
        '<div style="text-align:center;margin-bottom:2rem">'
        '<span class="status-chip chip-done">✓ Pipeline complete</span></div>',
        unsafe_allow_html=True,
    )

    # ── Row 1: Search + Scrape side by side ──
    col_a, col_b = st.columns(2, gap="large")

    with col_a:
        section_head("🔍", "icon-search", "Search Results",
                     "Step 1 · Web search agent output")
        st.markdown(
            f'<div class="output-card">{res.get("search_results", "—")}</div>',
            unsafe_allow_html=True,
        )

    with col_b:
        section_head("📄", "icon-scrape", "Scraped Content",
                     "Step 2 · Deep resource scraping")
        st.markdown(
            f'<div class="output-card">{res.get("scraped_content", "—")}</div>',
            unsafe_allow_html=True,
        )

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── Row 2: Report ──
    section_head("✍️", "icon-report", "Generated Report", "Step 3 · Writer chain synthesis")

    report_text = res.get("report", "")
    if hasattr(report_text, "content"):          # LangChain message object
        report_text = report_text.content
    st.markdown(
        f'<div class="report-card">{report_text}</div>',
        unsafe_allow_html=True,
    )

    dl_col, _ = st.columns([1, 3])
    with dl_col:
        st.download_button(
            label="⬇  Download Report (.txt)",
            data=str(report_text),
            file_name=f"report_{topic[:40].replace(' ','_')}.txt",
            mime="text/plain",
        )

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── Row 3: Critic ──
    section_head("🧠", "icon-critic", "Critic Feedback", "Step 4 · Quality evaluation")

    feedback_text = res.get("feedback", "")
    if hasattr(feedback_text, "content"):
        feedback_text = feedback_text.content
    st.markdown(
        f'<div class="critic-card">{feedback_text}</div>',
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄  Run another research"):
        st.session_state.results = None
        st.rerun()


# ── Idle state hint ────────────────────────────────────────────────────────────
if not st.session_state.running and st.session_state.results is None and not st.session_state.error:
    render_pipeline_steps(-1, False)
    st.markdown(
        '<p style="text-align:center;color:#4a6070;font-size:0.9rem;margin-top:1rem;">'
        'Enter a topic above and hit <strong style="color:#6b8fa8">Run Pipeline</strong> to begin.</p>',
        unsafe_allow_html=True,
    )
