# ============================================================
# main.py — AI Python Code Assistant (Entry Point)
# ============================================================
# This is the main Streamlit application.
# It handles all UI routing, page layout, and user interactions.
#
# Run with:  streamlit run main.py
# ============================================================

import streamlit as st

# STEP 1: Import all feature modules
from modules.error_fixer import fix_python_error, SAMPLE_BUGGY_CODE, SAMPLE_ERROR_MESSAGE
from modules.code_improver import improve_python_code, SAMPLE_CODE_TO_IMPROVE
from modules.code_generator import (
    get_clarification_questions,
    generate_python_code,
    SAMPLE_PROMPTS
)
from modules.code_explainer import explain_python_code, SAMPLE_CODE_TO_EXPLAIN

# STEP 2: Import utility helpers
from utils.helpers import init_session_state, add_to_history, get_history, MODEL_INFO
from utils.formatting import (
    render_error_box,
    render_success_box,
    render_info_box,
    render_model_badge,
    render_section_header,
    render_history_card
)

# ──────────────────────────────────────────────
# STEP 3: Streamlit page configuration
# ──────────────────────────────────────────────

st.set_page_config(
    page_title="AI Python Assistant",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ──────────────────────────────────────────────
# STEP 4: Custom CSS — dark, modern, developer theme
# ──────────────────────────────────────────────

st.markdown("""
<style>
/* ── Import fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Inter:wght@300;400;500;600;700&display=swap');

/* ── Global reset ── */
* { box-sizing: border-box; }

/* ── App background ── */
.stApp {
    background: #0d0d0d;
    color: #e0e0e0;
    font-family: 'Inter', sans-serif;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #111111 !important;
    border-right: 1px solid #222 !important;
}

[data-testid="stSidebar"] .stRadio > label {
    color: #aaa !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.05em !important;
}

/* ── Nav radio buttons ── */
[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label {
    background: #1a1a1a !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 8px !important;
    padding: 10px 16px !important;
    margin: 4px 0 !important;
    color: #ccc !important;
    font-size: 0.95rem !important;
    transition: all 0.2s ease !important;
    cursor: pointer !important;
}

[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label:hover {
    background: #222 !important;
    border-color: #444 !important;
    color: #fff !important;
}

/* ── Text areas ── */
.stTextArea textarea {
    background: #141414 !important;
    color: #e0e0e0 !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 8px !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.85rem !important;
    line-height: 1.6 !important;
}

.stTextArea textarea:focus {
    border-color: #4a9eff !important;
    box-shadow: 0 0 0 2px rgba(74, 158, 255, 0.15) !important;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #1a3a5c, #0d2240) !important;
    color: #7dc4ff !important;
    border: 1px solid #2a5a8a !important;
    border-radius: 8px !important;
    padding: 10px 24px !important;
    font-size: 0.92rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.02em !important;
    transition: all 0.2s ease !important;
    font-family: 'Inter', sans-serif !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #224a70, #112a4a) !important;
    border-color: #4a9eff !important;
    color: #a8d8ff !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 16px rgba(74, 158, 255, 0.2) !important;
}

/* ── Primary button (Run/Generate) ── */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1a5c3a, #0d3322) !important;
    color: #7dffb4 !important;
    border-color: #2a8a5a !important;
}

/* ── Code blocks ── */
code {
    background: #1a1a1a !important;
    color: #7dc4ff !important;
    padding: 2px 6px !important;
    border-radius: 4px !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.85em !important;
}

pre {
    background: #111 !important;
    border: 1px solid #222 !important;
    border-radius: 8px !important;
    padding: 16px !important;
}

/* ── Spinner ── */
.stSpinner > div {
    border-color: #4a9eff transparent transparent transparent !important;
}

/* ── Dividers ── */
hr {
    border-color: #222 !important;
    margin: 24px 0 !important;
}

/* ── Markdown headers in responses ── */
.stMarkdown h2 {
    color: #7dc4ff !important;
    font-size: 1.1rem !important;
    border-bottom: 1px solid #222 !important;
    padding-bottom: 6px !important;
    margin-top: 20px !important;
}

.stMarkdown h3 {
    color: #a8d8ff !important;
    font-size: 0.98rem !important;
    margin-top: 16px !important;
}

/* ── Expander ── */
.streamlit-expanderHeader {
    background: #141414 !important;
    color: #aaa !important;
    border: 1px solid #222 !important;
    border-radius: 6px !important;
}

/* ── Tab buttons ── */
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: #888 !important;
    border-bottom: 2px solid transparent !important;
    font-size: 0.9rem !important;
}

.stTabs [aria-selected="true"] {
    color: #4a9eff !important;
    border-bottom-color: #4a9eff !important;
}

/* ── Input fields ── */
.stTextInput input {
    background: #141414 !important;
    color: #e0e0e0 !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 8px !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #111; }
::-webkit-scrollbar-thumb { background: #333; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #444; }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
# STEP 5: Initialize session state
# ──────────────────────────────────────────────

init_session_state()

# ──────────────────────────────────────────────
# STEP 6: Sidebar — Navigation + Info
# ──────────────────────────────────────────────

with st.sidebar:

    # App logo / title
    st.markdown("""
    <div style="padding: 8px 0 24px 0; text-align: center;">
        <div style="font-size: 2.5rem; margin-bottom: 8px;">🐍</div>
        <div style="
            font-family: 'Space Mono', monospace;
            font-size: 1.05rem;
            font-weight: 700;
            color: #7dc4ff;
            letter-spacing: 0.05em;
        ">AI Python Assistant</div>
        <div style="font-size: 0.75rem; color: #555; margin-top: 4px;">Powered by Groq</div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Navigation
    st.markdown('<p style="color:#555; font-size:0.75rem; text-transform:uppercase; letter-spacing:0.1em; margin-bottom:8px;">Navigate</p>', unsafe_allow_html=True)

    page = st.radio(
        label="Navigation",
        options=["🏠 Home", "🔧 Fix Error", "✨ Improve Code", "⚡ Generate Code", "📖 Explain Code", "👤 About"],
        label_visibility="collapsed"
    )

    st.divider()

    # Models info section
    st.markdown('<p style="color:#555; font-size:0.75rem; text-transform:uppercase; letter-spacing:0.1em; margin-bottom:8px;">AI Models Used</p>', unsafe_allow_html=True)

    for model_id, info in MODEL_INFO.items():
        st.markdown(f"""
        <div style="
            background: {info['color']}11;
            border-left: 3px solid {info['color']};
            border-radius: 0 6px 6px 0;
            padding: 8px 10px;
            margin: 6px 0;
        ">
            <div style="color: {info['color']}; font-size: 0.78rem; font-weight: 600;">{info['label']}</div>
            <div style="color: #666; font-size: 0.72rem; margin-top: 2px;">{info['use_case']}</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # Query history section
    history = get_history()
    if history:
        st.markdown('<p style="color:#555; font-size:0.75rem; text-transform:uppercase; letter-spacing:0.1em; margin-bottom:8px;">Recent Queries</p>', unsafe_allow_html=True)
        for entry in history:
            render_history_card(entry)


# ──────────────────────────────────────────────
# STEP 7: Page routing — render the selected page
# ──────────────────────────────────────────────
# ═══════════════════════════════════
# PAGE 0: Home / Welcome
# ═══════════════════════════════════

if page == "🏠 Home":

    # Welcome hero section
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #0d1f2d 0%, #0a1628 50%, #0d0d0d 100%);
        border: 1px solid #1e3a5f;
        border-radius: 20px;
        padding: 60px 40px;
        text-align: center;
        margin-bottom: 32px;
    ">
        <div style="font-size: 4rem; margin-bottom: 20px;">🐍</div>
        <h1 style="
            font-family: 'Space Mono', monospace;
            font-size: 2.2rem;
            font-weight: 700;
            color: #7dc4ff;
            margin-bottom: 12px;
            line-height: 1.3;
        ">Welcome to AI Python Assistant</h1>
        <p style="
            color: #888;
            font-size: 1.05rem;
            margin-bottom: 32px;
            line-height: 1.8;
            max-width: 600px;
            margin-left: auto;
            margin-right: auto;
        ">
            Your intelligent coding companion — powered by <strong style="color:#7dc4ff;">Groq API</strong>.<br>
            Fix errors, improve code, generate scripts, and understand Python — all in one place.
        </p>
        <div style="
            display: inline-block;
            background: linear-gradient(135deg, #1a3a5c, #0d2240);
            border: 1px solid #2a5a8a;
            border-radius: 50px;
            padding: 12px 32px;
            color: #7dc4ff;
            font-size: 0.95rem;
            font-weight: 600;
        ">👈 Select a feature from the sidebar to get started!</div>
    </div>
    """, unsafe_allow_html=True)

    # Feature cards
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div style="
            background: #111;
            border: 1px solid #222;
            border-top: 3px solid #e74c3c;
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 16px;
            height: 160px;
        ">
            <div style="font-size: 1.8rem; margin-bottom: 10px;">🔧</div>
            <div style="color: #e74c3c; font-weight: 700; font-size: 1rem; margin-bottom: 8px;">Fix Error</div>
            <div style="color: #888; font-size: 0.85rem; line-height: 1.6;">
                Paste buggy code + error message. Get a full diagnosis and corrected code instantly.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style="
            background: #111;
            border: 1px solid #222;
            border-top: 3px solid #3498db;
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 16px;
            height: 160px;
        ">
            <div style="font-size: 1.8rem; margin-bottom: 10px;">⚡</div>
            <div style="color: #3498db; font-weight: 700; font-size: 1rem; margin-bottom: 8px;">Generate Code</div>
            <div style="color: #888; font-size: 0.85rem; line-height: 1.6;">
                Describe what you want to build. Get complete, commented, production-ready Python code.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="
            background: #111;
            border: 1px solid #222;
            border-top: 3px solid #f39c12;
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 16px;
            height: 160px;
        ">
            <div style="font-size: 1.8rem; margin-bottom: 10px;">✨</div>
            <div style="color: #f39c12; font-weight: 700; font-size: 1rem; margin-bottom: 8px;">Improve Code</div>
            <div style="color: #888; font-size: 0.85rem; line-height: 1.6;">
                Paste working code and get an optimized, cleaner version with best practices applied.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style="
            background: #111;
            border: 1px solid #222;
            border-top: 3px solid #27ae60;
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 16px;
            height: 160px;
        ">
            <div style="font-size: 1.8rem; margin-bottom: 10px;">📖</div>
            <div style="color: #27ae60; font-weight: 700; font-size: 1rem; margin-bottom: 8px;">Explain Code</div>
            <div style="color: #888; font-size: 0.85rem; line-height: 1.6;">
                Paste any Python code and get a step-by-step plain English explanation.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # How it works section
    st.markdown("""
    <div style="
        background: #111;
        border: 1px solid #222;
        border-radius: 12px;
        padding: 28px 32px;
        margin: 8px 0 16px 0;
    ">
        <div style="color: #555; font-size: 0.75rem; text-transform: uppercase;
                    letter-spacing: 0.1em; margin-bottom: 20px;">How It Works</div>
        <div style="display: flex; justify-content: space-around; text-align: center; gap: 16px;">
            <div>
                <div style="font-size: 1.5rem; margin-bottom: 8px;">1️⃣</div>
                <div style="color: #7dc4ff; font-weight: 600; font-size: 0.88rem;">Choose Feature</div>
                <div style="color: #666; font-size: 0.78rem; margin-top: 4px;">Pick from sidebar</div>
            </div>
            <div style="color: #333; font-size: 1.5rem; padding-top: 8px;">→</div>
            <div>
                <div style="font-size: 1.5rem; margin-bottom: 8px;">2️⃣</div>
                <div style="color: #7dc4ff; font-weight: 600; font-size: 0.88rem;">Paste Your Code</div>
                <div style="color: #666; font-size: 0.78rem; margin-top: 4px;">Or enter a prompt</div>
            </div>
            <div style="color: #333; font-size: 1.5rem; padding-top: 8px;">→</div>
            <div>
                <div style="font-size: 1.5rem; margin-bottom: 8px;">3️⃣</div>
                <div style="color: #7dc4ff; font-weight: 600; font-size: 0.88rem;">Get AI Response</div>
                <div style="color: #666; font-size: 0.78rem; margin-top: 4px;">Instant results</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Developer credit
    st.markdown("""
    <div style="text-align: center; margin-top: 16px; color: #444; font-size: 0.82rem;">
        Developed with ❤️ by <span style="color: #7dc4ff; font-weight: 600;">Jamshaid Nawaz</span>
        · AI Python Assistant v1.0
    </div>
    """, unsafe_allow_html=True)
# ═══════════════════════════════════
# PAGE 1: Fix Error
# ═══════════════════════════════════
elif page == "🔧 Fix Error":

    render_section_header(
        "🔧", "Fix Python Error",
        "Paste your buggy code and error message — I'll diagnose and fix it completely."
    )

    # Info box about the model
    render_info_box(
        "Using <strong>LLaMA 3.3 70B</strong> — highly accurate at understanding Python logic and tracebacks.")
    col1, col2 = st.columns(2)

    with col1:
        code_input = st.text_area(
            "🐛 Your Buggy Code",
            height=280,
            placeholder="Paste your Python code here...",
            key="fix_code"
        )

    with col2:
        error_input = st.text_area(
            "💥 Error / Traceback Message",
            height=280,
            placeholder="Paste the full error message or traceback here...",
            key="fix_error"
        )

    col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 4])

    with col_btn1:
        fix_btn = st.button("🔍 Fix My Code", type="primary", use_container_width=True)

    with col_btn2:
        if st.button("📋 Load Sample", use_container_width=True):
            st.session_state.fix_code = SAMPLE_BUGGY_CODE
            st.session_state.fix_error = SAMPLE_ERROR_MESSAGE
            st.rerun()

    if fix_btn:
        if not code_input.strip() or not error_input.strip():
            render_error_box("Please fill in both the code and the error message.")
        else:
            with st.spinner("🤖 Analyzing your code and error..."):
                result = fix_python_error(code_input, error_input)

            if result["success"]:
                render_success_box("Error diagnosed and fixed! See the full breakdown below.")
                render_model_badge(result["model_used"])
                st.divider()
                st.markdown(result["response"])
                add_to_history(
                    "Fix Error",
                    code_input[:60],
                    result["response"][:100]
                )
            else:
                render_error_box(result["response"])


# ═══════════════════════════════════
# PAGE 2: Improve Code
# ═══════════════════════════════════

elif page == "✨ Improve Code":

    render_section_header(
        "✨", "Improve Your Code",
        "Paste working code — I'll optimize it, clean it up, and explain every improvement."
    )

    render_info_box("Using <strong>GPT-OSS 20B</strong> — efficient and precise refactoring with clear explanations.")
    # ✅ Fixed code — set session state BEFORE widget renders
    if "improve_code" not in st.session_state:
        st.session_state.improve_code = ""

    col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 4])

    with col_btn2:
        if st.button("📋 Load Sample", use_container_width=True):
            st.session_state.improve_code = SAMPLE_CODE_TO_IMPROVE
            st.rerun()

    code_input = st.text_area(
        "📝 Your Code",
        height=300,
        placeholder="Paste your Python code here...",
        value=st.session_state.improve_code,
        key="improve_code"
    )

    with col_btn1:
        improve_btn = st.button("✨ Improve Code", type="primary", use_container_width=True)


    if improve_btn:
        if not code_input.strip():
            render_error_box("Please paste some Python code to improve.")
        else:
            with st.spinner("🤖 Analyzing and optimizing your code..."):
                result = improve_python_code(code_input)

            if result["success"]:
                render_success_box("Code analysis complete! See improvements below.")
                render_model_badge(result["model_used"])

                # Before/After display
                with st.expander("👀 View Original Code", expanded=False):
                    st.code(code_input, language="python")

                st.divider()
                st.markdown(result["response"])

                add_to_history("Improve Code", code_input[:60], result["response"][:100])
            else:
                render_error_box(result["response"])


# ═══════════════════════════════════
# PAGE 3: Generate Code
# ═══════════════════════════════════

elif page == "⚡ Generate Code":

    render_section_header(
        "⚡", "Generate Python Code",
        "Describe what you want to build — I'll ask a few questions, then write complete code."
    )

    render_info_box(
        "Using <strong>LLaMA 3.1 8B Instant</strong> — fast and efficient, ideal for complex code generation.")
    # Sub-pages within Generate Code
    tab1, tab2 = st.tabs(["💬 New Request", "📚 Example Prompts"])

    with tab1:

        # ── Stage 1: User enters prompt ──
        if st.session_state.gen_stage == "prompt":

            prompt_input = st.text_area(
                "📋 What do you want to build?",
                height=140,
                placeholder="Example: Build a CSV parser that reads student grades and calculates class averages...",
                value=st.session_state.gen_request,
                key="gen_prompt_input"
            )

            col_btn1, col_btn2 = st.columns([1, 4])
            with col_btn1:
                next_btn = st.button("➡️ Continue", type="primary", use_container_width=True)

            if next_btn:
                if not prompt_input.strip():
                    render_error_box("Please describe what you'd like to build.")
                else:
                    st.session_state.gen_request = prompt_input
                    with st.spinner("🤖 Preparing clarification questions..."):
                        result = get_clarification_questions(prompt_input)

                    if result["success"]:
                        st.session_state.gen_questions_response = result["response"]
                        st.session_state.gen_stage = "clarify"
                        st.rerun()
                    else:
                        render_error_box(result["response"])

        # ── Stage 2: Show clarification questions ──
        elif st.session_state.gen_stage == "clarify":

            render_success_box(f"Request received: <em>{st.session_state.gen_request[:80]}...</em>")

            st.divider()
            st.markdown(st.session_state.gen_questions_response)
            st.divider()

            clarify_input = st.text_area(
                "✏️ Your Answers (answer any or all questions above)",
                height=120,
                placeholder="e.g., 'Q1: b — medium complexity. Q2: a — use a class. Q3: just terminal output is fine.'",
                key="gen_clarify_input"
            )

            col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 4])

            with col_btn1:
                gen_btn = st.button("⚡ Generate Code", type="primary", use_container_width=True)

            with col_btn2:
                if st.button("◀️ Back", use_container_width=True):
                    st.session_state.gen_stage = "prompt"
                    st.rerun()

            if gen_btn:
                with st.spinner("⚡ Generating your complete Python code..."):
                    result = generate_python_code(
                        st.session_state.gen_request,
                        clarify_input
                    )

                if result["success"]:
                    st.session_state.gen_stage = "done"
                    st.session_state.gen_clarifications_text = clarify_input
                    st.session_state.gen_result = result
                    st.rerun()
                else:
                    render_error_box(result["response"])

        # ── Stage 3: Show generated code ──
        elif st.session_state.gen_stage == "done":

            render_success_box("Code generated successfully!")
            render_model_badge("mixtral-8x7b-32768")

            st.divider()

            if "gen_result" in st.session_state:
                st.markdown(st.session_state.gen_result["response"])
                add_to_history(
                    "Generate Code",
                    st.session_state.gen_request[:60],
                    st.session_state.gen_result["response"][:100]
                )

            st.divider()
            if st.button("🔄 Start New Request", use_container_width=False):
                st.session_state.gen_stage = "prompt"
                st.session_state.gen_request = ""
                st.session_state.gen_questions_response = ""
                st.rerun()

    with tab2:
        st.markdown("### 💡 Try one of these example prompts:")
        for i, prompt in enumerate(SAMPLE_PROMPTS):
            col_text, col_btn = st.columns([5, 1])
            with col_text:
                st.markdown(f"<div style='color:#aaa; padding: 8px 0; font-size:0.9rem;'>🔹 {prompt}</div>", unsafe_allow_html=True)
            with col_btn:
                if st.button("Use", key=f"sample_prompt_{i}", use_container_width=True):
                    st.session_state.gen_request = prompt
                    st.session_state.gen_stage = "prompt"
                    st.rerun()


# ═══════════════════════════════════
# PAGE 4: Explain Code
# ═══════════════════════════════════

elif page == "📖 Explain Code":

    render_section_header(
        "📖", "Explain Python Code",
        "Paste any Python code — I'll break it down step-by-step in plain English."
    )

    render_info_box("Using <strong>GPT-OSS 20B</strong> — efficient and precise explanations for any level.")
    code_input = st.text_area(
        "🔍 Code to Explain",
        height=300,
        placeholder="Paste any Python code here — from beginner to advanced...",
        key="explain_code"
    )

    col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 4])

    with col_btn1:
        explain_btn = st.button("📖 Explain It", type="primary", use_container_width=True)

    with col_btn2:
        if st.button("📋 Load Sample", use_container_width=True):
            st.session_state.explain_code = SAMPLE_CODE_TO_EXPLAIN
            st.rerun()

    if explain_btn:
        if not code_input.strip():
            render_error_box("Please paste some Python code to explain.")
        else:
            with st.spinner("📖 Reading and explaining your code..."):
                result = explain_python_code(code_input)

            if result["success"]:
                render_success_box("Explanation ready! Read through the breakdown below.")
                render_model_badge(result["model_used"])
                st.divider()
                st.markdown(result["response"])
                add_to_history("Explain Code", code_input[:60], result["response"][:100])
            else:
                render_error_box(result["response"])

# ═══════════════════════════════════
# PAGE 5: About
# ═══════════════════════════════════

elif page == "👤 About":

    render_section_header(
        "👤", "About This App",
        "Learn more about the AI Python Code Assistant and its developer."
    )

    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #0d1f2d, #0a1628);
        border: 1px solid #1e3a5f;
        border-radius: 16px;
        padding: 40px;
        margin: 16px 0;
        text-align: center;
    ">
        <div style="font-size: 3.5rem; margin-bottom: 16px;">🐍</div>
        <div style="
            font-family: 'Space Mono', monospace;
            font-size: 1.6rem;
            font-weight: 700;
            color: #7dc4ff;
            margin-bottom: 8px;
        ">AI Python Code Assistant</div>
        <div style="color: #666; font-size: 0.9rem; margin-bottom: 32px;">
            Version 1.0.0 — Powered by Groq API
        </div>
        <div style="
            display: inline-block;
            background: #1a3a5c;
            border: 1px solid #2a5a8a;
            border-radius: 50px;
            padding: 8px 24px;
            color: #7dc4ff;
            font-size: 0.85rem;
            margin-bottom: 32px;
        ">🚀 Built with Streamlit + Groq</div>
    </div>
    """, unsafe_allow_html=True)

    # Developer info
    st.markdown("""
    <div style="
        background: #111;
        border: 1px solid #222;
        border-left: 4px solid #7dc4ff;
        border-radius: 12px;
        padding: 28px 32px;
        margin: 16px 0;
    ">
        <div style="color: #555; font-size: 0.75rem; text-transform: uppercase; 
                    letter-spacing: 0.1em; margin-bottom: 12px;">Developer</div>
        <div style="font-size: 1.4rem; font-weight: 700; color: #e0e0e0; 
                    margin-bottom: 6px;">👨‍💻 Jamshaid Nawaz</div>
        <div style="color: #7dc4ff; font-size: 0.9rem; margin-bottom: 16px;">
            Machine Learning Engineer & Full Stack AI Developer
        </div>
        <div style="color: #888; font-size: 0.88rem; line-height: 1.8;">
            Passionate about building intelligent applications that make 
            coding easier and more accessible for everyone.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # App features summary
    st.markdown("""
    <div style="
        background: #111;
        border: 1px solid #222;
        border-left: 4px solid #27ae60;
        border-radius: 12px;
        padding: 28px 32px;
        margin: 16px 0;
    ">
        <div style="color: #555; font-size: 0.75rem; text-transform: uppercase; 
                    letter-spacing: 0.1em; margin-bottom: 16px;">App Features</div>
        <div style="display: grid; gap: 12px;">
            <div style="color: #ccc; font-size: 0.9rem;">🔧 <strong style="color:#e74c3c;">Fix Error</strong> — Diagnose and fix Python bugs instantly</div>
            <div style="color: #ccc; font-size: 0.9rem;">✨ <strong style="color:#f39c12;">Improve Code</strong> — Optimize and apply best practices</div>
            <div style="color: #ccc; font-size: 0.9rem;">⚡ <strong style="color:#3498db;">Generate Code</strong> — Build complete Python scripts from prompts</div>
            <div style="color: #ccc; font-size: 0.9rem;">📖 <strong style="color:#27ae60;">Explain Code</strong> — Understand any code in plain English</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Models used
    st.markdown("""
    <div style="
        background: #111;
        border: 1px solid #222;
        border-left: 4px solid #f39c12;
        border-radius: 12px;
        padding: 28px 32px;
        margin: 16px 0;
    ">
        <div style="color: #555; font-size: 0.75rem; text-transform: uppercase; 
                    letter-spacing: 0.1em; margin-bottom: 16px;">AI Models Used</div>
        <div style="display: grid; gap: 12px;">
            <div style="color: #ccc; font-size: 0.9rem;">🔴 <strong style="color:#e74c3c;">LLaMA 3.3 70B</strong> — Error Fixing</div>
            <div style="color: #ccc; font-size: 0.9rem;">🔵 <strong style="color:#3498db;">LLaMA 3.1 8B Instant</strong> — Code Generation</div>
            <div style="color: #ccc; font-size: 0.9rem;">🟢 <strong style="color:#27ae60;">GPT-OSS 20B</strong> — Explain & Improve</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Tech stack
    st.markdown("""
    <div style="
        background: #111;
        border: 1px solid #222;
        border-left: 4px solid #9b59b6;
        border-radius: 12px;
        padding: 28px 32px;
        margin: 16px 0;
    ">
        <div style="color: #555; font-size: 0.75rem; text-transform: uppercase; 
                    letter-spacing: 0.1em; margin-bottom: 16px;">Tech Stack</div>
        <div style="display: grid; gap: 12px;">
            <div style="color: #ccc; font-size: 0.9rem;">🐍 <strong>Python</strong> — Core language</div>
            <div style="color: #ccc; font-size: 0.9rem;">🎨 <strong>Streamlit</strong> — Web UI framework</div>
            <div style="color: #ccc; font-size: 0.9rem;">⚡ <strong>Groq API</strong> — Ultra-fast LLM inference</div>
            <div style="color: #ccc; font-size: 0.9rem;">🏗️ <strong>Modular Architecture</strong> — Clean, scalable codebase</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Footer
    st.markdown("""
    <div style="text-align: center; margin-top: 32px; color: #444; font-size: 0.82rem;">
        Made with ❤️ by <span style="color: #7dc4ff;">Jamshaid Nawaz</span> · 2024
    </div>
    """, unsafe_allow_html=True)