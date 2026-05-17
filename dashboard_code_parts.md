# Dashboard Code (Split into 3 Parts)

## Part 1: CSS (Styles)
```css
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: 'Outfit', sans-serif; background: #0f0f13; color: #e0e0e0; min-height: 100vh; }

    /* ── NAV ── */
    nav {
      display: flex; align-items: center; justify-content: space-between;
      padding: 16px 40px; background: #13131a;
      border-bottom: 1px solid rgba(255,255,255,.07);
      position: sticky; top: 0; z-index: 100;
    }
    .nav-logo {
      font-size: 1.6rem; font-weight: 800; letter-spacing: -.5px;
      background: linear-gradient(90deg, #00d2ff, #4CAF50);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
    }
    .nav-sub { color: #6b7280; font-size: .85rem; margin-top: 2px; }
    .nav-right { display: flex; align-items: center; gap: 14px; }
    .dot-online {
      display: flex; align-items: center; gap: 6px;
      color: #00E676; font-size: .8rem; font-weight: 600;
    }
    .dot-online::before {
      content: ''; display: block; width: 8px; height: 8px;
      background: #00E676; border-radius: 50%;
      box-shadow: 0 0 6px #00E676; animation: pulse 2s infinite;
    }
    @keyframes pulse { 0%,100%{box-shadow:0 0 6px #00E676} 50%{box-shadow:0 0 14px #00E676} }
    .signout-btn {
      padding: 8px 18px; border: 1px solid rgba(255,255,255,.12); border-radius: 8px;
      color: #9ca3af; background: transparent; font-family: 'Outfit', sans-serif;
      font-size: .85rem; font-weight: 600; cursor: pointer; transition: .2s;
    }
    .signout-btn:hover { border-color: #FF1744; color: #FF1744; }

    /* ── TABS ── */
    .tabs {
      display: flex; gap: 4px; padding: 20px 40px 0;
      background: #13131a; border-bottom: 1px solid rgba(255,255,255,.07);
    }
    .tab-btn {
      padding: 10px 22px; border: none; background: transparent;
      color: #6b7280; font-family: 'Outfit', sans-serif; font-size: .95rem;
      font-weight: 600; cursor: pointer; border-radius: 8px 8px 0 0;
      border-bottom: 2px solid transparent; transition: .2s; letter-spacing: .3px;
    }
    .tab-btn.active { color: #00d2ff; border-bottom-color: #00d2ff; background: rgba(0,210,255,.06); }
    .tab-btn:hover:not(.active) { color: #e0e0e0; background: rgba(255,255,255,.04); }

    /* ── TAB PANELS ── */
    .tab-panel { display: none; }
    .tab-panel.active { display: flex; min-height: calc(100vh - 120px); }

    /* ── SIDEBAR ── */
    .sidebar {
      width: 300px; min-width: 300px; background: #13131a;
      border-right: 1px solid rgba(255,255,255,.07);
      padding: 28px 22px; overflow-y: auto;
    }
    .sidebar-title { font-size: 1rem; font-weight: 700; color: #fff; margin-bottom: 4px; }
    .sidebar-sub   { font-size: .8rem; color: #6b7280; margin-bottom: 24px; }
    .form-label {
      display: flex; justify-content: space-between;
      font-size: .8rem; color: #9ca3af; margin-bottom: 7px;
    }
    .form-label span { color: #00d2ff; font-weight: 700; }
    .sidebar select,
    .sidebar input[type="number"] {
      width: 100%; padding: 10px 13px; background: #1c1c28;
      border: 1px solid rgba(255,255,255,.08); border-radius: 8px;
      color: #e0e0e0; font-family: 'Outfit', sans-serif; font-size: .92rem;
      margin-bottom: 18px; appearance: none; transition: border-color .2s;
    }
    .sidebar select:focus, .sidebar input[type="number"]:focus {
      outline: none; border-color: #00d2ff;
    }
    .sidebar input[type="range"] {
      -webkit-appearance: none; width: 100%; height: 4px;
      background: rgba(255,255,255,.1); border-radius: 2px;
      outline: none; cursor: pointer; margin-bottom: 18px;
    }
    .sidebar input[type="range"]::-webkit-slider-thumb {
      -webkit-appearance: none; width: 16px; height: 16px;
      background: #00d2ff; border-radius: 50%;
      box-shadow: 0 0 6px rgba(0,210,255,.5); cursor: pointer;
    }
    .divider { border: none; border-top: 1px solid rgba(255,255,255,.06); margin: 18px 0; }
    .action-btn {
      display: block; width: 100%; padding: 13px;
      background: linear-gradient(90deg, #00d2ff, #3a7bd5);
      border: none; border-radius: 10px; color: #fff;
      font-family: 'Outfit', sans-serif; font-size: .95rem;
      font-weight: 800; letter-spacing: 1px; cursor: pointer;
      box-shadow: 0 4px 18px rgba(0,210,255,.25);
      transition: transform .2s, box-shadow .2s, opacity .2s;
    }
    .action-btn:hover { transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,210,255,.38); }
    .action-btn:disabled { opacity: .6; cursor: not-allowed; transform: none; }

    /* ── MAIN CONTENT ── */
    .main { flex: 1; padding: 32px 36px; overflow-x: hidden; }
    .section-title {
      font-size: 1.25rem; font-weight: 700; color: #fff;
      padding-bottom: 12px; border-bottom: 1px solid rgba(255,255,255,.07); margin-bottom: 22px;
    }

    /* ── SINGLE PREDICT ── */
    .metric-row { display: flex; gap: 18px; margin-bottom: 24px; flex-wrap: wrap; }
    .metric-card {
      flex: 1; min-width: 160px; padding: 20px 22px;
      background: #16161e; border: 1px solid rgba(255,255,255,.07);
      border-radius: 14px; transition: transform .2s, border-color .2s;
    }
    .metric-card:hover { transform: translateY(-3px); border-color: rgba(255,255,255,.15); }
    .metric-label { font-size: .78rem; color: #6b7280; margin-bottom: 8px; }
    .metric-value { font-size: 2rem; font-weight: 800; color: #fff; }
    .status-box {
      padding: 32px 36px; background: #16161e;
      border: 1px solid rgba(255,255,255,.07); border-radius: 16px;
      text-align: center; margin-bottom: 28px;
    }
    .status-badge {
      display: inline-block; padding: 10px 26px; border-radius: 40px;
      font-size: 1.05rem; font-weight: 800; letter-spacing: .5px;
    }
    .badge-pass {
      background: rgba(0,230,118,.08); color: #00E676;
      border: 1px solid rgba(0,230,118,.25); box-shadow: 0 0 20px rgba(0,230,118,.08);
    }
    .badge-fail {
      background: rgba(255,23,68,.08); color: #FF1744;
      border: 1px solid rgba(255,23,68,.25); box-shadow: 0 0 20px rgba(255,23,68,.08);
    }
    .status-desc { color: #9ca3af; font-size: .95rem; margin-top: 12px; line-height: 1.55; }
    .suggestion-card {
      padding: 16px 18px; background: rgba(24,24,36,.8);
      border-left: 3px solid #00d2ff; border-radius: 8px;
      margin-bottom: 10px; font-size: .92rem; color: #d1d5db; line-height: 1.55;
    }
    .chart-row { display: flex; gap: 22px; flex-wrap: wrap; margin-top: 10px; }
    .chart-box {
      flex: 1; min-width: 280px; min-height: 370px;
      background: #16161e; border: 1px solid rgba(255,255,255,.07);
      border-radius: 14px; padding: 16px;
    }
    .chart-placeholder { color: #4b5563; font-size: .88rem; text-align: center; line-height: 1.6; padding-top: 150px; }
    #single-result-section { display: none; }

    /* ── BULK UPLOAD ── */
    .bulk-main { flex: 1; padding: 32px 36px; overflow-x: hidden; }

    .upload-zone {
      border: 2px dashed rgba(0,210,255,.3);
      border-radius: 16px; background: rgba(0,210,255,.03);
      padding: 48px 32px; text-align: center; cursor: pointer;
      transition: border-color .2s, background .2s; margin-bottom: 28px;
    }
    .upload-zone:hover, .upload-zone.drag-over {
      border-color: #00d2ff; background: rgba(0,210,255,.07);
    }
    .upload-icon { font-size: 3rem; margin-bottom: 12px; }
    .upload-title { font-size: 1.1rem; font-weight: 700; color: #fff; margin-bottom: 6px; }
    .upload-sub { font-size: .85rem; color: #6b7280; margin-bottom: 20px; }
    .upload-hint {
      font-size: .8rem; color: #4b5563; margin-top: 14px;
      background: rgba(255,255,255,.03); border-radius: 8px;
      padding: 10px 16px; display: inline-block;
    }
    .upload-hint code {
      background: rgba(255,255,255,.07); color: #9ca3af;
      padding: 1px 6px; border-radius: 4px; font-family: monospace; font-size: .85em;
    }
    #file-input { display: none; }
    .file-chosen {
      display: none; margin-top: 14px; align-items: center; gap: 10px;
      background: rgba(0,210,255,.08); border: 1px solid rgba(0,210,255,.2);
      border-radius: 8px; padding: 10px 16px; font-size: .9rem; color: #00d2ff;
    }
    .file-chosen.visible { display: flex; }
    .file-chosen button {
      margin-left: auto; background: none; border: none;
      color: #6b7280; cursor: pointer; font-size: 1.1rem; line-height: 1;
    }
    .file-chosen button:hover { color: #FF1744; }

    /* Bulk summary cards */
    .bulk-summary { display: flex; gap: 18px; flex-wrap: wrap; margin-bottom: 28px; }
    .bulk-card {
      flex: 1; min-width: 130px; padding: 18px 20px;
      background: #16161e; border: 1px solid rgba(255,255,255,.07);
      border-radius: 14px; text-align: center;
    }
    .bulk-card .blabel { font-size: .75rem; color: #6b7280; margin-bottom: 6px; }
    .bulk-card .bvalue { font-size: 1.9rem; font-weight: 800; }

    /* Results table */
    .table-wrapper {
      background: #16161e; border: 1px solid rgba(255,255,255,.07);
      border-radius: 14px; overflow: hidden; margin-bottom: 28px;
    }
    .table-header {
      display: flex; justify-content: space-between; align-items: center;
      padding: 18px 22px; border-bottom: 1px solid rgba(255,255,255,.07);
    }
    .table-header h3 { font-size: 1rem; font-weight: 700; color: #fff; }
    .export-btn {
      padding: 8px 16px; background: rgba(0,210,255,.1);
      border: 1px solid rgba(0,210,255,.25); border-radius: 8px;
      color: #00d2ff; font-family: 'Outfit', sans-serif;
      font-size: .82rem; font-weight: 700; cursor: pointer; transition: .2s;
    }
    .export-btn:hover { background: rgba(0,210,255,.18); }

    /* Search */
    .table-search {
      padding: 10px 22px; border-bottom: 1px solid rgba(255,255,255,.05);
    }
    .table-search input {
      width: 100%; padding: 9px 14px; background: #1c1c28;
      border: 1px solid rgba(255,255,255,.08); border-radius: 8px;
      color: #e0e0e0; font-family: 'Outfit', sans-serif; font-size: .88rem;
    }
    .table-search input:focus { outline: none; border-color: #00d2ff; }

    .tbl-scroll { overflow-x: auto; max-height: 420px; overflow-y: auto; }
    table { width: 100%; border-collapse: collapse; font-size: .85rem; }
    thead th {
      position: sticky; top: 0; background: #1c1c28;
      padding: 12px 14px; text-align: left; color: #9ca3af;
      font-weight: 600; font-size: .78rem; letter-spacing: .5px;
      border-bottom: 1px solid rgba(255,255,255,.07); white-space: nowrap;
    }
    tbody tr { border-bottom: 1px solid rgba(255,255,255,.04); transition: background .15s; }
    tbody tr:hover { background: rgba(255,255,255,.03); }
    tbody td { padding: 11px 14px; color: #d1d5db; white-space: nowrap; }

    .pill {
      display: inline-block; padding: 3px 12px; border-radius: 20px;
      font-size: .78rem; font-weight: 700;
    }
    .pill-pass { background: rgba(0,230,118,.1); color: #00E676; border: 1px solid rgba(0,230,118,.2); }
    .pill-fail { background: rgba(255,23,68,.1);  color: #FF1744; border: 1px solid rgba(255,23,68,.2); }
    .flag-good  { color: #00E676; font-size: .8rem; }
    .flag-warn  { color: #fb923c; font-size: .8rem; }

    .bulk-chart-row { display: flex; gap: 22px; flex-wrap: wrap; }
    .bulk-chart-box {
      flex: 1; min-width: 280px; min-height: 360px;
      background: #16161e; border: 1px solid rgba(255,255,255,.07);
      border-radius: 14px; padding: 16px;
    }

    #bulk-results-section { display: none; }

    /* ── Spinner ── */
    .spinner {
      display: inline-block; width: 16px; height: 16px;
      border: 2px solid rgba(255,255,255,.2); border-top-color: #fff;
      border-radius: 50%; animation: spin .7s linear infinite;
      vertical-align: middle; margin-right: 8px;
    }
    @keyframes spin { to { transform: rotate(360deg); } }

    .error-msg {
      padding: 14px 18px; background: rgba(255,23,68,.08);
      border: 1px solid rgba(255,23,68,.2); border-radius: 8px;
      color: #ff5370; font-size: .9rem; margin-bottom: 20px; display: none;
    }
    .error-msg.show { display: block; }

    @media (max-width: 860px) {
      .tab-panel.active { flex-direction: column; }
      .sidebar { width: 100%; min-width: unset; border-right: none; border-bottom: 1px solid rgba(255,255,255,.07); }
      nav { padding: 14px 20px; }
      .main, .bulk-main { padding: 24px 18px; }
      .tabs { padding: 16px 18px 0; }
    }
```

