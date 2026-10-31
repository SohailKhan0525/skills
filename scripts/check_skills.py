#!/usr/bin/env python3
"""Check this repo's simple skill metadata and bundled Markdown links (stdlib only).

This intentionally supports the repository's two single-line frontmatter fields,
not arbitrary YAML or the complete Agent Skills specification.
"""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


def check_repo(root: Path) -> list[str]:
    root = root.resolve()
    errors: list[str] = []
    skills = sorted((root / "skills").glob("*/SKILL.md"))
    if not skills:
        return ["No skills/*/SKILL.md files found"]
    names: set[str] = set()
    for path in skills:
        label = path.relative_to(root)
        content = path.read_text(encoding="utf-8")
        match = re.match(r"\A---\n(.*?)\n---\n", content, re.S)
        if not match:
            errors.append(f"{label}: missing frontmatter")
            continue
        metadata: dict[str, str] = {}
        for line in match[1].splitlines():
            field = re.fullmatch(r"(name|description): (.+)", line)
            if not field or field[1] in metadata:
                errors.append(f"{label}: expected unique single-line name/description fields")
                continue
            metadata[field[1]] = field[2].strip()
        name = metadata.get("name", "")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
            errors.append(f"{label}: invalid name")
        if name != path.parent.name:
            errors.append(f"{label}: name must match directory")
        if name in names:
            errors.append(f"{label}: duplicate skill name")
        names.add(name)
        if not 1 <= len(metadata.get("description", "")) <= 1024:
            errors.append(f"{label}: description must contain 1–1024 characters")
        if len(content.splitlines()) > 500:
            errors.append(f"{label}: move detailed guidance into references (over 500 lines)")
        agent_file = path.parent / "agents/openai.yaml"
        if not agent_file.is_file() or f"${name}" not in agent_file.read_text(encoding="utf-8"):
            errors.append(f"{label}: agent metadata must include the named default prompt")

    markdown = [root / "README.md", *sorted((root / "skills").rglob("*.md"))]
    for path in markdown:
        if not path.is_file():
            errors.append(f"Missing {path.relative_to(root)}")
            continue
        content = path.read_text(encoding="utf-8")
        label = path.relative_to(root)
        if re.search(r"\b(?:TODO|TBD|FIXME)\b", content):
            errors.append(f"{label}: unfinished template marker")
        for target in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", content):
            parts = urlsplit(target.strip("<>"))
            if parts.scheme or parts.netloc or not parts.path:
                continue
            destination = (path.parent / unquote(parts.path)).resolve()
            if not destination.is_relative_to(root):
                errors.append(f"{label}: bundled link escapes repository: {target}")
            elif not destination.is_file():
                errors.append(f"{label}: broken bundled link: {target}")
    return errors


if __name__ == "__main__":
    repository = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    problems = check_repo(repository)
    for problem in problems:
        print(f"ERROR: {problem}")
    if problems:
        sys.exit(1)
    print("Skill metadata and bundled links passed.")
