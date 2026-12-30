"""Prose Polish Studio - Clean Bright Streamlit AI Text Cleaner."""

from __future__ import annotations

import streamlit as st

from sanitizer import sanitize_text

st.set_page_config(
    page_title="Prose Polish Studio",
    page_icon="sparkles",
    layout="wide",
)

SAMPLE_DRAFT = (
    "### Study Summary\n"
    "**Artificial Intelligence** — when applied practically — helps solve real-world problems\\! "
    "Many generated drafts include **bold markers**, stray \\\\ backslashes, double -- hyphens, "
    "and “curly quotes” that make writing look robotic.\n"
    "---\n"
    "Use `Prose Polish Studio` to strip every formatting artifact while keeping the exact meaning."
)

if "draft_input" not in st.session_state:
    st.session_state.draft_input = ""

st.title("Prose Polish Studio")
st.caption("Remove em dashes, stray backslashes, markdown symbols, curly quotes, and hidden characters from AI-generated text while keeping the meaning intact.")

with st.sidebar:
    st.subheader("Cleaning Rules")
    strip_dashes = st.checkbox("Em & en dashes", value=True)
    strip_backslashes = st.checkbox("Stray backslashes", value=True)
    strip_markdown = st.checkbox("Markdown symbols", value=True)
    fix_quotes = st.checkbox("Curly quotes", value=True)
    strip_hidden = st.checkbox("Hidden unicode chars", value=True)
    st.divider()
    if st.button("Load Sample AI Draft", use_container_width=True):
        st.session_state.draft_input = SAMPLE_DRAFT
        st.rerun()
    if st.button("Clear Text", use_container_width=True):
        st.session_state.draft_input = ""
        st.rerun()

left, right = st.columns(2, gap="large")
with left:
    st.subheader("1. Original AI Draft")
    raw_text = st.text_area(
        "Paste AI-generated text here",
        key="draft_input",
        height=300,
        label_visibility="collapsed",
        placeholder="Paste text from ChatGPT, Claude, or Gemini (or click Load Sample AI Draft in the sidebar)...",
    )

result = sanitize_text(
    raw_text,
    strip_dashes=strip_dashes,
    strip_backslashes=strip_backslashes,
    strip_markdown=strip_markdown,
    fix_quotes=fix_quotes,
    strip_hidden=strip_hidden,
)

with right:
    st.subheader("2. Cleaned Prose")
    st.text_area(
        "Cleaned output",
        value=result["cleaned"],
        height=300,
        label_visibility="collapsed",
        placeholder="Cleaned text updates automatically here...",
    )
    if result["cleaned"]:
        st.download_button(
            "Download Cleaned .txt",
            data=result["cleaned"],
            file_name="cleaned_prose.txt",
            mime="text/plain",
            use_container_width=True,
        )

st.divider()
c1, c2, c3, c4, c5, c6 = st.columns(6)
c1.metric("Total Removed", result["total"])
c2.metric("Dashes", result["dashes"])
c3.metric("Backslashes", result["backslashes"])
c4.metric("Markdown", result["markdown"])
c5.metric("Curly Quotes", result["quotes"])
c6.metric("Meaning Retained", f"{result['retention_pct']:.0f}%")
