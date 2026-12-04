# Lab D6 — Telemetry & Anomaly Pipeline Governance Note (KDPA Compliance)

## 1. Data Minimization & No PII Collection
- **Aggregated Service Metrics Only:** The pipeline ingests and processes exclusively service-level operational telemetry (service, 	imestamp, calls, latency_p95, error_rate) for the Robot Shop microservices (payment, etc.).
- **Zero Personal Data:** No customer names, user IDs, IP addresses, payment card details, or request payloads are collected, stored, or scored in obot_shop_7d.parquet or payment_anomalies_scored.parquet.
- **Synthetic Baseline Fallback:** Local development and validation runs rely on synthetic 7-day telemetry series, preventing exposure of production user traffic.

## 2. Purpose Limitation
- Telemetry and anomaly scores (z_score, pred_zscore, pred_isoforest) are strictly restricted to Site Reliability Engineering (SRE) observability, latency degradation detection, and incident triage—never user profiling or behavioral tracking.

## 3. Storage, Access & Retention Controls
- **Credential Hygiene:** Instana API tokens and endpoint URLs are isolated via .env (excluded from version control via .gitignore) and never hardcoded into notebooks or Streamlit views.
- **Local Artifact Scoping:** Processed Parquet artifacts are stored locally under data/processed/ for analytical execution and dashboard rendering, subject to lifecycle purge once lab verification or incident review concludes.
