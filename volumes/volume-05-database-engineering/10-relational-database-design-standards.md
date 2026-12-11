# Relational Database Design Standards

Normative extension of DB-001–160. Apply by workload and engine/version; existing stricter controls remain in force. External verification follows [ASD-011–020](../../AI-GENERATED-CODE-SECURITY.md).

## Mandatory rules

- **DB-161** — Model entities, cardinalities, ownership and invariants in an ERD and data dictionary before material schema changes; validate against representative business workflows.
- **DB-162** — Use third normal form as a practical transactional baseline; evaluate BCNF or deliberate denormalization where dependencies or measured workload justify it. Avoid unnecessary decomposition.
- **DB-163** — Use consistent documented naming; snake_case is a default for new relational schemas unless framework or existing conventions justify another choice. Choose singular/plural consistently; avoid reserved words and ambiguous abbreviations.
- **DB-164** — Choose integer width from projected lifetime cardinality, growth and engine limits; avoid blanket BIGINT or UUID requirements. Document identifier strategy and migration headroom.
- **DB-165** — Choose generated integer, UUID or ULID identifiers from distribution, exposure, ordering, collision and index locality needs. Validate engine-specific storage and insertion behavior; identifiers never replace authorization.
- **DB-166** — Use bounded character types where domain limits exist, large text only where needed, and exact decimal precision/scale for money and quantities; define rounding, currency and overflow behavior.
- **DB-167** — Use native date/time, boolean and numeric types where supported; avoid storing structured domain values as arbitrary strings. Preserve UTC instants and explicit business-local dates/timezones.
- **DB-168** — Use Unicode-capable encodings and documented collation per engine; test Arabic text, mixed scripts, normalization, search, sort, uniqueness and case/accent behavior. Never silently normalize identifiers or names.
- **DB-169** — Define NULL, empty string, zero and default semantics explicitly; enforce required fields and business uniqueness in the database, accounting for engine-specific NULL and collation behavior.
- **DB-170** — Use lookup tables for governed or evolving classifications; constrained values or native enums may suit stable domains after migration compatibility review.
- **DB-171** — Model many-to-many relationships with junction tables and enforce appropriate pair uniqueness, foreign keys and access-path indexes; include relationship attributes when needed.
- **DB-172** — Use JSON for genuinely flexible or opaque attributes; relationalize frequently joined, constrained or filtered data unless measured engine-specific JSON capabilities justify the design.
- **DB-173** — Choose delete/update referential actions explicitly; default to restrictive behavior for sensitive or shared records unless cascade ownership and bounded impact are proven.
- **DB-174** — Define created/updated timestamps and actor/history fields where business or audit requirements justify them; distinguish operational timestamps from immutable audit evidence.
- **DB-175** — Choose database BLOB versus controlled object/file storage using size, access, atomicity, backup and security requirements; avoid unbounded payloads in hot rows.
- **DB-176** — Separate sensitive or infrequently accessed large attributes when justified by access patterns; do not split tables merely for speculative performance.
- **DB-177** — Define lifecycle, retention, archival and deletion per entity; avoid unbounded event, audit and history tables.
- **DB-178** — Validate schema constraints with negative tests and document any integrity rule that cannot be enforced by the chosen engine.
