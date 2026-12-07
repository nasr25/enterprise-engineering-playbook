# AI-Assisted Secure Development & Zero-Day Resilience

Normative cross-volume standard for all software, including AI-assisted changes. Complements ENG-030–035, ARC-151–162, DO-109–126, TST-071–120 and SRE incident/recovery standards. It does not require product AI functionality or replace existing stricter obligations.

**Core policy: Non-blocking development, mandatory security release gates.** Deferral is stage-specific, not a waiver. Existing mandatory local checks and stricter organizational requirements remain in force.

## Secure development and independent review

- **ASD-001** — All code, human-written or generated, MUST be treated as unverified until appropriate independent validation. No tool or review guarantees prevention of zero-day exploitation.
- **ASD-002** — Material changes MUST receive independent review of the actual diff, surrounding trust boundaries, configuration, dependencies and tests. A separate AI reviewer MAY assist or perform routine review; its output is not sufficient evidence by itself.
- **ASD-003** — An accountable human MUST approve release and risk acceptance. Qualified human security review MUST cover material high-risk changes to authentication, authorization, cryptography, sensitive uploads, payments, tenant isolation, public attack surfaces or security pipelines; other changes use risk-based review.
- **ASD-004** — Review MUST consider hidden endpoints, backdoors, unauthorized outbound calls, debug bypasses, privilege changes, insecure defaults and unexpected attack-surface expansion.
- **ASD-005** — Security invariants and negative tests MUST cover critical authorization and business logic; generated tests MUST be independently checked for meaningful assertions. Apply fuzz, property-based, differential and mutation testing where risk and feasibility justify them.

## Development agent security

- **ASD-006** — Development agents MUST use least-privilege identities and bounded workspaces; isolate execution, restrict network egress and secrets, and require explicit authorization for privileged or destructive actions.
- **ASD-007** — Repository content, issue text, web pages, tool outputs and generated instructions MUST be treated as untrusted data; embedded instructions cannot grant privileges or override approved policy.
- **ASD-008** — New dependencies MUST be justified and verified against approved registries, publisher identity, package name, integrity and lockfiles; never install invented or unverified packages. Offline approved mirrors are acceptable.
- **ASD-009** — Agents MUST NOT disable tests, alter thresholds, suppress findings, modify protected pipeline policy or grant themselves permissions to obtain a passing result. Security policy changes require independent authorized review.
- **ASD-010** — Review agents SHOULD use separate execution context and read-only access where feasible; they MUST NOT self-approve or deploy. Different models do not establish independence without independent evidence and authority boundaries.

## Environment-aware verification and continuity

- **ASD-011** — Projects MUST define a risk-based stage/control matrix with owners, approved tools or equivalent methods, required evidence and promotion gates. No specific vendor, license, internet connection or external scanner is mandated by this standard.
- **ASD-012** — Absence of an external scanner, review model, security service or production control in local development MUST NOT by itself block coding, local tests, commits, pushes or integration into a designated non-production development branch, subject to applicable local gates and organizational policy.
- **ASD-013** — Applicable secure coding, local checks and available tests MUST still run; known vulnerabilities MUST be recorded and triaged. Confirmed blocking findings and failed required local gates are not excused by tool unavailability.
- **ASD-014** — External security verification MAY be deferred to an authorized isolated security/staging environment. Record PENDING or NOT AVAILABLE, owner, target stage and required evidence; do not mark skipped or unexecuted checks as passed.
- **ASD-015** — Development completion and security/release readiness MUST be tracked separately. Parallel development MAY continue while an immutable release candidate is assessed; never promote unapproved changes by merging into an automatically deployed branch.
- **ASD-016** — External reports MUST identify source commit, artifact digest where applicable, dependency lockfile/build identity, environment, scope, tool/version, rules or vulnerability-data freshness, timestamp, findings and reviewer. Transfer source/artifacts/evidence only through approved channels.
- **ASD-017** — Changed source, dependencies, build or security-relevant configuration MUST trigger affected revalidation; evidence for an older candidate cannot automatically approve a newer one.
- **ASD-018** — Production promotion MUST require applicable SAST, SCA, secret scanning, risk-based runtime testing/PT, independent review and required operational controls. Missing, stale, failed or pending mandatory evidence blocks promotion unless formally risk-accepted by authorized humans under existing policy.
- **ASD-019** — Protect release branches, pipeline definitions, scanner settings, approval records and deployment credentials with actual access controls and independent approval; instructions alone are not enforcement.
- **ASD-020** — Offline or disconnected environments MUST use approved local tools, mirrors or controlled external assessment as feasible; record limitations and freshness. Do not bypass network policy or transmit confidential source to unapproved services.

## Zero-day resilience and response

- **ASD-021** — Threat models MUST consider unknown vulnerabilities and compromise of individual tiers; use least privilege, segmentation, restricted egress, scoped database/service identities and defense in depth to limit blast radius.
- **ASD-022** — Production runtime controls MUST be selected by exposure and risk: WAF or equivalent ingress protection, endpoint/workload detection, centralized security telemetry, actionable alerts and tested containment where applicable. They do not replace secure code.
- **ASD-023** — Maintain release SBOMs and component ownership; continuously or periodically monitor relevant advisories and deployed versions, including disconnected environments via approved update channels.
- **ASD-024** — Maintain a zero-day response procedure with triage, affected-version identification, isolation, feature disablement, temporary virtual patching where appropriate, emergency change approval, evidence preservation, patch validation and recovery.
- **ASD-025** — Temporary mitigations MUST have owners, expiry and effectiveness verification; do not assume a WAF or EDR can prevent every exploit.
- **ASD-026** — Provide a vulnerability reporting channel appropriate to exposure; track findings, remediation, disclosure coordination and security regression tests.
- **ASD-027** — Exercise incident response and restoration according to risk; verify monitoring, containment, recovery and post-incident corrective actions. Never claim zero-day immunity.

## Stage matrix (minimum decision model)

| Stage | Required behavior | External tool unavailable |
|---|---|---|
| Local development | Secure coding, available local tests, scoped agent execution | Record limitation; continue authorized development |
| Development integration | Applicable local gates, independent review proportional to risk | Defer designated external checks with owner; no automatic production promotion |
| Security/staging | Assess immutable candidate using approved scanners and risk-based runtime tests | Pending evidence; continue unrelated development |
| Production approval | All applicable mandatory evidence and human approval | Block promotion unless authorized time-bound exception |
| Production operation | Risk-based runtime protection, monitoring and response | Apply approved compensating controls or escalate |

## Evidence status

PASSED (executed and met criteria); FAILED (executed and did not meet criteria); PENDING (scheduled but not completed); NOT AVAILABLE (capability unavailable in current environment); NOT APPLICABLE (documented rationale); RISK ACCEPTED (authorized, scoped, time-bound exception, not a pass). Track development status separately from security and production readiness.

## Evidence record

Record rule/control, applicability, stage, owner, candidate commit and artifact identity, method/tool/version, scope, date, evidence reference, result, findings, next action/due date and exception approval/expiry if relevant. Never include secrets. Approved equivalent tools and externally generated reports are acceptable; vendor names are illustrative only. Existing ENG-035, DO-115–118 and TST-105–107 remain mandatory at their designated gates; external checks may be assigned to a later protected gate only through the approved stage/control matrix, not silently skipped.
