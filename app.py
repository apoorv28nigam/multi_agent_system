import streamlit as st
import time
from pipeline import run_research_pipeline

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:ital,wght@0,400;0,500;1,400&display=swap');

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'DM Mono', monospace;
    background-color: #0a0a0f;
    color: #e8e4d9;
}

.stApp {
    background-color: #0a0a0f;
}

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3.5rem 0 2rem;
    border-bottom: 1px solid #1e1e2e;
    margin-bottom: 2.5rem;
}

.hero-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    color: #5fffb0;
    margin-bottom: 0.75rem;
}

.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.2rem, 5vw, 4rem);
    font-weight: 800;
    color: #ffffff;
    line-height: 1.05;
    letter-spacing: -0.02em;
    margin: 0;
}

.hero-title span {
    color: #5fffb0;
}

.hero-sub {
    font-size: 0.82rem;
    color: #6b6b80;
    margin-top: 0.9rem;
    letter-spacing: 0.05em;
}

/* ── Input area ── */
.stTextInput > div > div > input {
    background: #12121a !important;
    border: 1px solid #2a2a3d !important;
    border-radius: 6px !important;
    color: #e8e4d9 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.95rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s;
}

.stTextInput > div > div > input:focus {
    border-color: #5fffb0 !important;
    box-shadow: 0 0 0 2px rgba(95, 255, 176, 0.12) !important;
}

/* ── Button ── */
.stButton > button {
    background: #5fffb0 !important;
    color: #0a0a0f !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 0.65rem 2.2rem !important;
    cursor: pointer !important;
    transition: background 0.18s, transform 0.12s !important;
    width: 100% !important;
}

.stButton > button:hover {
    background: #3de89a !important;
    transform: translateY(-1px) !important;
}

.stButton > button:active {
    transform: translateY(0) !important;
}

/* ── Pipeline step cards ── */
.step-card {
    background: #12121a;
    border: 1px solid #1e1e2e;
    border-radius: 8px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 0.8rem;
    position: relative;
    overflow: hidden;
}

.step-card.active {
    border-color: #5fffb0;
    box-shadow: 0 0 18px rgba(95, 255, 176, 0.08);
}

.step-card.done {
    border-color: #2a3a2e;
    background: #0f1a14;
}

.step-card.waiting {
    opacity: 0.45;
}

.step-badge {
    display: inline-block;
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    padding: 0.2rem 0.6rem;
    border-radius: 3px;
    margin-bottom: 0.5rem;
}

