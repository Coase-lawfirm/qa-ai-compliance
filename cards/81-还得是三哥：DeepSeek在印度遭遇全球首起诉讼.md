<!-- markdownlint-disable -->
---
id: "081"
archetype: case_report
title: 还得是三哥：DeepSeek在印度遭遇全球首起诉讼
source_url: https://mp.weixin.qq.com/s/bcychl7LtNT1BOVimbhnnA
source_file: store/81-还得是三哥：DeepSeek在印度遭遇全球首起诉讼.md
as_of: 2026-04-21

industries: [出海, 数据合规, 公益诉讼]
laws: [印度信息技术规则2011, 印度数字个人数据保护法2023]
jurisdictions: [IN]

primary_scenarios:
  - 出海应用在印度被挑战
  - 紧急禁令申请策略
  - 多国监管并行情报

cross_refs: []

cards:
  - card_id: 081-CA-India_PIL_DeepSeek
    type: case
    title: 印度德里高院公益诉讼（PIL）对 DeepSeek 提出了哪些核心指控？
    tags: [PIL, 数据泄露, 隐私政策]
    scenarios: [出海诉讼监控]
    confidence: high
    content: |
      **案情要点**：
      - 申请人请求限制 DeepSeek 在印度提供服务；
      - 指控包括：漏洞攻击导致在线数据泄露影响大量用户；使用条款与隐私政策未充分保护印度公民隐私；未遵守 2011 IT 规则与 2023 数字个人数据保护法关于收集、披露与安全的规定；并主张对国家主权、安全与公共秩序构成紧迫威胁（文章归纳）。

      **程序进展（文章信息）**：
      - 法院认为缺乏紧迫性，驳回提前审理请求；后续听证会日期文章载明为 2025-04-16（以法院最新日程为准）。

      **外推边界**：
      - PIL 策略与法院态度因国别差异极大，不可直接套用于其他法域。
    sources:
      - { kind: article_quote, at: "store/81-还得是三哥：DeepSeek在印度遭遇全球首起诉讼.md L12-L24"}
      - { kind: article_quote, at: "store/81-还得是三哥：DeepSeek在印度遭遇全球首起诉讼.md L25-L37" }

  - card_id: 081-L-CourtQuote_UserChoice
    type: lesson
    title: 法官对“紧急禁止 DeepSeek”的态度传递了什么信号？
    tags: [紧迫性, 用户选择]
    scenarios: [危机公关, 监管沟通叙事]
    confidence: high
    content: |
      **信息点**：
      - 文章引用法官表述：若认为 DeepSeek 有害，则可以选择不使用它。

      **经验启示**：
      - 紧急禁令路径失败时，企业可转向合规披露、漏洞修复与监管对话；同时评估其他国家并行禁令风险（文章列举多国审查现象）。
    sources:
      - { kind: article_quote, at: "store/81-还得是三哥：DeepSeek在印度遭遇全球首起诉讼.md L29-L34" }

  - card_id: 081-L-GlobalFragmentation
    type: lesson
    title: 文章如何概括 DeepSeek 在全球面临的监管环境？
    tags: [意大利, 爱尔兰, 韩国, 澳大利亚]
    scenarios: [出海合规地图]
    confidence: medium
    content: |
      **风险点**：
      - 多国/地区禁令与审查并存，中国 AI 企业出海需适应多元标准（文章结论性表述）。

      **规避建议**：
      - 建立分区域数据治理、法务响应与产品可用性策略，而不是单一全球默认配置。
    sources:
      - { kind: article_quote, at: "store/81-还得是三哥：DeepSeek在印度遭遇全球首起诉讼.md L42-L44" }
---

**一句话结论**：印度这案先把“紧急禁令”挡在门外，但多国并行的“可用性风险”才是出海常态。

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
