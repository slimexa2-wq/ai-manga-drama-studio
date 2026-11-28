"""Enforceable architecture checks for ai-manga-drama-studio."""

from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"
FORBIDDEN_ROOT_FILES = ["plan.md"]


def main() -> int:
    errors: list[str] = []

    for name in FORBIDDEN_ROOT_FILES:
        if (ROOT / name).exists():
            errors.append(f"Forbidden scratch file in root: {name}")

    for py_file in sorted(SRC_DIR.glob("*.py")):
        rel = py_file.relative_to(ROOT).as_posix()
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=rel)
        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler):
                if node.type is None:
                    errors.append(f"{rel}:{node.lineno} bare except is forbidden")
                if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                    errors.append(f"{rel}:{node.lineno} silent except-pass is forbidden")

    hub_file = ROOT / "ultra_modules" / "hub.py"
    if hub_file.is_file():
        tree = ast.parse(hub_file.read_text(encoding="utf-8"), filename="ultra_modules/hub.py")
        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler) and len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                errors.append(f"ultra_modules/hub.py:{node.lineno} silent except-pass is forbidden")

    if errors:
        for err in errors:
            print(f"[ARCH-CHECK FAIL] {err}", file=sys.stderr)
        return 1
    print("arch_check OK (ai-manga-drama-studio)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
