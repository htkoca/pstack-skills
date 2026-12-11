#!/usr/bin/env python3
"""Check marketplace packages and build one portable ZIP per plugin."""

import argparse
import json
from pathlib import Path
import re
import sys
import tomllib
from zipfile import ZIP_DEFLATED, ZipFile

from sync_plugin import generated_files, read_prompt
from check_compatibility import check_compatibility


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
EXCLUDED = {".DS_Store", "desktop.ini", "__pycache__", ".git", ".env", "node_modules", ".venv"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_links(path, boundary):
    for target in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", path.read_text(encoding="utf-8")):
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
            continue
        relative = target.split("#", 1)[0]
        resolved = (path.parent / relative).resolve()
        require(resolved.is_relative_to(boundary.resolve()), f"Link escapes package: {path}: {target}")
        require(resolved.exists(), f"Broken link: {path}: {target}")


def check_agents(plugin, codex, claude):
    require("agents" not in codex, "Codex plugins cannot register Markdown agents")
    sources = sorted((plugin / "common-agents").glob("*.md"))
    require(sources, "No shared agent definitions")
    expected = [f"./common-agents/{path.name}" for path in sources]
    require(claude.get("agents") == expected, "Claude agent paths differ from shared sources")
    require({path.name for path in (plugin / "agents").glob("*.md")} == {path.name for path in sources},
            "Grok agent copies differ from shared sources")
    require({path.stem for path in (plugin / "codex-agents").glob("*.toml")} == {path.stem for path in sources},
            "Codex agent templates differ from shared sources")
    for path in sources:
        fields, body = read_prompt(path)
        template = plugin / "codex-agents" / f'{fields["name"]}.toml'
        agent = tomllib.loads(template.read_text(encoding="utf-8"))
        require(set(agent) == {"name", "description", "developer_instructions"},
                f"Unexpected Codex agent settings: {template}")
        require(agent["name"] == fields["name"] and agent["description"] == fields["description"],
                f"Codex agent identity differs: {template}")
        require(agent["developer_instructions"] == body, f"Codex agent prompt differs: {template}")


def check_packages():
    check_compatibility(ROOT / "plugins/pstack")
    for path, content in generated_files().items():
        require(path.is_file() and path.read_text(encoding="utf-8") == content,
                f"Run scripts/sync_plugin.py: {path} is stale")
    check_links(ROOT / "README.md", ROOT)
    codex = read_json(ROOT / ".agents/plugins/marketplace.json")
    claude = read_json(ROOT / ".claude-plugin/marketplace.json")
    require(codex["name"] == claude["name"], "Marketplace names differ")
    codex_entries = {entry["name"]: entry for entry in codex["plugins"]}
    claude_entries = {entry["name"]: entry for entry in claude["plugins"]}
    require(len(codex_entries) == len(codex["plugins"]), "Duplicate Codex entries")
    require(len(claude_entries) == len(claude["plugins"]), "Duplicate Claude entries")
    require(codex_entries.keys() == claude_entries.keys(), "Marketplace plugins differ")
    packages = []
    for name, entry in codex_entries.items():
        relative = f"./plugins/{name}"
        require(entry["source"] == {"source": "local", "path": relative},
                f"{name}: unexpected Codex source")
        require(claude_entries[name]["source"] == relative,
                f"{name}: unexpected Claude source")
        plugin = ROOT / "plugins" / name
        portable = read_json(plugin / "plugin.json")
        legacy = read_json(plugin / ".codex-plugin/plugin.json")
        anthropic = read_json(plugin / ".claude-plugin/plugin.json")
        cursor = read_json(plugin / ".cursor-plugin/plugin.json")
        require(portable["$schema"] == SCHEMA, f"{name}: invalid portable schema")
        require(portable["name"] == name, f"{name}: manifest name differs")
        for key in ("name", "version", "description", "author", "repository", "license", "keywords"):
            require(portable[key] == legacy[key] == anthropic[key] == cursor[key],
                    f"{name}: {key} differs between manifests")
        interface = portable["extensions"]["com.openai"]["interface"]
        require(interface == legacy["interface"], f"{name}: OpenAI presentation differs")
        require(0 < len(interface["shortDescription"]) <= 30,
                f"{name}: subtitle must be 1–30 characters")
        require(interface["longDescription"] == portable["description"],
                f"{name}: long description differs")
        require(claude_entries[name]["description"] == portable["description"],
                f"{name}: catalog description differs")
        require(portable["description"] in (plugin / "README.md").read_text(),
                f"{name}: README summary differs")
        require(any((plugin / "skills").glob("*/SKILL.md")), f"{name}: no skills")
        require(legacy["skills"] == "./skills/", f"{name}: unexpected Codex skills path")
        require((plugin / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes(),
                f"{name}: license differs")
        check_agents(plugin, legacy, anthropic)
        for path in [plugin / "README.md", *(plugin / "docs/harness").glob("*.md")]:
            check_links(path, plugin)
        for path in (plugin / "skills").glob("*/SKILL.md"):
            read_prompt(path)
            require("[runtime guidance](../../docs/harness/README.md)" in path.read_text(),
                    f"{path}: missing runtime guidance")
        files = []
        for path in sorted(plugin.rglob("*")):
            if EXCLUDED.intersection(path.relative_to(plugin).parts):
                continue
            require(not path.is_symlink(), f"{name}: symlink cannot be packaged: {path}")
            if path.is_file():
                files.append(path)
        packages.append((plugin, portable["version"], files))
    return packages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate without building ZIPs")
    parser.add_argument("--output", type=Path, default=ROOT / "dist", help="ZIP output directory")
    args = parser.parse_args()
    packages = check_packages()
    if args.check:
        print(f"Validated both catalogs and {len(packages)} plugin packages.")
        return
    output = args.output.resolve()
    require(not output.is_relative_to(ROOT / "plugins"), "Output must be outside plugins/")
    output.mkdir(parents=True, exist_ok=True)
    for plugin, version, files in packages:
        archive = output / f"{plugin.name}-{version}.zip"
        with ZipFile(archive, "w", ZIP_DEFLATED) as package:
            for path in files:
                package.write(path, path.relative_to(plugin).as_posix())
        with ZipFile(archive) as package:
            require(package.testzip() is None, f"Invalid ZIP: {archive}")
            require("plugin.json" in package.namelist(), f"Missing manifest: {archive}")
        print(archive)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as error:
        sys.exit(f"Packaging failed: {error}")
