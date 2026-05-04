<!-- markdownlint-disable -->
---
id: "20"
archetype: concept_explainer
title: 首个开源 AI 定义发布，Meta Llama成了伪开源
source_url: https://mp.weixin.qq.com/s/kDrxqqFq6BsypU1ABVaypQ
source_file: store/20-首个开源 AI 定义发布，Meta Llama成了伪开源.md
date_published: unknown
as_of: 2026-04-21

industries: [开源生态, 大模型, AI治理]
laws: [OSAID（OSI开源AI定义）]
jurisdictions: [US]

primary_scenarios:
  - “开源AI”对外宣传口径与合规审查
  - 大模型开源策略（数据/代码/权重）取舍
  - 训练数据公开与版权诉讼风险评估

cross_refs: []
cards:
  - card_id: 20-C-osaid-core-freedoms
    type: concept
    title: OSI 的 OSAID：开源AI系统应满足“自由使用/研究/修改/分享”，且数据、代码、参数可被修改
    tags: [OSI, OSAID, 开源AI定义, 自由, 数据代码参数]
    scenarios: [开源策略制定, 法务审核, 对外传播]
    confidence: medium
    content: |
      定义：OSI发布开源AI定义（OSAID），强调系统应可自由用于任何目的、研究并检查组件、修改（含输出）、以及共享给他人使用（无论是否修改）。
      关键点：不仅是“能下载”，还涉及对机器学习系统“数据信息/代码/参数”的可修改性与可获得性。
      启示：OSAID 把开源门槛从“开放权重”抬升到“开放数据/代码/参数能力”的组合。
    sources:
      - { kind: article_quote, at: "store/20-首个开源 AI 定义发布，Meta Llama成了伪开源.md L18-L49" }

  - card_id: 20-CP-osaid-vs-llama-license
    type: comparison
    title: 为什么按 OSAID 标准 Llama 可能“不算开源AI”：用途许可限制、不得用于改进其他模型、训练数据不可得
    tags: [Llama, 社区许可, 商业限制, 训练数据, 开源争议]
    scenarios: [竞品对标, 采购评审, 开源合规]
    confidence: medium
    content: |
      对比维度：用途与许可
      - OSAID：可自由用于任何目的，无需请求许可
      - Llama（文中例示）：月活>7亿组织需向Meta请求许可证
      对比维度：衍生与改进
      - OSAID：可自由修改系统（含输出）并共享
      - Llama（文中例示）：不得用于改进除Llama外的其他大模型
      对比维度：训练数据
      - OSAID：强调数据信息可被修改/研究
      - Llama（文中例示）：不提供训练数据访问
    sources:
      - { kind: article_quote, at: "store/20-首个开源 AI 定义发布，Meta Llama成了伪开源.md L29-L35" }
      - { kind: article_quote, at: "store/20-首个开源 AI 定义发布，Meta Llama成了伪开源.md L42-L49" }

  - card_id: 20-L-why-osaid-hard-for-llm
    type: lesson
    title: OSAID 对大模型公司难以接受：开放数据会放大版权诉讼风险与商业竞争压力
    tags: [版权诉讼, 训练数据, 商业变现, 竞争, 风险]
    scenarios: [开源路线图, 诉讼风险评估, 对外沟通]
    confidence: medium
    content: |
      场景：大模型企业普遍面临训练数据版权诉讼，且竞争激烈。
      风险点：若为满足“开源AI”定义而公开训练数据，可能在各国版权法尚未形成充分共识时显著抬升诉讼风险。
      根因：训练数据来源与合理使用边界未定，要求“完全开放”会使企业在同业与版权人面前更难自处。
      规避建议：区分开放层级（权重/代码/数据）；对外声明避免把“可下载”直接等同“完全开源”。
    sources:
      - { kind: article_quote, at: "store/20-首个开源 AI 定义发布，Meta Llama成了伪开源.md L56-L74" }

  - card_id: 20-CA-apple-dclm-open-release
    type: case
    title: 苹果 DCLM 的“接近OSAID”的开源尝试：一次性开放 data、weight models、training code（按文中描述）
    tags: [Apple, DCLM, data, weights, training code, 开源尝试]
    scenarios: [开源对标, 研发策略, 合规评审]
    confidence: low
    content: |
      案情要点：苹果推出DCLM并一次性开放 data、weight models 与 training code，所用许可为 Apple Sample Code License，整体接近 OSAID（文中判断）。
      争议焦点：许可条款是否与 OSAID 完全一致、开放范围是否可复制到其他大模型公司。
      可外推结论：具有公信力的大厂可能推动“开源AI”定义与实践进一步收敛；外推边界：具体许可差异与法律效力需逐条审阅。
    sources:
      - { kind: article_quote, at: "store/20-首个开源 AI 定义发布，Meta Llama成了伪开源.md L76-L83"}
      - { kind: article_quote, at: "store/20-首个开源 AI 定义发布，Meta Llama成了伪开源.md L84-L90" }

  - card_id: 20-R-claims-of-open-source-ai
    type: rule
    title: 对外宣称“开源AI”前应先做定义对齐：明确开放了什么（权重/代码/数据）以及使用限制
    tags: [开源口径, 合规宣传, 许可限制, 透明披露]
    scenarios: [市场传播审核, 法务审查, 开源项目发布]
    confidence: medium
    content: |
      规则一句话：不要把“可下载/可本地部署”直接等同“开源AI”；对外应明确开放层级与许可限制，并对照主流定义（如OSAID）说明差异。
      适用前提：企业计划在品牌、融资、招聘或产品宣传中使用“开源AI/开源大模型”表述。
      合规做法：列明是否开放训练数据、训练代码、权重；列明商用限制与衍生限制；必要时使用“开放权重/可用源”等更精确措辞。
      不做的后果：引发开源社区信任危机与“伪开源”争议，进而扩大声誉与合规风险。
    sources:
      - { kind: article_quote, at: "store/20-首个开源 AI 定义发布，Meta Llama成了伪开源.md L29-L35" }
      - { kind: article_quote, at: "store/20-首个开源 AI 定义发布，Meta Llama成了伪开源.md L42-L55" }
---

一句话结论：“开源AI”正在被重新定义——开放权重可能已不够，未来的争论焦点会落在训练数据与可修改性上。

## 遗留问题 / 待核验

- OSAID v1.0 原文条款与最终解释口径（文中为概括）
- Apple Sample Code License 与 OSAID 的具体差异点（如需对外结论需逐条比对）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里（许可差异待核验）
- [x] `cross_refs` 为 `[]`
- [x] qa_post 推理链要求不适用（本包非 qa_post）
- [x] 每张 case 卡的 `sources` 至少 2 条 `at`，分别覆盖案情与要旨/焦点（已满足）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）
