import streamlit as st
from prompts import build_prompt
from rephraser import rephrase_caption
import streamlit.components.v1 as components
import html
import re

st.set_page_config(
    page_title="AI Content Rephraser",
    layout="centered"
)

st.title("AI Content Rephraser")
st.caption("Turn one caption into 5 premium content styles")

caption = st.text_area(
    "Enter your caption",
    height=120,
    placeholder="e.g. Consistency is more important than motivation if you want real success."
)


def extract_sections(text):
    patterns = {
        "🔥 Viral Version": r"\[VIRAL\](.*?)\[SHORT\]",
        "✂️ Short Version": r"\[SHORT\](.*?)\[EMOTIONAL\]",
        "❤️ Emotional Version": r"\[EMOTIONAL\](.*?)\[PROFESSIONAL\]",
        "💼 Professional Version": r"\[PROFESSIONAL\](.*?)\[INSPIRATIONAL\]",
        "✨ Inspirational Version": r"\[INSPIRATIONAL\](.*)"
    }

    results = {}

    for title, pattern in patterns.items():
        match = re.search(pattern, text, re.S)
        if match:
            results[title] = match.group(1).strip()

    return results


def render_card(title, content, idx):
    safe_text = html.escape(content)

    components.html(
        f"""
        <div style="
            background:#1e1e1e;
            border:1px solid #333;
            border-radius:12px;
            padding:16px;
            margin-bottom:24px;
            color:white;
            font-family: Arial;
        ">
            <h4 style="margin-bottom:10px;">{title}</h4>

            <pre id="copy_{idx}" style="
                white-space:pre-wrap;
                font-size:15px;
                line-height:1.6;
                margin:0;
            ">{safe_text}</pre>

            <button onclick="
                navigator.clipboard.writeText(
                    document.getElementById('copy_{idx}').innerText
                );
                this.innerText='Copied ✓';
            "
            style="
                margin-top:12px;
                padding:8px 14px;
                border-radius:8px;
                border:none;
                background:#4CAF50;
                color:white;
                cursor:pointer;
                font-size:14px;
            ">
                📋 Copy
            </button>
        </div>
        """,
        height=240
    )


if st.button("Generate Content"):
    if not caption.strip():
        st.warning("Please enter a caption.")
    else:
        with st.spinner("Generating premium content..."):
            prompt = build_prompt(caption)
            output = rephrase_caption(prompt)

        if output.startswith("❌"):
            st.error(output)
        else:
            sections = extract_sections(output)

            if len(sections) != 5:
                st.error("AI response format error. Please try again.")
            else:
                st.success("Content generated successfully")

                for i, (title, content) in enumerate(sections.items()):
                    render_card(title, content, i)
