from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Instana Telemetry & Anomaly Monitor", layout="wide")
st.title("Robot Shop — Telemetry & Anomaly Detection Dashboard")

root = next((p for p in [Path.cwd(), *Path.cwd().parents] if (p / "data").exists() and (p / "phase3_cornerstone").exists()), Path.cwd())
scored_path = root / "data/processed/payment_anomalies_scored.parquet"
if not scored_path.exists():
    st.warning("Run D5_timeseries.ipynb and D6_anomaly.ipynb first to generate data/processed/payment_anomalies_scored.parquet.")
    st.stop()

@st.cache_data
def load_scored(path: Path) -> pd.DataFrame:
    return pd.read_parquet(path)

df = load_scored(scored_path)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Windows Analyzed", len(df))
c2.metric("Instana Events (Ground Truth)", int(df["instana_event_ground_truth"].sum()))
c3.metric("Z-Score Flagged", int(df["pred_zscore"].sum()))
c4.metric("Isolation Forest Flagged", int(df["pred_isoforest"].sum()))

fig, ax = plt.subplots(figsize=(12, 4))
ax.plot(df["timestamp"], df["latency_p95"], label="p95 Latency (ms)", color="#0f62fe")

z_hits = df[df["pred_zscore"] == 1]
iso_hits = df[df["pred_isoforest"] == 1]
ax.scatter(z_hits["timestamp"], z_hits["latency_p95"], marker="x", s=70, color="#ff832b", label="Rolling Z-Score", zorder=5)
ax.scatter(iso_hits["timestamp"], iso_hits["latency_p95"], color="#da1e28", label="Isolation Forest", zorder=6)

ax.set_ylabel("Latency (ms)")
ax.legend()
st.pyplot(fig)

st.subheader("Flagged Windows")
flagged = df[(df["pred_zscore"] == 1) | (df["pred_isoforest"] == 1)]
st.dataframe(flagged[["timestamp", "calls", "latency_p95", "error_rate", "z_score", "pred_zscore", "pred_isoforest", "instana_event_ground_truth"]])
