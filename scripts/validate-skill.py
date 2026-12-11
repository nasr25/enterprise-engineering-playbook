#!/usr/bin/env python3
"""Validate package structure and reference integrity; not semantic compliance."""
import argparse
import hashlib
import json
from pathlib import Path

def validate(root):
    root = Path(root).resolve()
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\nname: enterprise-engineering\ndescription: ") or "\n---\n" not in skill:
        raise ValueError("Invalid skill metadata")
    refs = root / "references"
    if not (refs / "routing.md").is_file():
        raise ValueError("Missing routing")
    manifest = json.loads((refs / "manifest.json").read_text(encoding="utf-8"))
    standards = refs / "standards"
    for name, digest in manifest.items():
        path = (standards / name).resolve()
        if not path.is_relative_to(standards.resolve()) or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Invalid reference: {name}")
    inventory = json.loads((refs / "rule-inventory.json").read_text(encoding="utf-8"))
    ids = {r["id"] for r in inventory}
    required = {f"DB-{i:03}" for i in range(1,238)} | {f"ASD-{i:03}" for i in range(1,28)}
    if not required <= ids:
        raise ValueError(f"Missing required IDs: {sorted(required-ids)}")
    for row in inventory:
        if row["source"] not in manifest:
            raise ValueError("Unknown rule source")
        lines = (standards / row["source"]).read_text(encoding="utf-8").splitlines()
        if row["line"] < 1 or row["line"] > len(lines) or row["id"] not in lines[row["line"]-1]:
            raise ValueError(f"Invalid rule location: {row}")
    print(f"Structural validation passed: {len(manifest)} references, {len(ids)} distinct IDs")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("package")
    validate(parser.parse_args().package)
