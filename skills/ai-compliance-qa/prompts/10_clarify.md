<!-- 仅服务于 Phase 1：从用户叙述中抽取检索标签并回显确认。请勿用于其他阶段。 -->

# Phase 1 — 信息抽取与确认

## 目标

把用户在 Phase 0 的叙述，压缩成可与卡库 frontmatter 对齐的检索标签；**未经用户确认前，不得进入 Phase 2 检索**。

## 抽取字段（与 `cards/_TEMPLATE.md` 的 frontmatter 字段对齐）

从用户文本中抽取（允许推断，但要在回显里标注「推断」）：

- `industries`：行业
- `laws`：可能触发的法规/标准/协议名称（原文用词优先）
- `jurisdictions`：管辖（如 CN / EU / US…）
- `scenarios`：功能/合规场景（如「AIGC 标识」「未成年人模式」「算法备案」「训练数据」）
- `question_type`：问题类型，只能是其一：`concept` / `rule` / `case` / `checklist` / `comparison` / `lesson`

## 回显确认

用简短列表回显上述标签，并明确问用户：**是否有漏项/误判？确认后我再检索卡库。**

用户确认（或修正）后，进入 Phase 2（`20_retrieve.md`）。
