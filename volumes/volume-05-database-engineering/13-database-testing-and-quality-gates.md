# Database Testing and Quality Gates

Normative extension of DB-001–160. Apply by workload and engine/version; existing stricter controls remain in force. External verification follows [ASD-011–020](../../AI-GENERATED-CODE-SECURITY.md).

## Mandatory rules

- **DB-211** — Test primary/foreign/unique/check constraints, nullability, defaults and domain invariants using positive and negative cases on a representative engine.
- **DB-212** — Test concurrent updates, duplicate submissions, isolation anomalies, deadlocks and retry behavior with deterministic assertions.
- **DB-213** — Test critical query results, pagination stability, query counts and authorization including tenant boundaries and reporting/export paths.
- **DB-214** — Define workload-specific latency, throughput, concurrency and resource budgets with owners; no universal millisecond threshold is mandated.
- **DB-215** — Run representative load, stress and soak tests according to risk; capture p50/p95/p99, throughput, errors, CPU, I/O, locks, pool waits and replication lag as applicable.
- **DB-216** — Test capacity at projected growth and peak demand; identify saturation and safe operating headroom rather than only average response times.
- **DB-217** — Use synthetic or approved masked data; preserve realistic distributions and relationships without exposing production secrets or personal data.
- **DB-218** — Verify migration, restore, failover and recovery at the appropriate stage; record actual RPO/RTO and business integrity evidence.
- **DB-219** — Validate database privilege separation, injection resistance, encryption and audit controls with negative tests.
- **DB-220** — Use regression budgets for critical queries and schema changes; investigate significant regressions and require approved exceptions for unmet release criteria.
- **DB-221** — Record unavailable external environments as PENDING or NOT AVAILABLE; local development continues under ASD-011–020 without fabricated test evidence.
- **DB-222** — Require candidate-bound evidence and accountable approval before production; independent review must verify generated database tests and meaningful assertions.
