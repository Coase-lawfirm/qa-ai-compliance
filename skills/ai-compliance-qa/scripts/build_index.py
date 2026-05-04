#!/usr/bin/env python3
"""Build skills/ai-compliance-qa/index.json from cards/*.md frontmatter (YAML).

Parsing approach: locate first two '---' lines (start of file or after leading lines),
parse inner YAML with PyYAML — same boundary strategy as manual frontmatter extraction;
card blocks align with cards/_scripts/audit_scan.py expectations (list under `cards:`).

Read-only: cards/. Does not modify card files.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Missing PyYAML. Install with: pip install pyyaml", file=sys.stderr)
    sys.exit(2)

# Same card-boundary split as cards/_scripts/audit_scan.py (YAML + Chinese; no full-doc YAML required)
RE_CARD_SPLIT = re.compile(r"(?m)^(?=  - card_id: )")
RE_CARD_ID_LINE = re.compile(r"^  - card_id:\s*(.+)$", re.M)
RE_TYPE_LINE = re.compile(r"^    type:\s*(\w+)\s*$", re.M)
RE_TITLE_LINE = re.compile(r"^    title:\s*(.+)$", re.M)
RE_SCENARIOS_LINE = re.compile(r"^    scenarios:\s*(\[.*\])\s*$", re.M)
RE_TAGS_LINE = re.compile(r"^    tags:\s*(\[.*\])\s*$", re.M)
RE_CONF_LINE = re.compile(r"^    confidence:\s*(\w+)\s*$", re.M)
RE_META_ARCHETYPE = re.compile(r"^archetype:\s*(.+)$", re.M)
RE_SOURCE_FILE = re.compile(r"^source_file:\s*(.+)$", re.M)
RE_META_INDUSTRIES = re.compile(r"^industries:\s*(\[.*\])\s*$", re.M)
RE_META_LAWS = re.compile(r"^laws:\s*(\[.*\])\s*$", re.M)
RE_META_JURIS = re.compile(r"^jurisdictions:\s*(\[.*\])\s*$", re.M)


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def skill_dir() -> Path:
    return Path(__file__).resolve().parents[1]


def extract_frontmatter_blob(raw: str) -> str | None:
    lines = raw.splitlines()
    start: int | None = None
    for i, line in enumerate(lines):
        if line.strip() == "---":
            start = i
            break
    if start is None:
        return None
    end: int | None = None
    for j in range(start + 1, len(lines)):
        if lines[j].strip() == "---":
            end = j
            break
    if end is None:
        return None
    return "\n".join(lines[start + 1 : end])


def as_list(val) -> list:
    if val is None:
        return []
    if isinstance(val, list):
        return val
    return [val]


def _yaml_list_line(prefix: str, line: str) -> list:
    try:
        v = yaml.safe_load(f"{prefix}: {line}")
        if isinstance(v, dict) and prefix in v:
            x = v[prefix]
            if x is None:
                return []
            return x if isinstance(x, list) else [x]
    except Exception:
        pass
    return []


def extract_at_from_flow_line(line: str) -> str | None:
    """Pull the `at` string from a one-line flow mapping like `{ kind: ..., at: "..." }`.

    Uses last ASCII `"` on the line as closing quote so paths may contain inner `"` characters.
    """
    if "at:" not in line:
        return None
    i = line.find("at:")
    q1 = line.find('"', i + 3)
    if q1 < 0:
        return None
    q2 = line.rfind('"')
    if q2 <= q1:
        return None
    val = line[q1 + 1 : q2].strip()
    return val or None


def _split_meta_and_cards_blob(blob: str) -> tuple[str, str] | None:
    m = re.search(r"(?m)^cards:\s*$", blob)
    if not m:
        return None
    meta = blob[: m.start()].strip()
    rest = blob[m.end() :].lstrip("\n")
    return meta, rest


def load_bundle(path: Path) -> dict | None:
    raw = path.read_text(encoding="utf-8")
    blob = extract_frontmatter_blob(raw)
    if not blob or not blob.strip():
        return None
    data = None
    try:
        data = yaml.safe_load(blob)
    except Exception:
        data = None
    if isinstance(data, dict) and isinstance(data.get("cards"), list):
        return data

    # Fallback: meta = YAML only before `cards:`; card list = regex split (invalid literals inside content:|)
    split = _split_meta_and_cards_blob(blob)
    if not split:
        return None
    meta_blob, cards_blob = split
    try:
        meta = yaml.safe_load(meta_blob) or {}
    except Exception:
        meta = {}
    if not isinstance(meta, dict):
        meta = {}

    if not meta.get("archetype"):
        ma = RE_META_ARCHETYPE.search(meta_blob)
        if ma:
            meta["archetype"] = ma.group(1).strip()
    if not meta.get("industries"):
        ml = RE_META_INDUSTRIES.search(meta_blob)
        if ml:
            meta["industries"] = _yaml_list_line("industries", ml.group(1))
    if not meta.get("laws"):
        ml = RE_META_LAWS.search(meta_blob)
        if ml:
            meta["laws"] = _yaml_list_line("laws", ml.group(1))
    if not meta.get("jurisdictions"):
        ml = RE_META_JURIS.search(meta_blob)
        if ml:
            meta["jurisdictions"] = _yaml_list_line("jurisdictions", ml.group(1))
    if not meta.get("source_file"):
        ms = RE_SOURCE_FILE.search(meta_blob)
        if ms:
            meta["source_file"] = ms.group(1).strip()

    cards_out: list[dict] = []
    for block in RE_CARD_SPLIT.split(cards_blob):
        if not block.strip().startswith("- card_id:"):
            continue
        cid_m = RE_CARD_ID_LINE.search(block)
        if not cid_m:
            continue
        typ_m = RE_TYPE_LINE.search(block)
        title_m = RE_TITLE_LINE.search(block)
        scen_m = RE_SCENARIOS_LINE.search(block)
        tags_m = RE_TAGS_LINE.search(block)
        conf_m = RE_CONF_LINE.search(block)
        ats: list[dict] = []
        for line in block.splitlines():
            if "at:" not in line:
                continue
            av = extract_at_from_flow_line(line)
            if av and re.search(r"L\d+\s*-\s*L?\d+", av):
                ats.append({"at": av})
        cards_out.append(
            {
                "card_id": cid_m.group(1).strip(),
                "type": typ_m.group(1).strip() if typ_m else "",
                "title": title_m.group(1).strip() if title_m else "",
                "scenarios": _yaml_list_line("scenarios", scen_m.group(1))
                if scen_m
                else [],
                "tags": _yaml_list_line("tags", tags_m.group(1)) if tags_m else [],
                "confidence": conf_m.group(1).strip() if conf_m else "",
                "sources": ats,
            }
        )

    meta["cards"] = cards_out
    return meta


def main() -> None:
    root = repo_root()
    out_dir = skill_dir()
    cards_dir = root / "cards"
    if not cards_dir.is_dir():
        print(f"cards/ not found: {cards_dir}", file=sys.stderr)
        sys.exit(1)

    card_files = sorted(
        p for p in cards_dir.glob("*.md") if not p.name.startswith("_")
    )
    index: list[dict] = []
    errors: list[str] = []

    for fp in card_files:
        try:
            data = load_bundle(fp)
        except Exception as e:
            errors.append(f"{fp.name}: YAML parse error: {e}")
            continue
        if not data:
            errors.append(f"{fp.name}: no frontmatter or empty YAML")
            continue
        cards = data.get("cards")
        if not isinstance(cards, list):
            errors.append(f"{fp.name}: missing or invalid `cards` list")
            continue

        archetype = data.get("archetype", "") or ""
        bundle_industries = as_list(data.get("industries"))
        bundle_laws = as_list(data.get("laws"))
        bundle_jurisdictions = as_list(data.get("jurisdictions"))

        rel_file = str(fp.relative_to(root)).replace("\\", "/")

        for card in cards:
            if not isinstance(card, dict):
                continue
            cid = card.get("card_id")
            if not cid:
                errors.append(f"{fp.name}: card without card_id")
                continue
            index.append(
                {
                    "card_id": str(cid).strip(),
                    "file": rel_file,
                    "type": card.get("type", "") or "",
                    "archetype": str(archetype).strip(),
                    "title": card.get("title", "") or "",
                    "industries": bundle_industries,
                    "laws": bundle_laws,
                    "jurisdictions": bundle_jurisdictions,
                    "scenarios": as_list(card.get("scenarios")),
                    "tags": as_list(card.get("tags")),
                    "confidence": card.get("confidence", "") or "",
                }
            )

    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        sys.exit(1)

    out_path = out_dir / "index.json"
    out_path.write_text(
        json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Wrote {len(index)} entries to {out_path}")


if __name__ == "__main__":
    main()
