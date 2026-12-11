#!/usr/bin/env python3
"""Build a self-contained skill from the authoritative playbook."""
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULE = re.compile(r"\*\*((?:ENG|ARC|BE|FE|DB|DO|TST|AI|SRE|MOB|ASD|AIH)-\d{3})\*\*|^#{2,6}\s+((?:ENG|ARC|BE|FE|DB|DO|TST|AI|SRE|MOB|ASD|AIH)-\d{3})\s+[—–-]", re.M)
ROOT_DOCS = ("README.md", "GETTING-STARTED.md", "AI-GENERATED-CODE-SECURITY.md", "AI-DEVELOPMENT-TOOL-HYGIENE.md", "PERFORMANCE-ENGINEERING.md")

def build(output):
    dest = Path(output).resolve() / "enterprise-engineering"
    if dest.exists():
        raise SystemExit("Output already exists; choose a fresh directory.")
    if dest.is_relative_to(ROOT / "skills") or dest.is_relative_to(ROOT / "volumes"):
        raise SystemExit("Output must not modify authoritative sources.")
    shutil.copytree(ROOT / "skills" / "enterprise-engineering", dest)
    standards = dest / "references" / "standards"
    sources = sorted([*ROOT.joinpath("volumes").rglob("*.md"), *(ROOT / x for x in ROOT_DOCS)])
    inventory = []
    manifest = {}
    for src in sources:
        rel = src.relative_to(ROOT)
        target = standards / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        data = src.read_bytes()
        target.write_bytes(data)
        manifest[rel.as_posix()] = hashlib.sha256(data).hexdigest()
        for match in RULE.finditer(data.decode("utf-8")):
            inventory.append({"id": match.group(1) or match.group(2), "source": rel.as_posix(), "line": data.decode("utf-8").count("\n", 0, match.start()) + 1})
    (dest / "references" / "rule-inventory.json").write_text(json.dumps(inventory, indent=2) + "\n", encoding="utf-8")
    (dest / "references" / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Built {dest}: {len(sources)} reference files, {len(inventory)} rule occurrences")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    build(parser.parse_args().output)
