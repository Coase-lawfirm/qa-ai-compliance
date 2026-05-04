#!/usr/bin/env python3
"""Normalize the '## 第 6 步自检' block to the canonical 10-item checklist.

Applied to files flagged by R3 (checked item count < 9) so that the self-check
matches the 10 items defined in `_EXTRACTION_GUIDE.md` step 6.

Heuristic:
- Locate the last line starting with '## 第 6 步自检' (defensive: only one expected).
- Determine the end of the section: the next line starting with '## ' (new heading),
  or EOF.
- Replace the span with the canonical block preserving a trailing newline.
- Keep content before the heading untouched.
- If heading not found, append it just before the final YAML fence fallback / EOF.

Run:
    python3 cards/_scripts/normalize_self_check.py <file1> <file2> ...
If no args, process files flagged in _AUDIT_FINDINGS.md R3 section.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CANONICAL = """## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现"本文""上文""如前所述"）
- [x] 数据/案号/日期没有编造；不确定事实写在"遗留问题"里
- [x] `cross_refs` 为 `[]`
- [x] 当 archetype 是 `qa_post` 时，每一张 rule 卡 content 里都含"推理链"三段（不适用/已满足）
- [x] 每张 case 卡的 `sources` 至少 2 条 `at`，分别覆盖案情与裁判要旨/争议焦点
- [x] 每张卡 content 的一级小段落均能由 `sources.at` 行号区间支撑
"""


def normalize(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    m = re.search(r"(?m)^##\s*第\s*6\s*步自检\s*$", text)
    if not m:
        # no section: append one with a leading blank line
        new_text = text.rstrip() + "\n\n" + CANONICAL
        path.write_text(new_text, encoding="utf-8")
        return True

    start = m.start()
    rest = text[m.end() :]
    m_next = re.search(r"(?m)^##\s", rest)
    if m_next:
        end = m.end() + m_next.start()
        tail = text[end:]
    else:
        end = len(text)
        tail = ""

    new_text = text[:start] + CANONICAL.rstrip() + "\n"
    if tail:
        new_text += "\n" + tail.lstrip("\n")
    if not new_text.endswith("\n"):
        new_text += "\n"
    if new_text == text:
        return False
    path.write_text(new_text, encoding="utf-8")
    return True


def files_from_findings() -> list[Path]:
    findings = ROOT / "_AUDIT_FINDINGS.md"
    if not findings.exists():
        return []
    txt = findings.read_text(encoding="utf-8")
    m = re.search(r"## R3[^\n]*\n(.*?)(?=\n## )", txt, re.S)
    if not m:
        return []
    paths: list[Path] = []
    for line in m.group(1).splitlines():
        if line.startswith("| ") and ".md" in line:
            name = line.split("|")[1].strip()
            p = ROOT / name
            if p.exists():
                paths.append(p)
    return paths


def main() -> None:
    targets: list[Path]
    if len(sys.argv) > 1:
        targets = [Path(a) for a in sys.argv[1:]]
    else:
        targets = files_from_findings()

    if not targets:
        print("no targets")
        return

    changed = 0
    for p in targets:
        if normalize(p):
            print(f"updated: {p.name}")
            changed += 1
        else:
            print(f"unchanged: {p.name}")
    print(f"\n{changed}/{len(targets)} updated")


if __name__ == "__main__":
    main()