## Part 2: HTML (Structure)
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>EduPredict | Dashboard</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap" rel="stylesheet">
  <script src="https://cdn.plot.ly/plotly-2.27.0.min.js" charset="utf-8"></script>
  <link rel="stylesheet" href="dashboard.css">
</head>
<body>

<!-- ── NAV ── -->
<nav>
  <div>
    <div class="nav-logo">EduPredict Intelligence</div>
    <div class="nav-sub">AI-Powered Student Performance Forecasting</div>
  </div>
  <div class="nav-right">
    <div class="dot-online">Model Online</div>
    <button class="signout-btn" onclick="doLogout()">Sign Out</button>
  </div>
</nav>

<!-- ── TABS ── -->
<div class="tabs">
  <button class="tab-btn active" onclick="switchTab('single', this)">🎯 Single Prediction</button>
  <button class="tab-btn"        onclick="switchTab('bulk',   this)">📂 Bulk Upload</button>
  <button class="tab-btn"        onclick="switchTab('analytics', this)">📈 Analytics</button>
</div>

<!-- ═══════════════════════════════════════
     TAB 1 — SINGLE PREDICTION
════════════════════════════════════════ -->
<div class="tab-panel active" id="tab-single">
  <aside class="sidebar">
    <div class="sidebar-title">🎯 Scenario Engine</div>
    <div class="sidebar-sub">Adjust parameters and run the ML forecast.</div>

    <div class="form-label">Gender</div>
    <select id="gender">
      <option value="Male">Male</option>
      <option value="Female">Female</option>
    </select>

    <div class="form-label">Attendance <span id="att-lbl">75%</span></div>
    <input type="range" id="attendance" min="0" max="100" value="75"
           oninput="document.getElementById('att-lbl').textContent=this.value+'%'">

    <div class="form-label">Study Hours / Week <span id="st-lbl">20 hrs</span></div>
    <input type="range" id="study_hours" min="0" max="40" value="20"
           oninput="document.getElementById('st-lbl').textContent=this.value+' hrs'">

    <hr class="divider">

    <div class="form-label">Internal Assessment <span>/ 30</span></div>
    <input type="number" id="internal_marks" value="15" min="0" max="30">

    <div class="form-label">Assignment Scores <span>/ 20</span></div>
    <input type="number" id="assignment_scores" value="10" min="0" max="20">

    <div class="form-label">Final Exam Marks <span>/ 50</span></div>
    <input type="number" id="final_exam_marks" value="25" min="0" max="50">

    <button class="action-btn" id="forecast-btn" onclick="runForecast()">
      EXECUTE FORECAST →
    </button>
  </aside>

  <main class="main">
    <div id="single-result-section">
      <div class="section-title">📊 Live Evaluation Matrix</div>
      <div class="metric-row">
        <div class="metric-card" id="card-status">
          <div class="metric-label">Predicted Status</div>
          <div class="metric-value" id="metric-result">—</div>
        </div>
        <div class="metric-card" style="border-top:3px solid #00d2ff;">
          <div class="metric-label">Model Confidence</div>
          <div class="metric-value" id="metric-confidence">—</div>
        </div>
        <div class="metric-card" style="border-top:3px solid #a78bfa;">
          <div class="metric-label">Projected Score</div>
          <div class="metric-value" style="color:#a78bfa;">
            <span id="metric-score">—</span><span style="font-size:1rem;color:#6b7280;">/100</span>
          </div>
        </div>
      </div>

      <div class="status-box" id="status-box">
        <div class="status-badge" id="status-badge">—</div>
        <p class="status-desc" id="status-desc"></p>
      </div>

      <div class="section-title">💡 Personalised Recommendations</div>
      <div id="suggestions-container"></div>
      <br>
    </div>

    <div class="section-title">📈 Cohort Analytics</div>
    <div style="color:#6b7280;font-size:.85rem;margin-top:-18px;margin-bottom:18px;">
      Pattern analysis across 1,000 student records
    </div>
    <div class="chart-row">
      <div class="chart-box" id="chart1"><div class="chart-placeholder">Loading chart…</div></div>
      <div class="chart-box" id="chart2"><div class="chart-placeholder">Loading chart…</div></div>
    </div>
  </main>
