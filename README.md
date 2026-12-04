# Instana Telemetry Pipeline — Data Science & Analysis (Phase 2 & 3)

## Overview
End-to-end telemetry modeling, time-series analysis, anomaly detection, and data-governance pipeline built on the **IBM Instana sandbox** and **Robot Shop** microservices, structured across Phase 2 labs (**D4**, **D5**, **D6**) and the **Phase 3 Cornerstone**.

## Setup
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

## Deliverables Map
- `phase2_labs/lab_d4/D4_data_dictionary.xlsx` — 5 Robot Shop services + telemetry schema (metrics, traces, events).
- `phase2_labs/lab_d4/D4_erd.md` — Entity Relationship Diagram (`application -> service -> endpoint -> call -> host`).
- `phase2_labs/lab_d5/D5_timeseries.ipynb` — Ingestion (API/snapshot/fallback) -> `Parquet` -> rolling p95 latency & error rate.
- `phase2_labs/lab_d6/D6_anomaly.ipynb` — Rolling Z-Score & Isolation Forest evaluated against Instana events.
- `phase2_labs/lab_d6/D6_governance_note.md` — KDPA classification, minimization, and retention controls.
- `phase3_cornerstone/dashboard_app.py` — Streamlit dashboard for telemetry and anomaly inspection.
- `phase3_cornerstone/CORNERSTONE_REPORT.md` — Final Phase 3 architecture and evaluation write-up.