#!/usr/bin/env python3
"""Compare pinned Miuix baseline against a newer local tag/ref and report what the Skill needs to update.

Read-only against the upstream repository; never fetches from the network.

Usage:
    python scripts/check_upstream_update.py v0.9.6
    python scripts/check_upstream_update.py HEAD --miuix-dir D:\\AndroidProjects\\miuix-main
    python scripts/check_upstream_update.py v0.9.6 --output update-report.md
"""

from __future__ import annotations

import argparse
import collections
import pathlib
import re
import subprocess
import sys

SKILL_ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_MIUIX_DIR = r"D:\AndroidProjects\miuix-main"

MODULES = (
    "miuix-ui",
    "miuix-preference",
    "miuix-glass",
    "miuix-blur",
    "miuix-material",
    "miuix-squircle",
    "miuix-nav",
    "miuix-icons-symbol",
    "miuix-core",
)


def run_git(repo: pathlib.Path, *args: str) -> str:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"git {' '.join(args)} failed")
    return proc.stdout


def resolve_local_ref(repo: pathlib.Path, ref: str) -> str:
    try:
        return run_git(repo, "rev-parse", "--verify", f"{ref}^{{commit}}").strip()
    except RuntimeError as exc:
        raise SystemExit(
            f"ERROR: ref '{ref}' not found locally in {repo}.\n"
            f"Fetch it manually first (this script does not access the network).\n"
            f"Details: {exc}"
        )


def read_pinned_baseline() -> tuple[str, str]:
    skill_md = (SKILL_ROOT / "miuix-components" / "SKILL.md").read_text(encoding="utf-8")
    ver_match = re.search(r"tag `(v[^`]+)`", skill_md)
    sha_match = re.search(r"\b([0-9a-f]{40})\b", skill_md)
    if not sha_match:
        raise SystemExit("ERROR: could not locate 40-char pinned commit SHA in miuix-components/SKILL.md")
    version = ver_match.group(1) if ver_match else "unknown"
    return version, sha_match.group(1)


def parse_name_status(output: str) -> list[tuple[str, str, str | None]]:
    rows: list[tuple[str, str, str | None]] = []
    for line in output.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        status = parts[0]
        if status.startswith("R") and len(parts) >= 3:
            rows.append((status, parts[1], parts[2]))
        elif len(parts) >= 2:
            rows.append((status, parts[1], None))
    return rows


def format_status_section(title: str, rows: list[tuple[str, str, str | None]], only_adr: bool = False) -> list[str]:
    if only_adr:
        rows = [r for r in rows if r[0][0] in ("A", "D", "R")]
    lines = [f"## {title}", ""]
    if not rows:
        lines.append("_No changes._")
        lines.append("")
        return lines
    lines.append("| Status | Path |")
    lines.append("|---|---|")
    for status, old_path, new_path in rows:
        if new_path:
            lines.append(f"| `{status}` | `{old_path}` → `{new_path}` |")
        else:
            lines.append(f"| `{status}` | `{old_path}` |")
    lines.append("")
    return lines


def expand_skill_path(raw: str) -> list[str]:
    if raw.startswith("docs/demo/"):
        if "src/commonMain/kotlin/" in raw:
            return [raw]
        rest = raw[len("docs/demo/"):]
        if rest.startswith(".../"):
            rest = rest[4:]
        return [f"docs/demo/src/commonMain/kotlin/{rest}"]
    if raw.startswith("example/shared/"):
        if "src/commonMain/kotlin/" in raw:
            return [raw]
        rest = raw[len("example/shared/"):]
        if rest.startswith(".../"):
            rest = rest[4:]
        return [f"example/shared/src/commonMain/kotlin/{rest}"]
    if raw.startswith(("docs/components/", "docs/guide/")):
        return [raw]
    m = re.match(r"^(miuix-[a-z-]+)/\.\.\./(.+\.kt)$", raw)
    if m:
        mod, rest = m.group(1), m.group(2)
        return [
            f"{mod}/src/commonMain/kotlin/top/yukonga/miuix/kmp/{rest}",
            f"{mod}/src/androidMain/kotlin/top/yukonga/miuix/kmp/{rest}",
        ]
    return [raw]


def check_skill_paths(target_files: set[str]) -> list[tuple[str, int, str]]:
    path_re = re.compile(
        r"`("
        r"docs/(?:demo|components|guide)/[A-Za-z0-9_./-]+\.(?:kt|md)"
        r"|example/shared/(?:\.\.\./|src/commonMain/kotlin/)?[A-Za-z0-9_./-]+\.kt"
        r"|(?:miuix-(?:ui|preference|glass|blur|material|squircle|nav|icons-symbol|core))/\.\.\./[A-Za-z0-9_./-]+\.kt"
        r")`"
    )
    missing: list[tuple[str, int, str]] = []
    seen: set[tuple[str, str]] = set()
    # Ignore negative notes explicitly stating a demo does not exist.
    ignore_line_re = re.compile(r"no standalone|does not exist", re.IGNORECASE)

    md_files = sorted(
        p
        for sub in ("miuix-components", "miuix-guidelines")
        for p in (SKILL_ROOT / sub).rglob("*.md")
    )
    for md in md_files:
        rel = str(md.relative_to(SKILL_ROOT)).replace("\\", "/")
        for lineno, line in enumerate(md.read_text(encoding="utf-8").splitlines(), start=1):
            if ignore_line_re.search(line):
                continue
            for m in path_re.finditer(line):
                raw = m.group(1)
                if "*" in raw or "<" in raw or raw.endswith("/"):
                    continue
                if (rel, raw) in seen:
                    continue
                seen.add((rel, raw))
                candidates = expand_skill_path(raw)
                if not any(c in target_files for c in candidates):
                    missing.append((rel, lineno, raw))
    return missing


