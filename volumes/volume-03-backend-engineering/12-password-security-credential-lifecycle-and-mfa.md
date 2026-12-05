# Password Security, Credential Lifecycle and Multi-Factor Authentication

Rules `BE-181`–`BE-200`. Extends BE-027–038, BE-093–095, BE-133 and BE-145–180. Applies to web, mobile, APIs, administrative access and identity integrations. Local-password requirements apply only where the system owns password verification; federated systems must verify the identity provider's applicable controls rather than duplicate credential storage.

## Mandatory Rules

- **BE-181** — Applications MUST delegate authentication to an approved identity provider where available; local password stores require documented approval and ownership.
- **BE-182** — Locally verified passwords MUST be stored only as salted, adaptive password hashes. Plaintext, reversible encryption and direct fast hashes (MD5, SHA-1, SHA-256, SHA-512) MUST NOT be used as password verifiers.
- **BE-183** — Argon2id SHOULD be preferred; bcrypt or PBKDF2 MAY be used when justified by platform or compliance constraints. Use maintained framework/library implementations, never custom cryptography.
- **BE-184** — Each password verifier MUST use a unique cryptographically random salt and retain algorithm/version/work parameters. Any optional pepper MUST be protected separately in an approved secret store with a recovery/rotation plan.
- **BE-185** — Work factors MUST meet the organization's approved current cryptographic baseline, be benchmarked against representative hardware and authentication capacity, and be reviewed periodically. Document parameters and abuse resistance.
- **BE-186** — Legacy verifiers MUST have a migration plan: rehash after successful verification when parameters are outdated, or require secure reset where safe verification is impossible. Never recover plaintext or silently truncate passwords (including bcrypt input limits).
- **BE-187** — Passwords MUST NOT appear in logs, telemetry, URLs, analytics, queues, exports or test fixtures containing real credentials. Directory/SSO user passwords MUST NOT be persisted by consuming applications.
- **BE-188** — Password policy MUST support long passphrases, password managers and paste; screen new passwords against approved compromised/common-password lists without exposing credentials externally. Avoid arbitrary periodic resets absent compromise or binding policy.
- **BE-189** — Password reset and enrollment tokens MUST be unpredictable, purpose/account-bound, short-lived, single-use, securely stored and rate-limited; responses MUST resist account enumeration.
- **BE-190** — Credential changes, suspected compromise and account recovery MUST trigger risk-appropriate session/token revocation and user notification; never expose credentials in notifications.
- **BE-191** — MFA MUST be enforced for human privileged/administrative access and remote human access to production environments, including alternate login paths; exceptions require formal time-bound approval.
- **BE-192** — Other human users MUST have MFA requirements determined by documented system classification, threat model and applicable policy; high-risk access MUST require appropriate additional assurance.
- **BE-193** — Phishing-resistant MFA (FIDO2/WebAuthn or equivalent) SHOULD be preferred for privileged/high-risk access. Weaker factors require risk assessment; email/SMS codes MUST NOT be represented as phishing-resistant.
- **BE-194** — MFA enrollment, replacement, disabling and recovery MUST require appropriate identity verification, recent authentication and audit; recovery MUST NOT silently weaken required assurance.
- **BE-195** — OTP and recovery codes MUST be protected, rate-limited, expire where applicable and resist replay; recovery codes MUST be single-use and stored as protected verifiers.
- **BE-196** — Backend services MUST validate trusted identity-provider assurance claims and freshness when required; client flags, local biometrics and UI visibility MUST NOT establish server-side MFA assurance.
- **BE-197** — Sensitive operations MUST require risk-appropriate step-up authentication or transaction confirmation, bound to the intended action and freshness requirements.
- **BE-198** — All authentication routes, APIs, legacy clients, mobile flows and recovery paths MUST enforce applicable assurance requirements; machine identities MUST use scoped non-human credentials rather than interactive MFA.
- **BE-199** — Emergency access MUST be explicitly governed, restricted, monitored, tested and reviewed under ARC-162; identity-provider outages MUST NOT silently disable MFA.
- **BE-200** — Release evidence MUST include credential storage/configuration review, migration tests, reset/replay/abuse tests, MFA bypass and recovery negative tests, and assurance enforcement across applicable clients; never include secret values in evidence.

## Review Evidence

Record identity ownership, approved hashing algorithm and parameters (not hashes or secrets), credential migration strategy, MFA coverage matrix by identity and entry point, recovery and emergency access controls, negative test results and approved exceptions. Use synthetic accounts and isolated environments for tests. Existing systems require a staged migration and recovery plan before enforcing changes that could lock out users.
