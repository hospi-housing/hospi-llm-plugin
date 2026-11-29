"""Build the ChatGPT plugin package from this repository's Claude plugin.

The skill and the icon have one copy, in ../hospi-housing/. This script puts them next to the OpenAI manifest and MCP
configuration (../openai/) in the Agent Plugins layout OpenAI asks for, checks the listing limits of OpenAI's
submission guide, and writes dist/hospi-housing-openai.zip:

    plugin.json                        from openai/
    mcp.json                           from openai/
    skills/hospi-housing/SKILL.md      from hospi-housing/skills/
    assets/logo.png                    from hospi-housing/.claude-plugin/icon.png

Run: python3 scripts/build-openai-package.py   (from the folder above scripts/)
"""

from __future__ import annotations

import json
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAUDE = ROOT / "hospi-housing"
OPENAI = ROOT / "openai"
DIST = ROOT / "dist"

#: OpenAI's limits for the listing (developers.openai.com/apps-sdk/deploy/submission, read 2026-11-28).
LIMITS = {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80}
REQUIRED_URLS = ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL")


def check(manifest: dict, claude_manifest: dict) -> list[str]:
    problems: list[str] = []
    if manifest.get("version") != claude_manifest.get("version"):
        problems.append(
            f"version {manifest.get('version')} differs from the Claude plugin's {claude_manifest.get('version')}"
        )
    openai = manifest.get("extensions", {}).get("com.openai", {})
    interface = openai.get("interface", {})
    for field, limit in LIMITS.items():
        value = interface.get(field)
        if not isinstance(value, str) or not value:
            problems.append(f"interface.{field} is missing")
        elif len(value) > limit:
            problems.append(f"interface.{field} is {len(value)} characters, at most {limit}")
    for field in REQUIRED_URLS:
        if not str(interface.get(field, "")).startswith("https://"):
            problems.append(f"interface.{field} must be an https:// URL")
    prompts = interface.get("defaultPrompt", [])
    if len(prompts) > 3 or any(len(p) > 128 or "@" in p for p in prompts):
        problems.append("defaultPrompt: at most 3 prompts of 128 characters, no @mentions")
    cases = openai.get("review", {}).get("test_cases", {})
    if len(cases.get("positive", [])) != 5 or len(cases.get("negative", [])) != 3:
        problems.append("review.test_cases needs exactly 5 positive and 3 negative cases")
    for case in cases.get("positive", []):
        if not all(case.get(key) for key in ("description", "prompt", "tools_triggered", "expected_behavior")):
            problems.append(f"positive case {case.get('description')!r} misses a field")
    servers = json.loads((OPENAI / "mcp.json").read_text())["mcpServers"]
    if len(servers) != 1:
        problems.append("exactly one MCP server per plugin")
    for name, server in servers.items():
        if server.get("headers"):
            problems.append(f"MCP server {name} has headers: public submission rejects them")
    claude_servers = json.loads((CLAUDE / ".mcp.json").read_text())["mcpServers"]
    if {s["url"] for s in servers.values()} != {s["url"] for s in claude_servers.values()}:
        problems.append("the MCP server URL differs from the Claude plugin's")
    return problems


def main() -> int:
    manifest = json.loads((OPENAI / "plugin.json").read_text())
    claude_manifest = json.loads((CLAUDE / ".claude-plugin" / "plugin.json").read_text())
    problems = check(manifest, claude_manifest)
    if problems:
        print("Not built:\n- " + "\n- ".join(problems), file=sys.stderr)
        return 1

    staging = DIST / "hospi-housing-openai"
    shutil.rmtree(staging, ignore_errors=True)
    (staging / "assets").mkdir(parents=True)
    shutil.copy(OPENAI / "plugin.json", staging / "plugin.json")
    shutil.copy(OPENAI / "mcp.json", staging / "mcp.json")
    shutil.copytree(CLAUDE / "skills", staging / "skills")
    shutil.copy(CLAUDE / ".claude-plugin" / "icon.png", staging / "assets" / "logo.png")

    archive = DIST / "hospi-housing-openai.zip"
    archive.unlink(missing_ok=True)
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zipped:
        for path in sorted(staging.rglob("*")):
            if path.is_file():
                zipped.write(path, path.relative_to(staging).as_posix())
    print(f"Built {archive.relative_to(ROOT)}")
    for name in sorted(zipfile.ZipFile(archive).namelist()):
        print(f"  {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
