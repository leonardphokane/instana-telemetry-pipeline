# Lab D4 — Telemetry Entity Relationship Diagram (ERD)

Relational model connecting **Application -> Service -> Endpoint -> Call -> Host** observed in the IBM Instana sandbox for **Robot Shop**.

```mermaid
erDiagram
    APPLICATION ||--o{ SERVICE : "contains (1:N)"
    SERVICE ||--o{ ENDPOINT : "exposes (1:N)"
    ENDPOINT ||--o{ CALL : "receives / handles (1:N)"
    HOST ||--o{ SERVICE : "runs instances of (1:N)"
    HOST ||--o{ CALL : "executes on (1:N)"
    CALL ||--o{ CALL : "triggers downstream (parent_span_id)"

    APPLICATION {
        string application_id PK
        string name
        string boundary_scope
    }

    SERVICE {
        string service_id PK
        string application_id FK
        string host_id FK
        string service_name
        string tech_stack
        int calls_count
        float latency_mean_ms
        float latency_p90_ms
        float latency_p99_ms
        float erroneous_call_rate
    }

    ENDPOINT {
        string endpoint_id PK
        string service_id FK
        string endpoint_name
        string endpoint_type
    }

    CALL {
        string span_id PK
        string trace_id
        string parent_span_id FK
        string endpoint_id FK
        string host_id FK
        timestamp start_time
        float duration_ms
        int http_status_code
        boolean is_erroneous
        string client_ip
    }

    HOST {
        string host_id PK
        string hostname
        string os_type
        float cpu_utilization
        float memory_used_bytes
    }

    ---

### 2. `phase2_labs/lab_d6/D6_governance_note.md`

```markdown
# Telemetry Data Governance Note (KDPA Alignment)

## 1. Scope
Applies to Robot Shop telemetry (metrics, distributed spans/traces, and Instana events) processed in Labs D4-D6 and the Phase 3 Cornerstone under **Kenya Data Protection Act (KDPA)** principles of data minimization, purpose limitation, storage limitation, and security.

## 2. Field Classification & Controls
| Field | Pillar | Classification | KDPA Risk | Control |
| :--- | :--- | :--- | :--- | :--- |
| `client.ip` | Trace / Host | Direct Identifier (Personal Data) | High | Mask/hash or truncate before analytics storage. |
| `call.http.url` / `path` | Trace | Potential PII / Identifier | Medium-High | Parameterize IDs and strip sensitive query parameters. |
| `db.statement` | Trace | Confidential / Potential PII | Medium | Redact query literals/parameters (`?`). |
| `trace.id` / `span.id` | Trace | Technical Correlation ID | Low | Retain only for observability correlation. |
| `latency_p95`, `calls`, `erroneousCalls` | Metric | Aggregated Telemetry | None | Use for golden-signal & anomaly modeling. |

## 3. Minimization & Retention
- **Minimization:** Exclude raw headers, cookies, and authentication tokens from analytical exports.
- **Retention:** Keep detailed trace data short-lived (e.g., 7 days) and aggregated Parquet metrics/anomaly outputs bounded to operational analysis windows (e.g., 90 days) with role-restricted access.