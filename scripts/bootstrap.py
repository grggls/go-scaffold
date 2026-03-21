#!/usr/bin/env python3
"""Bootstrap script for go-scaffold.

Renames all placeholder strings to match the new project name, then deletes itself.

Usage:
    python3 scripts/bootstrap.py <project-name> <github-user>

    project-name  — the new project name (e.g. "url-shortener" or "my_tool")
    github-user   — your GitHub username (e.g. "octocat")

Placeholders replaced:
    myproject                    → slug (kebab-case binary/repo name)
    GoScaffold                   → PascalCase type name
    MYPROJECT                    → UPPER_CASE env var prefix
    github.com/grggls/go-scaffold → new module path
    grggls/go-scaffold           → new GitHub repo slug
    go-scaffold                  → new repo name
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Name helpers
# ---------------------------------------------------------------------------

SKIP_DIRS = {".git", ".venv", "__pycache__", "vendor", "bin", "dist"}
SKIP_FILES = {"bootstrap.py"}

# File extensions that are plain text and safe to replace in.
TEXT_EXTENSIONS = {
    ".go", ".mod", ".sum", ".yml", ".yaml", ".md", ".txt", ".toml",
    ".json", ".sh", ".py", ".mk", "Makefile", ".gitignore",
}


def to_kebab(name: str) -> str:
    """Convert name to kebab-case (replace underscores with hyphens)."""
    return name.replace("_", "-")


def to_snake(name: str) -> str:
    """Convert name to snake_case (replace hyphens with underscores)."""
    return name.replace("-", "_")


def to_pascal(name: str) -> str:
    """Convert kebab-case or snake_case name to PascalCase."""
    parts = re.split(r"[-_]", name)
    return "".join(part.capitalize() for part in parts if part)


def to_upper(name: str) -> str:
    """Convert name to UPPER_CASE for env var prefixes."""
    return re.sub(r"[-]", "_", name).upper()


def validate_name(name: str) -> str:
    """Validate that *name* is a legal project name.

    Accepts kebab-case and snake_case identifiers.
    Rejects names that are the placeholder itself.
    """
    if not re.match(r"^[a-z][a-z0-9_-]*$", name):
        sys.exit(
            f"Error: project name {name!r} must start with a lowercase letter and "
            "contain only lowercase letters, digits, hyphens, or underscores."
        )
    if name in ("myproject", "go-scaffold"):
        sys.exit(
            f"Error: {name!r} is the scaffold placeholder — choose a real project name."
        )
    return name


# ---------------------------------------------------------------------------
# File operations
# ---------------------------------------------------------------------------

def should_skip(path: Path) -> bool:
    """Return True for paths that must not be modified."""
    parts = path.parts
    if any(part in SKIP_DIRS for part in parts):
        return True
    if path.name in SKIP_FILES:
        return True
    return False


def is_text_file(path: Path) -> bool:
    """Return True if the file should be treated as text."""
    suffix = path.suffix or path.name
    if suffix in TEXT_EXTENSIONS:
        return True
    # Makefile and similar extensionless files
    if path.name in {"Makefile", "Dockerfile", "Procfile"}:
        return True
    return False


def rename_in_file(path: Path, replacements: list[tuple[str, str]]) -> bool:
    """Apply *replacements* to *path* in-place.

    Returns True if any replacement was made, False otherwise.
    Skips binary files silently.
    """
    if not is_text_file(path):
        return False

    try:
        content = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, PermissionError):
        return False

    new_content = content
    for old, new in replacements:
        new_content = new_content.replace(old, new)

    if new_content == content:
        return False

    path.write_text(new_content, encoding="utf-8")
    return True


def rename_dir(old: Path, new: Path) -> None:
    """Rename directory *old* to *new* if *old* exists."""
    if old.exists():
        old.rename(new)
        print(f"  renamed  {old} → {new}")


# ---------------------------------------------------------------------------
# Scaffold cleanup
# ---------------------------------------------------------------------------

def cleanup_scaffold(root: Path) -> None:
    """Remove bootstrap-specific files and references after renaming.

    Deletes:
      - scripts/bootstrap.py  (this script)
      - tests/bootstrap_test.go (scaffold-only tests)
      - .claude/commands/bootstrap.md

    Prunes from Makefile:
      - The 'new' target
      - The 'bootstrap' target
      - The .PHONY entries for them

    Prunes from CLAUDE.md:
      - The bootstrap-related bullet point

    Rewrites README.md Quick Start section to developer-friendly content.
    """
    # Delete files
    for rel in [
        "scripts/bootstrap.py",
        "cmd/myproject/main_bootstrap_test.go",
        ".claude/commands/bootstrap.md",
    ]:
        p = root / rel
        if p.exists():
            p.unlink()
            print(f"  deleted  {p.relative_to(root)}")

    # Prune Makefile targets: new, bootstrap
    makefile = root / "Makefile"
    if makefile.exists():
        content = makefile.read_text(encoding="utf-8")
        content = _remove_makefile_target(content, "new")
        content = _remove_makefile_target(content, "bootstrap")
        # Clean up .PHONY line
        content = re.sub(r"\s*\bnew\b", "", content.replace(" bootstrap", ""))
        # Normalise doubled blank lines
        content = re.sub(r"\n{3,}", "\n\n", content)
        makefile.write_text(content, encoding="utf-8")
        print("  pruned   Makefile (new, bootstrap targets)")

    # Prune CLAUDE.md bootstrap bullet
    claude_md = root / "CLAUDE.md"
    if claude_md.exists():
        lines = claude_md.read_text(encoding="utf-8").splitlines(keepends=True)
        lines = [l for l in lines if "bootstrap" not in l.lower()]
        claude_md.write_text("".join(lines), encoding="utf-8")
        print("  pruned   CLAUDE.md (bootstrap references)")

    # Rewrite README Quick Start
    readme = root / "README.md"
    if readme.exists():
        _rewrite_readme_quick_start(readme)
        print("  updated  README.md (Quick Start section)")


def _remove_makefile_target(content: str, target: str) -> str:
    """Remove a named Makefile target block from *content*."""
    # Match: optional comment line(s) immediately before the target, the target
    # line, and all recipe lines (lines starting with tab) that follow.
    pattern = (
        r"(?:^##[^\n]*\n)*"          # optional comment lines
        rf"^{re.escape(target)}:[^\n]*\n"  # target line
        r"(?:\t[^\n]*\n)*"           # recipe lines
    )
    return re.sub(pattern, "", content, flags=re.MULTILINE)


def _rewrite_readme_quick_start(readme: Path) -> None:
    content = readme.read_text(encoding="utf-8")
    # Replace only the Quick Start section
    new_quick_start = (
        "## Quick Start\n\n"
        "```sh\n"
        "make dev      # install tools and git hooks\n"
        "make check    # vet + lint + test\n"
        "make build    # compile binary to ./bin/\n"
        "```\n"
    )
    content = re.sub(
        r"## Quick Start\n.*?(?=\n## |\Z)",
        new_quick_start,
        content,
        flags=re.DOTALL,
    )
    readme.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    if len(sys.argv) != 3:  # noqa: PLR2004
        sys.exit(__doc__)

    raw_name = sys.argv[1]
    github_user = sys.argv[2]

    validate_name(raw_name)

    slug = to_kebab(raw_name)          # url-shortener   (binary/repo name)
    pkg = to_snake(raw_name)           # url_shortener   (Go package dir — not used in source)
    pascal = to_pascal(raw_name)       # UrlShortener    (type names)
    upper = to_upper(raw_name)         # URL_SHORTENER   (env var prefix)
    module = f"github.com/{github_user}/{slug}"

    print(f"Bootstrapping go-scaffold → {slug}")
    print(f"  module path : {module}")
    print(f"  binary name : {slug}")
    print(f"  PascalCase  : {pascal}")
    print(f"  env prefix  : {upper}")
    print()

    # Order matters: longer/more specific strings first.
    replacements: list[tuple[str, str]] = [
        ("github.com/grggls/go-scaffold", module),
        ("grggls/go-scaffold", f"{github_user}/{slug}"),
        ("go-scaffold", slug),
        ("GoScaffold", pascal),
        ("MYPROJECT", upper),
        ("myproject", slug),
    ]

    root = Path(__file__).resolve().parent.parent

    changed: list[Path] = []
    for path in sorted(root.rglob("*")):
        if path.is_dir():
            continue
        if should_skip(path.relative_to(root)):
            continue
        if rename_in_file(path, replacements):
            changed.append(path.relative_to(root))

    print(f"Updated {len(changed)} file(s):")
    for p in changed:
        print(f"  {p}")

    # Rename cmd/myproject → cmd/<slug>
    old_cmd = root / "cmd" / "myproject"
    new_cmd = root / "cmd" / slug
    if old_cmd.exists() and old_cmd != new_cmd:
        rename_dir(old_cmd, new_cmd)

    print()
    cleanup_scaffold(root)

    print()
    print("Bootstrap complete.")
    print(f"  Next: cd ../{slug} && make dev && make check")


if __name__ == "__main__":
    main()
