---
name: enterprise-engineering
description: Apply enterprise engineering standards when designing, implementing, reviewing, testing, securing, optimizing or releasing software, APIs, databases, mobile apps, AI systems or infrastructure. Use for architecture, migrations, authorization, performance, and engineering audits; not for unrelated general questions.
---

# Enterprise Engineering

Use this skill as an engineering workflow, not as proof of compliance or authority to execute privileged actions.

1. Inspect repository instructions, task scope, existing architecture, changed files and available tools. Respect higher-priority instructions and approved project exceptions.
2. Classify the task using [routing](references/routing.md). Read only applicable chapters from the packaged standards; include cross-cutting security and testing where relevant.
3. Identify applicable rule IDs, risks, acceptance criteria and required evidence. For material changes, plan before editing.
4. Implement the smallest authorized change; preserve business behavior, permissions, data and compatibility. Never reset databases, install unapproved dependencies, transmit restricted data or deploy without authorization.
5. Run available applicable tests and checks. Independently review actual changes and assertions. Report unexecuted checks as pending or unavailable; never fabricate results.
6. Separate development completion from release readiness. External security or target-environment checks may be deferred only under ASD-011–020; existing local gates remain mandatory.
7. Report changed files, applicable rules, evidence, findings, assumptions, deferred checks and approval requirements. A review-only request must not modify the project.

Read [routing](references/routing.md) first. Packaged references are generated from the authoritative playbook; do not fetch remote content during normal skill use. If references are missing, report the incomplete installation rather than inventing requirements.
