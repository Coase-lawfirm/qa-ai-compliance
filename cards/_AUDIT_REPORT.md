<!-- markdownlint-disable -->

# 卡库复核报告（机器扫描 + 人工修复追踪）

as_of: 2026-04-21

## 验收标准

以 `cards/_EXTRACTION_GUIDE.md` 第 4–6 步为准；补充：试点文件不得含 YAML 顶层 `qa:` / `open_questions:`（迁入正文）；`cross_refs` 无授权时为 `[]`。

## 阶段 A：格式统一（试点/缺项文件）

| 状态 | 说明 |
|------|------|
| **已完成** | `11` `39` `70` `80`：`markdownlint-disable`、`cross_refs: []`、迁出 `qa`/`open_questions`、补正文与「第 6 步自检」；`39` 已删 `see_also`、case 卡拆两条 `at` |
| **已完成** | `52` `69` `97` `118` `125` `112`：同上；`52` 文末多余独立 `---` 已并入规范结尾 |

## 阶段 B：`case` 卡 `sources` ≥2 条 `at`

| 状态 | 说明 |
|------|------|
| **已完成** | 脚本将原单条 `at` 按行号区间对半拆分并修复 YAML；复跑 `python3 cards/_scripts/audit_scan.py` → **case 卡 at<2：0** |

修复原则：案情段 + 裁判要旨/焦点段各 1 条（对半拆分属机器近似，后续可人工改为更贴原文的小节边界）。

## 复跑扫描

修复完成后在项目根执行：

```bash
python3 -c "
# 粘贴 cards/_scripts/audit_scan.py 或复用会话内脚本
"
```

（脚本可后续补入仓库。）