.badge-active { background: rgba(95,255,176,0.15); color: #5fffb0; }
.badge-done   { background: rgba(95,255,176,0.08); color: #3de89a; }
.badge-wait   { background: rgba(255,255,255,0.05); color: #555570; }

.step-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1.0rem;
    color: #ffffff;
    margin: 0;
}

/* ── Expandable result sections ── */
.stExpander {
    background: #12121a !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 8px !important;
}

.stExpander > div > div {
    background: #12121a !important;
}

/* ── Final report box ── */
.report-box {
    background: #0d1a12;
    border: 1px solid #2a5c3a;
    border-radius: 10px;
    padding: 2rem 2.2rem;
    margin-top: 1.5rem;
}

.report-box h3 {
    font-family: 'Syne', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: #5fffb0;
    margin-bottom: 1.2rem;
    letter-spacing: -0.01em;
}

/* ── Feedback box ── */
.feedback-box {
    background: #13121e;
    border: 1px solid #3a2a5c;
    border-radius: 10px;
    padding: 2rem 2.2rem;
    margin-top: 1rem;
}

.feedback-box h3 {
    font-family: 'Syne', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: #b07fff;
    margin-bottom: 1.2rem;
}

/* ── Divider ── */
hr {
    border: none;
    border-top: 1px solid #1e1e2e;
    margin: 2rem 0;
}

/* ── Spinner tweak ── */
.stSpinner > div {
    border-top-color: #5fffb0 !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: #0a0a0f; }
::-webkit-scrollbar-thumb { background: #2a2a3d; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-label">⬡ Multi-Agent Pipeline</div>
    <h1 class="hero-title">Research<span>.</span>AI</h1>
    <p class="hero-sub">Search → Scrape → Write → Critique</p>
</div>
""", unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────────────────────────────────
col_inp, col_btn = st.columns([5, 1], gap="small")
with col_inp:
    topic = st.text_input(
        "",
        placeholder="Enter a research topic — e.g. 'Quantum computing breakthroughs 2024'",
        label_visibility="collapsed",
        key="topic_input",
    )
with col_btn:
    run = st.button("Run", key="run_btn")

st.markdown("<hr>", unsafe_allow_html=True)

# ── Pipeline steps config ─────────────────────────────────────────────────────
STEPS = [
    ("🔍", "Search Agent",   "Fetching recent & reliable sources from the web"),
    ("📄", "Reader Agent",   "Scraping the most relevant URL for deep content"),
    ("✍️",  "Writer Chain",   "Drafting a structured research report"),
    ("🔎", "Critic Chain",   "Reviewing and scoring the report quality"),
]

def render_steps(current: int):
    """Render the 4 pipeline step cards. current=-1 means all waiting."""
    cols = st.columns(4, gap="small")
    for i, (icon, title, desc) in enumerate(STEPS):
        with cols[i]:
            if current == -1 or i > current:
                status, badge_cls, badge_txt = "waiting", "badge-wait", "waiting"
            elif i == current:
                status, badge_cls, badge_txt = "active",  "badge-active", "running…"
            else:
                status, badge_cls, badge_txt = "done",    "badge-done",   "done ✓"

            st.markdown(f"""
            <div class="step-card {status}">
                <span class="step-badge {badge_cls}">{badge_txt}</span>
                <p class="step-title">{icon} {title}</p>
                <p style="font-size:0.72rem;color:#555570;margin:0.35rem 0 0;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)

# ── Initial state (all waiting) ───────────────────────────────────────────────
if "result" not in st.session_state:
    st.session_state.result = None

if not run and st.session_state.result is None:
    render_steps(-1)

# ── Run pipeline ──────────────────────────────────────────────────────────────
if run:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        step_ph   = st.empty()   # step tracker placeholder
        status_ph = st.empty()   # running status text

        # ── Step 1: search ──
        step_ph.empty()
        with step_ph.container():
            render_steps(0)
        status_ph.markdown(
            "<p style='font-size:0.8rem;color:#5fffb0;text-align:center;'>🔍 Search agent is querying the web…</p>",
            unsafe_allow_html=True,
        )

        from agents import build_search_agent, build_reader_agent, writer_chian, critic_chian

        state = {}
        search_agent = build_search_agent()
        search_result = search_agent.invoke({
            "messages": [("human", f"Find recent, reliable and detailed information about: {topic}")]
        })
        state["search_results"] = search_result["messages"][-1].content

        # ── Step 2: reader ──
        step_ph.empty()
        with step_ph.container():
            render_steps(1)
        status_ph.markdown(
            "<p style='font-size:0.8rem;color:#5fffb0;text-align:center;'>📄 Reader agent scraping top resource…</p>",
            unsafe_allow_html=True,
        )

        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke({
            "messages": [(
                "human",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_results'][:800]}"
            )]
        })
        state["scraped_content"] = reader_result["messages"][-1].content

        # ── Step 3: writer ──
        step_ph.empty()
        with step_ph.container():
            render_steps(2)
        status_ph.markdown(
            "<p style='font-size:0.8rem;color:#5fffb0;text-align:center;'>✍️ Writer drafting the report…</p>",
            unsafe_allow_html=True,
        )

        research_combined = (
            f"SEARCH RESULTS:\n{state['search_results']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
        )
        state["report"] = writer_chian.invoke({
            "topic": topic,
            "research": research_combined,
        })

        # ── Step 4: critic ──
        step_ph.empty()
        with step_ph.container():
            render_steps(3)
        status_ph.markdown(
            "<p style='font-size:0.8rem;color:#5fffb0;text-align:center;'>🔎 Critic reviewing the report…</p>",
            unsafe_allow_html=True,
        )

        state["feedback"] = critic_chian.invoke({"report": state["report"]})

        # ── All done ──
        step_ph.empty()
        with step_ph.container():
            # render all as done (current > last index)
            cols = st.columns(4, gap="small")
            for i, (icon, title, desc) in enumerate(STEPS):
                with cols[i]:
                    st.markdown(f"""
                    <div class="step-card done">
                        <span class="step-badge badge-done">done ✓</span>
                        <p class="step-title">{icon} {title}</p>
                        <p style="font-size:0.72rem;color:#555570;margin:0.35rem 0 0;">{desc}</p>
                    </div>
                    """, unsafe_allow_html=True)

        status_ph.empty()
        st.session_state.result = state
        st.session_state.topic  = topic

# ── Results ───────────────────────────────────────────────────────────────────
if st.session_state.result:
    res   = st.session_state.result
    topic_used = st.session_state.get("topic", "")

    if run and topic.strip():  # just finished — already rendered steps above
        pass
    else:
        render_steps(-1)  # page reload — show neutral steps

    st.markdown("<hr>", unsafe_allow_html=True)

    # Raw outputs (collapsible)
    with st.expander("🔍 Search Results", expanded=False):
        st.text_area("", value=res["search_results"], height=220,
                     label_visibility="collapsed", key="sr_out")

    with st.expander("📄 Scraped Content", expanded=False):
        st.text_area("", value=res["scraped_content"], height=220,
                     label_visibility="collapsed", key="sc_out")

    st.markdown("<hr>", unsafe_allow_html=True)

    # Final report
    st.markdown(f"""
    <div class="report-box">
        <h3>📋 Research Report — {topic_used}</h3>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(res["report"] if isinstance(res["report"], str) else str(res["report"]))

    # Critic feedback
    st.markdown("""
    <div class="feedback-box">
        <h3>🔎 Critic Feedback</h3>
    </div>
    """, unsafe_allow_html=True)
    feedback_text = res["feedback"] if isinstance(res["feedback"], str) else str(res["feedback"])
    st.markdown(feedback_text)

    # Download button
    st.markdown("<br>", unsafe_allow_html=True)
    full_output = (
        f"# Research Report: {topic_used}\n\n"
        f"{res['report']}\n\n"
        f"---\n\n## Critic Feedback\n\n{feedback_text}"
    )
    st.download_button(
        label="⬇ Download Report (.md)",
        data=full_output,
        file_name=f"research_{topic_used[:40].replace(' ','_')}.md",
        mime="text/markdown",
    )