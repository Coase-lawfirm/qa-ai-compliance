<!-- markdownlint-disable -->
---
id: "069"
archetype: lesson_roundup
title: AI创业中使用开源AI、数据爬取，有哪些风险？｜AI合规圈下午茶精华
source_url: https://mp.weixin.qq.com/s/Xiytms3Vu4FYh1Ta3Ssxdg
source_file: store/69-AI创业中使用开源AI、数据爬取，有哪些风险？｜AI合规圈下午茶精华.md
as_of: 2026-04-20

industries: [AI创业, 开源模型, 数据获取, 爬虫, 法律AI]
laws: [开源许可证(一般), 刑法285条(提及), 数据合规/个人信息合规(一般)]
jurisdictions: [CN, Global]

primary_scenarios:
  - 创业团队用开源模型/开源代码：许可证与“传染性”风险
  - 用爬虫获取公开数据做训练/产品：来源合规与客户尽调压力
  - 监管滞后与政策收紧：历史操作的“回头刀”

cross_refs: []
cards:
  - card_id: 069-C-OpenSourceAI_DefinitionTension
    type: concept
    title: 为什么“开源AI”比传统开源更难定义？（代码之外还有数据与参数）
    tags: [开源AI, OSD, 数据, 模型参数]
    scenarios: [开源尽调, 对外宣传, 投资问答]
    confidence: high
    content: |
      **文章要点**：
      - 传统开源标准（如 OSD）主要针对源代码；但 AI 还包含大量数据信息与模型参数。\n
      - 因此出现新框架尝试重新定义开源AI（文章提到 OSI 定义、LF AI&Data 的 MOF）。\n
      - 但“开源范围过于广泛→实际应用少、推广难”的现实张力仍在。
    sources:
      - { kind: article_quote, at: "store/69 L18-L19" }

  - card_id: 069-R-OpenSource_NotRiskFree
    type: rule
    title: “开源≠无风险”：至少要做许可证条款审查（商用/署名/再分发/传染性）
    tags: [开源合规, 许可证, 商用, 署名, 传染性]
    scenarios: [产品上线, 合规自查, 法务审查]
    confidence: medium
    content: |
      **文章的最小必要提醒**：
      - 使用开源AI仍需关注许可证：能否商用？是否需保留版权声明？违反可能构成违约或侵权。\n
      - 文章还提示：开源项目可能被用于违法犯罪目的，开发者应树立警戒意识（并提到刑法 285 条第三款风险）。
    sources:
      - { kind: article_quote, at: "store/69 L20-L21" }

  - card_id: 069-L-CrawlerData_Uncertainty
    type: lesson
    title: 爬虫数据的“合规性”缺少统一定论：法律依据难找→客户尽调敏感→行业长期困惑
    tags: [爬虫, 数据来源, 不确定性, 尽调]
    scenarios: [训练数据获取, B端销售, 合规背书]
    confidence: high
    content: |
      **文章描述的行业痛点**：
      - 爬取数据是否合规尚无统一定论；很多场景难从现行法直接找到答案。\n
      - 即便未被明确禁止，客户仍可能对数据来源合法性高度敏感。\n
      - 监管层对爬虫数据持有权/使用权缺乏明确标准 → 边界模糊，形成“达摩克利斯之剑”。
    sources:
      - { kind: article_quote, at: "store/69 L34-L35" }

  - card_id: 069-L-PolicyLag_Backfire
    type: lesson
    title: 政策滞后+野蛮生长：当规则逐步落地时，历史“不合规操作”会被迫调整
    tags: [政策滞后, 监管收紧, 合规改造]
    scenarios: [合规路线图, 历史遗留整改, 风险评估]
    confidence: high
    content: |
      **文章观点**：
      - 国内 AI 监管规则普遍滞后于技术，企业容易在“野蛮生长”阶段形成合规隐患。\n
      - 随着国标/政策逐步落地，过去的“不合规操作”面临调整。\n
      - 中小企业因缺乏政策敏感度与合规资源，可能在监管收紧后成为高风险主体。
    sources:
      - { kind: article_quote, at: "store/69 L36-L37" }

  - card_id: 069-C-Explainability_AsProduct
    type: concept
    title: “可解释性”不仅是技术指标，也是一种产品：决定了企业高层是否敢用AI辅助决策
    tags: [可解释性, 决策, 企业落地]
    scenarios: [B端产品设计, 风控审批, 合规卖点]
    confidence: medium
    content: |
      **文章观点**：
      - 大模型辅助决策在技术上不难，但缺乏逻辑透明度会导致企业高层难以信任，从而阻碍落地。\n
      - 可解释性本身就是产品，需要企业重点关注。
    sources:
      - { kind: article_quote, at: "store/69 L28-L29" }
---

一句话结论：开源要看许可证；爬虫数据难在“合法性证明”；政策收紧会清算历史粗放操作。

## 遗留问题 / 待核验

- 沙龙体未给爬虫数据「证据包」模板；后续可补来源、授权链、robots/条款、范围、反爬绕过、用途限定等清单。

## Skill 可复用 Q&A（非 YAML 字段）

- **问**：公开网页爬数训练/做产品，客户最难接受什么？
- **答**：常是「合法性怎么证明」——见 `069-L-CrawlerData_Uncertainty`。

- **问**：用开源模型/代码的最小合规动作？
- **答**：「开源≠无风险」，做许可证审查（`069-R-OpenSource_NotRiskFree`）。

## 第 6 步自检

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
