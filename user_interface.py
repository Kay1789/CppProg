import html
import re

import streamlit as st

from diagnostic_manager import DiagnosticSession


# -------------------------------------------------
# 1. Page configuration
# -------------------------------------------------

st.set_page_config(
    page_title="C++ Programming Error Advisor",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)


# -------------------------------------------------
# 2. Bespoke Designer Visual Styling (CSS)
# -------------------------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

    /* Global App Canvas — Obsidian Emerald & Teal Developer Studio */
    .stApp {
        background:
            radial-gradient(1200px circle at 8% 2%, rgba(20, 184, 166, 0.15), transparent 45%),
            radial-gradient(1000px circle at 92% 6%, rgba(56, 189, 248, 0.13), transparent 45%),
            radial-gradient(900px circle at 50% 98%, rgba(16, 185, 129, 0.08), transparent 50%),
            linear-gradient(180deg, #060a0e 0%, #0a1017 50%, #0d1520 100%) !important;
        color: #f1f5f9 !important;
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    .block-container {
        max-width: 1120px !important;
        padding-top: 1.6rem !important;
        padding-bottom: 3.5rem !important;
    }

    /* Hide default Streamlit chrome clutter */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    /* Typography overrides */
    h1, h2, h3, h4, h5, h6, p, label, span, div {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .stMarkdown, .stMarkdown p, .stMarkdown li {
        color: #e2e8f0;
    }

    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] p {
        color: #94a3b8 !important;
    }

    [data-testid="stWidgetLabel"] p,
    [data-testid="stRadio"] label,
    [data-testid="stRadio"] p,
    [data-testid="stRadio"] span {
        color: #f1f5f9 !important;
    }

    [data-testid="stMetricLabel"] p,
    [data-testid="stMetricLabel"] div {
        color: #94a3b8 !important;
        font-weight: 600 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.04em !important;
        font-size: 0.75rem !important;
    }

    [data-testid="stMetricValue"] div {
        color: #2dd4bf !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-weight: 700 !important;
    }

    [data-testid="stExpander"] {
        background: rgba(11, 19, 27, 0.85) !important;
        border: 1px solid rgba(45, 212, 191, 0.22) !important;
        border-radius: 16px !important;
    }

    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary p,
    [data-testid="stExpanderDetails"] {
        color: #e2e8f0 !important;
    }

    [data-testid="stSpinner"] p {
        color: #e2e8f0 !important;
    }

    hr {
        border-color: rgba(148, 163, 184, 0.16) !important;
    }

    code, .mono-badge {
        font-family: 'JetBrains Mono', monospace !important;
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #05080c 0%, #091017 100%) !important;
        border-right: 1px solid rgba(45, 212, 191, 0.16) !important;
    }

    [data-testid="stSidebar"] * {
        color: #e2e8f0;
    }

    /* Hero Header Card */
    .hero-banner {
        position: relative;
        padding: 2.2rem 2.5rem;
        border-radius: 22px;
        background:
            radial-gradient(700px circle at 100% 0%, rgba(20, 184, 166, 0.20), transparent 55%),
            radial-gradient(600px circle at 0% 100%, rgba(14, 165, 233, 0.16), transparent 55%),
            linear-gradient(135deg, rgba(11, 19, 27, 0.96) 0%, rgba(17, 29, 40, 0.88) 100%);
        border: 1px solid rgba(45, 212, 191, 0.28);
        box-shadow:
            0 24px 48px -15px rgba(0, 0, 0, 0.75),
            0 0 30px -10px rgba(20, 184, 166, 0.18),
            inset 0 1px 0 rgba(255, 255, 255, 0.10);
        margin-bottom: 1.4rem;
        overflow: hidden;
    }

    .hero-top-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 0.75rem;
        margin-bottom: 0.95rem;
    }

    .hero-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.55rem;
        padding: 0.35rem 0.95rem;
        border-radius: 999px;
        background: rgba(20, 184, 166, 0.14);
        border: 1px solid rgba(45, 212, 191, 0.42);
        color: #5eead4;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
    }

    .hero-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #10b981;
        box-shadow: 0 0 12px #10b981;
        display: inline-block;
    }

    .hero-stats-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.35rem 0.95rem;
        border-radius: 999px;
        background: rgba(15, 23, 42, 0.82);
        border: 1px solid rgba(56, 189, 248, 0.28);
        color: #7dd3fc;
        font-size: 0.76rem;
        font-weight: 600;
        font-family: 'JetBrains Mono', monospace !important;
    }

    .hero-title {
        margin: 0;
        font-size: 2.35rem;
        font-weight: 800;
        letter-spacing: -0.03em;
        background: linear-gradient(90deg, #ffffff 0%, #ccfbf1 50%, #2dd4bf 80%, #38bdf8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1.18;
    }

    .hero-subtitle {
        margin: 0.65rem 0 0 0;
        color: #94a3b8;
        font-size: 1.01rem;
        line-height: 1.6;
        max-width: 820px;
    }

    /* 4-Stage Pipeline Stepper */
    .pipeline-stepper {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 0.8rem;
        margin-bottom: 1.55rem;
    }

    .step-card {
        padding: 0.85rem 1.05rem;
        border-radius: 16px;
        background: rgba(11, 19, 27, 0.72);
        border: 1px solid rgba(148, 163, 184, 0.16);
        display: flex;
        align-items: center;
        gap: 0.8rem;
        transition: all 0.22s ease;
    }

    .step-card.active {
        background: linear-gradient(135deg, rgba(20, 184, 166, 0.22) 0%, rgba(14, 165, 233, 0.16) 100%);
        border: 1px solid rgba(45, 212, 191, 0.68);
        box-shadow: 0 10px 26px -8px rgba(20, 184, 166, 0.35);
    }

    .step-card.completed {
        background: rgba(16, 185, 129, 0.11);
        border: 1px solid rgba(16, 185, 129, 0.42);
    }

    .step-num {
        width: 32px;
        height: 32px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.8rem;
        font-weight: 700;
        background: rgba(148, 163, 184, 0.14);
        color: #94a3b8;
        flex-shrink: 0;
    }

    .step-card.active .step-num {
        background: linear-gradient(135deg, #14b8a6, #0ea5e9);
        color: #042f2e;
        box-shadow: 0 0 14px rgba(45, 212, 191, 0.65);
    }

    .step-card.completed .step-num {
        background: #10b981;
        color: #022c22;
    }

    .step-meta {
        overflow: hidden;
    }

    .step-title {
        font-size: 0.84rem;
        font-weight: 700;
        color: #f1f5f9;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .step-desc {
        font-size: 0.73rem;
        color: #64748b;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .step-card.active .step-desc {
        color: #5eead4;
    }

    .step-card.completed .step-desc {
        color: #6ee7b7;
    }

    /* Streamlit bordered containers -> Frosted Obsidian Glass Cards */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(11, 19, 27, 0.82) !important;
        border: 1px solid rgba(45, 212, 191, 0.20) !important;
        border-radius: 20px !important;
        padding: 0.45rem !important;
        box-shadow: 0 16px 36px -12px rgba(0, 0, 0, 0.6) !important;
        backdrop-filter: blur(14px);
    }

    /* TextAreas and Inputs */
    .stTextArea textarea {
        background: rgba(6, 11, 16, 0.90) !important;
        color: #f8fafc !important;
        border: 1px solid rgba(45, 212, 191, 0.28) !important;
        border-radius: 14px !important;
        padding: 0.95rem 1.05rem !important;
        font-size: 0.96rem !important;
        line-height: 1.58 !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    }

    .stTextArea textarea:focus {
        border-color: #2dd4bf !important;
        box-shadow: 0 0 0 3px rgba(45, 212, 191, 0.22) !important;
    }

    .stTextArea label {
        color: #cbd5e1 !important;
        font-weight: 600 !important;
        font-size: 0.92rem !important;
    }

    /* Buttons */
    .stButton > button,
    .stFormSubmitButton > button {
        border-radius: 12px !important;
        min-height: 2.9rem !important;
        font-weight: 700 !important;
        font-size: 0.93rem !important;
        letter-spacing: 0.01em !important;
        transition: all 0.2s ease !important;
    }

    .stButton > button[kind="primary"],
    .stFormSubmitButton > button[kind="primary"] {
        background: linear-gradient(135deg, #0d9488 0%, #14b8a6 50%, #0284c7 100%) !important;
        color: #ffffff !important;
        border: 1px solid rgba(255, 255, 255, 0.18) !important;
        box-shadow: 0 10px 24px -8px rgba(20, 184, 166, 0.65) !important;
    }

    .stButton > button[kind="primary"]:hover,
    .stFormSubmitButton > button[kind="primary"]:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 14px 30px -6px rgba(14, 165, 233, 0.7) !important;
        filter: brightness(1.08) !important;
    }

    .stButton > button[kind="secondary"] {
        background: rgba(17, 29, 40, 0.82) !important;
        color: #e2e8f0 !important;
        border: 1px solid rgba(45, 212, 191, 0.24) !important;
        font-size: 0.83rem !important;
        min-height: 2.5rem !important;
    }

    .stButton > button[kind="secondary"]:hover {
        background: rgba(20, 184, 166, 0.18) !important;
        border-color: rgba(45, 212, 191, 0.65) !important;
        color: #ffffff !important;
        transform: translateY(-1px) !important;
    }

    /* Section Headers */
    .section-eyebrow {
        font-size: 0.74rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #2dd4bf;
        margin-bottom: 0.28rem;
    }

    .section-heading {
        font-size: 1.38rem;
        font-weight: 800;
        color: #f8fafc;
        margin: 0 0 0.35rem 0;
        letter-spacing: -0.015em;
    }

    .section-subtext {
        font-size: 0.91rem;
        color: #94a3b8;
        margin-bottom: 1.05rem;
        line-height: 1.55;
    }

    /* Domain Coverage Cards Grid */
    .domain-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(230px, 1fr));
        gap: 0.65rem;
        margin-top: 0.75rem;
        margin-bottom: 0.35rem;
    }

    .domain-chip {
        padding: 0.65rem 0.9rem;
        border-radius: 12px;
        background: rgba(15, 25, 35, 0.85);
        border: 1px solid rgba(45, 212, 191, 0.18);
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.5rem;
    }

    .domain-chip-name {
        color: #e2e8f0;
        font-size: 0.82rem;
        font-weight: 600;
    }

    .domain-chip-count {
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.72rem;
        font-weight: 700;
        color: #5eead4;
        background: rgba(20, 184, 166, 0.14);
        border: 1px solid rgba(45, 212, 191, 0.3);
        padding: 0.16rem 0.5rem;
        border-radius: 6px;
        white-space: nowrap;
    }

    /* Callout prompt card */
    .query-callout {
        padding: 1.2rem 1.4rem;
        border-radius: 15px;
        background: linear-gradient(135deg, rgba(17, 32, 42, 0.92) 0%, rgba(11, 19, 27, 0.96) 100%);
        border-left: 4px solid #2dd4bf;
        border-top: 1px solid rgba(45, 212, 191, 0.28);
        border-right: 1px solid rgba(45, 212, 191, 0.16);
        border-bottom: 1px solid rgba(45, 212, 191, 0.16);
        color: #f1f5f9;
        font-size: 1.05rem;
        font-weight: 600;
        line-height: 1.55;
        margin: 0.75rem 0 1.15rem 0;
    }

    /* Evidence box */
    .evidence-quote {
        padding: 0.68rem 1rem;
        border-radius: 11px;
        background: rgba(6, 11, 16, 0.78);
        border-left: 3px solid #14b8a6;
        color: #cbd5e1;
        font-size: 0.88rem;
        margin: 0.55rem 0 0.75rem 0;
    }

    /* Status & polarity badges */
    .badge-row {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        flex-wrap: wrap;
        margin-bottom: 0.45rem;
    }

    .id-badge {
        padding: 0.22rem 0.65rem;
        border-radius: 7px;
        background: rgba(20, 184, 166, 0.14);
        border: 1px solid rgba(45, 212, 191, 0.35);
        color: #5eead4;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.75rem;
        font-weight: 600;
    }

    .polarity-pos {
        padding: 0.22rem 0.65rem;
        border-radius: 7px;
        background: rgba(16, 185, 129, 0.16);
        border: 1px solid rgba(16, 185, 129, 0.38);
        color: #6ee7b7;
        font-size: 0.73rem;
        font-weight: 700;
        text-transform: uppercase;
    }

    .polarity-neg {
        padding: 0.22rem 0.65rem;
        border-radius: 7px;
        background: rgba(244, 63, 94, 0.16);
        border: 1px solid rgba(244, 63, 94, 0.38);
        color: #fda4af;
        font-size: 0.73rem;
        font-weight: 700;
        text-transform: uppercase;
    }

    /* Diagnosis cards */
    .diag-header-row {
        display: flex;
        align-items: flex-start;
        justify-content: space-between;
        gap: 1rem;
        flex-wrap: wrap;
        margin-bottom: 0.7rem;
    }

    .diag-rank-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        padding: 0.3rem 0.8rem;
        border-radius: 999px;
        background: rgba(16, 185, 129, 0.16);
        border: 1px solid rgba(16, 185, 129, 0.45);
        color: #6ee7b7;
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.05em;
        text-transform: uppercase;
    }

    .diag-match-pill {
        padding: 0.4rem 0.95rem;
        border-radius: 12px;
        background: linear-gradient(135deg, rgba(20, 184, 166, 0.24), rgba(14, 165, 233, 0.24));
        border: 1px solid rgba(45, 212, 191, 0.5);
        color: #ecfdf5;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.92rem;
        font-weight: 700;
    }

    .diag-title {
        font-size: 1.58rem;
        font-weight: 800;
        color: #ffffff;
        margin: 0.28rem 0 0.32rem 0;
        letter-spacing: -0.02em;
    }

    .diag-explanation {
        padding: 1rem 1.2rem;
        border-radius: 14px;
        background: rgba(6, 11, 16, 0.75);
        border: 1px solid rgba(45, 212, 191, 0.18);
        color: #cbd5e1;
        font-size: 0.95rem;
        line-height: 1.62;
        margin: 0.75rem 0 1rem 0;
    }

    /* Symptom pills in results */
    .symptom-pill-matched {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.5rem;
        padding: 0.55rem 0.85rem;
        border-radius: 11px;
        background: rgba(16, 185, 129, 0.11);
        border: 1px solid rgba(16, 185, 129, 0.30);
        color: #d1fae5;
        font-size: 0.86rem;
        font-weight: 500;
        margin-bottom: 0.45rem;
    }

    .symptom-pill-missing {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.5rem;
        padding: 0.55rem 0.85rem;
        border-radius: 11px;
        background: rgba(245, 158, 11, 0.11);
        border: 1px solid rgba(245, 158, 11, 0.30);
        color: #fef3c7;
        font-size: 0.86rem;
        font-weight: 500;
        margin-bottom: 0.45rem;
    }

    .symptom-pill-denied {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.5rem;
        padding: 0.55rem 0.85rem;
        border-radius: 11px;
        background: rgba(244, 63, 94, 0.11);
        border: 1px solid rgba(244, 63, 94, 0.30);
        color: #ffe4e6;
        font-size: 0.86rem;
        font-weight: 500;
        margin-bottom: 0.45rem;
    }

    /* Action resolution step card */
    .action-step-card {
        display: flex;
        align-items: flex-start;
        gap: 0.95rem;
        padding: 1rem 1.2rem;
        border-radius: 14px;
        background: rgba(6, 11, 16, 0.78);
        border: 1px solid rgba(45, 212, 191, 0.22);
        margin-bottom: 0.65rem;
        transition: border-color 0.2s ease;
    }

    .action-step-card:hover {
        border-color: rgba(45, 212, 191, 0.55);
    }

    .action-step-num {
        width: 32px;
        height: 32px;
        border-radius: 9px;
        background: linear-gradient(135deg, #0d9488, #0284c7);
        color: #ffffff;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.8rem;
        font-weight: 700;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        margin-top: 0.08rem;
    }

    .action-step-text {
        color: #e2e8f0;
        font-size: 0.94rem;
        line-height: 1.58;
    }

    /* Metrics & progress bars */
    [data-testid="stMetric"] {
        background: rgba(11, 19, 27, 0.86) !important;
        padding: 0.9rem 1.1rem !important;
        border-radius: 16px !important;
        border: 1px solid rgba(45, 212, 191, 0.22) !important;
    }

    [data-testid="stProgressBar"] > div > div > div > div {
        background: linear-gradient(90deg, #0d9488 0%, #14b8a6 50%, #38bdf8 100%) !important;
    }

    /* Sidebar cards */
    .sidebar-card {
        padding: 0.95rem 1.05rem;
        border-radius: 15px;
        background: rgba(11, 19, 27, 0.90);
        border: 1px solid rgba(45, 212, 191, 0.18);
        margin-bottom: 0.85rem;
    }

    .sidebar-card-title {
        font-size: 0.73rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #5eead4;
        margin-bottom: 0.5rem;
    }

    .arch-layer {
        display: flex;
        align-items: center;
        gap: 0.7rem;
        padding: 0.55rem 0.7rem;
        border-radius: 10px;
        background: rgba(17, 29, 40, 0.65);
        border: 1px solid rgba(148, 163, 184, 0.14);
        margin-bottom: 0.45rem;
    }

    .arch-icon {
        font-size: 1.08rem;
    }

    .arch-name {
        font-size: 0.83rem;
        font-weight: 700;
        color: #f1f5f9;
        line-height: 1.2;
    }

    .arch-role {
        font-size: 0.72rem;
        color: #94a3b8;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# -------------------------------------------------
# 3. Helper functions & Sample Presets (C++ Basics & OOP)
# -------------------------------------------------

SAMPLE_PROBLEMS = [
    {
        "label": "⚡ Missing Semicolon After Class",
        "text": (
            "My C++ program fails to compile and shows a compiler error message "
            "right after my class closing brace."
        ),
    },
    {
        "label": "➗ Integer Division Loss (5 / 2 = 2)",
        "text": (
            "When I divide two int variables using the / operator in my C++ code, "
            "the decimal part is cut off and becomes zero."
        ),
    },
    {
        "label": "⌨️ getline() Skipped After cin >>",
        "text": (
            "My C++ program compiles and links without errors, but getline(cin, str) "
            "skips waiting for user input right after cin >> var."
        ),
    },
    {
        "label": "🔒 Private Class Member Error (OOP)",
        "text": (
            "My code outside a class tries to access a private variable directly, "
            "and the compiler reports that the class member is private within this context."
        ),
    },
]


def format_label(value):
    """Convert internal IDs into readable names."""
    value = str(value).replace("_", " ").replace("-", " ").title()

    acronyms = {
        "Cpp": "C++",
        "Iostream": "<iostream>",
        "Std": "std::",
        "Oop": "OOP",
        "Eof": "EOF",
        "Cin": "cin",
        "Cout": "cout",
        "Getline": "getline()",
        "Ptr": "Pointer",
        "Ctor": "Constructor",
        "Dtor": "Destructor",
        "Var": "Variable",
        "Msg": "Message",
        "Eq": "==",
        "2D": "2D",
    }

    for original, replacement in acronyms.items():
        value = re.sub(rf"\b{original}\b", replacement, value)

    return value


def process_result(result):
    """Handle the transition from follow-up questions to results."""
    if result["status"] == "results_ready":
        return session.get_results()

    if result["status"] == "followup" and result["question"] is None:
        return session.get_results()

    return result


def get_active_step_index(workflow_result):
    """Determine which step of the 4-stage pipeline is currently active."""
    if workflow_result is None:
        return 1
    status = workflow_result.get("status")
    if status in ("invalid_input", "error"):
        return 1
    if status in ("clarification", "confirmation"):
        return 2
    if status == "followup":
        return 3
    return 4


def render_pipeline_stepper(active_step):
    """Render a 4-stage visual diagnostic pipeline bar."""
    steps = [
        ("01", "Describe Error", "Natural-language input"),
        ("02", "NLP & Validation", "Symptom & evidence check"),
        ("03", "Rule Inference", "Backward-chaining Q&A"),
        ("04", "Diagnostic Report", "Root cause & C++ fixes"),
    ]
    cards_html = []
    for idx, (num, title, desc) in enumerate(steps, start=1):
        if idx < active_step:
            state_cls = "completed"
            badge_text = "✓"
        elif idx == active_step:
            state_cls = "active"
            badge_text = num
        else:
            state_cls = ""
            badge_text = num

        cards_html.append(
            f'<div class="step-card {state_cls}">'
            f'<div class="step-num">{badge_text}</div>'
            f'<div class="step-meta">'
            f'<div class="step-title">{title}</div>'
            f'<div class="step-desc">{desc}</div>'
            f"</div></div>"
        )

    st.markdown(
        f'<div class="pipeline-stepper">{"".join(cards_html)}</div>',
        unsafe_allow_html=True,
    )


def render_symptom_pills(symptoms, pill_class="symptom-pill-matched", icon="✓"):
    """Display styled symptom cards with readable names and monospace IDs."""
    for symptom in symptoms:
        readable = html.escape(format_label(symptom))
        raw_id = html.escape(str(symptom))
        st.markdown(
            f'<div class="{pill_class}">'
            f"<span><strong>{icon}</strong>&nbsp; {readable}</span>"
            f'<span class="id-badge">{raw_id}</span>'
            f"</div>",
            unsafe_allow_html=True,
        )


# -------------------------------------------------
# 4. Initialize diagnostic session
# -------------------------------------------------

if "diagnostic_session" not in st.session_state:
    session = DiagnosticSession()

    try:
        session.start()
        st.session_state.diagnostic_session = session
        st.session_state.workflow_result = None

    except Exception as error:
        session.close()
        st.error(f"Could not start C++ Programming Error Advisor: {error}")
        st.stop()

if "problem_input" not in st.session_state:
    st.session_state.problem_input = ""

session = st.session_state.diagnostic_session


# -------------------------------------------------
# 5. Hero Banner & Pipeline Progress
# -------------------------------------------------

st.markdown(
    """
    <div class="hero-banner">
        <div class="hero-top-row">
            <span class="hero-pill">
                <span class="hero-dot"></span>
                Rule-Based C++ Expert System Studio
            </span>
            <span class="hero-stats-badge">100 Rules · 304 Assertions · C++ Basics &amp; OOP</span>
        </div>
        <h1 class="hero-title">⚡ C++ Programming Error Advisor</h1>
        <p class="hero-subtitle">
            Intelligent natural-language diagnostics for C++ syntax errors, operators, control flow loops,
            functions, arrays, pointers, and Object-Oriented Programming (OOP) — powered by NLP symptom
            extraction, Pydantic validation, and a 100-rule inference engine.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

active_step = get_active_step_index(st.session_state.workflow_result)
render_pipeline_stepper(active_step)


# -------------------------------------------------
# 6. Initial problem form
# -------------------------------------------------

if st.session_state.workflow_result is None:
    with st.container(border=True):
        st.markdown(
            """
            <div class="section-eyebrow">Stage 01 · Natural-Language Symptom Capture</div>
            <div class="section-heading">Describe Your C++ Error or Unexpected Output</div>
            <div class="section-subtext">
                Explain what happens when you compile or run your C++ program. You can type your problem in
                plain English, paste a compiler error, or click one of the quick sample scenarios below.
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.caption("✨ Quick-Load C++ Basics & OOP Scenarios (Click to autofill):")
        preset_cols = st.columns(4)
        for idx, sample in enumerate(SAMPLE_PROBLEMS):
            with preset_cols[idx]:
                if st.button(
                    sample["label"],
                    key=f"preset_{idx}",
                    use_container_width=True,
                    type="secondary",
                ):
                    st.session_state.problem_input = sample["text"]
                    st.rerun()

        with st.form("problem_form"):
            user_input = st.text_area(
                "C++ Problem Description / Compiler Error Message",
                placeholder=(
                    "Example: My C++ program fails to compile and shows a compiler error message "
                    "right after my class closing brace."
                ),
                height=150,
                key="problem_input",
            )

            submitted = st.form_submit_button(
                "🔍  Analyze C++ Problem & Run Diagnostic Engine",
                type="primary",
                use_container_width=True,
            )

        if submitted:
            if not user_input.strip():
                st.warning("Please describe your C++ programming problem first.")
            else:
                with st.spinner(
                    "Extracting C++ symptoms and evaluating knowledge base rules..."
                ):
                    result = session.analyze_problem(user_input)
                    st.session_state.workflow_result = process_result(result)
                st.rerun()

    with st.container(border=True):
        st.markdown(
            """
            <div class="section-eyebrow">Knowledge Base Architecture · 100 Rules</div>
            <div class="section-heading" style="font-size:1.1rem;">Supported C++ Fundamentals &amp; OOP Domains</div>
            <div class="domain-grid">
                <div class="domain-chip">
                    <span class="domain-chip-name">01 · Basic Syntax &amp; Headers</span>
                    <span class="domain-chip-count">14 Rules</span>
                </div>
                <div class="domain-chip">
                    <span class="domain-chip-name">02 · Variables &amp; Operators</span>
                    <span class="domain-chip-count">14 Rules</span>
                </div>
                <div class="domain-chip">
                    <span class="domain-chip-name">03 · Control Flow &amp; Loops</span>
                    <span class="domain-chip-count">14 Rules</span>
                </div>
                <div class="domain-chip">
                    <span class="domain-chip-name">04 · Functions &amp; Arrays</span>
                    <span class="domain-chip-count">16 Rules</span>
                </div>
                <div class="domain-chip">
                    <span class="domain-chip-name">05 · Strings, cin/cout &amp; Files</span>
                    <span class="domain-chip-count">10 Rules</span>
                </div>
                <div class="domain-chip">
                    <span class="domain-chip-name">06 · Pointers &amp; Dynamic Memory</span>
                    <span class="domain-chip-count">10 Rules</span>
                </div>
                <div class="domain-chip">
                    <span class="domain-chip-name">07 · Classes &amp; OOP Concepts</span>
                    <span class="domain-chip-count">22 Rules</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# -------------------------------------------------
# 7. Diagnostic workflow
# -------------------------------------------------

else:
    result = st.session_state.workflow_result
    status = result["status"]

    # ---------------------------------------------
    # A. Clarification
    # ---------------------------------------------

    if status == "clarification":
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="section-eyebrow">Stage 02 · Interactive Ambiguity Resolution</div>
                <div class="section-heading">A Little More Information Is Needed</div>
                <div class="section-subtext">
                    Your description matches multiple possible C++ symptoms. Answer the question below to help narrow down the issue.
                </div>
                <div class="query-callout">
                    💬 {html.escape(result["question"])}
                </div>
                """,
                unsafe_allow_html=True,
            )

            with st.form("clarification_form"):
                clarification = st.text_area(
                    "Your Clarification Details",
                    placeholder="Provide the compiler error message or describe what your C++ code is doing...",
                    height=120,
                )

                submitted = st.form_submit_button(
                    "➡️  Submit Clarification & Continue",
                    type="primary",
                    use_container_width=True,
                )

            if submitted:
                if not clarification.strip():
                    st.warning("Please provide a clarification before continuing.")
                else:
                    with st.spinner("Re-evaluating your problem with the new details..."):
                        next_result = session.answer_clarification(clarification)
                        st.session_state.workflow_result = process_result(next_result)
                    st.rerun()

    # ---------------------------------------------
    # B. Confirm uncertain symptoms
    # ---------------------------------------------

    elif status == "confirmation":
        with st.container(border=True):
            st.markdown(
                """
                <div class="section-eyebrow">Stage 02 · Human-in-the-Loop Grounding</div>
                <div class="section-heading">Verify Candidate C++ Symptoms</div>
                <div class="section-subtext">
                    The symptom extractor detected the following uncertain observations from your description.
                    Confirm whether each symptom applies before rule-based reasoning begins.
                </div>
                """,
                unsafe_allow_html=True,
            )

            with st.form("confirmation_form"):
                decisions = {}

                for idx, observation in enumerate(result["observations"]):
                    symptom_id = observation["symptom_id"]
                    polarity = observation["polarity"]
                    pol_class = "polarity-pos" if polarity == "positive" else "polarity-neg"
                    pol_label = f"Detected: {polarity.title()}"

                    with st.container(border=True):
                        st.markdown(
                            f"""
                            <div class="badge-row">
                                <span class="id-badge">{html.escape(symptom_id)}</span>
                                <span class="{pol_class}">{html.escape(pol_label)}</span>
                            </div>
                            <div style="font-size:1.12rem;font-weight:700;color:#f8fafc;">
                                {html.escape(format_label(symptom_id))}
                            </div>
                            <div class="evidence-quote">
                                <strong>Extracted Evidence:</strong> &ldquo;{html.escape(observation['evidence'])}&rdquo;
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )

                        answer = st.radio(
                            "Does this symptom apply to your C++ program?",
                            options=["Yes", "No"],
                            index=None,
                            horizontal=True,
                            key=f"confirm_{idx}_{symptom_id}",
                        )

                        decisions[symptom_id] = answer

                submitted = st.form_submit_button(
                    "✅  Confirm Symptoms & Run Rule Inference",
                    type="primary",
                    use_container_width=True,
                )

            if submitted:
                if any(answer is None for answer in decisions.values()):
                    st.warning("Please select Yes or No for every symptom above.")
                else:
                    decisions = {
                        symptom: answer == "Yes"
                        for symptom, answer in decisions.items()
                    }
                    next_result = session.confirm_pending_observations(decisions)
                    st.session_state.workflow_result = process_result(next_result)
                    st.rerun()

    # ---------------------------------------------
    # C. Inference engine follow-up questions
    # ---------------------------------------------

    elif status == "followup":
        question = result["question"]
        symptom_id = question["symptom_id"]

        with st.container(border=True):
            st.markdown(
                f"""
                <div class="section-eyebrow">Stage 03 · Rule-Based Interrogation</div>
                <div class="section-heading">Additional Diagnostic Question</div>
                <div class="section-subtext">
                    The inference engine found a promising rule match and needs one more fact to confirm or rule out a candidate C++ diagnosis.
                </div>
                <div class="badge-row">
                    <span class="id-badge">Querying Symptom: {html.escape(symptom_id)}</span>
                    <span class="polarity-pos">Backward-Chaining Check</span>
                </div>
                <div class="query-callout">
                    ❓ {html.escape(question["question"])}
                </div>
                """,
                unsafe_allow_html=True,
            )

            with st.form("followup_form"):
                answer = st.radio(
                    "Select your answer:",
                    options=["Yes", "No"],
                    index=None,
                    horizontal=True,
                    key=f"followup_{symptom_id}",
                )

                submitted = st.form_submit_button(
                    "⚡  Record Answer & Evaluate Rules",
                    type="primary",
                    use_container_width=True,
                )

            if submitted:
                if answer is None:
                    st.warning("Please select Yes or No.")
                else:
                    next_result = session.answer_followup(
                        symptom_id,
                        answer.lower(),
                    )
                    st.session_state.workflow_result = process_result(next_result)
                    st.rerun()

    # ---------------------------------------------
    # D. Final diagnoses
    # ---------------------------------------------

    elif status == "completed":
        diagnoses = result["diagnoses"]
        observed_list = result.get("observed_symptoms", [])
        denied_list = result.get("denied_symptoms", [])

        m_col1, m_col2, m_col3, m_col4 = st.columns(4)
        with m_col1:
            st.metric("Confirmed Diagnoses", len(diagnoses))
        with m_col2:
            top_match = f"{diagnoses[0]['match_percentage']}%" if diagnoses else "0%"
            st.metric("Top Rule Confidence", top_match)
        with m_col3:
            st.metric("Observed Symptoms", len(observed_list))
        with m_col4:
            st.metric("Denied Symptoms", len(denied_list))

        if not diagnoses:
            st.info("No confirmed diagnoses are available.")

        for index, diagnosis in enumerate(diagnoses, start=1):
            issue_id = diagnosis["issue"]
            issue_name = format_label(issue_id)
            match = diagnosis["match_percentage"]
            matched = diagnosis["matched_symptoms"]
            missing = diagnosis["missing_symptoms"]
            actions = diagnosis["recommended_actions"]

            with st.container(border=True):
                st.markdown(
                    f"""
                    <div class="diag-header-row">
                        <div>
                            <div class="badge-row">
                                <span class="diag-rank-pill">✓ Confirmed Diagnosis #{index}</span>
                                <span class="id-badge">rule: {html.escape(str(issue_id))}</span>
                            </div>
                            <div class="diag-title">{html.escape(issue_name)}</div>
                        </div>
                        <div class="diag-match-pill">{match}% KB Match</div>
                    </div>
                    <div class="diag-explanation">
                        <strong style="color:#2dd4bf;">Root Cause Analysis:</strong><br/>
                        {html.escape(diagnosis["explanation"])}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                progress = max(0.0, min(float(match) / 100.0, 1.0))
                st.progress(progress)

                st.write("")
                col1, col2 = st.columns(2)

                with col1:
                    st.markdown(
                        '<div class="section-eyebrow" style="color:#10b981;">Verified Evidence</div>'
                        '<div style="font-weight:700;margin-bottom:0.55rem;">Matched Rule Symptoms</div>',
                        unsafe_allow_html=True,
                    )
                    if matched:
                        render_symptom_pills(
                            matched,
                            pill_class="symptom-pill-matched",
                            icon="✓",
                        )
                    else:
                        st.caption("No matched symptoms.")

                with col2:
                    st.markdown(
                        '<div class="section-eyebrow" style="color:#f59e0b;">Rule Completeness</div>'
                        '<div style="font-weight:700;margin-bottom:0.55rem;">Missing Rule Symptoms</div>',
                        unsafe_allow_html=True,
                    )
                    if missing:
                        render_symptom_pills(
                            missing,
                            pill_class="symptom-pill-missing",
                            icon="•",
                        )
                    else:
                        st.markdown(
                            '<div class="symptom-pill-matched">'
                            "<span><strong>✓</strong>&nbsp; All required rule conditions satisfied (0 missing)</span>"
                            "</div>",
                            unsafe_allow_html=True,
                        )

                st.divider()

                st.markdown(
                    '<div class="section-eyebrow">Actionable Remediation Plan</div>'
                    '<div style="font-size:1.15rem;font-weight:700;margin-bottom:0.75rem;">'
                    "🛠️ Recommended C++ Fix &amp; Solution</div>",
                    unsafe_allow_html=True,
                )

                if actions:
                    steps_html = []
                    for action_index, action in enumerate(actions, start=1):
                        steps_html.append(
                            f'<div class="action-step-card">'
                            f'<div class="action-step-num">{action_index:02d}</div>'
                            f'<div class="action-step-text">{html.escape(str(action))}</div>'
                            f"</div>"
                        )
                    st.markdown("".join(steps_html), unsafe_allow_html=True)
                else:
                    st.caption("No recommended actions available.")

        with st.expander("📋  View Complete Session Symptom Audit (Observed & Denied Facts)"):
            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Observed Symptoms (`observed_symptoms`)**")
                if observed_list:
                    render_symptom_pills(
                        observed_list,
                        pill_class="symptom-pill-matched",
                        icon="✓",
                    )
                else:
                    st.caption("No observed symptoms recorded.")

            with col2:
                st.markdown("**Denied Symptoms (`denied_symptoms`)**")
                if denied_list:
                    render_symptom_pills(
                        denied_list,
                        pill_class="symptom-pill-denied",
                        icon="✗",
                    )
                else:
                    st.caption("No denied symptoms recorded.")

    # ---------------------------------------------
    # E. Other diagnostic outcomes
    # ---------------------------------------------

    elif status == "invalid_input":
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="section-eyebrow" style="color:#fb7185;">Input Validation · Rejected</div>
                <div class="section-heading">Invalid or Non-C++ Input Detected</div>
                <div class="query-callout" style="border-left-color:#f43f5e;">
                    🚫 {html.escape(result["message"])}
                </div>
                <div class="section-subtext" style="margin-bottom:0.2rem;">
                    <strong>Valid examples:</strong> Paste a C++ compiler/linker error (e.g., <em>expected ';' before '}}' token</em> or <em>cout was not declared</em>), or describe a C++ runtime bug (e.g., <em>My pointer is nullptr and crashes at runtime</em>).
                </div>
                """,
                unsafe_allow_html=True,
            )

    elif status == "unsupported":
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="section-eyebrow" style="color:#f59e0b;">Out of Knowledge Base Scope</div>
                <div class="section-heading">Issue Outside Current C++ Basics &amp; OOP Coverage</div>
                <div class="query-callout" style="border-left-color:#f59e0b;">
                    ⚠️ {html.escape(result["message"])}
                </div>
                """,
                unsafe_allow_html=True,
            )

    elif status in (
        "unclear",
        "no_observations",
        "no_confirmed_observations",
        "submission_failed",
        "clarification_limit",
        "no_diagnosis",
    ):
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="section-eyebrow">Diagnostic Session Result</div>
                <div class="section-heading">No Confirmed Diagnosis Reached</div>
                <div class="query-callout">
                    ℹ️ {html.escape(result["message"])}
                </div>
                <div class="section-subtext" style="margin-bottom:0.2rem;">
                    <strong>Tip:</strong> Try starting a new diagnosis and specify whether the problem happens
                    at <em>compile time</em>, <em>link time</em>, or <em>runtime</em>, along with the C++ topic involved (syntax, loop, function, array, pointer, or OOP class).
                </div>
                """,
                unsafe_allow_html=True,
            )

    elif status == "error":
        st.error(result["message"])

    else:
        st.error(f"Unexpected workflow status: {status}")

    # ---------------------------------------------
    # F. New diagnosis
    # ---------------------------------------------

    st.write("")
    if st.button(
        "🔄  Start a New C++ Diagnosis",
        type="primary",
        use_container_width=True,
    ):
        session.reset()
        st.session_state.workflow_result = None
        st.session_state.problem_input = ""
        st.rerun()


# -------------------------------------------------
# 8. Designer Sidebar
# -------------------------------------------------

with st.sidebar:
    st.markdown(
        """
        <div style="padding:0.4rem 0 0.85rem 0;">
            <div style="font-size:1.32rem;font-weight:800;color:#ffffff;letter-spacing:-0.02em;">
                ⚡ C++ Error Advisor
            </div>
            <div style="font-size:0.78rem;color:#5eead4;margin-top:0.18rem;font-weight:600;">
                C++ Fundamentals &amp; OOP Expert System
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    symptom_count = len(getattr(session, "available_symptoms", [])) or 100

    st.markdown(
        f"""
        <div class="sidebar-card">
            <div class="sidebar-card-title">Knowledge Base Telemetry</div>
            <div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.6rem;">
                <span class="hero-dot"></span>
                <span style="font-size:0.86rem;font-weight:700;color:#6ee7b7;">Inference Engine Online</span>
            </div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.45rem;margin-top:0.4rem;">
                <div style="background:rgba(17,29,40,0.78);padding:0.5rem 0.65rem;border-radius:9px;border:1px solid rgba(45,212,191,0.16);">
                    <div style="font-size:0.68rem;color:#94a3b8;font-weight:600;">RULES</div>
                    <div style="font-size:1.02rem;font-weight:700;color:#f8fafc;font-family:'JetBrains Mono',monospace;">100</div>
                </div>
                <div style="background:rgba(17,29,40,0.78);padding:0.5rem 0.65rem;border-radius:9px;border:1px solid rgba(45,212,191,0.16);">
                    <div style="font-size:0.68rem;color:#94a3b8;font-weight:600;">ASSERTIONS</div>
                    <div style="font-size:1.02rem;font-weight:700;color:#f8fafc;font-family:'JetBrains Mono',monospace;">304</div>
                </div>
            </div>
            <div style="background:rgba(17,29,40,0.78);padding:0.5rem 0.65rem;border-radius:9px;margin-top:0.45rem;border:1px solid rgba(45,212,191,0.16);display:flex;justify-content:space-between;align-items:center;">
                <span style="font-size:0.72rem;color:#94a3b8;font-weight:600;">TRACKED SYMPTOMS</span>
                <span style="font-size:0.9rem;font-weight:700;color:#2dd4bf;font-family:'JetBrains Mono',monospace;">{symptom_count}</span>
            </div>
        </div>

        <div class="sidebar-card">
            <div class="sidebar-card-title">System Architecture</div>
            <div class="arch-layer">
                <div class="arch-icon">✨</div>
                <div>
                    <div class="arch-name">Gemini NLP Layer</div>
                    <div class="arch-role">Natural-Language Extraction</div>
                </div>
            </div>
            <div class="arch-layer">
                <div class="arch-icon">🛡️</div>
                <div>
                    <div class="arch-name">Python + Pydantic</div>
                    <div class="arch-role">Evidence &amp; Schema Validation</div>
                </div>
            </div>
            <div class="arch-layer" style="margin-bottom:0;">
                <div class="arch-icon">⚙️</div>
                <div>
                    <div class="arch-name">Python Inference Engine</div>
                    <div class="arch-role">100-Rule Diagnostic Reasoning</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.workflow_result is not None:
        if st.button("🔄 Reset Current Session", use_container_width=True):
            session.reset()
            st.session_state.workflow_result = None
            st.session_state.problem_input = ""
            st.rerun()

    st.caption(
        "Combines natural-language symptom extraction with deterministic "
        "Python rule-based inference across 7 C++ Fundamentals & OOP domains."
    )
