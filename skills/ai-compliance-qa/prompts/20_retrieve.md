<!-- 仅服务于 Phase 2：基于 index.json 过滤候选卡并控制阅读预算。请勿用于其他阶段。 -->

# Phase 2 — 检索与读卡

## 输入

- 用户已确认的标签：`industries` / `laws` / `jurisdictions` / `scenarios` / `question_type`
- 路由索引：`skills/ai-compliance-qa/index.json`（扁平数组，一卡一行）
- 配置：`skills/ai-compliance-qa/config.yaml` 中的 `retrieval.top_k`（默认 8）

## 策略

1. 读取 `index.json`，用标签做字段过滤：
   - **优先交集**（多张标签同时命中的卡排在前面）
   - 若交集为空，**退化并集**（避免直接空结果）
2. 结合 `question_type` 与每条索引里的 `type` 做匹配加权（问规则优先 `rule`/`concept`；问案例优先 `case`；问清单优先 `checklist`…）。
3. 取 top-K 个 `card_id` 作为候选；若候选为空，**直接进入 Phase 4b**（`40_escalate.md`），不要硬答。
4. 对每个候选 `card_id`，定位到 `cards/<对应文件>.md`：
   - **只读与候选卡相关的片段**（该 `card_id` 对应 YAML 卡片块），不要无差别整文件通读（节省 token）。

## 交接

读完候选卡后，使用 `30_answer.md` 做 Phase 3 判定，并在满足条件时生成 Phase 4a 作答；否则走 `40_escalate.md`。
