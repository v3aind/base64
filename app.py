import base64
import os
import streamlit as st

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Base64 Image Decoder",
    page_icon="🖼️",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #0f1117;
    color: #e8e8e8;
}

h1, h2, h3 {
    font-family: 'DM Mono', monospace;
    color: #f0f0f0;
}

.step-label {
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    letter-spacing: 2px;
    color: #5b9cf6;
    text-transform: uppercase;
    margin-bottom: 6px;
    margin-top: 20px;
}

.success-box {
    background: #0d2b1f;
    border: 1px solid #1a6641;
    border-radius: 10px;
    padding: 18px 22px;
    color: #4ade80;
    font-family: 'DM Mono', monospace;
    font-size: 14px;
    margin-top: 16px;
}

.error-box {
    background: #2b0d0d;
    border: 1px solid #6b1a1a;
    border-radius: 10px;
    padding: 14px 18px;
    color: #f87171;
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    margin-top: 10px;
}

.info-box {
    background: #0d1f2b;
    border: 1px solid #1a4a6b;
    border-radius: 10px;
    padding: 14px 18px;
    color: #60a5fa;
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    margin-bottom: 14px;
}

.stTextInput > div > div > input,
.stSelectbox > div > div {
    background-color: #12151f !important;
    border: 1px solid #2a2d3a !important;
    color: #e8e8e8 !important;
    border-radius: 8px !important;
    font-family: 'DM Mono', monospace !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: #1a1d27;
    border: 1.5px dashed #2a2d3a;
    border-radius: 10px;
    padding: 10px;
}

.stButton > button {
    background: #5b9cf6;
    color: #0f1117;
    font-family: 'DM Mono', monospace;
    font-weight: 500;
    font-size: 14px;
    letter-spacing: 1px;
    border: none;
    border-radius: 8px;
    padding: 10px 28px;
    width: 100%;
    transition: background 0.2s;
}
.stButton > button:hover {
    background: #3b82f6;
    color: #fff;
}

hr { border-color: #2a2d3a; margin: 24px 0; }
#MainMenu, footer, header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("## 🖼️ Base64 → Image Decoder")
st.markdown(
    "<div style='color:#888;font-size:14px;margin-bottom:28px;'>"
    "Upload a Base64 text file and decode it into a downloadable image."
    "</div>",
    unsafe_allow_html=True
)

# ── Step 1: Upload File ───────────────────────────────────────────────────────
st.markdown("<div class='step-label'>Step 1 — Upload Base64 File</div>", unsafe_allow_html=True)
uploaded_file = st.file_uploader(
    "Choose a .txt or .b64 file",
    type=["txt", "b64", "text"],
    help="The file should contain only the Base64 string (with or without data URI prefix).",
    label_visibility="collapsed",
)

# ── Step 2: Image Format ──────────────────────────────────────────────────────
st.markdown("<div class='step-label'>Step 2 — Image Format</div>", unsafe_allow_html=True)
formats = ["png", "jpg", "jpeg", "webp", "gif", "bmp", "tiff"]
col1, col2 = st.columns([2, 1])
with col1:
    image_format = st.selectbox("Format", formats, index=0, label_visibility="collapsed")
with col2:
    custom_format = st.text_input("Custom format", placeholder="e.g. ico", label_visibility="collapsed")

if custom_format.strip():
    image_format = custom_format.strip().lower()

# ── Step 3: Output Filename ───────────────────────────────────────────────────
st.markdown("<div class='step-label'>Step 3 — Output Filename</div>", unsafe_allow_html=True)
output_name = st.text_input(
    "Filename (no extension)",
    placeholder="output",
    label_visibility="collapsed",
)
final_name = (output_name.strip() or "output") + f".{image_format}"
st.markdown(f"<div class='info-box'>📄 Output file will be: <b>{final_name}</b></div>", unsafe_allow_html=True)

# ── Decode Button ─────────────────────────────────────────────────────────────
st.markdown("<hr>", unsafe_allow_html=True)
decode_clicked = st.button("🔓 Decode Image")

if decode_clicked:
    # Validate upload
    if uploaded_file is None:
        st.markdown("<div class='error-box'>❌ Please upload a Base64 text file first.</div>", unsafe_allow_html=True)
        st.stop()

    # Read uploaded file
    try:
        raw = uploaded_file.read().decode("utf-8").strip()
    except Exception as e:
        st.markdown(f"<div class='error-box'>❌ Could not read file: {e}</div>", unsafe_allow_html=True)
        st.stop()

    if not raw:
        st.markdown("<div class='error-box'>❌ File is empty.</div>", unsafe_allow_html=True)
        st.stop()

    # Strip data URI prefix if present
    stripped = False
    if raw.startswith("data:"):
        try:
            raw = raw.split(",", 1)[1]
            stripped = True
        except IndexError:
            st.markdown("<div class='error-box'>❌ Invalid data URI format.</div>", unsafe_allow_html=True)
            st.stop()

    # Decode Base64
    try:
        image_data = base64.b64decode(raw)
    except Exception as e:
        st.markdown(f"<div class='error-box'>❌ Base64 decode failed: {e}</div>", unsafe_allow_html=True)
        st.stop()

    # ── Success ───────────────────────────────────────────────────────────────
    notes = "· Data URI prefix was stripped automatically" if stripped else ""
    st.markdown(f"""
    <div class='success-box'>
        ✅ Decoded successfully!<br><br>
        📄 File: <b>{final_name}</b><br>
        📦 Size: {len(image_data):,} bytes<br>
        {"<br>" + notes if notes else ""}
    </div>
    """, unsafe_allow_html=True)

    # Preview
    preview_formats = ["png", "jpg", "jpeg", "webp", "gif", "bmp"]
    if image_format.lower() in preview_formats:
        try:
            st.markdown("<br>**Preview:**", unsafe_allow_html=True)
            st.image(image_data, use_column_width=True)
        except Exception:
            st.markdown("<div class='info-box'>⚠️ Preview not available for this file.</div>", unsafe_allow_html=True)

    # Download
    st.download_button(
        label="⬇️ Download Image",
        data=image_data,
        file_name=final_name,
        mime=f"image/{image_format}",
        use_container_width=True,
    )
