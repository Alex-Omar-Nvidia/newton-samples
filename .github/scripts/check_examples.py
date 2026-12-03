# SPDX-FileCopyrightText: Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Validate sample layout and explicit per-sample CODEOWNERS entries."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path, PurePosixPath


def validate_examples(files: list[str], codeowners: str) -> list[str]:
    errors = []
    samples: set[str] = set()
    entry_points: set[str] = set()
    shared = {"examples/__init__.py", "examples/__main__.py"}
    for name in sorted(files):
        path = PurePosixPath(name)
        parts = path.parts
        if not parts or parts[0] != "examples" or name in shared:
            continue
        if len(parts) == 3 and path.name == "__init__.py":
            continue
        if len(parts) < 4:
            errors.append(
                f"{name}: misplaced file; put each sample and its supporting files in "
                "examples/<topic>/<example_folder>/ (see CONTRIBUTING.md)."
            )
            continue
        sample = "/".join(parts[:3])
        samples.add(sample)
        if path.match("example_*.py"):
            if len(parts) != 4:
                errors.append(
                    f"{name}: example entry points must be directly inside "
                    "examples/<topic>/<example_folder>/; remove extra directory levels."
                )
            else:
                entry_points.add(sample)

    # Exact keys intentionally exclude wildcard and topic-wide rules. Retain
    # the last occurrence, so an ownerless duplicate cannot count as owned.
    rules = {}
    for line in codeowners.splitlines():
        fields = line.split("#", 1)[0].split()
        if fields:
            rules[fields[0]] = fields[1:]

    for sample in sorted(samples):
        if sample not in entry_points:
            errors.append(
                f"{sample}/: missing a direct example_*.py entry point; expected "
                "examples/<topic>/<example_folder>/example_<name>.py."
            )
        pattern = f"/{sample}/"
        if not any(owner.startswith("@") and len(owner) > 1 for owner in rules.get(pattern, [])):
            errors.append(
                f"{sample}/: missing an explicit owned folder rule in .github/CODEOWNERS. "
                f"Add '{pattern} @your-handle'; wildcard and topic-wide rules do not count."
            )
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    # Include untracked, non-ignored files for local use as well as CI's checkout.
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z", "--", "examples"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )
    files = [name for name in result.stdout.split("\0") if name]
    codeowners = root / ".github/CODEOWNERS"
    if not codeowners.is_file():
        print("ERROR: .github/CODEOWNERS is missing; add an explicit owner rule for every sample.", file=sys.stderr)
        return 1
    errors = validate_examples(files, codeowners.read_text(encoding="utf-8"))
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        return 1
    print("All example folders follow the required layout and have explicit CODEOWNERS entries.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
