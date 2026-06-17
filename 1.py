import streamlit as st
from pathlib import Path
import os
import time

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="FileVault · File Manager",
    page_icon="🗂️",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
}

/* ── Background ── */
.stApp {
    background: #0d0f14;
    color: #e8eaf0;
}

/* ── Hide default Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── Hero banner ── */
.hero {
    background: linear-gradient(135deg, #151821 0%, #1a1f2e 60%, #141926 100%);
    border: 1px solid #2a2f42;
    border-radius: 16px;
    padding: 36px 40px 28px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 200px; height: 200px;
    background: radial-gradient(circle, rgba(99,102,241,0.18) 0%, transparent 70%);
    pointer-events: none;
}
.hero-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #6366f1;
    margin-bottom: 8px;
}
.hero-title {
    font-size: 36px;
    font-weight: 700;
    color: #f0f2ff;
    line-height: 1.15;
    margin-bottom: 6px;
}
.hero-sub {
    font-size: 14px;
    color: #6b7280;
    font-weight: 400;
}

/* ── Operation cards ── */
.op-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin-bottom: 28px;
}
.op-card {
    background: #151821;
    border: 1px solid #1f2535;
    border-radius: 10px;
    padding: 16px 12px;
    text-align: center;
    cursor: pointer;
    transition: all 0.2s;
}
.op-card:hover { border-color: #6366f1; }
.op-card .icon { font-size: 22px; margin-bottom: 6px; }
.op-card .label { font-size: 11px; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; color: #9ca3af; }

/* ── Panel ── */
.panel {
    background: #151821;
    border: 1px solid #1f2535;
    border-radius: 14px;
    padding: 28px 32px;
    margin-bottom: 20px;
}
.panel-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 20px;
    padding-bottom: 16px;
    border-bottom: 1px solid #1f2535;
}
.panel-icon {
    width: 38px; height: 38px;
    background: rgba(99,102,241,0.12);
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-size: 18px;
}
.panel-title { font-size: 18px; font-weight: 600; color: #e8eaf0; }

/* ── File list ── */
.file-item {
    display: flex;
    align-items: center;
    gap: 10px;
    background: #0d0f14;
    border: 1px solid #1a1f2e;
    border-radius: 8px;
    padding: 10px 14px;
    margin-bottom: 6px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    color: #9ca3af;
}
.file-dot { color: #6366f1; font-size: 8px; }

/* ── Toast messages ── */
.toast-success {
    background: rgba(16,185,129,0.1);
    border: 1px solid rgba(16,185,129,0.3);
    border-radius: 8px;
    padding: 12px 16px;
    color: #34d399;
    font-size: 13px;
    font-weight: 500;
    margin-top: 12px;
}
.toast-error {
    background: rgba(239,68,68,0.1);
    border: 1px solid rgba(239,68,68,0.3);
    border-radius: 8px;
    padding: 12px 16px;
    color: #f87171;
    font-size: 13px;
    font-weight: 500;
    margin-top: 12px;
}
.toast-info {
    background: rgba(99,102,241,0.1);
    border: 1px solid rgba(99,102,241,0.3);
    border-radius: 8px;
    padding: 12px 16px;
    color: #a5b4fc;
    font-size: 13px;
    margin-top: 12px;
}

/* ── Content preview ── */
.content-box {
    background: #0d0f14;
    border: 1px solid #1a1f2e;
    border-radius: 8px;
    padding: 16px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    color: #9ca3af;
    line-height: 1.7;
    white-space: pre-wrap;
    word-break: break-word;
    margin-top: 12px;
    max-height: 300px;
    overflow-y: auto;
}

/* ── Streamlit widget overrides ── */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div > div {
    background: #0d0f14 !important;
    border: 1px solid #2a2f42 !important;
    border-radius: 8px !important;
    color: #e8eaf0 !important;
    font-family: 'Space Grotesk', sans-serif !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 2px rgba(99,102,241,0.15) !important;
}
.stTextInput label, .stTextArea label, .stSelectbox label {
    color: #6b7280 !important;
    font-size: 12px !important;
    font-weight: 500 !important;
    letter-spacing: 0.5px !important;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #6366f1, #4f46e5) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    padding: 10px 22px !important;
    letter-spacing: 0.3px !important;
    transition: opacity 0.2s !important;
}
.stButton > button:hover { opacity: 0.88 !important; }

/* ── Radio ── */
.stRadio > div { gap: 8px !important; }
.stRadio > div > label {
    background: #0d0f14 !important;
    border: 1px solid #1f2535 !important;
    border-radius: 8px !important;
    padding: 10px 16px !important;
    color: #9ca3af !important;
    font-size: 13px !important;
    cursor: pointer !important;
    width: 100% !important;
}
.stRadio > div > label:has(input:checked) {
    border-color: #6366f1 !important;
    color: #a5b4fc !important;
    background: rgba(99,102,241,0.08) !important;
}

/* ── Divider ── */
.divider { height: 1px; background: #1f2535; margin: 20px 0; }

/* ── Stats bar ── */
.stats-bar {
    display: flex;
    gap: 20px;
    background: #0d0f14;
    border: 1px solid #1a1f2e;
    border-radius: 10px;
    padding: 14px 20px;
    margin-bottom: 20px;
}
.stat { text-align: center; flex: 1; }
.stat-num { font-size: 22px; font-weight: 700; color: #6366f1; }
.stat-lbl { font-size: 10px; text-transform: uppercase; letter-spacing: 1.5px; color: #4b5563; margin-top: 2px; }
</style>
""", unsafe_allow_html=True)

# ── Helper: list txt files in working dir ─────────────────────────────────────
def get_files():
    return sorted([f.name for f in Path(".").iterdir() if f.is_file() and not f.name.startswith(".")])

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-label">● FileVault</div>
  <div class="hero-title">File Manager</div>
  <div class="hero-sub">Create · Read · Update · Delete — all in one place</div>
</div>
""", unsafe_allow_html=True)

# ── Stats bar ─────────────────────────────────────────────────────────────────
files_now = get_files()
total_size = sum(Path(f).stat().st_size for f in files_now if Path(f).exists())
size_kb = round(total_size / 1024, 1)

st.markdown(f"""
<div class="stats-bar">
  <div class="stat"><div class="stat-num">{len(files_now)}</div><div class="stat-lbl">Files</div></div>
  <div class="stat"><div class="stat-num">{size_kb}</div><div class="stat-lbl">KB Total</div></div>
  <div class="stat"><div class="stat-num">4</div><div class="stat-lbl">Operations</div></div>
</div>
""", unsafe_allow_html=True)

# ── Operation selector ────────────────────────────────────────────────────────
operation = st.selectbox(
    "Choose an operation",
    ["📄  Create File", "👁️  Read File", "✏️  Update File", "🗑️  Delete File"],
    label_visibility="collapsed"
)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# CREATE
# ═══════════════════════════════════════════════════════════════════════════════
if operation == "📄  Create File":
    st.markdown("""
    <div class="panel-header">
      <div class="panel-icon">📄</div>
      <div class="panel-title">Create a New File</div>
    </div>""", unsafe_allow_html=True)

    file_name = st.text_input("File name", placeholder="e.g.  notes.txt")
    content   = st.text_area("File content", placeholder="Type what you want to write...", height=160)

    if st.button("Create File"):
        if not file_name.strip():
            st.markdown('<div class="toast-error">⚠️  Please enter a file name.</div>', unsafe_allow_html=True)
        else:
            fp = Path(file_name.strip())
            if fp.exists():
                st.markdown(f'<div class="toast-error">⚠️  A file named <b>{file_name}</b> already exists.</div>', unsafe_allow_html=True)
            else:
                fp.write_text(content)
                st.markdown(f'<div class="toast-success">✓  <b>{file_name}</b> created successfully.</div>', unsafe_allow_html=True)
                st.balloons()

# ═══════════════════════════════════════════════════════════════════════════════
# READ
# ═══════════════════════════════════════════════════════════════════════════════
elif operation == "👁️  Read File":
    st.markdown("""
    <div class="panel-header">
      <div class="panel-icon">👁️</div>
      <div class="panel-title">Read a File</div>
    </div>""", unsafe_allow_html=True)

    files = get_files()
    if not files:
        st.markdown('<div class="toast-info">ℹ️  No files found. Create one first.</div>', unsafe_allow_html=True)
    else:
        file_name = st.selectbox("Select file", files)
        if st.button("Read File"):
            fp = Path(file_name)
            if fp.exists():
                content = fp.read_text()
                size    = fp.stat().st_size
                mtime   = time.strftime('%Y-%m-%d %H:%M', time.localtime(fp.stat().st_mtime))
                st.markdown(f'<div class="toast-info">📂  <b>{file_name}</b> &nbsp;·&nbsp; {size} bytes &nbsp;·&nbsp; Last modified {mtime}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="content-box">{content if content.strip() else "(empty file)"}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="toast-error">⚠️  File not found.</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# UPDATE
# ═══════════════════════════════════════════════════════════════════════════════
elif operation == "✏️  Update File":
    st.markdown("""
    <div class="panel-header">
      <div class="panel-icon">✏️</div>
      <div class="panel-title">Update a File</div>
    </div>""", unsafe_allow_html=True)

    files = get_files()
    if not files:
        st.markdown('<div class="toast-info">ℹ️  No files found. Create one first.</div>', unsafe_allow_html=True)
    else:
        file_name = st.selectbox("Select file to update", files)
        action    = st.radio(
            "How would you like to update it?",
            ["Append content", "Overwrite content", "Rename file"],
            horizontal=True,
        )

        if action == "Append content":
            new_data = st.text_area("Content to append", height=120, placeholder="New lines to add at the end...")
            if st.button("Append"):
                if not new_data.strip():
                    st.markdown('<div class="toast-error">⚠️  Nothing to append.</div>', unsafe_allow_html=True)
                else:
                    with open(file_name, "a") as f:
                        f.write("\n" + new_data)
                    st.markdown(f'<div class="toast-success">✓  Content appended to <b>{file_name}</b>.</div>', unsafe_allow_html=True)

        elif action == "Overwrite content":
            existing = Path(file_name).read_text() if Path(file_name).exists() else ""
            new_data = st.text_area("New content (replaces everything)", value=existing, height=160)
            if st.button("Overwrite"):
                Path(file_name).write_text(new_data)
                st.markdown(f'<div class="toast-success">✓  <b>{file_name}</b> overwritten.</div>', unsafe_allow_html=True)

        elif action == "Rename file":
            new_name = st.text_input("New file name", placeholder="e.g.  renamed.txt")
            if st.button("Rename"):
                if not new_name.strip():
                    st.markdown('<div class="toast-error">⚠️  Please enter a new name.</div>', unsafe_allow_html=True)
                elif Path(new_name).exists():
                    st.markdown(f'<div class="toast-error">⚠️  <b>{new_name}</b> already exists.</div>', unsafe_allow_html=True)
                else:
                    Path(file_name).rename(new_name)
                    st.markdown(f'<div class="toast-success">✓  Renamed to <b>{new_name}</b>.</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# DELETE
# ═══════════════════════════════════════════════════════════════════════════════
elif operation == "🗑️  Delete File":
    st.markdown("""
    <div class="panel-header">
      <div class="panel-icon">🗑️</div>
      <div class="panel-title">Delete a File</div>
    </div>""", unsafe_allow_html=True)

    files = get_files()
    if not files:
        st.markdown('<div class="toast-info">ℹ️  No files to delete.</div>', unsafe_allow_html=True)
    else:
        file_name = st.selectbox("Select file to delete", files)
        st.markdown(f'<div class="toast-error" style="margin-top:0;margin-bottom:12px;">⚠️  This will permanently remove <b>{file_name}</b>.</div>', unsafe_allow_html=True)
        confirm = st.checkbox(f'Yes, I want to permanently delete "{file_name}"')
        if st.button("Delete File"):
            if not confirm:
                st.markdown('<div class="toast-error">⚠️  Check the confirmation box first.</div>', unsafe_allow_html=True)
            else:
                fp = Path(file_name)
                if fp.exists():
                    fp.unlink()
                    st.markdown(f'<div class="toast-success">✓  <b>{file_name}</b> deleted.</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="toast-error">⚠️  File not found.</div>', unsafe_allow_html=True)

# ── File browser ──────────────────────────────────────────────────────────────
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="panel-header" style="margin-bottom:12px;">
  <div class="panel-icon">🗂️</div>
  <div class="panel-title">Files in Current Directory</div>
</div>""", unsafe_allow_html=True)

all_files = get_files()
if all_files:
    for f in all_files:
        sz = Path(f).stat().st_size
        st.markdown(f'<div class="file-item"><span class="file-dot">●</span>{f}<span style="margin-left:auto;color:#374151;font-size:11px;">{sz} B</span></div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="toast-info">ℹ️  Directory is empty — create your first file above.</div>', unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;margin-top:40px;padding-top:20px;border-top:1px solid #1f2535;">
  <span style="font-family:'JetBrains Mono',monospace;font-size:11px;color:#374151;letter-spacing:2px;">
    FILEVAULT · BUILT WITH STREAMLIT · PYTHON CRUD
  </span>
</div>
""", unsafe_allow_html=True)