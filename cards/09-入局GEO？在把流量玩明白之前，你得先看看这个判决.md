<!-- markdownlint-disable -->
---
id: "09"
archetype: case_report
title: 入局GEO？在把流量玩明白之前，你得先看看这个判决
source_url: https://mp.weixin.qq.com/s/fFBtWaCU0KWV7qgUKCAO3g
source_file: store/09-入局GEO？在把流量玩明白之前，你得先看看这个判决.md
date_published: unknown
as_of: 2026-04-21

industries: [AI内容生成, SEO/GEO, 软件行业]
laws: [反不正当竞争法]
jurisdictions: [CN]

primary_scenarios:
  - GEO/SEO 服务中用 AI 批量生成“伪测评”内容的合规评估
  - 竞品关键词引流与“流量截取”风险识别
  - AI搜索时代内容策略从“刷量”转向“提质”

cross_refs: []
cards:
  - card_id: 09-CA-wuxi-ai-eval-articles-unfair-competition
    type: case
    title: 无锡新吴法院：AI批量生成友商测评文章并嵌推广信息截流，构成不正当竞争
    tags: [不正当竞争, 伪测评, 流量截取, 关键词, 数据污染]
    scenarios: [GEO业务风控, 市场投放合规, 法务合规培训]
    confidence: medium
    content: |
      案情要点：B公司搭建“AI测评文章生产线”，以友商品牌/关键词生成大量“测评”文章，并在页面前后嵌入自家产品推广链接，用于引流转化。
      争议焦点：未诋毁友商的“客观介绍”是否构成攀附商誉与不正当竞争；是否造成竞争秩序与消费者权益损害。
      裁判要旨：法院认为该行为本质为借助AI批量生成含他人品牌关键词内容以实现推广，属于流量截取；未基于真实体验生成内容，违背诚实信用与商业道德；造成交易机会减少、低质信息“数据污染”、扰乱搜索算法并损害市场竞争秩序。
      可外推结论：用AI做“文海战术”的友商关键词截流，即便不直接诋毁，也可能因流量截取+虚假/非真实体验评价被认定不正当竞争；外推边界：具体适用要结合内容真实性、呈现方式与损害证据。
    sources:
      - { kind: article_quote, at: "store/09-入局GEO？在把流量玩明白之前，你得先看看这个判决.md L16-L33" }
      - { kind: article_quote, at: "store/09-入局GEO？在把流量玩明白之前，你得先看看这个判决.md L41-L58" }

  - card_id: 09-R-ai-content-must-not-ride-on-competitor-brand
    type: rule
    title: 用友商品牌关键词批量造“伪测评”引流，可能被认定为搭便车式营销与不正当竞争
    tags: [搭便车, 友商关键词, 引流, 内容真实性, 商业道德]
    scenarios: [GEO服务设计, 市场投放策略, 合规评审]
    confidence: medium
    content: |
      规则一句话：以友商品牌/关键词为标题批量生成测评文章并嵌入自家推广信息，若并非基于真实体验，容易被认定为借他人商誉截流，构成不正当竞争风险。
      适用前提：面向搜索流量进行规模化内容发布，且内容围绕竞争对手品牌/产品以实现转化。
      合规做法：避免将友商品牌作为流量入口进行“伪测评”；如确需对比，应基于真实体验与可核验事实，避免误导性呈现与暗度陈仓式引流链接。
      不做的后果：交易机会损失、竞争秩序破坏等可构成损害后果并触发民事责任。
    sources:
      - { kind: article_quote, at: "store/09-入局GEO？在把流量玩明白之前，你得先看看这个判决.md L26-L33" }
      - { kind: article_quote, at: "store/09-入局GEO？在把流量玩明白之前，你得先看看这个判决.md L45-L58" }

  - card_id: 09-L-seo-to-geo-quality-shift
    type: lesson
    title: AI搜索时代“刷量”策略可能失效：低质伪测评不仅引发法律风险，还可能被AI搜索过滤
    tags: [AI搜索, RAG, 内容质量, 权威性, 过滤]
    scenarios: [内容增长策略, GEO方法论, 业务转型]
    confidence: low
    content: |
      场景：用AI快速生成海量页面抢占关键词排名，试图在AI搜索时代继续复制传统SEO打法。
      风险点：低质量、非权威的批量内容可能在AI搜索的索引/排序中被识别与过滤，商业效果下降，同时法律风险上升。
      根因：把“信息数量”当作核心资产，忽视“权威性/时效性/匹配度/质量”成为新门槛。
      规避建议：从“文海战术”转为结构化高质量内容；在合规框架下与权威媒体/垂类官方媒体合作提升语义价值。
    sources:
      - { kind: article_quote, at: "store/09-入局GEO？在把流量玩明白之前，你得先看看这个判决.md L73-L80" }
      - { kind: article_quote, at: "store/09-入局GEO？在把流量玩明白之前，你得先看看这个判决.md L89-L92" }

  - card_id: 09-K-geo-compliance-checklist
    type: checklist
    title: GEO/SEO 服务的合规自查清单（竞品内容与引流风险）
    tags: [GEO, SEO, 不正当竞争, 关键词, 内容合规]
    scenarios: [服务交付前自查, 客户方案评审, 风险审计]
    confidence: medium
    content: |
      适用场景：为客户提供 SEO/GEO 增长服务，计划用AI生成内容矩阵获取搜索流量。
      动作清单：
      - [ ] 是否使用竞争对手品牌名/商标作为关键词与标题入口（高风险点）
      - [ ] 内容是否基于真实体验/可核验事实（避免“伪测评”）
      - [ ] 是否在竞品介绍页面暗插自家推广链接或诱导性转化信息
      - [ ] 规模化发布是否造成低质信息泛滥与“数据污染”
      - [ ] 有无可替代的“提质”路径（权威合作、结构化内容、专业深度）
      每项依据：
      - [ ] 法院对“流量截取/违背商业道德/数据污染/竞争秩序破坏”的认定逻辑
    sources:
      - { kind: article_quote, at: "store/09-入局GEO？在把流量玩明白之前，你得先看看这个判决.md L41-L58" }
      - { kind: article_quote, at: "store/09-入局GEO？在把流量玩明白之前，你得先看看这个判决.md L83-L92" }
---

一句话结论：GEO如果走“友商关键词+AI伪测评+暗插转化”的捷径，既可能被判不正当竞争，也可能在AI搜索时代失去效果；可持续的策略是“提质而非刷量”。

## 遗留问题 / 待核验

- 判决案号、裁判要点原文与救济结果（文中为概括性描述）
- “AI搜索更偏好高权威/高时效/高匹配/高质量”的具体平台口径与实证数据（文中为判断性分析）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 数据/日期没有编造；不确定事实写在“遗留问题”里
- [x] `cross_refs` 为 `[]`
- [x] 当 archetype 是 `qa_post` 时每张 rule 必有推理链（本包非 qa_post）
- [x] 每张 case 卡的 `sources` 至少 2 条 `at`，分别覆盖案情与要旨/焦点（已满足）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）
