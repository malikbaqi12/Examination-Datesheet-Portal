# ╔══════════════════════════════════════════════════════════════════════════════╗
# ║   IQRA University – Examination Date Sheet Search Portal                    ║
# ║   Streamlit App  |  app.py                                                  ║
# ║   Search exams by course, section, batch, program, day, instructor & room  ║
# ║   Created by Abdul Baqi Malik  |  Department of Computer Science            ║
# ╚══════════════════════════════════════════════════════════════════════════════╝

import io
import warnings

import pandas as pd
import streamlit as st

warnings.filterwarnings("ignore")

# ── Embedded Iqra University Chak Shahzad Campus logo (base64) ─────────────────
# Embedding the logo keeps the project to a single front-end file (no assets/).
LOGO_B64 = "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"

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Examination Date Sheet Portal | IQRA University",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Iqra University inspired palette (navy + white) ───────────────────────────
IU_NAVY = "#002B5C"
IU_BLUE = "#00509E"
IU_LIGHT = "#E8EEF6"
IU_ACCENT = "#C8A24B"

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
  .stApp {{ background-color: #FFFFFF; }}

  /* Header banner */
  .main-header {{
    background: linear-gradient(135deg, {IU_NAVY}, {IU_BLUE});
    color: white; border-radius: 12px; padding: 18px 26px; margin-bottom: 20px;
    border-bottom: 4px solid {IU_ACCENT};
    display: flex; align-items: center; gap: 22px;
  }}
  .main-header img {{
    height: 62px; background: #FFFFFF; padding: 6px 10px; border-radius: 8px;
  }}
  .main-header h1 {{ margin: 0 0 3px; font-size: 24px; font-weight: 800; }}
  .main-header p  {{ margin: 0; opacity: .9; font-size: 13px; }}
  .main-header .author {{ color: {IU_ACCENT}; font-weight: 700; font-size: 13px; margin-top: 5px; }}

  /* KPI cards */
  .kpi-card {{
    background: {IU_LIGHT}; border-radius: 10px; padding: 16px 12px;
    text-align: center; border-left: 5px solid {IU_BLUE};
  }}
  .kpi-label {{ font-size: 11px; font-weight: 700; color: #44607F; text-transform: uppercase; letter-spacing: .8px; }}
  .kpi-value {{ font-size: 30px; font-weight: 800; margin: 4px 0 2px; color: {IU_NAVY}; }}

  /* Section headers */
  .section-header {{
    background: {IU_LIGHT}; border-left: 4px solid {IU_BLUE};
    padding: 8px 14px; border-radius: 0 8px 8px 0;
    font-weight: 700; font-size: 15px; color: {IU_NAVY}; margin: 18px 0 10px;
  }}

  /* Sidebar */
  section[data-testid="stSidebar"] {{ background-color: {IU_NAVY}; }}
  section[data-testid="stSidebar"] * {{ color: #FFFFFF !important; }}
  section[data-testid="stSidebar"] .stMultiSelect div[data-baseweb="tag"] {{ background-color: {IU_BLUE} !important; }}

  /* Buttons */
  .stButton > button, .stDownloadButton > button {{
    background-color: {IU_BLUE}; color: #FFFFFF; border: none; border-radius: 8px;
    padding: 8px 20px; font-weight: 600;
  }}
  .stButton > button:hover, .stDownloadButton > button:hover {{ background-color: {IU_NAVY}; color:#FFFFFF; }}

  /* Tables */
  .stDataFrame thead tr th {{ background-color: {IU_NAVY} !important; color: #FFFFFF !important; font-weight: 700 !important; }}

  /* Footer */
  .iu-footer {{
    margin-top: 36px; padding: 20px; background-color: {IU_NAVY};
    border-radius: 12px; border-top: 4px solid {IU_ACCENT}; text-align: center;
  }}
  .iu-footer p {{ color: #FFFFFF; margin: 2px 0; font-size: 14px; }}
  .iu-footer .name {{ font-weight: 700; font-size: 15px; color: {IU_ACCENT}; }}
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# DATA LOADING & CLEANING
# ══════════════════════════════════════════════════════════════════════════════
REQUIRED_COLS = [
    "Day", "Time", "CourseCode", "CourseTitle",
    "SectionCode", "Program", "Department", "RoomsAllocated",
]


@st.cache_data(show_spinner="Reading examination date sheet …")
def load_datesheet(file_bytes: bytes):
    """Read, clean and consolidate an exam date sheet workbook."""
    xls = pd.ExcelFile(io.BytesIO(file_bytes))

    # Prefer a sheet whose name contains "datesheet"; else use the first sheet.
    sheet = next(
        (s for s in xls.sheet_names if "datesheet" in s.lower().replace(" ", "")),
        xls.sheet_names[0],
    )
    df = pd.read_excel(xls, sheet_name=sheet, dtype=str)

    missing = [c for c in REQUIRED_COLS if c not in df.columns]
    if missing:
        raise ValueError(
            "The workbook is missing required columns: "
            + ", ".join(missing)
            + f".  Found columns: {', '.join(df.columns)}"
        )

    # Clean text
    for col in df.columns:
        df[col] = df[col].astype(str).str.strip().replace({"nan": "", "None": ""})

    if "Batch" in df.columns:
        df["Batch"] = df["Batch"].replace("", "—")
    else:
        df["Batch"] = "—"
    if "Instructor" in df.columns:
        df["Instructor"] = df["Instructor"].replace("", "TBA")
    else:
        df["Instructor"] = "TBA"
    if "SLOT" not in df.columns:
        df["SLOT"] = ""

    # Consolidate room-split duplicates: one row per section per exam sitting
    group_keys = [
        "SLOT", "Day", "Time", "CourseCode", "CourseTitle",
        "SectionCode", "Batch", "Program", "Department", "Instructor",
    ]
    group_keys = [k for k in group_keys if k in df.columns]

    def join_rooms(series: pd.Series) -> str:
        rooms = [r for r in dict.fromkeys(series) if r]  # unique, order-preserving
        return " | ".join(rooms)

    df = (
        df.groupby(group_keys, dropna=False, as_index=False)
          .agg(RoomsAllocated=("RoomsAllocated", join_rooms))
    )

    sort_cols = [c for c in ["SLOT", "CourseCode", "SectionCode"] if c in df.columns]
    df = df.sort_values(sort_cols).reset_index(drop=True)
    return df, sheet


def render_header():
    logo_html = (
        f'<img src="data:image/png;base64,{LOGO_B64}" alt="IU logo"/>'
        if LOGO_B64 and not LOGO_B64.startswith("__") else ""
    )
    st.markdown(f"""
    <div class="main-header">
      {logo_html}
      <div>
        <h1>Examination Date Sheet Search Portal</h1>
        <p>Iqra University &mdash; Chak Shahzad Campus, Islamabad</p>
        <p class="author">Created by Abdul Baqi Malik</p>
      </div>
    </div>
    """, unsafe_allow_html=True)
    if not LOGO_B64 or LOGO_B64.startswith("__"):
        st.warning("⚠️ Logo image is missing — displaying title only.")


def render_footer():
    st.markdown("""
    <div class="iu-footer">
      <p class="name">Developed by Abdul Baqi Malik</p>
      <p>Department of Computer Science</p>
      <p>Iqra University, Chak Shahzad Campus, Islamabad</p>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR – Upload
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    if LOGO_B64 and not LOGO_B64.startswith("__"):
        st.markdown(
            f'<div style="background:#fff;padding:8px;border-radius:8px;text-align:center;">'
            f'<img src="data:image/png;base64,{LOGO_B64}" style="width:150px;"/></div>',
            unsafe_allow_html=True,
        )
    st.markdown("## 🎓 Date Sheet Portal")
    st.markdown("---")

    uploaded = st.file_uploader(
        "📂 Upload Date Sheet (.xlsx)",
        type=["xlsx"],
        help="Upload the examination date sheet workbook (sheet name contains 'Datesheet').",
    )

# ══════════════════════════════════════════════════════════════════════════════
# LANDING PAGE (no file yet)
# ══════════════════════════════════════════════════════════════════════════════
if uploaded is None:
    render_header()
    c1, c2, c3 = st.columns(3)
    with c1:
        st.info("**🔎 What it does**\n\nSearch the exam date sheet by course code, title, "
                "section, batch, program, department, instructor, day, and time slot.")
    with c2:
        st.success("**⚡ Instant results**\n\nLive filters and a free-text search return "
                    "matching exams sorted chronologically across all exam days.")
    with c3:
        st.warning("**📥 Export**\n\nDownload your filtered results as a CSV file for "
                   "printing or record-keeping.")

    st.markdown('<div class="section-header">📋 How to use</div>', unsafe_allow_html=True)
    st.markdown(
        "1. Click **Upload Date Sheet (.xlsx)** in the sidebar.\n"
        "2. Use the **search box** or **sidebar filters** to narrow down exams.\n"
        "3. **Download** the results as CSV.\n\n"
        "_The workbook should contain a sheet named like **FinalDatesheet** with columns: "
        "Day, Time, CourseCode, CourseTitle, SectionCode, Program, Department, "
        "Instructor, RoomsAllocated._"
    )
    render_footer()
    st.stop()

# ══════════════════════════════════════════════════════════════════════════════
# LOAD DATA
# ══════════════════════════════════════════════════════════════════════════════
try:
    df, sheet_used = load_datesheet(uploaded.read())
except Exception as e:  # noqa: BLE001
    render_header()
    st.error(f"❌ Could not read the date sheet: {e}")
    render_footer()
    st.stop()

# ── Sidebar filters (built from the loaded data) ──────────────────────────────
with st.sidebar:
    st.markdown("### 🔎 Filter Exams")

    day_order = (
        df[["SLOT", "Day"]].drop_duplicates().sort_values("SLOT")["Day"].drop_duplicates().tolist()
        if "SLOT" in df.columns else sorted(df["Day"].unique())
    )
    sel_programs = st.multiselect("Program", sorted(df["Program"].unique()))
    sel_departments = st.multiselect("Department", sorted(df["Department"].unique()))
    sel_days = st.multiselect("Exam Day", day_order)
    sel_times = st.multiselect("Time Slot", sorted(df["Time"].unique()))

    st.markdown("---")
    if st.button("♻️ Reset Filters", use_container_width=True):
        st.rerun()
    st.caption(f"Sheet loaded: {sheet_used}\nTotal exams (sections): {len(df)}")

# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════
render_header()

# Search bar
sc, bc = st.columns([6, 1])
with sc:
    query = st.text_input(
        "Search", label_visibility="collapsed",
        placeholder="Search by course code, title, section, batch or instructor "
                    "(e.g. CMC252, Algorithms, CS-FA-24, BUSHRA)",
    )
with bc:
    st.button("Search", use_container_width=True)

# Apply filters
result = df.copy()
if sel_programs:
    result = result[result["Program"].isin(sel_programs)]
if sel_departments:
    result = result[result["Department"].isin(sel_departments)]
if sel_days:
    result = result[result["Day"].isin(sel_days)]
if sel_times:
    result = result[result["Time"].isin(sel_times)]

if query:
    q = query.strip().lower()
    cols = [c for c in ["CourseCode", "CourseTitle", "SectionCode", "Batch", "Instructor"]
            if c in result.columns]
    mask = pd.Series(False, index=result.index)
    for col in cols:
        mask |= result[col].str.lower().str.contains(q, na=False, regex=False)
    result = result[mask]

# KPI cards
kpis = [
    ("Results", len(result)),
    ("Courses", result["CourseCode"].nunique()),
    ("Exam Days", result["Day"].nunique()),
    ("Programs", result["Program"].nunique()),
]
cols = st.columns(4)
for col, (label, val) in zip(cols, kpis):
    col.markdown(
        f'<div class="kpi-card"><div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{val}</div></div>',
        unsafe_allow_html=True,
    )

st.markdown("&nbsp;")

# Results table
if result.empty:
    st.info("No exams match your search and filters. Try broadening your criteria.")
else:
    rename = {
        "Day": "Exam Day / Date", "Time": "Time", "CourseCode": "Course Code",
        "CourseTitle": "Course Title", "SectionCode": "Section", "Batch": "Batch",
        "Program": "Program", "Department": "Dept", "Instructor": "Instructor",
        "RoomsAllocated": "Room(s)",
    }
    order = ["Exam Day / Date", "Time", "Course Code", "Course Title", "Section",
             "Batch", "Program", "Dept", "Instructor", "Room(s)"]
    display = result.rename(columns=rename)
    display = display[[c for c in order if c in display.columns]]

    st.markdown('<div class="section-header">📅 Matching Exams</div>', unsafe_allow_html=True)
    st.dataframe(display, use_container_width=True, hide_index=True, height=520)

    st.download_button(
        "⬇️ Download results as CSV",
        data=display.to_csv(index=False).encode("utf-8"),
        file_name="exam_datesheet_results.csv",
        mime="text/csv",
    )

render_footer()
