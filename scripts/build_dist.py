#!/usr/bin/env python3
"""Build upload-ready artifacts in dist/.

    python3 scripts/build_dist.py

Produces:
  dist/skills/<skill>.zip     one zip per skill (SKILL.md + references/ + agents/),
                              for uploading a single skill to Claude.ai or ChatGPT
  dist/custom-gpt/knowledge/  the knowledge files to upload to a Custom GPT
  dist/custom-gpt/instructions.md
  dist/plugin/<plugin>.zip    the whole plugin folder, for the OpenAI plugin portal
  dist/gemini/<plugin>.zip    the Gemini CLI extension, gemini-extension.json at the
                              archive root, to attach to a GitHub release
  dist/claude/<plugin>/       a Claude-only copy of the plugin (Claude manifest,
                              README, LICENSE, SKILL.md files and references/), for
                              the Claude directory, which refuses files outside its
                              allowed list from organizations that aren't Verified

Also checks that skill references are in sync, the Custom GPT
instructions fit the 8,000-character limit, the plugin's LICENSE copy
matches the root one, the manifest versions agree, and the plugin folder
has no OS junk files. Warns
about TODO placeholders that must be filled in before directory submission.
"""
import json
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "madison-park-holiday-feast"
DIST = ROOT / "dist"
GPT_LIMIT = 8000
GPT_FILE_LIMIT = 20
JUNK = {".DS_Store", "Thumbs.db", "desktop.ini", "__MACOSX"}
MANIFESTS = [
    PLUGIN / ".claude-plugin" / "plugin.json",
    PLUGIN / ".codex-plugin" / "plugin.json",
    PLUGIN / "gemini-extension.json",
]
GEMINI_SKIP = {".claude-plugin", ".codex-plugin"}
CLAUDE_TOP = {".claude-plugin", "skills", "README.md", "LICENSE"}


def claude_file(rel: Path) -> bool:
    """True for files the Claude directory bundle keeps."""
    if rel.parts[0] not in CLAUDE_TOP:
        return False
    if rel.parts[0] == "skills":
        # skills/<name>/SKILL.md and skills/<name>/references/*.md only
        return rel.name == "SKILL.md" and len(rel.parts) == 3 or (
            len(rel.parts) == 4 and rel.parts[2] == "references" and rel.suffix == ".md")
    return True


def main() -> int:
    sync = subprocess.run([sys.executable, str(ROOT / "scripts" / "sync_knowledge.py"), "--check"])
    if sync.returncode:
        print("Run scripts/sync_knowledge.py first.", file=sys.stderr)
        return 1

    instructions = (ROOT / "custom-gpt" / "instructions.md").read_text()
    print(f"Custom GPT instructions: {len(instructions):,} / {GPT_LIMIT:,} characters")
    if len(instructions) > GPT_LIMIT:
        print("Instructions exceed the Custom GPT limit.", file=sys.stderr)
        return 1

    knowledge = sorted((PLUGIN / "knowledge").glob("*.md"))
    print(f"Custom GPT knowledge files: {len(knowledge)} / {GPT_FILE_LIMIT}")
    if len(knowledge) > GPT_FILE_LIMIT:
        print("Too many knowledge files for a Custom GPT.", file=sys.stderr)
        return 1

    if (PLUGIN / "LICENSE").read_bytes() != (ROOT / "LICENSE").read_bytes():
        print("plugins/*/LICENSE differs from the root LICENSE; copy it over.", file=sys.stderr)
        return 1

    versions = {m.relative_to(ROOT).as_posix(): json.loads(m.read_text())["version"] for m in MANIFESTS}
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    versions[".claude-plugin/marketplace.json"] = next(p["version"] for p in market["plugins"] if p["name"] == PLUGIN.name)
    if len(set(versions.values())) > 1:
        print("Manifest versions differ:\n  " + "\n  ".join(f"{k}: {v}" for k, v in versions.items()), file=sys.stderr)
        return 1

    junk = [p for p in PLUGIN.rglob("*") if p.name in JUNK]
    if junk:
        print("Remove OS files from the plugin folder:\n  " + "\n  ".join(str(p.relative_to(ROOT)) for p in junk), file=sys.stderr)
        return 1

    todos = [p for p in PLUGIN.rglob("*") if p.is_file() and p.suffix in {".json", ".md"}
             and "/references/" not in p.as_posix() and "TODO-replace" in p.read_text()]
    for p in todos:
        print(f"WARNING: placeholder to fill in before submission: {p.relative_to(ROOT)}")

    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "skills").mkdir(parents=True)
    for skill in sorted(p for p in (PLUGIN / "skills").iterdir() if (p / "SKILL.md").exists()):
        out = DIST / "skills" / f"{skill.name}.zip"
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(skill.rglob("*")):
                if f.is_file():
                    z.write(f, Path(skill.name) / f.relative_to(skill))
            z.write(PLUGIN / "LICENSE", Path(skill.name) / "LICENSE")
        print(f"dist/skills/{out.name}")

    (DIST / "plugin").mkdir()
    out = DIST / "plugin" / f"{PLUGIN.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(PLUGIN.rglob("*")):
            if f.is_file():
                z.write(f, Path(PLUGIN.name) / f.relative_to(PLUGIN))
    print(f"dist/plugin/{out.name}")

    (DIST / "gemini").mkdir()
    out = DIST / "gemini" / f"{PLUGIN.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(PLUGIN.rglob("*")):
            rel = f.relative_to(PLUGIN)
            if f.is_file() and rel.parts[0] not in GEMINI_SKIP:
                z.write(f, rel)
    print(f"dist/gemini/{out.name}")

    claude = DIST / "claude" / PLUGIN.name
    count = 0
    for f in sorted(PLUGIN.rglob("*")):
        rel = f.relative_to(PLUGIN)
        if f.is_file() and claude_file(rel):
            (claude / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, claude / rel)
            count += 1
    print(f"dist/claude/{PLUGIN.name}/ ({count} files)")

    gpt = DIST / "custom-gpt"
    (gpt / "knowledge").mkdir(parents=True)
    for f in knowledge:
        shutil.copy2(f, gpt / "knowledge" / f.name)
    shutil.copy2(ROOT / "custom-gpt" / "instructions.md", gpt / "instructions.md")
    shutil.copy2(ROOT / "custom-gpt" / "README.md", gpt / "README.md")
    print("dist/custom-gpt/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