def summarize_source_modules(rows: list[tuple[str, str, str | None]]) -> list[str]:
    counts: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for status, path, _ in rows:
        if not path.endswith(".kt"):
            continue
        mod = path.split("/", 1)[0]
        if mod not in MODULES:
            continue
        if status.startswith("A"):
            counts[mod]["added"] += 1
        elif status.startswith("D"):
            counts[mod]["deleted"] += 1
        elif status.startswith("R"):
            counts[mod]["renamed"] += 1
        elif status.startswith("M"):
            counts[mod]["modified"] += 1

    lines = ["## 5. Component Source Changes by Module", ""]
    if not counts:
        lines.append("_No component `.kt` changes._")
        lines.append("")
        return lines
    lines.append("| Module | Added | Deleted | Renamed | Modified |")
    lines.append("|---|---:|---:|---:|---:|")
    for mod in sorted(counts):
        c = counts[mod]
        lines.append(f"| `{mod}` | {c['added']} | {c['deleted']} | {c['renamed']} | {c['modified']} |")
    lines.append("")
    return lines


def generate_report(target_ref: str, miuix_dir: pathlib.Path) -> str:
    if not (miuix_dir / ".git").exists():
        raise SystemExit(f"ERROR: not a git repository: {miuix_dir}")

    base_ver, base_sha = read_pinned_baseline()
    resolved_base = resolve_local_ref(miuix_dir, base_sha)
    resolved_target = resolve_local_ref(miuix_dir, target_ref)

    out: list[str] = [
        "# Upstream Miuix Update Report",
        "",
        f"- **Baseline**: `{base_ver}` (`{resolved_base[:12]}`)",
        f"- **Target**: `{target_ref}` (`{resolved_target[:12]}`)",
        f"- **Upstream repo**: `{miuix_dir}` (read-only local check)",
        "",
    ]

    if resolved_base == resolved_target:
        out.append("> Baseline and target resolve to the same commit — no diff expected.")
        out.append("")

    demo_rows = parse_name_status(
        run_git(miuix_dir, "diff", "--name-status", "-M", resolved_base, resolved_target, "--", "docs/demo/")
    )
    out.extend(format_status_section("1. `docs/demo/` Added / Deleted / Renamed", demo_rows, only_adr=True))

    example_rows = parse_name_status(
        run_git(
            miuix_dir,
            "diff",
            "--name-status",
            "-M",
            resolved_base,
            resolved_target,
            "--",
            "example/shared/src/commonMain/kotlin/",
        )
    )
    out.extend(format_status_section("2. `example/shared/` Changed Kotlin Files", example_rows, only_adr=False))

    target_tree = set(run_git(miuix_dir, "ls-tree", "-r", "--name-only", resolved_target).splitlines())
    missing_paths = check_skill_paths(target_tree)
    out.extend(["## 3. Broken Skill References at Target Ref", ""])
    if not missing_paths:
        out.append("_All checked literal `docs/`, `example/shared/`, and `<module>/.../` paths exist at target._")
    else:
        out.append("| Skill File | Line | Missing Path |")
        out.append("|---|---:|---|")
        for rel, lineno, raw in missing_paths:
            out.append(f"| `{rel}` | {lineno} | `{raw}` |")
    out.append("")

    docs_rows = parse_name_status(
        run_git(miuix_dir, "diff", "--name-status", "-M", resolved_base, resolved_target, "--", "docs/components/")
    )
    out.extend(format_status_section("4. `docs/components/` Added / Deleted / Renamed", docs_rows, only_adr=True))

    src_rows = parse_name_status(
        run_git(miuix_dir, "diff", "--name-status", "-M", resolved_base, resolved_target, "--", *MODULES)
    )
    out.extend(summarize_source_modules(src_rows))

    return "\n".join(out)


def main() -> None:
    parser = argparse.ArgumentParser(description="Check what miuix-skill needs to update for a new Miuix tag/ref.")
    parser.add_argument("target_ref", help="New local Miuix tag, branch, or commit (e.g. v0.9.6 or HEAD)")
    parser.add_argument("--miuix-dir", default=DEFAULT_MIUIX_DIR, help=f"Local miuix-main path (default: {DEFAULT_MIUIX_DIR})")
    parser.add_argument("--output", help="Optional output Markdown file path (default: stdout)")
    args = parser.parse_args()

    report = generate_report(args.target_ref, pathlib.Path(args.miuix_dir))
    if args.output:
        out_path = pathlib.Path(args.output)
        out_path.write_text(report, encoding="utf-8")
        print(f"Report written to {out_path}")
    else:
        print(report)


if __name__ == "__main__":
    main()
