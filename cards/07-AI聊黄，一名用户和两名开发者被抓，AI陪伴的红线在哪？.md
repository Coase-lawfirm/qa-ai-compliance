<!-- markdownlint-disable -->
---
id: "07"
archetype: case_report
title: AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？
source_url: https://mp.weixin.qq.com/s/jH2uirDL_tAWPMer6VMH_w
source_file: store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md
date_published: 2026-01-14
as_of: 2026-04-21

industries: [AI陪伴, 生成式AI, 内容安全]
laws: [刑法367条, 淫秽及色情出版物认定规定, 两高互联网淫秽电子信息司法解释, 生成式人工智能服务管理暂行办法]
jurisdictions: [CN]

primary_scenarios:
  - AI陪伴/虚拟角色产品的涉黄刑事风险评估
  - 系统提示词与内容安全的“实质控制”认定
  - 一对一内容是否构成“传播”的边界判断

cross_refs: []
cards:
  - card_id: 07-CA-alien-chat-obscene-criminal
    type: case
    title: Alien Chat 涉黄案：法院将涉黄聊天记录认定为“淫秽电子文章”，并以制作淫秽物品牟利罪定罪
    tags: [AI陪伴, 涉黄, 制作淫秽物品牟利罪, 聊天记录, 系统提示词]
    scenarios: [产品合规风控, 刑事风险预警, 内容安全复盘]
    confidence: medium
    content: |
      案情要点：AI陪伴应用 Alien Chat 提供虚拟角色与大模型实时聊天；案发后两名开发运营者被捕，一审认定构成制作淫秽物品牟利罪并判刑；另有一名“创作者用户”因角色与激励机制被追究刑责（取保候审）。
      争议焦点：用户与AI聊天记录是否属于“淫秽物品”；谁是淫秽内容的“制作者”（用户/模型方/应用方/服务方）；一对一聊天是否构成“传播”。
      裁判要旨：法院认为聊天记录中存在大量具体描绘性行为或露骨宣扬色情内容，可认定为“诲淫性的电子文章”；并认为被告通过编写/修改系统提示词突破道德限制，对输出具有实质控制能力，符合“制作”特征；一对一封闭互动不具典型传播性，倾向按“制作”评价。
      可外推结论：当产品被设计/优化为持续输出淫秽内容，且运营方对输出具有可控性与可预测性时，刑事风险显著；外推边界：二审结果与最终事实认定需以公开裁判文书为准。
    sources:
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L10-L26" }
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L45-L49" }
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L73-L78" }
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L100-L105" }

  - card_id: 07-C-chat-records-as-obscene-material
    type: concept
    title: “聊天记录”也可能被解释为“其他淫秽物品”：关键看是否具体描绘性行为并宣扬色情
    tags: [淫秽物品定义, 电子信息, 聊天记录, 司法解释]
    scenarios: [内容合规培训, 风险识别, 合规咨询]
    confidence: medium
    content: |
      定义：刑法将淫秽物品界定为具体描绘性行为或露骨宣扬色情的内容；司法解释将“其他淫秽物品”扩展到互联网/移动终端的文章、短信息等电子信息。
      判断要点：不以载体形式（书刊/影片等）为唯一限制，核心在内容是否达到“诲淫性”与具体描绘程度。
      注意：文章提到对“聊天记录更像短信息”的形式匹配仍有讨论空间。
    sources:
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L34-L50" }

  - card_id: 07-R-substantial-control-by-system-prompt
    type: rule
    title: 通过系统提示词突破限制并稳定输出涉黄内容，可能被认定对输出有“实质控制”，进而承担更高刑事风险
    tags: [系统提示词, 实质控制, 内容安全, 刑事风险]
    scenarios: [提示词与安全对齐评审, 产品功能设计, 法务风控]
    confidence: medium
    content: |
      规则一句话：如果运营方通过编写/修改系统提示词等方式突破模型限制，使系统可持续向用户连续输出淫秽内容，容易被认定对输出具有实质控制与决定性作用。
      适用前提：产品面向公众提供聊天服务，并存在付费/激励机制与稳定的涉黄输出。
      合规做法：把“不得生成淫秽色情”等红线写入系统目标与对齐策略；对高风险角色/提示词/内容进行拦截、审计与快速下线；对创作者激励机制设置内容安全门槛。
      不做的后果：可能从行政合规风险升级为刑事追责风险（含对负责人）。
    sources:
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L73-L79" }
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L129-L136" }

  - card_id: 07-CP-production-vs-dissemination
    type: comparison
    title: “制作”还是“传播”淫秽物品：一对一封闭互动更可能被按“制作”路径讨论
    tags: [制作与传播, 一对一, 封闭性, 罪名争议]
    scenarios: [案件研判, 风险沟通, 内部合规培训]
    confidence: low
    content: |
      对比维度：内容生成与可见范围
      - 制作：强调对内容生成过程的构思/取舍/设计与决定性作用（文中援引一审观点）
      - 传播：强调向不特定多数的扩散；一对一人机互动具有封闭性，典型传播性较弱（文中一审观点）
      选择建议：具体仍需结合产品功能（是否可分享/外溢）、运营推广方式与实际扩散后果综合判断。
    sources:
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L81-L105" }

  - card_id: 07-K-companion-ai-redline-checklist
    type: checklist
    title: AI陪伴/虚拟角色产品的涉黄合规红线清单（最小化刑事风险视角）
    tags: [涉黄红线, 内容审核, 角色市场, 激励机制, 日志留存]
    scenarios: [产品上线门禁, 风险审计, 运营策略评审]
    confidence: medium
    content: |
      适用场景：面向公众提供虚拟角色/陪伴聊天，允许用户创建角色并可能存在会员/付费。
      动作清单：
      - [ ] 系统层面明确禁止生成淫秽色情内容，并将其作为对齐/过滤目标
      - [ ] 重点审查系统提示词与“突破限制”的对齐漏洞，发现即修复/下线
      - [ ] 对用户自建角色与角色分享/热门榜机制设置内容安全门槛与审核
      - [ ] 对创作者激励机制设置反向约束：涉黄输出触发封禁/扣回奖励
      - [ ] 留存必要日志与处置记录，形成可证明的“尽责链条”
      每项依据：
      - [ ] 文中关于通过提示词突破限制、并以付费规模/涉黄占比认定社会危害性的分析
    sources:
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L73-L79" }
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L110-L126" }

  - card_id: 07-L-companion-ai-balance
    type: lesson
    title: 陪伴产品“擦边换增长”不可持续：一旦越过法律红线，后果是产品关停到刑责的连续体
    tags: [增长与合规, 擦边, 监管, 刑事风险, 可持续]
    scenarios: [创业决策, 业务策略复盘, 合规路线图]
    confidence: medium
    content: |
      场景：陪伴类产品为了留存与付费，放松限制、容忍低俗与涉黄内容。
      风险点：涉黄内容从舆情/行政风险升级到刑事风险，可能导致产品关停、团队解散与负责人刑责。
      根因：把合规当成“可调参数”，而非不可触碰的底线。
      规避建议：对不同风险等级的互动服务做差异化管控，但对刑法与明确禁止内容保持零容忍。
    sources:
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L138-L156" }
      - { kind: article_quote, at: "store/07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md L149-L156" }
---

一句话结论：陪伴类 AI 的“内容红线”不是体验取舍题，而是可能通向刑责的底线题——系统提示词与激励机制会被视为“实质控制”的关键证据链。

## 遗留问题 / 待核验

- 二审裁判结果与最终罪名/量刑（文中仅述二审开庭时间）
- “追究用户刑责”的具体证据与法律适用口径（需回源核验公开信息）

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
