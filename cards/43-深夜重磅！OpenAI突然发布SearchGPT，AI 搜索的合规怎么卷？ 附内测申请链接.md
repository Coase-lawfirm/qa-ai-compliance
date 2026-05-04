<!-- markdownlint-disable -->
---
id: "43"
archetype: product_breakdown
title: 深夜重磅！OpenAI突然发布SearchGPT，AI 搜索的合规怎么卷？ 附内测申请链接
source_url: https://mp.weixin.qq.com/s/qqYj3g4JEuyuFruu_z05ng
source_file: store/43-深夜重磅！OpenAI突然发布SearchGPT，AI 搜索的合规怎么卷？ 附内测申请链接.md
date_published: unknown
as_of: 2026-04-21

industries: [AI搜索, 内容平台, 搜索引擎]
laws: [反不正当竞争法, 网络安全法, 具有舆论属性或社会动员能力的互联网信息服务安全评估规定, 生成式人工智能服务管理暂行办法]
jurisdictions: [CN, US]

primary_scenarios:
  - AI搜索产品的内容引用边界与不正当竞争风险评估
  - 同一公司内“内容平台A→AI搜索B”复用UGC内容的授权与限度设计
  - AI搜索产品实名与安全评估/备案的合规预判

cross_refs: []
cards:
  - card_id: 43-C-searchgpt-attribution
    type: concept
    title: SearchGPT强调“清晰归属+链接”并声称爬虫用于搜索展示而不用于训练基础模型（按文中转述）
    tags: [SearchGPT, 引用归属, 外链, 爬虫, 不用于训练]
    scenarios: [产品对标, 合规宣导, 风险沟通]
    confidence: medium
    content: |
      定义：AI搜索产品在回答中内联展示引用来源，并通过侧边栏提供源链接，核心目的是让用户知道信息从何而来，并促进与发布商的连接。
      特征（按文中转述）：爬虫用于搜索并显示网站内容，不用于训练“基础模型”。
      启示：在AI搜索被频繁起诉的背景下，归属与链接既是产品体验要素，也是合规风险的关键控制点。
    sources:
      - { kind: article_quote, at: "store/43-深夜重磅！OpenAI突然发布SearchGPT，AI 搜索的合规怎么卷？ 附内测申请链接.md L50-L65" }

  - card_id: 43-R-ucl-risk-mitigation
    type: rule
    title: AI搜索概括内容的合规优化三件事：提供来源链接、控制引用合理限度、避免呈现付费内容
    tags: [不正当竞争, 合理限度, 来源链接, 付费内容]
    scenarios: [产品设计评审, 合规整改, 诉讼预防]
    confidence: high
    content: |
      规则一句话：当AI搜索的答案足以替代用户点击原文时，存在不正当竞争风险；可通过提供信息源链接、控制引用合理限度、避免呈现付费内容来降低风险。
      适用前提：产品抓取网页内容并用模型概括生成“直接答案”呈现给用户。
      合规做法：
      - 提供信息源链接以降低“完全替代”与主观故意风险
      - 控制引用合理限度（篇幅、是否引用核心观点等）
      - 避免直接呈现付费内容
      不做的后果：被内容平台主张“流量劫持/实质替代”并引发不正当竞争纠纷。
    sources:
      - { kind: article_quote, at: "store/43-深夜重磅！OpenAI突然发布SearchGPT，AI 搜索的合规怎么卷？ 附内测申请链接.md L69-L87" }

  - card_id: 43-CA-baidu-dianping-2016
    type: case
    title: 百度与大众点评不正当竞争案启示：少量点评+不全文显示+提供来源链接，难以构成实质替代
    tags: [百度地图, 大众点评, 合理限度, 来源链接, 实质替代]
    scenarios: [产品对标, 诉讼预防, 引用策略]
    confidence: medium
    content: |
      案情要点：百度地图早期版本仅提供三条来自大众点评的点评信息，每条不全文显示，并设置指向信息源网站的链接。
      裁判要旨（按文中引述）：该使用方式不足以替代大众点评网向公众提供点评信息，不会造成实质损害，不违背公认商业道德与诚实信用原则，不构成不正当竞争。
      可外推结论：AI搜索引用策略应尽量避免“可被原服务替代”的形态；外推边界：需以判决书全文为准。
    sources:
      - { kind: article_quote, at: "store/43-深夜重磅！OpenAI突然发布SearchGPT，AI 搜索的合规怎么卷？ 附内测申请链接.md L82-L85" }
      - { kind: article_quote, at: "store/43-深夜重磅！OpenAI突然发布SearchGPT，AI 搜索的合规怎么卷？ 附内测申请链接.md L84-L85" }

  - card_id: 43-R-internal-ugc-authorization
    type: rule
    title: 同一公司内“内容平台A→AI搜索B”复用创作者完整内容，关键在授权与不超出必要限度
    tags: [UGC授权, 用户协议, 流量劫持, 合理限度, 著作权]
    scenarios: [集团产品协同, 协议条款设计, 合规评审]
    confidence: medium
    content: |
      规则一句话：即便同一母公司，B产品在AI搜索中直接呈现A产品创作者完整内容，也不当然被授权；应在协议中取得授权，并控制引用不构成对原平台内容的实质替代。
      适用前提：公司同时运营内容平台与AI工具/搜索产品，计划把平台内容用于搜索答案展示。
      合规做法：在用户协议/平台规则中明确授权范围；搜索结果适度引用并引导跳转原文；将B的曝光与A的阅读/收益机制做一致性设计。
      不做的后果：可能损害创作者权益并被主张侵权或违规。
    sources:
      - { kind: article_quote, at: "store/43-深夜重磅！OpenAI突然发布SearchGPT，AI 搜索的合规怎么卷？ 附内测申请链接.md L89-L104" }

  - card_id: 43-R-ai-search-realname-forecast
    type: rule
    title: AI搜索可能被纳入更高监管要求：具舆论属性/社会动员能力时需关注实名核验与安全评估要求
    tags: [实名认证, 安全评估, 舆论属性, 注册留存]
    scenarios: [产品合规路线图, 监管预判, 上线门禁]
    confidence: low
    content: |
      规则一句话：传统搜索未必强制实名，但AI搜索作为AI生成服务，可能被认为具有舆论属性或社会动员能力，从而面临更高的实名核验与注册信息留存要求。
      适用前提：产品提供AI生成式答案并可能影响舆论或公共决策。
      合规做法：评估是否纳入安全评估规则；预留实名与留存能力；结合产品形态与监管动态分级实施。
      不做的后果：监管趋严时整改成本更高、上线不确定性更大。
    sources:
      - { kind: article_quote, at: "store/43-深夜重磅！OpenAI突然发布SearchGPT，AI 搜索的合规怎么卷？ 附内测申请链接.md L106-L123" }

  - card_id: 43-K-ai-search-compliance
    type: checklist
    title: AI搜索合规清单（链接归属/合理限度/付费内容/授权/安全与标识/实名预案）
    tags: [AI搜索, 不正当竞争, 引用, 付费墙, 实名]
    scenarios: [上线门禁, 合规整改, 竞品对标]
    confidence: medium
    content: |
      适用场景：对外提供“联网检索+概括生成答案”的AI搜索产品或功能。
      动作清单：
      - [ ] 明确归属与外链：回答中内联引用、命名归属、提供源链接侧边栏
      - [ ] 控制引用合理限度：避免大段正文与核心观点直接搬运造成实质替代
      - [ ] 避免呈现付费内容：不穿透付费墙、不展示付费章节核心内容
      - [ ] 内部UGC复用先授权：用户协议取得授权并保持“跳转原文/收益机制”一致性
      - [ ] 安全与标识：防提示词攻击、对生成内容进行标识
      - [ ] 实名预案：若监管趋严，预留实名核验与留存能力
      每项依据：
      - [ ] 文中对AI搜索不正当竞争风险、UGC复用授权、实名预判与标识要求的归纳
    sources:
      - { kind: article_quote, at: "store/43-深夜重磅！OpenAI突然发布SearchGPT，AI 搜索的合规怎么卷？ 附内测申请链接.md L69-L87" }
      - { kind: article_quote, at: "store/43-深夜重磅！OpenAI突然发布SearchGPT，AI 搜索的合规怎么卷？ 附内测申请链接.md L89-L104" }
      - { kind: article_quote, at: "store/43-深夜重磅！OpenAI突然发布SearchGPT，AI 搜索的合规怎么卷？ 附内测申请链接.md L106-L132" }
---

一句话结论：AI搜索的“合规内核”是两件事——不要让答案形态实质替代原内容平台的价值，同时把来源链接与授权边界写进产品与协议里。

## 遗留问题 / 待核验

- SearchGPT 爬虫“仅用于搜索展示、不用于训练基础模型”的官方原文与具体例外（文中为转述）
- AI搜索在国内是否会被明确纳入更高实名与安全评估要求（需持续跟踪监管动态）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里
- [x] `cross_refs` 为 `[]`
- [x] qa_post 推理链要求不适用（本包非 qa_post）
- [x] 每张 case 卡的 `sources` 至少 2 条 `at`，分别覆盖案情与要旨/焦点（已满足）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）

