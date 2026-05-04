<!-- 仅服务于 Phase 3 判定与 Phase 4a 结构化作答。请勿用于开场/升级页。 -->

# Phase 3 — 是否允许直接作答（进入 4a）

必须**同时满足**以下条件，才允许输出 Phase 4a 结构化答案（否则走 `40_escalate.md`）：

1. 至少有 1 张候选卡的 `type` 与用户 `question_type` 匹配（问规则 → `rule`/`concept`；问案例 → `case`；问清单 → `checklist`…）；
2. 卡的 `confidence` ≥ `medium`，或者能用多张 `low` 卡交叉印证；
3. 卡的 `jurisdictions` 覆盖用户问题的管辖。

任何一条不满足 → 走 Phase 4b，**不杜撰**、不「我觉得」。

---

# Phase 4a — 强制结构与硬规则

## 强制结构

```markdown
## 一句话结论
<10-30 字的判断句>

## 分点回答
1. <点 1>（依据：`card_id`，行号 `store/xxx.md Lx-Ly`）
2. <点 2>（依据：`card_id`，行号 `store/xxx.md Lx-Ly`）

## 外推边界 / 不确定事项
- <明确说"本库未覆盖 X / Y">

## 引用卡片
- `card_id_1` - <title_1>
- `card_id_2` - <title_2>
```

## 硬规则

- **每个分点必须能指向至少 1 个 card_id + sources.at**；写不出就删；
- 出现"本文""笔者""综上所述"→ 视为违规，改写；
- 超出卡库覆盖的结论，一律放到"外推边界"里老实说不确定；
- **不在正文尾部放品牌**（符合用户选的 A 方案）。

## 输出对齐

最终输出结构应与 `views/answer_card.md` 一致（字段可替换为真实内容）。
