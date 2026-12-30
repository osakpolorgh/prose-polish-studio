"""Prose Polish Studio - Polished Bright Streamlit AI Text Cleaner."""

from __future__ import annotations

import html
import re

import streamlit as st

from sanitizer import sanitize_text

st.set_page_config(
    page_title="Prose Polish Studio",
    page_icon="sparkles",
    layout="wide",
    initial_sidebar_state="expanded",
)

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
}
[data-testid="stDecoration"], #MainMenu, footer { display: none !important; }
.stApp { background-color: #f4f6fa; color: #0f172a; }
[data-testid="stSidebar"] {
  background-color: #ffffff;
  border-right: 1px solid rgba(15, 23, 42, 0.08);
}
.block-container {
  max-width: 1120px;
  padding-top: 2rem !important;
  padding-bottom: 3rem !important;
}
.hero-card {
  background: #ffffff;
  border: 1px solid rgba(15, 23, 42, 0.08);
  border-radius: 20px;
  padding: 24px 28px;
  margin-bottom: 20px;
  box-shadow: 0 10px 30px -14px rgba(15, 23, 42, 0.08);
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 14px;
}
.hero-title { margin: 0 0 6px; font-size: 1.85rem; font-weight: 700; letter-spacing: -0.03em; }
.hero-sub { margin: 0; color: #475569; font-size: 0.95rem; }
.teal-pill {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.78rem;
  font-weight: 600;
  color: #0f766e;
  background: rgba(13, 148, 136, 0.11);
  padding: 7px 14px;
  border-radius: 999px;
}
.diff-box {
  background: #ffffff;
  border: 1px solid rgba(15, 23, 42, 0.10);
  border-radius: 16px;
  padding: 18px 20px;
  min-height: 290px;
  white-space: pre-wrap;
  line-height: 1.72;
  font-size: 0.96rem;
}
.hit {
  background: rgba(225, 29, 72, 0.12);
  color: #be123c;
  text-decoration: line-through;
  padding: 1px 4px;
  border-radius: 5px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.88em;
}
.stat-grid {
  display: grid;
  grid-template-columns: repeat(6, 1fr);
  gap: 12px;
  margin-top: 18px;
}
@media (max-width: 820px) { .stat-grid { grid-template-columns: repeat(3, 1fr); } }
.stat-card {
  background: #ffffff;
  border: 1px solid rgba(15, 23, 42, 0.08);
  border-radius: 16px;
  padding: 14px 16px;
  box-shadow: 0 6px 20px -12px rgba(15, 23, 42, 0.08);
}
.stat-val {
  display: block;
  font-family: 'JetBrains Mono', monospace;
  font-size: 1.45rem;
  font-weight: 600;
  color: #0f172a;
}
.stat-val.accent { color: #0d9488; }
.stat-lbl { display: block; margin-top: 3px; font-size: 0.78rem; color: #64748b; font-weight: 500; }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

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


def highlight_artifacts(src: str, dashes: bool, slashes: bool, md: bool, quotes: bool) -> str:
    if not src.strip():
        return '<span style="color:#94a3b8;">Paste an AI draft on the left to inspect highlighted formatting clutter here.</span>'
    out = html.escape(src)
    if md:
        out = re.sub(r"(^|\n)(#{1,6}\s+)", r'\1<span class="hit">\2</span>', out)
        out = re.sub(r"(\*{1,3}|__|`|^\s*---+\s*$)", r'<span class="hit">\1</span>', out, flags=re.MULTILINE)
    if slashes:
        out = re.sub(r"(\\+)", r'<span class="hit">\1</span>', out)
    if dashes:
        out = re.sub(r"([—–]| --+ )", r'<span class="hit">\1</span>', out)
    if quotes:
        out = re.sub(r"([“”‘’])", r'<span class="hit">\1</span>', out)
    return out


with st.sidebar:
    st.subheader("Cleaning Rules")
    strip_dashes = st.toggle("Em & en dashes", value=True)
    strip_backslashes = st.toggle("Stray backslashes", value=True)
    strip_markdown = st.toggle("Markdown symbols", value=True)
    fix_quotes = st.toggle("Curly quotes", value=True)
    strip_hidden = st.toggle("Hidden unicode chars", value=True)
    st.divider()
    if st.button("Load Sample AI Draft", type="primary", use_container_width=True):
        st.session_state.draft_input = SAMPLE_DRAFT
        st.rerun()
    if st.button("Clear Text", use_container_width=True):
        st.session_state.draft_input = ""
        st.rerun()
    st.divider()
    st.markdown(
        "**Student:** Emmanuel Isibor Osakpolor  \n"
        "**Course:** Financial Technology (CSC 331)  \n"
        "**Matric No:** `24AG034849`"
    )

st.markdown(
    """
    <div class="hero-card">
      <div>
        <h1 class="hero-title">Prose Polish Studio</h1>
        <p class="hero-sub">Paste any AI-generated draft to strip dashes, backslashes, markdown symbols, and curly quotes while preserving meaning.</p>
      </div>
      <div style="font-family:'JetBrains Mono',monospace; font-size:0.74rem; font-weight:600; color:#0f766e; background:rgba(13,148,136,0.10); border:1px solid rgba(13,148,136,0.20); padding:7px 13px; border-radius:12px; text-align:right; line-height:1.45;">
        Emmanuel Isibor Osakpolor<br/>Financial Technology · 24AG034849
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns(2, gap="large")
with left:
    st.markdown("**1. Original AI Draft**")
    raw_text = st.text_area(
        "Paste AI-generated text",
        key="draft_input",
        height=310,
        label_visibility="collapsed",
        placeholder="Paste text from ChatGPT, Claude, or Gemini — or click 'Load Sample AI Draft' in the sidebar...",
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
    tab_clean, tab_diff = st.tabs(["2. Cleaned Prose", "Inspect Removed Clutter"])
    with tab_clean:
        st.text_area(
            "Cleaned output",
            value=result["cleaned"],
            height=268,
            label_visibility="collapsed",
            placeholder="Cleaned text appears automatically here...",
        )
        if result["cleaned"]:
            st.download_button(
                "Download Cleaned .txt",
                data=result["cleaned"],
                file_name="cleaned_prose.txt",
                mime="text/plain",
                use_container_width=True,
            )
    with tab_diff:
        diff_html = highlight_artifacts(raw_text, strip_dashes, strip_backslashes, strip_markdown, fix_quotes)
        st.markdown(f'<div class="diff-box">{diff_html}</div>', unsafe_allow_html=True)

st.markdown(
    f"""
    <div class="stat-grid">
      <div class="stat-card"><span class="stat-val accent">{result['total']}</span><span class="stat-lbl">Total Removed</span></div>
      <div class="stat-card"><span class="stat-val">{result['dashes']}</span><span class="stat-lbl">Dashes</span></div>
      <div class="stat-card"><span class="stat-val">{result['backslashes']}</span><span class="stat-lbl">Backslashes</span></div>
      <div class="stat-card"><span class="stat-val">{result['markdown']}</span><span class="stat-lbl">Markdown</span></div>
      <div class="stat-card"><span class="stat-val">{result['quotes']}</span><span class="stat-lbl">Curly Quotes</span></div>
      <div class="stat-card"><span class="stat-val accent">{result['retention_pct']:.0f}%</span><span class="stat-lbl">Meaning Kept</span></div>
    </div>
    """,
    unsafe_allow_html=True,
)
