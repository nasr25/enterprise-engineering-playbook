# Engineering Harness — private-use pilot

Phase 1: portable skill, local packaging, rule inventory and deterministic structural validation. This is not a runtime sandbox, policy enforcement engine or agent orchestrator.

The Markdown playbook remains authoritative. Generated inventory records rule IDs, exact source text and source paths; it does not infer severity, applicability or pass/fail. Future reviewed policy metadata and validators must distinguish automated evidence from human judgment.

Build using Python 3.10+ standard library:
```sh
python3 scripts/build-skill.py --output ./build
python3 scripts/validate-skill.py ./build/enterprise-engineering
```

The output directory must not already contain enterprise-engineering. The package is self-contained and requires no network to read. The agent itself may still require a model service. Install the generated directory using the agent's supported skill location; verify discovery in the installed version. Do not install the source-only skill directory.

Pilot scope: local usage only. No public release, license change, repository visibility change, telemetry, external service, hooks, automatic deployment or new permissions. Future phases require actual evaluation on target agents.