</div>

<!-- ═══════════════════════════════════════
     TAB 2 — BULK UPLOAD
════════════════════════════════════════ -->
<div class="tab-panel" id="tab-bulk">
  <main class="bulk-main" style="max-width:1300px; width:100%;">
    <div class="section-title">📂 Bulk Student Prediction</div>

    <!-- Error banner -->
    <div class="error-msg" id="bulk-error"></div>

    <!-- Drop zone -->
    <div class="upload-zone" id="drop-zone"
         onclick="document.getElementById('file-input').click()"
         ondragover="handleDragOver(event)"
         ondragleave="handleDragLeave(event)"
         ondrop="handleDrop(event)">
      <div class="upload-icon">📄</div>
      <div class="upload-title">Drop your CSV here or click to browse</div>
      <div class="upload-sub">Upload a CSV file with student records and get instant batch predictions.</div>
      <input type="file" id="file-input" accept=".csv" onchange="handleFileSelect(this)" onclick="event.stopPropagation()">
      <button class="action-btn" style="max-width:200px;margin:0 auto;"
              onclick="event.stopPropagation(); document.getElementById('file-input').click()">
        Browse Files
      </button>
      <div class="upload-hint">
        Required columns: <code>Gender</code>, <code>Attendance</code>, <code>Study_Hours</code>,
        <code>Internal_Marks</code>, <code>Assignment_Scores</code>, <code>Final_Exam_Marks</code>
        <br>Optional: <code>Student_ID</code>
      </div>
    </div>

    <!-- File chosen preview -->
    <div class="file-chosen" id="file-chosen">
      <span>📎</span>
      <span id="file-name-display">—</span>
      <button onclick="clearFile()" title="Remove file">✕</button>
    </div>

    <!-- Run button -->
    <button class="action-btn" id="bulk-btn" onclick="runBulkPredict()"
            style="max-width:260px; margin-bottom:32px;" disabled>
      RUN BATCH FORECAST →
    </button>

    <!-- ── RESULTS ── -->
    <div id="bulk-results-section">
      <!-- Summary cards -->
      <div class="section-title">📊 Batch Summary</div>
      <div class="bulk-summary">
        <div class="bulk-card" style="border-top:3px solid #00d2ff;">
          <div class="blabel">Total Students</div>
          <div class="bvalue" id="b-total" style="color:#00d2ff;">—</div>
        </div>
        <div class="bulk-card" style="border-top:3px solid #00E676;">
          <div class="blabel">Predicted Pass</div>
          <div class="bvalue" id="b-pass" style="color:#00E676;">—</div>
        </div>
        <div class="bulk-card" style="border-top:3px solid #FF1744;">
          <div class="blabel">Predicted Fail</div>
          <div class="bvalue" id="b-fail" style="color:#FF1744;">—</div>
        </div>
        <div class="bulk-card" style="border-top:3px solid #a78bfa;">
          <div class="blabel">Pass Rate</div>
          <div class="bvalue" id="b-rate" style="color:#a78bfa;">—</div>
        </div>
        <div class="bulk-card" style="border-top:3px solid #fb923c;">
          <div class="blabel">Avg Score</div>
          <div class="bvalue" id="b-avg" style="color:#fb923c;">—</div>
        </div>
      </div>

      <!-- Results table -->
      <div class="table-wrapper">
        <div class="table-header">
          <h3>All Student Results</h3>
          <button class="export-btn" onclick="exportCSV()">⬇ Export CSV</button>
        </div>
        <div class="table-search">
          <input type="text" id="table-search" placeholder="Search by ID, status, or flags…" oninput="filterTable()">
        </div>
        <div class="tbl-scroll">
          <table id="results-table">
            <thead>
              <tr>
                <th>#</th>
                <th>Student ID</th>
                <th>Gender</th>
                <th>Attendance</th>
                <th>Study Hrs</th>
                <th>Internal</th>
                <th>Assignment</th>
                <th>Final Exam</th>
                <th>Total Score</th>
                <th>Prediction</th>
                <th>Confidence</th>
                <th>Flags</th>
              </tr>
            </thead>
            <tbody id="results-tbody"></tbody>
          </table>
        </div>
      </div>

      <!-- Bulk charts -->
      <div class="section-title">📈 Batch Analytics</div>
      <div class="bulk-chart-row">
        <div class="bulk-chart-box" id="bulk-chart1"></div>
        <div class="bulk-chart-box" id="bulk-chart2"></div>
      </div>
    </div>
  </main>
