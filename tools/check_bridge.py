#!/usr/bin/env python3
"""Static consistency checks for the GM online-bridge registry.

The bridge has two halves that must agree:

* the C side (``src/db_online.c``) inserts into ``dnf_gm_online_vN`` with an
  operation name, and
* the game-side Lua worker (``src/gm_bridge.lua``) declares the same
  version/operation table and creates the matching tables.

A mismatch does not break the build; it only fails at runtime on a live
server, which is exactly the kind of defect this check exists to catch.

Exit code 0 when both halves agree, 1 on drift. UI/README gaps are warnings:
they are known and tracked separately, but they must not hide a hard error.

Standard library only; runs on the same Python as the regression suite.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_ONLINE = ROOT / "src" / "db_online.c"
BRIDGE_PROTO = ROOT / "src" / "bridge_proto.h"
LUA_BRIDGE = ROOT / "src" / "gm_bridge.lua"
UI_CHAR = ROOT / "src" / "ui_char.c"
README = ROOT / "README.md"


def c_registry(text: str) -> dict[int, set[str]]:
    """Map version -> operations passed to online_submit()."""
    registry: dict[int, set[str]] = {}
    for match in re.finditer(r"online_submit\s*\(", text):
        start = match.end()
        depth = 1
        i = start
        while i < len(text) and depth:
            if text[i] == "(":
                depth += 1
            elif text[i] == ")":
                depth -= 1
            i += 1
        args = [part.strip() for part in text[start : i - 1].split(",")]
        if len(args) < 5:
            continue
        version_arg = args[-3]
        if not version_arg.isdigit():
            continue
        ops = set(re.findall(r'"(\w+)"', args[-4]))
        registry.setdefault(int(version_arg), set()).update(ops)
    return registry


def lua_registry(text: str) -> dict[int, set[str]]:
    block = text.split("local queues = {", 1)[1].split("\n        }", 1)[0]
    registry: dict[int, set[str]] = {}
    for match in re.finditer(r'\{version=(\d+),.*?operations="([^"]*)"', block):
        registry[int(match.group(1))] = set(re.findall(r"'(\w+)'", match.group(2)))
    return registry


def c_version_bounds(text: str) -> set[int]:
    """The literal upper bounds written next to the version loops."""
    return {int(value) for value in re.findall(r"(?:v|version)<=(\d+)", text)}


def bridge_version_max(text: str) -> int | None:
    """BRIDGE_VERSION_MAX from src/bridge_proto.h, if present."""
    match = re.search(r"#define\s+BRIDGE_VERSION_MAX\s+(\d+)", text)
    return int(match.group(1)) if match else None


def effective_bounds(db_text: str, proto_text: str) -> set[int]:
    """Bound values the C side declares, literal or via BRIDGE_VERSION_MAX."""
    bounds = c_version_bounds(db_text)
    declared = bridge_version_max(proto_text)
    if declared is not None:
        bounds |= {declared}
    return bounds


def ui_versions(text: str) -> set[int]:
    body = text.split("static int gm_bridge_version", 1)[1].split("\n}", 1)[0]
    return {int(value) for value in re.findall(r"return (\d+);", body)}


def readme_versions(text: str) -> set[int]:
    return {int(value) for value in re.findall(r"\bv(\d{1,2})\b", text)}


def compare(
    c: dict[int, set[str]],
    lua: dict[int, set[str]],
    bounds: set[int],
    ui: set[int],
    readme: set[int],
) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for the two registries and their mirrors."""
    errors: list[str] = []
    warnings: list[str] = []

    for version in sorted(c):
        for op in sorted(c[version] - lua.get(version, set())):
            errors.append(f"v{version} operation '{op}' is not declared in gm_bridge.lua")

    for version in sorted(set(lua) - set(c)):
        errors.append(f"gm_bridge.lua declares v{version} but src/db_online.c never uses it")

    top = max(lua) if lua else 0
    if bounds != {top}:
        errors.append(
            "version bound literals in src/db_online.c are "
            f"{sorted(bounds)}, expected only {top}"
        )

    missing_ui = sorted(set(lua) - ui)
    if missing_ui:
        warnings.append(
            "ui_char.c gm_bridge_version does not map "
            + ", ".join(f"v{version}" for version in missing_ui)
        )

    missing_readme = sorted(set(lua) - readme)
    if missing_readme:
        warnings.append(
            "README does not mention "
            + ", ".join(f"v{version}" for version in missing_readme)
        )
    return errors, warnings


def main() -> int:
    db_text = DB_ONLINE.read_text(encoding="utf-8")
    lua_text = LUA_BRIDGE.read_text(encoding="utf-8")
    c = c_registry(db_text)
    lua = lua_registry(lua_text)
    bounds = effective_bounds(db_text, BRIDGE_PROTO.read_text(encoding="utf-8"))
    errors, warnings = compare(
        c,
        lua,
        bounds,
        ui_versions(UI_CHAR.read_text(encoding="utf-8")),
        readme_versions(README.read_text(encoding="utf-8")),
    )

    for message in warnings:
        print(f"warning: {message}")
    for message in errors:
        print(f"error: {message}")
    operations = sum(len(ops) for ops in lua.values())
    print(
        f"bridge check: {len(lua)} versions, {operations} operations, "
        f"{len(errors)} errors, {len(warnings)} warnings -> "
        + ("FAILED" if errors else "ok")
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
