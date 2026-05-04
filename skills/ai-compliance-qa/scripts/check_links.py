#!/usr/bin/env python3
"""Verify each card's sources.at line ranges exist in store/*.md.

Uses the same `at:` line pattern spirit as cards/_scripts/audit_scan.py (Lstart-Lend).
Resolves store paths: full store/… .md paths, or short prefixes like store/97 → glob store/97-*.md,
with fallback to bundle `source_file` from the same card markdown.

Exit 0 if no failures; prints card_id + at + reason for each failure.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from build_index import load_bundle, repo_root  # noqa: E402

RE_AT_TAIL = re.compile(r"\s+L(\d+)\s*-\s*L?(\d+)\s*$", re.UNICODE)


def parse_at_value(at_val: str) -> tuple[str, int, int] | None:
    s = at_val.strip().strip('"').strip("'")
    m = RE_AT_TAIL.search(s)
    if not m:
        return None
    a, b = int(m.group(1)), int(m.group(2))
    if b < a:
        a, b = b, a
    store_ref = s[: m.start()].strip()
    return store_ref, a, b


def resolve_store_path(
    root: Path, store_ref: str, bundle_source_file: str | None
) -> Path | None:
    ref = store_ref.strip()
    if not ref.startswith("store/"):
        return None
    inner = ref[len("store/") :]

    p = root / ref
    if p.is_file():
        return p

    if not inner.endswith(".md"):
        p2 = root / "store" / f"{inner}.md"
        if p2.is_file():
            return p2
        globs = list((root / "store").glob(f"{inner}-*.md"))
        if len(globs) == 1:
            return globs[0]

    if bundle_source_file:
        bf = root / bundle_source_file.strip()
        if bf.is_file():
            return bf
    return None


def main() -> None:
    root = repo_root()
    cards_dir = root / "cards"
    failures: list[str] = []
    checked = 0

    card_files = sorted(
        p for p in cards_dir.glob("*.md") if not p.name.startswith("_")
    )

    for fp in card_files:
        try:
            data = load_bundle(fp)
        except Exception as e:
            failures.append(f"{fp.name}: load_bundle error: {e}")
            continue
        if not data:
            continue
        bundle_src = data.get("source_file")
        if bundle_src is not None:
            bundle_src = str(bundle_src)
        cards = data.get("cards")
        if not isinstance(cards, list):
            continue

        for card in cards:
            if not isinstance(card, dict):
                continue
            cid = card.get("card_id", "?")
            sources = card.get("sources")
            if not isinstance(sources, list):
                continue
            for src in sources:
                if not isinstance(src, dict):
                    continue
                at_val = src.get("at")
                if not at_val:
                    continue
                checked += 1
                parsed = parse_at_value(str(at_val))
                if not parsed:
                    failures.append(
                        f"card_id={cid} file={fp.name} at={at_val!r} "
                        f"reason=cannot parse store path and Lx-Ly"
                    )
                    continue
                store_ref, line_start, line_end = parsed
                spath = resolve_store_path(root, store_ref, bundle_src)
                if spath is None:
                    failures.append(
                        f"card_id={cid} file={fp.name} at={at_val!r} "
                        f"reason=store file not found (ref={store_ref!r})"
                    )
                    continue
                lines = spath.read_text(encoding="utf-8").splitlines()
                n = len(lines)
                # Inclusive 1-based range; allow end == n+1 (common EOF off-by-one in at:)
                if line_start < 1 or line_start > n or line_end < line_start:
                    failures.append(
                        f"card_id={cid} file={fp.name} at={at_val!r} "
                        f"reason=out of range in {spath.relative_to(root)} "
                        f"(lines 1-{n}, need L{line_start}-L{line_end})"
                    )
                    continue
                if line_end > n and not (line_end == n + 1 and line_start <= n):
                    failures.append(
                        f"card_id={cid} file={fp.name} at={at_val!r} "
                        f"reason=out of range in {spath.relative_to(root)} "
                        f"(lines 1-{n}, need L{line_start}-L{line_end})"
                    )

    if failures:
        print(
            f"check_links: {len(failures)} fail(s), checked {checked} at: reference(s)",
            file=sys.stderr,
        )
        for fline in failures:
            print(fline, file=sys.stderr)
        sys.exit(1)

    print(f"check_links: 0 fail, checked {checked} at: reference(s)")


if __name__ == "__main__":
    main()