</div>

<!-- ═══════════════════════════════════════
     TAB 3 — ANALYTICS
════════════════════════════════════════ -->
<div class="tab-panel" id="tab-analytics">
  <main class="main" style="padding-top: 32px;">
    <div class="section-title">📈 Cohort Analytics Dashboard</div>
    <div style="color:#6b7280;font-size:.85rem;margin-top:-18px;margin-bottom:18px;">
      Pattern analysis across 1,000 training records
    </div>
    <div class="chart-row">
      <div class="chart-box" id="chart3"><div class="chart-placeholder">Loading chart…</div></div>
      <div class="chart-box" id="chart4"><div class="chart-placeholder">Loading chart…</div></div>
    </div>
  </main>
</div>

<!-- ═══════════════════ JS ════════════════════ -->
<script src="dashboard.js"></script>
</body>
</html>

```

## Part 3: JavaScript (Logic)
```javascript
/* ── Utilities ─────────────────────────────────────────────── */
  var allRows = [];    // store all bulk result rows for filtering/export

  function doLogout() {
    fetch('/api/logout', { method: 'POST' })
      .finally(function() { window.location.href = '/'; });
  }

  function switchTab(name, btn) {
    document.querySelectorAll('.tab-btn').forEach(function(b) { b.classList.remove('active'); });
    document.querySelectorAll('.tab-panel').forEach(function(p) { p.classList.remove('active'); });
    btn.classList.add('active');
    document.getElementById('tab-' + name).classList.add('active');
  }

  /* ── Load analytics charts on page load ────────────────────── */
  window.addEventListener('load', function() {
    fetch('/api/charts')
      .then(function(r) {
        if (r.status === 401) { window.location.href = '/'; return null; }
        return r.json();
      })
      .then(function(data) {
        if (!data) return;
        renderPlot('chart1', data.chart1);
        renderPlot('chart2', data.chart2);
        renderPlot('chart3', data.chart1);   // duplicate for analytics tab
        renderPlot('chart4', data.chart2);
      })
      .catch(function() {
        setChartErr('chart1', 'Failed to load.');
        setChartErr('chart2', 'Failed to load.');
      });
  });

  function renderPlot(id, fig) {
    var el = document.getElementById(id);
    el.innerHTML = '';
    if (fig && fig.data && fig.data.length > 0) {
      Plotly.newPlot(id, fig.data, fig.layout, { responsive: true, displayModeBar: false });
    } else {
      setChartErr(id, 'No data. Run model.py first.');
    }
  }
  function setChartErr(id,msg) {
    document.getElementById(id).innerHTML = '<div class="chart-placeholder">' + msg + '</div>';
  }

  /* ── Single Predict ─────────────────────────────────────────── */
  function runForecast() {
    var btn = document.getElementById('forecast-btn');
    btn.disabled = true;
    btn.innerHTML = '<span class="spinner"></span>Forecasting…';

    fetch('/api/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        gender:            document.getElementById('gender').value,
        attendance:        +document.getElementById('attendance').value,
        study_hours:       +document.getElementById('study_hours').value,
        internal_marks:    +document.getElementById('internal_marks').value,
        assignment_scores: +document.getElementById('assignment_scores').value,
        final_exam_marks:  +document.getElementById('final_exam_marks').value
      })
    })
    .then(function(r) { if (r.status===401){window.location.href='/'; return null;} return r.json(); })
    .then(function(d) {
      if (!d) return;
      showSingleResult(d);
      btn.disabled = false;
      btn.innerHTML = 'EXECUTE FORECAST →';
    })
    .catch(function() {
      alert('Prediction failed. Ensure app.py is running.');
      btn.disabled = false;
      btn.innerHTML = 'EXECUTE FORECAST →';
    });
  }

  function showSingleResult(d) {
    var pass = d.result === 'Pass';
    document.getElementById('single-result-section').style.display = 'block';

    var rv = document.getElementById('metric-result');
    rv.textContent = d.result || '—';
    rv.style.color = pass ? '#00E676' : '#FF1744';
    document.getElementById('card-status').style.borderTop = '3px solid ' + (pass ? '#00E676' : '#FF1744');
    document.getElementById('metric-confidence').textContent = d.confidence || '—';
    document.getElementById('metric-score').textContent      = d.total_score || '—';

    var badge = document.getElementById('status-badge');
    var desc  = document.getElementById('status-desc');
    if (pass) {
      badge.textContent = '✨ APPROVED TRAJECTORY — PASS';
      badge.className   = 'status-badge badge-pass';
      desc.textContent  = 'This student profile aligns with historical pass patterns. All key indicators are within acceptable ranges.';
    } else {
      badge.textContent = '⚠ AT-RISK TRAJECTORY — FAIL';
      badge.className   = 'status-badge badge-fail';
      desc.textContent  = 'This profile signals high probability of failure. Immediate academic intervention is recommended.';
    }

    var c = document.getElementById('suggestions-container');
    c.innerHTML = '';
    (d.suggestions || []).forEach(function(s) {
      var el = document.createElement('div');
      el.className   = 'suggestion-card';
      el.textContent = s;
      c.appendChild(el);
    });
    document.getElementById('single-result-section').scrollIntoView({ behavior: 'smooth' });
  }

  /* ── Bulk Upload ─────────────────────────────────────────────── */
  var selectedFile = null;

  function handleFileSelect(input) {
    if (input.files && input.files[0]) setFile(input.files[0]);
  }
  function handleDragOver(e) {
    e.preventDefault();
    document.getElementById('drop-zone').classList.add('drag-over');
  }
  function handleDragLeave(e) {
    document.getElementById('drop-zone').classList.remove('drag-over');
  }
  function handleDrop(e) {
    e.preventDefault();
    document.getElementById('drop-zone').classList.remove('drag-over');
    if (e.dataTransfer.files[0]) setFile(e.dataTransfer.files[0]);
  }

  function setFile(file) {
    if (!file.name.toLowerCase().endsWith('.csv')) {
      showBulkError('Only CSV files are accepted.');
      return;
    }
    selectedFile = file;
    document.getElementById('file-name-display').textContent = file.name + ' (' + (file.size/1024).toFixed(1) + ' KB)';
    document.getElementById('file-chosen').classList.add('visible');
    document.getElementById('bulk-btn').disabled = false;
    hideBulkError();
  }

  function clearFile() {
    selectedFile = null;
    document.getElementById('file-input').value = '';
    document.getElementById('file-chosen').classList.remove('visible');
    document.getElementById('bulk-btn').disabled = true;
    document.getElementById('bulk-results-section').style.display = 'none';
  }

  function runBulkPredict() {
    if (!selectedFile) return;
    var btn = document.getElementById('bulk-btn');
    btn.disabled = true;
    btn.innerHTML = '<span class="spinner"></span>Processing…';
    hideBulkError();

    var form = new FormData();
    form.append('file', selectedFile);

    fetch('/api/bulk_predict', { method: 'POST', body: form })
    .then(function(r) {
      if (r.status === 401) { window.location.href = '/'; return null; }
      return r.json();
    })
    .then(function(d) {
      btn.disabled = false;
      btn.innerHTML = 'RUN BATCH FORECAST →';
      if (!d) return;
      if (d.error) { showBulkError(d.error); return; }
      showBulkResults(d);
    })
    .catch(function(e) {
      btn.disabled = false;
      btn.innerHTML = 'RUN BATCH FORECAST →';
      showBulkError('Upload failed. Check app.py is running. ' + e);
    });
  }

  function showBulkResults(d) {
    var s = d.summary;
    document.getElementById('b-total').textContent = s.total;
    document.getElementById('b-pass').textContent  = s.pass;
    document.getElementById('b-fail').textContent  = s.fail;
    document.getElementById('b-rate').textContent  = s.pass_rate;
    document.getElementById('b-avg').textContent   = s.avg_score;

    // Populate table
    allRows = d.rows;
    renderTableRows(allRows);

    // Charts
    renderPlot('bulk-chart1', d.pie_chart);
    renderPlot('bulk-chart2', d.hist_chart);

    document.getElementById('bulk-results-section').style.display = 'block';
    document.getElementById('bulk-results-section').scrollIntoView({ behavior: 'smooth' });
  }

  function renderTableRows(rows) {
    var tbody = document.getElementById('results-tbody');
    tbody.innerHTML = '';
    rows.forEach(function(r, i) {
      var tr = document.createElement('tr');
      var flagClass = r.flags === '✅ All Good' ? 'flag-good' : 'flag-warn';
      tr.innerHTML = ''
        + '<td>' + (i+1) + '</td>'
        + '<td>' + r.student_id + '</td>'
        + '<td>' + r.gender + '</td>'
        + '<td>' + r.attendance + '%</td>'
        + '<td>' + r.study_hours + ' hrs</td>'
        + '<td>' + r.internal_marks + '/30</td>'
        + '<td>' + r.assignment_scores + '/20</td>'
        + '<td>' + r.final_exam_marks + '/50</td>'
        + '<td><strong>' + r.total_score + '/100</strong></td>'
        + '<td><span class="pill ' + (r.result === 'Pass' ? 'pill-pass' : 'pill-fail') + '">' + r.result + '</span></td>'
        + '<td>' + r.confidence + '</td>'
        + '<td class="' + flagClass + '">' + r.flags + '</td>';
      tbody.appendChild(tr);
    });
  }

  function filterTable() {
    var q = document.getElementById('table-search').value.toLowerCase();
    var filtered = allRows.filter(function(r) {
      return (r.student_id + r.result + r.flags + r.gender).toLowerCase().includes(q);
    });
    renderTableRows(filtered);
  }

  function exportCSV() {
    if (!allRows.length) return;
    var headers = ['Row','Student_ID','Gender','Attendance','Study_Hours','Internal_Marks',
                   'Assignment_Scores','Final_Exam_Marks','Total_Score','Prediction','Confidence','Flags'];
    var csvContent = headers.join(',') + '\n';
    allRows.forEach(function(r, i) {
      csvContent += [i+1, r.student_id, r.gender, r.attendance, r.study_hours,
                     r.internal_marks, r.assignment_scores, r.final_exam_marks,
                     r.total_score, r.result, r.confidence, '"'+r.flags+'"'].join(',') + '\n';
    });
    var blob = new Blob([csvContent], { type: 'text/csv' });
    var a    = document.createElement('a');
    a.href   = URL.createObjectURL(blob);
    a.download = 'edupredict_results.csv';
    a.click();
  }

  function showBulkError(msg) {
    var el = document.getElementById('bulk-error');
    el.textContent = '⚠ ' + msg;
    el.classList.add('show');
  }
  function hideBulkError() {
    document.getElementById('bulk-error').classList.remove('show');
  }
```
