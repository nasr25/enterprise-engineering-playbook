# Advanced Indexing and Query Optimization

Normative extension of DB-001–160. Apply by workload and engine/version; existing stricter controls remain in force. External verification follows [ASD-011–020](../../AI-GENERATED-CODE-SECURITY.md).

## Mandatory rules

- **DB-179** — Maintain an inventory of critical query shapes, frequency, filters, joins, ordering, returned rows and latency budgets; prioritize by measured workload impact.
- **DB-180** — Design composite indexes from actual predicates, range and ordering behavior, engine access methods and execution plans; do not apply a universal column-order heuristic.
- **DB-181** — Assess cardinality, selectivity, skew and correlation using representative statistics; low-cardinality columns may be useful in composite or filtered indexes when evidence supports them.
- **DB-182** — Evaluate covering, filtered/partial, expression, full-text and specialized indexes only where supported and justified; account for storage, write amplification and maintenance.
- **DB-183** — Review overlapping and redundant indexes before adding new ones; validate usage across full workload cycles before removal and preserve constraint-supporting indexes.
- **DB-184** — Keep predicates index-friendly where practical; inspect implicit conversions, collation mismatches, functions, leading wildcards and expression predicates. Use engine-specific alternatives when justified.
- **DB-185** — Capture representative execution plans and actual runtime metrics for critical queries; compare estimated versus actual rows, scans, joins, sorts, spills, waits and I/O. Execute potentially mutating analysis only in authorized safe environments.
- **DB-186** — Use parameterized SQL and allowlisted dynamic identifiers; evaluate parameter-sensitive plans and skew without sacrificing injection protection.
- **DB-187** — Select only needed columns, bound result sizes and avoid unnecessary DISTINCT, sorting, repeated aggregates and correlated work; rewrite only after verifying equivalent semantics.
- **DB-188** — Use deterministic keyset pagination with unique tie-breakers for large sequential listings where appropriate; offset pagination remains acceptable for bounded workloads.
- **DB-189** — Detect ORM N+1, over-fetching and cartesian expansion using query-count and payload budgets; use explicit projections, batching or eager loading appropriate to the workload.
- **DB-190** — Bound bulk operations and IN lists according to engine limits; use batch sizes measured against locks, memory, log growth and latency.
- **DB-191** — Keep optimizer statistics current and investigate plan regressions before forcing hints; hints require documented evidence and review after upgrades.
- **DB-192** — Do not treat full scans, joins, subqueries or stored procedures as inherently bad; optimize measured cost and correctness rather than syntax.
- **DB-193** — Define query latency and resource budgets for critical paths including p95/p99 where meaningful; measure database and end-to-end latency separately.
- **DB-194** — Use representative data volumes, skew, concurrency, cold/warm cache and realistic read/write mixes; compare before/after throughput, latency and resource cost.
- **DB-195** — Review index deployment locking, disk/log headroom and engine/version online-DDL support; schedule or throttle expensive changes.
- **DB-196** — Record query/index changes with plan evidence, workload impact and rollback strategy; avoid speculative indexes and blanket tuning.
