# Database Migrations and Version Compatibility

Normative extension of DB-001–160. Apply by workload and engine/version; existing stricter controls remain in force. External verification follows [ASD-011–020](../../AI-GENERATED-CODE-SECURITY.md).

## Mandatory rules

- **DB-197** — Maintain an explicit engine/version/edition compatibility matrix for development, test and production, including extensions, SQL modes, collations and driver versions.
- **DB-198** — Use version-controlled forward migrations with immutable applied history; correct released migrations through new changes rather than silently editing them.
- **DB-199** — Detect schema drift using migration history and schema comparison; reconcile through reviewed migrations, not untracked production edits.
- **DB-200** — Use expand/backfill/validate/switch/contract sequencing for incompatible changes where rolling availability is required; verify mixed-version application compatibility.
- **DB-201** — Assess DDL locking, transaction semantics, table rewrites, replication lag and disk/log capacity on the actual target engine/version before production.
- **DB-202** — Backfill in bounded resumable batches with checkpoints, throttling, reconciliation and monitoring; avoid long transactions and unsafe concurrent writes.
- **DB-203** — Separate reference-data seeders from synthetic/demo fixtures; production seeders must be idempotent and must not overwrite administrator-managed permissions or business data.
- **DB-204** — Never reset, truncate or drop existing data to resolve migration failures without explicit authorized scope, verified recovery and impact assessment.
- **DB-205** — Test migrations from supported prior versions and representative data, including interrupted execution and recovery; rollback or roll-forward must preserve data semantics.
- **DB-206** — Do not assume transactional DDL or online schema changes are supported; document engine-specific behavior and maintenance-window requirements.
- **DB-207** — Use approved local substitutes when target infrastructure is unavailable; record unverified compatibility and continue authorized development under ASD-011–020. Target-specific mandatory evidence remains a production gate.
- **DB-208** — Bind migration evidence to source commit, target engine/version and schema baseline; reassess affected evidence after changes.
- **DB-209** — Coordinate deployment ordering, migration ownership and concurrent execution locks; validate application health and data integrity after promotion.
- **DB-210** — Maintain verified backup/recovery and explicit approval for destructive or irreversible changes; do not claim zero downtime without measured evidence.
