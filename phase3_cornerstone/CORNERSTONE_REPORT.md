# Phase 3 Cornerstone Report — Data Science & Analysis

## 1. Architecture Summary
- **Source:** IBM Instana sandbox (Robot Shop metrics, traces, and events).
- **Pipeline (D5_timeseries.ipynb):** Extracts 7-day service metrics (REST API, CSV/JSON snapshot, or local fallback), computes rolling golden signals, and writes data/processed/robot_shop_7d.parquet.
- **Anomaly Detection (D6_anomaly.ipynb):** Compares **Rolling Z-Score** and **Isolation Forest** against Instana event windows using precision, recall, and F1.
- **Governance (D6_governance_note.md):** Classifies telemetry fields under KDPA and defines minimization and retention rules.
- **Dashboard (dashboard_app.py):** Interactive view of p95 latency and flagged anomaly windows.

## 2. Evaluation Results
- **Dataset & Window:** Evaluated 2,016 five-minute windows (7 days) for the payment service, with 13 ground-truth event windows (1500:1512).
- **Flag Counts & Behavior:**
  - **Rolling Z-Score (|z| > 3.0, 24-step rolling window):** Flagged 2 windows on the sharp ~210 ms spike. High precision on extreme outliers, but lower recall across multi-step incidents because elevated values shift the rolling mean and standard deviation (masking trailing windows).
  - **Isolation Forest (contamination=0.015, features: calls, latency_p95, error_rate):** Flagged 31 windows across the 7-day timeline. Higher sensitivity to multi-dimensional metric combinations and diurnal/operational outliers, at the cost of extra false positives relative to the narrow ground-truth window.
- **Operational Trade-Off:** Pair univariate Z-score alerting for rapid latency/error spikes with multivariate Isolation Forest scoring (and calibrated contamination or real Instana event labels) to balance alert fatigue against missed degradations.

- **Scored Metrics (D6_anomaly.ipynb):**
  - Rolling Z-Score    -> Precision: 1.000 | Recall: 0.154 | F1: 0.267
  - Isolation Forest   -> Precision: 0.387 | Recall: 0.923 | F1: 0.545
