# Database Design Patterns and Scalability

Normative extension of DB-001–160. Apply by workload and engine/version; existing stricter controls remain in force. External verification follows [ASD-011–020](../../AI-GENERATED-CODE-SECURITY.md).

## Mandatory rules

- **DB-223** — Scale from measured bottlenecks: correct schema/query design, tune indexes and transactions, bound workload and pool sizes, then assess vertical scaling and architectural alternatives.
- **DB-224** — Use capacity models covering peak read/write rates, data/index growth, retention, I/O, memory, connections and failure headroom; revisit as workload changes.
- **DB-225** — Use caching only for demonstrated benefit with explicit invalidation, TTL, authorization scope, stampede control and fallback; database remains authoritative where designated.
- **DB-226** — Use read replicas only when read pressure and consistency tolerance justify them; route read-after-write and critical decisions to an appropriate consistent source.
- **DB-227** — Partition only where pruning, retention or maintenance benefits outweigh complexity; verify key choice, skew, uniqueness constraints and engine limitations.
- **DB-228** — Shard only after simpler options fail objectives; document routing, global uniqueness, cross-shard operations, rebalancing, recovery and operational ownership.
- **DB-229** — Separate OLTP and heavy analytics when measured contention warrants it; use governed replicas, ETL or analytical stores with freshness and reconciliation contracts.
- **DB-230** — Use bounded connection pools across all instances, backpressure, admission control and timeouts; do not increase connection counts blindly.
- **DB-231** — Avoid generic entity-attribute-value schemas, polymorphic references without integrity, comma-separated IDs, repeated columns and unbounded JSON for core relational data unless a documented design justifies tradeoffs.
- **DB-232** — Prefer explicit junction tables, database-enforced uniqueness and atomic updates over application-only duplicate checks or read-modify-write races.
- **DB-233** — Use outbox or equivalent atomic event publication where required; do not hold database transactions open across remote calls.
- **DB-234** — Design hot counters, queues and high-contention keys using measured contention and appropriate atomicity or partitioning; preserve business correctness.
- **DB-235** — Define archive/purge strategy for high-growth audit, event and history tables; test retention, legal holds and retrieval.
- **DB-236** — Use workload isolation and rate limits to protect interactive transactions from exports, reporting, backfills and batch jobs.
- **DB-237** — Document architecture decisions and measured benefits for each scaling mechanism; reject premature distributed complexity and verify failure modes.

## Illustrative patterns (not engine-specific DDL)

| Scenario | Prefer | Avoid |
|---|---|---|
| Order items | order_id/product_id foreign keys and quantity constraint | comma-separated product IDs |
| Tenant-scoped lookup | tenant-aware uniqueness and index matching query | global lookup without scope |
| Large activity feed | bounded keyset on timestamp + unique ID | unbounded SELECT or deep offsets |
| Concurrent inventory | atomic conditional update or reviewed locking | unchecked read-modify-write |
| Reporting | measured workload isolation | heavy unbounded reports on hot OLTP paths |
