# Project Master Engineering Checklist

Use this as the final cross-volume gate. Detailed evidence SHOULD link to the applicable review or template.

## Governance & Architecture
- [ ] Ownership, scope, criticality, and data classification are defined.
- [ ] Architecture and deployment diagrams are current.
- [ ] Major decisions have ADRs.
- [ ] Dependencies, failure modes, and trust boundaries are known.

## Backend & Authorization
- [ ] API contracts and validation are defined.
- [ ] HTTP APIs use GET only for read-only operations and POST for mutations; PUT, PATCH, and DELETE are not used unless a documented exception is approved.
- [ ] Authentication uses approved mechanisms.
- [ ] Authorization is enforced server-side at operation and resource level.
- [ ] Permissions/policies are configurable where business access changes; code does not depend on fixed business role names for authorization.
- [ ] Background jobs and integrations are idempotent where required.

## Frontend
- [ ] UI handles loading, empty, error, expired-session, and unauthorized states.
- [ ] Sensitive authorization decisions are not trusted to the client.
- [ ] Accessibility, responsiveness, localization, and browser/device requirements are tested.
- [ ] Frontend security and dependency controls pass.

## Mobile Lifecycle — When Applicable
- [ ] Foreground/background, inactive, hidden, paused, detached, process termination and restoration behavior follow [MOB-181–MOB-200](../volume-11-mobile-application-engineering/09-mobile-application-lifecycle-and-state-management.md).
- [ ] Resume refreshes and API polling are deduplicated; session/token races, background execution limits and sensitive snapshots are controlled.
- [ ] iOS/Android lifecycle interruption, process kill, offline recovery, deep-link/push reentry and resource cleanup have test evidence.

## Database
- [ ] Schema integrity and naming reviewed.
- [ ] Critical queries and indexes reviewed with evidence.
- [ ] Transactions and concurrency behavior defined.
- [ ] Migrations are controlled and production-safe.
- [ ] Backup, restore, retention, and deletion are verified.

- [ ] DB-161–237: relational design, Unicode/collation, engine compatibility, critical query plans and performance budgets assessed.
- [ ] Representative load/concurrency, growth and migration tests support production readiness; deferred external evidence tracked separately.
- [ ] Caching, replicas, partitioning and sharding justified by measured workload where used.

## Security
- [ ] Threat model completed.
- [ ] Least privilege applied end to end.
- [ ] Secrets / certificates have controlled storage and rotation.
- [ ] SAST, SCA, secret scanning, and applicable DAST passed.
- [ ] Critical/high findings are remediated or formally risk-accepted.
- [ ] Audit logging covers privileged and sensitive actions.

## Nine-Point Security Baseline
- [ ] XSS: context-aware escaping/sanitization and negative tests (FE-047–048, TST-079).
- [ ] SQL injection: parameterized queries and negative tests (DB-039, BE-125, TST-078).
- [ ] Password hashing: approved adaptive salted verifiers or verified delegated identity controls (BE-181–188).
- [ ] IDOR/BOLA: cross-user and cross-tenant object authorization tests (BE-028–031, TST-080).
- [ ] Secrets: protected injection, rotation and scanning (ARC-157, BE-093–095, TST-075).
- [ ] Backups: successful isolated restore and application/data integrity evidence (SRE-124–125).
- [ ] CSRF: protection appropriate to ambient credentials and negative tests (BE-130, FE-055, TST-079).
- [ ] MFA: privileged human and remote production coverage, risk-based user coverage, recovery and bypass tests (BE-191–200).
- [ ] Broken access control: server-side deny-by-default, function and object authorization, negative tests (ARC-153, BE-028–038, TST-077).
- [ ] Applicability, evidence and approved exceptions recorded; see [BE-181–200](../volume-03-backend-engineering/12-password-security-credential-lifecycle-and-mfa.md).

## Performance Engineering — 31-Point Catalog
- [ ] All 31 controls in [Performance Engineering](../../PERFORMANCE-ENGINEERING.md) have applicability/status and owner recorded; Not Applicable and exceptions have rationale.
- [ ] Frontend loading, image formats, duplicate calls, debounce, lazy loading, code splitting, list virtualization, fonts, re-renders, and third-party scripts are measured and optimized where relevant.
- [ ] API pagination, bounded timeouts, concurrency, background jobs, database projections/indexes/N+1, and connection pooling are verified at representative load.
- [ ] CDN, Redis caching, Brotli/gzip, browser caching, SSR/static generation, load balancing, and application/database placement have explicit architecture decisions where applicable.
- [ ] AI streaming and optimistic UI are evaluated only for appropriate workloads with cancellation, authorization, rollback and error handling.
- [ ] OpenTelemetry or equivalent tracing, privacy-approved Real User Monitoring, and performance regression testing provide evidence against agreed budgets.

## Testing & Quality
- [ ] Requirements trace to acceptance tests.
- [ ] Unit / integration / API / E2E coverage matches risk.
- [ ] Negative, authorization, concurrency, and failure scenarios are tested.
- [ ] Performance / resilience tests are complete where applicable.
- [ ] UAT and regression gates pass.

## DevOps & Supply Chain
- [ ] Reproducible build and controlled CI/CD exist.
- [ ] Artifacts are immutable and traceable to source.
- [ ] Dependencies and images are scanned.
- [ ] Environments and configuration are separated.
- [ ] Deployment and rollback procedures are validated.

## Operations & SRE
- [ ] Service owner and support model are documented.
- [ ] SLI/SLO and critical dashboards exist where required.
- [ ] Alerts are actionable.
- [ ] Runbooks cover likely failures.
- [ ] Capacity and dependency risks are acceptable.
- [ ] RTO/RPO and recovery tests meet business needs.

## AI — When Applicable
- [ ] AI use case, model/provider, data, and risk are documented.
- [ ] Evaluation evidence meets acceptance criteria.
- [ ] Prompt injection, data leakage, and retrieval authorization are tested.
- [ ] Agents/tools have bounded permissions and human approval where required.
- [ ] Model/prompt/RAG changes are regression-tested.

## AI Development Tool Hygiene
- [ ] No unnecessary development-assistant/vendor references remain in source, comments, docs, filenames, configuration, or generated artifacts.
- [ ] No unapproved AI/model/agent SDKs, libraries, integrations, hooks, or telemetry were introduced.
- [ ] Commit messages and trailers contain no unnecessary AI-tool attribution such as AI-specific Co-authored-by / Generated-by / Assisted-by entries.
- [ ] Assistant-specific hidden files, prompts, transcripts, caches, session state, and local tool artifacts are excluded unless explicitly required and reviewed.
- [ ] Any retained AI reference is either approved product functionality or has a documented exception; legitimate human authorship, licensing, provenance, and audit evidence are preserved.


## Secure Development & Zero-Day Resilience
- [ ] [ASD-001–027](../../AI-GENERATED-CODE-SECURITY.md) stage/control matrix and independent review documented.
- [ ] Agent privileges, dependencies and protected gates verified.
- [ ] External evidence bound to candidate; pending mandatory checks block production unless formally risk-accepted.
- [ ] Runtime containment, vulnerability monitoring and zero-day response verified according to risk.

## Release Gate
- [ ] Production Readiness Review approved.
- [ ] Change record / implementation plan complete.
- [ ] Rollback or roll-forward path exists.
- [ ] Monitoring is active before traffic is enabled.
- [ ] Known residual risks have named owners and expiry/review dates.

## Final Decision
**Approved / Approved with time-bound conditions / Rejected pending remediation**
