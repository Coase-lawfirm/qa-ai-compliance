#!/usr/bin/env python3
"""
Scan cards/*.md for common quality issues.

Rules (priorities in comments):
  R1 [P0] case 卡 at 数量 < 2，或最长一条 `at` 跨度 < 4（无 at 能充分覆盖裁判要旨）
  R2 [P0] archetype: qa_post 的 rule 卡，content 里不含"推理链"
  R3 [P1] 文末"第 6 步自检"区块 [x] 条目数 < 9（自检缩水）
  R4 [P1] 一张 case 卡 content 里出现 ≥ 2 个独立案件名（多案混入）
  R5 [P2] 卡 title 无 `？`、`：` 后也无判断动词（纯名词短语）

Usage:
    python3 cards/_scripts/audit_scan.py > cards/_AUDIT_FINDINGS.md
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARDS = sorted(p for p in ROOT.glob("*.md") if not p.name.startswith("_"))

# Regex helpers
RE_CARD_SPLIT = re.compile(r"(?m)^(?=  - card_id: )")
RE_CARD_ID = re.compile(r"^  - card_id: (.+)$", re.M)
RE_TYPE = re.compile(r"^    type: (\w+)\s*$", re.M)
RE_TITLE = re.compile(r"^    title: (.+)$", re.M)
RE_ARCHETYPE = re.compile(r"^archetype: (\w+)\s*$", re.M)
RE_AT = re.compile(
    r'at:\s*"?[^"\n]*?\s+L(\d+)\s*-\s*L?(\d+)',  # at: "store/xxx Lstart-Lend" or Lx-Ly (no L on 2nd)
)
# Case-name heuristic: match contiguous substrings ending with "案"
RE_CASE_NAMES = re.compile("[\"\u201c\u300c]?([\u4e00-\u9fa5A-Za-z0-9\u00b7]+?\u6848)[\"\u201d\u300d]?")
# Title判断动词启发式
DECISION_VERBS = [
    "是", "不是", "能否", "要", "应", "应当", "需", "必须",
    "可", "不可", "为何", "为什么", "怎么", "如何", "会不会",
    "？", "?", "吗",
]


def parse_cards(raw: str):
    """Split frontmatter card blocks; yield (card_id, type, title, block_text)."""
    # Only care about YAML cards list (inside frontmatter between --- --- )
    parts = RE_CARD_SPLIT.split(raw)
    for block in parts:
        if not block.strip().startswith("- card_id:"):
            continue
        cid = RE_CARD_ID.search(block)
        typ = RE_TYPE.search(block)
        title = RE_TITLE.search(block)
        yield (
            cid.group(1).strip() if cid else "?",
            typ.group(1).strip() if typ else "?",
            title.group(1).strip() if title else "?",
            block,
        )


def get_sources_tail(block: str) -> str:
    if "sources:" not in block:
        return ""
    tail = block.split("sources:", 1)[1]
    # cut at next card_id if any (shouldn't happen since we split on it, but guard)
    m = re.search(r"(?m)^  - card_id: ", tail[1:])
    return tail[: m.start() + 1] if m else tail


def parse_at_ranges(sources_text: str):
    """Return list of (start, end) integer line ranges from 'at:' lines."""
    ranges = []
    for m in RE_AT.finditer(sources_text):
        start = int(m.group(1))
        end = int(m.group(2))
        if end < start:
            start, end = end, start
        ranges.append((start, end))
    return ranges


def extract_self_check_block(raw: str) -> str | None:
    """Grab the '## 第 6 步自检' section to count [x] lines."""
    m = re.search(r"##\s*第\s*6\s*步自检", raw)
    if not m:
        return None
    return raw[m.end():]


def count_checked_items(section: str) -> int:
    if not section:
        return 0
    # Count lines with [x] or [X]
    lines = section.splitlines()
    stop_patterns = ("##", "---")
    count = 0
    for line in lines:
        s = line.strip()
        if s.startswith(stop_patterns):
            # self-check section ended
            break
        # Count both "[x] ...; [x] ..." inline compressed lines
        count += len(re.findall(r"\[[xX]\]", line))
    return count


def title_looks_like_noun_phrase(title: str) -> bool:
    # Strip leading slug like "某案：..." keep right side
    # Simple heuristic: if title contains any decision verb OR ends with 吗/？/?
    for v in DECISION_VERBS:
        if v in title:
            return False
    return True


_VERB_OR_DEMO_BLACKLIST = (
    # 含有这些子串的"stem + 案"更像"动词+案"而非案名，排除
    "应对", "引用", "评价", "核验", "认为", "提交", "承担", "采取", "审查",
    "该", "本", "此", "涉", "处理", "代理", "发布", "讨论", "参考", "查阅",
    "虚假", "典型", "相似", "先前", "后续", "真实", "其他", "更多", "类似",
)


def scan_case_names(content: str) -> list[str]:
    """Return unique case names like '春风案'/'伴心案' appearing as plausible proper nouns.

    Heuristics:
    - stem length 2-8
    - stem not containing obvious verbs/demonstratives
    - stem starts with a non-verb Chinese char or a digit/letter
    """
    hits = RE_CASE_NAMES.findall(content)
    uniq = []
    seen = set()
    for h in hits:
        stem = h.rstrip("案")
        if not (2 <= len(stem) <= 8):
            continue
        if any(bad in stem for bad in _VERB_OR_DEMO_BLACKLIST):
            continue
        if h in seen:
            continue
        seen.add(h)
        uniq.append(h)
    return uniq


def main() -> None:
    r1_findings: list[tuple] = []  # (file, cid, at_count, min_span)
    r2_findings: list[tuple] = []  # (file, cid)
    r3_findings: list[tuple] = []  # (file, checked_count)
    r4_findings: list[tuple] = []  # (file, cid, case_names)
    r5_findings: list[tuple] = []  # (file, cid, title)

    for p in CARDS:
        raw = p.read_text(encoding="utf-8")
        archetype_m = RE_ARCHETYPE.search(raw)
        archetype = archetype_m.group(1).strip() if archetype_m else "?"

        # R3 self-check
        sc_section = extract_self_check_block(raw)
        if sc_section is not None:
            n = count_checked_items(sc_section)
            if n < 9:
                r3_findings.append((p.name, n))

        for cid, typ, title, block in parse_cards(raw):
            # R5 title noun phrase
            if title_looks_like_noun_phrase(title):
                r5_findings.append((p.name, cid, title))

            # R1 / R4 for case cards
            if typ == "case":
                src = get_sources_tail(block)
                ranges = parse_at_ranges(src)
                at_count = len(ranges)
                spans = [e - s + 1 for s, e in ranges]
                if at_count < 2:
                    r1_findings.append((p.name, cid, at_count, None))
                else:
                    max_span = max(spans)
                    if max_span < 4:
                        r1_findings.append((p.name, cid, at_count, max_span))

                # R4: multi case names in content
                # Extract content section
                cm = re.search(r"(?s)^    content: \|\s*\n(.*?)(?=\n    sources:|\n    see_also:|\n  - card_id:|\Z)", block, re.M)
                content_text = cm.group(1) if cm else ""
                names = scan_case_names(content_text)
                if len(names) >= 2:
                    r4_findings.append((p.name, cid, names))

            # R2 qa_post rule 推理链
            if archetype == "qa_post" and typ == "rule":
                cm = re.search(r"(?s)^    content: \|\s*\n(.*?)(?=\n    sources:|\n  - card_id:|\Z)", block, re.M)
                content_text = cm.group(1) if cm else ""
                if "推理链" not in content_text:
                    r2_findings.append((p.name, cid))

    # --- Print markdown report ---
    print("<!-- markdownlint-disable -->")
    print("# 卡库质量扫描 (_AUDIT_FINDINGS.md)")
    print(f"\nas_of: scanned by `cards/_scripts/audit_scan.py`；共扫描 {len(CARDS)} 份卡。\n")

    print("## R1 [P0] case 卡 `at` 异常（数量<2 或最长跨度<4 行——即无 at 能充分覆盖裁判要旨）\n")
    if not r1_findings:
        print("- （无）")
    else:
        print("| 文件 | card_id | at 数量 | 最长跨度 |")
        print("|------|---------|---------|----------|")
        for f, cid, n, span in r1_findings:
            span_s = "-" if span is None else str(span)
            print(f"| {f} | `{cid}` | {n} | {span_s} |")

    print("\n## R2 [P0] qa_post 的 rule 卡缺少“推理链”\n")
    if not r2_findings:
        print("- （无）")
    else:
        print("| 文件 | card_id |")
        print("|------|---------|")
        for f, cid in r2_findings:
            print(f"| {f} | `{cid}` |")

    print("\n## R3 [P1] 第 6 步自检 `[x]` 条目数 < 9\n")
    if not r3_findings:
        print("- （无）")
    else:
        print("| 文件 | [x] 条目数 |")
        print("|------|-----------|")
        for f, n in r3_findings:
            print(f"| {f} | {n} |")

    print("\n## R4 [P1] 一张 case 卡 content 中出现 ≥ 2 个案件名\n")
    if not r4_findings:
        print("- （无）")
    else:
        print("| 文件 | card_id | 出现的案件名 |")
        print("|------|---------|-------------|")
        for f, cid, names in r4_findings:
            print(f"| {f} | `{cid}` | {', '.join(names)} |")

    print("\n## R5 [P2] 卡 title 未用问句/判断句（纯名词短语嫌疑）\n")
    if not r5_findings:
        print("- （无）")
    else:
        print(f"共 {len(r5_findings)} 张卡（样例前 20 张）：\n")
        print("| 文件 | card_id | title |")
        print("|------|---------|-------|")
        for f, cid, t in r5_findings[:20]:
            t_short = t if len(t) <= 60 else t[:57] + "..."
            print(f"| {f} | `{cid}` | {t_short} |")
        if len(r5_findings) > 20:
            print(f"\n…（共 {len(r5_findings)} 条，已截断）")

    print("\n---\n")
    print("### 汇总")
    print(f"- R1: {len(r1_findings)}")
    print(f"- R2: {len(r2_findings)}")
    print(f"- R3: {len(r3_findings)}")
    print(f"- R4: {len(r4_findings)}")
    print(f"- R5: {len(r5_findings)}")


if __name__ == "__main__":
    main()
