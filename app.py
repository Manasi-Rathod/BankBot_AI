from pathlib import Path

import numpy as np
import streamlit as st

from src.chatbot import BankingChatbot
from src.doc_loader import load_docx
from src.retriever import retrieve_relevant_text


DOC_PATH = Path("data/Banking_Knowledge_Base.docx")
EMBEDDINGS_PATH = Path("data/kb_docx_embeddings.npy")

SAMPLE_QUESTIONS = [
    "What is KYC?",
    "What documents are required for opening a bank account?",
    "Explain NEFT step by step.",
    "What is a fixed deposit?",
    "Explain EMI with an example.",
    "What is the difference between debit card and credit card?",
]


st.set_page_config(page_title="BankBot AI", page_icon="🏦", layout="wide")

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(circle at top left, rgba(31, 118, 104, 0.12), transparent 34%),
            linear-gradient(180deg, #e8eef5 0%, #f5f8fb 48%, #eaf0f6 100%);
        color: #111827;
    }

    header[data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stDecoration"] {
        display: none;
    }

    .stApp > div:first-child {
        padding-top: 0;
    }

    .stApp,
    .stApp p,
    .stApp li,
    .stApp span,
    .stApp label,
    .stApp div {
        color: #111827;
    }

    .block-container {
        padding-top: 0.75rem;
        padding-bottom: 1.5rem;
        max-width: 1080px;
        margin: 0 auto;
    }

    .app-header {
        background: linear-gradient(135deg, #09263f 0%, #0f3d5e 64%, #1f7668 100%);
        border-radius: 8px;
        color: white;
        padding: 18px 24px;
        margin: 0 auto 20px auto;
        border: 1px solid rgba(255, 255, 255, 0.14);
        box-shadow: 0 12px 28px rgba(9, 38, 63, 0.18);
        text-align: center;
        max-width: 920px;
    }

    .app-header,
    .app-header div {
        color: white;
    }

    .app-title {
        font-size: 30px;
        font-weight: 800;
        line-height: 1.1;
        margin-bottom: 0;
    }

    .panel,
    .welcome-box,
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.82);
        border: 1px solid rgba(150, 169, 189, 0.58);
        border-radius: 20px;
        padding: 20px;
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        box-shadow:
            0 24px 58px rgba(9, 38, 63, 0.16),
            0 10px 22px rgba(15, 61, 94, 0.10),
            inset 0 1px 0 rgba(255, 255, 255, 0.72);
        transition: border-color 180ms ease, box-shadow 180ms ease, transform 180ms ease;
    }

    .panel {
        min-height: 340px;
        margin-bottom: 14px;
    }

    .answer-panel {
        max-height: 56vh;
        overflow-y: auto;
    }

    .panel-title {
        color: #09263f;
        font-size: 18px;
        font-weight: 800;
        margin-bottom: 12px;
    }

    .panel-caption {
        color: #4b5563;
        font-size: 14px;
        margin-bottom: 14px;
        line-height: 1.5;
    }

    .welcome-box {
        margin: 0;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        border: 2px solid rgba(15, 61, 94, 0.24);
        padding: 18px 20px 20px;
        outline: 1px solid rgba(255, 255, 255, 0.82);
        outline-offset: -4px;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(31, 118, 104, 0.50);
        box-shadow:
            0 28px 68px rgba(9, 38, 63, 0.18),
            0 12px 28px rgba(15, 61, 94, 0.12),
            inset 0 1px 0 rgba(255, 255, 255, 0.78);
    }

    div[data-testid="stVerticalBlockBorderWrapper"] div[data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px solid rgba(185, 199, 214, 0.66);
        border-radius: 18px;
        box-shadow:
            inset 0 1px 0 rgba(255, 255, 255, 0.86),
            0 8px 22px rgba(9, 38, 63, 0.05);
        padding: 0;
        background: rgba(251, 253, 255, 0.92);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        outline: 0;
        outline-offset: 0;
    }

    .ask-section-title {
        margin-top: 28px;
    }

    .welcome-box h3 {
        margin-top: 0;
        color: #111827;
    }

    .welcome-box p {
        color: #374151;
        margin-bottom: 0;
    }

    .stButton > button {
        width: 100%;
        border-radius: 8px;
        border: 1px solid #c8d3df;
        background: #ffffff;
        color: #111827;
        text-align: left;
        min-height: 42px;
        font-weight: 500;
        margin-bottom: 4px;
    }

    .stButton > button:hover {
        border-color: #1f7668;
        color: #09263f;
        background: #eef8f6;
    }

    div[data-testid="stFormSubmitButton"] button {
        background: #0f3d5e !important;
        color: #ffffff !important;
        border: 1px solid #0f3d5e !important;
        border-radius: 8px !important;
        min-height: 42px;
        font-weight: 700 !important;
        text-align: center !important;
    }

    div[data-testid="stFormSubmitButton"] button:hover {
        background: #1f7668 !important;
        color: #ffffff !important;
        border-color: #1f7668 !important;
    }

    div[data-testid="stFormSubmitButton"] button *,
    div[data-testid="stFormSubmitButton"] p {
        color: #ffffff !important;
    }

    [data-testid="stSidebar"] {
        background: #f9fbfd;
        border-right: 1px solid #d4dde8;
    }

    [data-testid="stSidebar"] * {
        color: #111827;
    }

    [data-testid="stChatMessage"] {
        background: #ffffff;
        border: 1px solid #d4dde8;
        border-radius: 8px;
        box-shadow: 0 6px 18px rgba(9, 38, 63, 0.06);
        margin-bottom: 12px;
    }

    [data-testid="stChatMessage"] * {
        color: #111827;
    }

    textarea,
    input {
        color: #111827 !important;
        background: #ffffff !important;
        border-color: #9fb0c3 !important;
    }

    textarea {
        min-height: 92px !important;
    }

    textarea::placeholder,
    input::placeholder {
        color: #6b7280 !important;
        opacity: 1 !important;
    }

    .stCodeBlock,
    code,
    pre {
        color: #111827 !important;
        background: #eef2f7 !important;
    }

    details,
    details * {
        color: #111827;
    }

    div[data-testid="stForm"] {
        border: 0;
        padding: 0;
        background: transparent;
    }

    div[data-testid="stForm"] textarea {
        border-radius: 18px !important;
        border: 1px solid rgba(159, 176, 195, 0.78) !important;
        box-shadow:
            0 12px 26px rgba(9, 38, 63, 0.08),
            inset 0 1px 0 rgba(255, 255, 255, 0.72);
        transition: border-color 180ms ease, box-shadow 180ms ease;
    }

    div[data-testid="stForm"] textarea:focus {
        border-color: rgba(31, 118, 104, 0.72) !important;
        box-shadow:
            0 14px 30px rgba(9, 38, 63, 0.10),
            0 0 0 3px rgba(31, 118, 104, 0.10),
            inset 0 1px 0 rgba(255, 255, 255, 0.78);
    }

    [data-testid="stVerticalBlock"] {
        gap: 0.75rem;
    }

    div[data-testid="stForm"] button {
        width: 100%;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="app-header">
        <div class="app-title">🏦 BankBot AI</div>
    </div>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def load_resources():
    texts = load_docx(DOC_PATH)
    embeddings = np.load(EMBEDDINGS_PATH)
    chatbot = BankingChatbot()
    return texts, embeddings, chatbot


if not DOC_PATH.exists() or not EMBEDDINGS_PATH.exists():
    st.error("Knowledge base or embeddings are missing. Run `python generate_doc.py` first.")
    st.stop()

texts, embeddings, chatbot = load_resources()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_query" not in st.session_state:
    st.session_state.pending_query = None

left_panel, middle_panel = st.columns([0.95, 2.05], gap="large")

with left_panel:
    st.markdown('<div class="panel-title">Basic Questions</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="panel-caption">Start with one of these common banking topics.</div>',
        unsafe_allow_html=True,
    )

    for index, sample in enumerate(SAMPLE_QUESTIONS):
        if st.button(sample, key=f"sample_{index}"):
            st.session_state.pending_query = sample
            st.rerun()

query = st.session_state.pending_query

with middle_panel:
    with st.container(border=True):
        st.markdown('<div class="panel-title">Answer</div>', unsafe_allow_html=True)

        answer_area = st.container(height=390, border=True)

        st.markdown(
            '<div class="panel-title ask-section-title">Ask Your Question</div>',
            unsafe_allow_html=True,
        )

        with st.form("question_form", clear_on_submit=True):
            typed_query = st.text_area(
                "Question",
                placeholder="Example: Explain NEFT step by step.",
                height=96,
                label_visibility="collapsed",
            )
            submit_col, spacer_col, clear_col = st.columns([1, 1.5, 1])
            submitted = submit_col.form_submit_button("Ask BankBot")
            clear_requested = clear_col.form_submit_button("Clear chat")

    if clear_requested:
        st.session_state.messages = []
        st.session_state.pending_query = None
        query = None

    if submitted and typed_query.strip():
        query = typed_query.strip()

    if query:
        st.session_state.pending_query = None
        st.session_state.messages.append({"role": "user", "content": query})

        context = retrieve_relevant_text(query, texts, embeddings, top_k=4)

        with st.spinner("Searching the knowledge base and preparing an answer..."):
            response = chatbot.generate_response(query, context)

        st.session_state.messages.append({"role": "assistant", "content": response})

    with answer_area:
        if not st.session_state.messages:
            st.markdown(
                """
                <div class="welcome-box">
                    <h3>Welcome. What would you like to understand today?</h3>
                    <p>Ask any banking question to get a clear answer in simple steps.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
