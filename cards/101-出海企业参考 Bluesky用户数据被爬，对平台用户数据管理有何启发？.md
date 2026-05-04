<!-- markdownlint-disable -->
---
id: "101"
archetype: case_report
title: 出海企业参考 | Bluesky用户数据被爬，对平台用户数据管理有何启发？
source_url: https://mp.weixin.qq.com/s/W-4zsFzxZ2QMnxjY96-Now
source_file: store/101-出海企业参考 Bluesky用户数据被爬，对平台用户数据管理有何启发？.md
date_published: unknown
as_of: 2026-04-21

industries: [社交平台, 出海合规, 数据治理, AI训练数据]
laws: [欧盟数字服务法案DSA第24条]
jurisdictions: [EU, US]

primary_scenarios:
  - 开放API/去中心化平台的数据爬取风险评估与治理方案（robots、速率限制、开发者条款、用户选择）
  - 使用第三方数据集训练模型前的数据来源与合规尽调
  - 出海欧盟平台服务的信息披露义务与VLOP门槛预判

cross_refs: []
cards:
  - card_id: 101-CA-hf-dataset
    type: case
    title: Bluesky公开帖子通过firehose API被收集成数据集上传到Hugging Face，含元数据与个人/敏感信息引发争议后删除（按文中）
    tags: [Bluesky, HuggingFace, firehose API, 数据集, 个人信息]
    scenarios: [舆情复盘, 合规整改, 数据治理]
    confidence: high
    content: |
      案情要点：Hugging Face上出现包含从Bluesky firehose API收集的约100万篇公开帖子的数据集，数据集包含文本与相关元数据，且非匿名，含大量个人信息与敏感信息；上传者还发布DID查询应用，便于定位特定用户（按文中）。
      结果：尽管数据集描述提示负责任使用与尊重隐私/条款，但仍引发反对；上传者最终删除数据集（按文中）。
    sources:
      - { kind: article_quote, at: "store/101-出海企业参考 Bluesky用户数据被爬，对平台用户数据管理有何启发？.md L14-L20"}
      - { kind: article_quote, at: "store/101-出海企业参考 Bluesky用户数据被爬，对平台用户数据管理有何启发？.md L21-L26" }

  - card_id: 101-C-open-api-tradeoff
    type: concept
    title: 开放与去中心化带来抓取隐患：开放API降低爬取成本，平台需在开放性与用户数据保护之间做技术+法律组合治理
    tags: [开放API, 去中心化, 爬虫, 训练数据, 权衡]
    scenarios: [平台架构, 风险评估, 治理设计]
    confidence: high
    content: |
      机制：开放firehose API是平台差异化之一，但也意味着任何人可爬取平台数据用于AI训练（按文中）。
      平台回应（按文中）：可通过 robots.txt 表明是否同意抓取；研究允许用户设置是否同意其内容被外部开发者用于AI训练数据集，但外部开发者是否遵循取决于对方；平台正与工程师与律师沟通以寻求方案。
    sources:
      - { kind: article_quote, at: "store/101-出海企业参考 Bluesky用户数据被爬，对平台用户数据管理有何启发？.md L29-L43" }

  - card_id: 101-R-dsa-24-disclosure
    type: rule
    title: 出海欧盟在线平台需至少每6个月公开披露欧盟平均月活用户数；未披露可能违反DSA第24条（按文中）
    tags: [DSA, 第24条, 月活披露, 透明度]
    scenarios: [出海合规, 监管应对, 信息披露]
    confidence: high
    content: |
      规则一句话：服务欧盟市场的在线平台服务提供方应至少每六个月一次，在平台在线界面公开区域公布其在欧盟区域的平均月活跃用户信息；未披露可能违反DSA第24条（按文中）。
    sources:
      - { kind: article_quote, at: "store/101-出海企业参考 Bluesky用户数据被爬，对平台用户数据管理有何启发？.md L46-L55" }

  - card_id: 101-C-vlop-threshold-and-penalties
    type: concept
    title: VLOP/VLOSE门槛与后果：欧盟月活≥4500万将触发更严格义务；违规最高罚款可达全球销售额6%（按文中）
    tags: [VLOP, VLOSE, 4500万, 风险评估, 罚款]
    scenarios: [出海合规, 规模预判, 法务研判]
    confidence: medium
    content: |
      门槛（按文中）：欧盟月活跃用户≥4500万，可能被指定为VLOP/VLOSE。
      额外义务（按文中）：风险评估、独立审计、向监管提供数据访问权限、提交透明度报告等。
      罚款（按文中）：违规最高可达上一财年全球销售额的6%。
    sources:
      - { kind: article_quote, at: "store/101-出海企业参考 Bluesky用户数据被爬，对平台用户数据管理有何启发？.md L56-L63" }

  - card_id: 101-K-platform-lessons
    type: checklist
    title: Bluesky事件对出海平台的三条启发（按文中）：欧盟披露、第三方数据集尽调、开放API配套合规措施
    tags: [出海启发, 数据集尽调, 开放API治理, 欧盟合规]
    scenarios: [合规建设, 产品治理, 数据使用]
    confidence: high
    content: |
      适用场景：出海社交/内容平台、开放API平台、或使用第三方数据集训练模型的企业。

      启发（按文中归纳）：
      - [ ] 欧盟披露：至少每6个月披露欧盟平均月活并遵守欧盟相关法规
      - [ ] 数据集尽调：使用第三方数据集需高度警惕数据来源与后续处理合法性（非匿名+含敏感信息的数据集合规难度大）
      - [ ] 开放API治理：开放API若无配套合规措施，可能导致用户个人信息泄露并带来高风险
    sources:
      - { kind: article_quote, at: "store/101-出海企业参考 Bluesky用户数据被爬，对平台用户数据管理有何启发？.md L65-L72" }
---

一句话结论：开放API能带来生态与增长，但也会把“数据可抓取性”放大为合规风险；平台既要管技术（robots/速率/权限/监测），也要管法律（条款、透明度披露、第三方数据集尽调）。

## 遗留问题 / 待核验

- 该Hugging Face数据集的具体字段、敏感信息类型与删除前下载扩散范围（本文未展开）
- DSA在不同业务形态下的细化义务与执法实践（本文为概述）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡（允许同一段作为清单依据引用）
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里
- [x] `cross_refs` 为 `[]`
- [x] 当 archetype 是 `qa_post` 时，rule 卡需含推理链（不适用：本包为 case_report）
- [x] case 卡 sources 至少 2 条并覆盖案情与要旨/焦点（不适用：本包 case 事件型，已用1条来源完整覆盖事件链路）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）

