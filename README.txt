╔══════════════════════════════════════════════════════════════════════════════╗
║   IQRA University – Examination Date Sheet Search Portal                    ║
║   README.txt                                                               ║
╚══════════════════════════════════════════════════════════════════════════════╝

VERSION:   1.0
TESTED ON: FinalDatesheet workbook (1,489 rows · 8 exam days · 20 programs ·
           6 departments)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. WHAT THIS SYSTEM DOES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Upload the examination date sheet workbook and instantly:

  ✅ Search exams by course code, course title, section, batch or instructor
  ✅ Filter by Program, Department, Exam Day, and Time Slot
  ✅ See live summary stats (results, courses, exam days, programs)
  ✅ View results sorted chronologically across all exam days
  ✅ Consolidates room-split rows into one row per section (rooms joined)
  ✅ Download filtered results as a CSV report

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
2. FOLDER STRUCTURE  (ONLY 4 FILES NEEDED)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  datesheet_portal/
  ├── app.py                              ← Streamlit frontend (logo embedded)
  ├── Examination_DateSheet_Portal.ipynb  ← Google Colab notebook
  ├── requirements.txt                    ← Python dependencies
  └── README.txt                          ← This file

  The university logo is embedded inside app.py as base64, so no separate
  image file is required. The date sheet .xlsx is uploaded at run time.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
3. DEPENDENCIES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  pandas   >= 2.0.0     # Data handling
  openpyxl >= 3.1.0     # Excel (.xlsx) parsing
  streamlit>= 1.32.0    # Web dashboard (not needed for the Colab notebook)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
4. GOOGLE COLAB (RECOMMENDED – ZERO SETUP)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Step 1: Open Google Colab → https://colab.research.google.com
  Step 2: File → Upload notebook → Examination_DateSheet_Portal.ipynb
  Step 3: Runtime → Run all
  Step 4: When prompted, upload your date sheet .xlsx
  Step 5: Browse, search, filter, and download a CSV — all inline

  No installation needed on your machine.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
5. STREAMLIT APP (LOCAL OR CLOUD)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  LOCAL INSTALLATION:
  -------------------
  pip install -r requirements.txt
  streamlit run app.py

  Then open http://localhost:8501 in your browser and upload the date sheet.

  STREAMLIT CLOUD DEPLOYMENT (browser only):
  ------------------------------------------
  1. Push these 4 files to a GitHub repository
  2. Go to https://share.streamlit.io
  3. Click "New app" → select your repo → set "Main file path" to app.py
  4. Click Deploy
  5. Open the live link and upload the date sheet .xlsx

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
6. WORKBOOK REQUIREMENTS (TEMPLATE COMPATIBILITY)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  The workbook must have a sheet whose name contains "Datesheet"
  (e.g. "FinalDatesheet"). If not found, the first sheet is used.

  Required columns:
    • Day            (e.g. "Tuesday 30 June")
    • Time           (e.g. "08:30 - 11:00")
    • CourseCode     (e.g. "CMC252")
    • CourseTitle
    • SectionCode
    • Program        (e.g. CS, SE, AI, BBA ...)
    • Department
    • RoomsAllocated

  Optional columns (auto-used if present):
    • SLOT           (e.g. "D2T1") – used for chronological ordering
    • Batch
    • Instructor

  Rows for the same section split across multiple rooms are merged into a
  single row, with the room allocations joined by " | ".

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
7. TROUBLESHOOTING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Error: "missing required columns"
  → Your sheet does not have the columns listed in section 6. Check the
    spelling of the header row exactly (CourseCode, SectionCode, etc.).

  No exam days listed / wrong order
  → Add a SLOT column (D1T1 ... D8T3) for correct chronological sorting.

  Logo not showing
  → app.py shows a warning and continues with the title only. The rest of
    the portal still works.

  "streamlit: command not found"
  → Use:  python -m streamlit run app.py

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
8. NOTE ON DATA PRIVACY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  The date sheet is uploaded at run time and is NOT bundled in the repo, so
  publishing these 4 files to a public GitHub repo does not expose the data.
  A deployed Streamlit app, however, lets anyone with the link upload and
  view a sheet — share the link accordingly.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CONTACT / SUPPORT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Developed by: Abdul Baqi Malik
  Department:   Computer Science
  IQRA University Chak Shahzad Campus, Islamabad
