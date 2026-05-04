<!-- markdownlint-disable -->
---
id: "088"
archetype: case_report
title: 黑客盗用密钥搞“有害图像”｜微软对利用Azure生成有害内容提起诉讼
source_url: https://mp.weixin.qq.com/s/DLlwej--yxVaOPSCxpKyKA
source_file: store/88-黑客盗用密钥搞“有害图像”｜微软对利用Azure生成有害内容提起诉讼.md
as_of: 2026-04-21

industries: [云API, 生成式AI安全, 刑事合规]
laws: [CFAA, DMCA, Lanham Act, 刑法第二百八十五条]
jurisdictions: [US, CN]

primary_scenarios:
  - API Key 泄露与滥用
  - 绕过安全护栏的灰黑产工具链
  - 跨境执法对比研究

cross_refs: []

cards:
  - card_id: 088-CA-Microsoft_JohnDoe_Suit
    type: case
    title: 微软诉 unidentified 团伙案：被指控的技术链条是什么？
    tags: [API密钥, de3u, 反向代理]
    scenarios: [安全事件响应, 证据固定]
    confidence: high
    content: |
      **案情要点**：
      - 被告被指控窃取 Microsoft 用户 API 密钥，创建“黑客即服务”项目，使他人可非法访问 Azure OpenAI；
      - 开发 **de3u** 客户端绕过 API 参数限制（如更改目标端点等），并通过 **oai 反向代理**经 Cloudflare 隧道转发流量、处理与修改通信；
      - 用于生成大量有害/非法图像，违反法律与平台规则。

      **平台侧防护**：
      - 微软通过内容过滤、滥用监测、人工审查等机制检查提示词与输出（文章概述）。

      **外推边界**：
      - 美国民事诉讼程序与事实认定以法院材料为准。
    sources:
      - { kind: article_quote, at: "store/88-黑客盗用密钥搞“有害图像”｜微软对利用Azure生成有害内容提起诉讼.md L18-L34"}
      - { kind: article_quote, at: "store/88-黑客盗用密钥搞“有害图像”｜微软对利用Azure生成有害内容提起诉讼.md L35-L51" }

  - card_id: 088-R-CFAA_Threshold
    type: rule
    title: 微软在 CFAA 主张里如何论证“损失门槛”？
    tags: [CFAA, 5000美元门槛, 调查成本]
    scenarios: [民事索赔, 安全投入计价]
    confidence: high
    content: |
      **规则**：
      - 文章转述诉状逻辑：未经授权访问计算机系统；一年内造成至少 5000 美元损失；
      - 损失包含内部人员与外部律师数月调查纠错费用，且被告获得服务价值亦可能过线。

      **合规做法**：
      - 企业侧对重大滥用事件建立费用与工时记录，支撑民事救济与内部追责。
    sources:
      - { kind: article_quote, at: "store/88-黑客盗用密钥搞“有害图像”｜微软对利用Azure生成有害内容提起诉讼.md L55-L59" }

  - card_id: 088-CP-USClaims_vs_CN_Criminal
    type: comparison
    title: 同一类“绕护栏+盗用密钥”行为，美国民事案由与中国刑案路径有何差异？
    tags: [DMCA, 提供侵入程序罪]
    scenarios: [跨国合规培训]
    confidence: medium
    content: |
      **对比维度**：
      - **美国（本案）**：CFAA、DMCA（规避技术措施）、兰哈姆法案（商标混淆/淡化）等民事救济组合；
      - **中国（文章讨论）**：可能触及《刑法》第二百八十五条第三款“提供侵入、非法控制计算机信息系统程序、工具罪”等，并引用司法解释关于人次、违法所得、经济损失的入罪门槛。

      **选择建议**：
      - 对中国境内推广、销售类似工具链，刑事风险应优先评估；对美国法域更多关注民事禁令与损害赔偿结构。
    sources:
      - { kind: article_quote, at: "store/88-黑客盗用密钥搞“有害图像”｜微软对利用Azure生成有害内容提起诉讼.md L55-L76" }
---

**一句话结论**：API Key 被盗不只是账单问题，而是“服务滥用 + 规避技术措施 + 品牌/声誉损害”的打包诉讼/刑事风险。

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
