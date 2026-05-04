<!-- markdownlint-disable -->
---
id: "089"
archetype: concept_explainer
title: OpenAI爬虫频繁爬取导致人体3D模型网站瘫痪
source_url: https://mp.weixin.qq.com/s/xtZvcP500SBKyLd1QeDkFQ
source_file: store/89-OpenAI爬虫频繁爬取导致人体3D模型网站瘫痪.md
as_of: 2026-04-21

industries: [爬虫, 模型训练数据, 开源互联网]
laws: [著作权, 个人信息, 不正当竞争（讨论中）]
jurisdictions: [CN, US]

primary_scenarios:
  - robots.txt 配置
  - 训练数据爬取合规
  - 防 DDoS 与带宽成本

cross_refs: []

cards:
  - card_id: 089-C-OpenAICrawler_Types
    type: concept
    title: OpenAI 公开的三类爬虫各自用途是什么？哪类可能用于模型训练？
    tags: [GPTBot, OAI-SearchBot, ChatGPT-User]
    scenarios: [站点运营, 反爬策略, 训练退出]
    confidence: high
    content: |
      **定义**：
      - **OAI-SearchBot**：用于搜索；在 ChatGPT 搜索功能中链接网站并展示结果；**不用于**训练基础模型。
      - **ChatGPT-User**：用于用户触发访问网页、展示来源链接等；**不用于**自动化爬网训练。
      - **GPTBot**：用于使生成式基础模型更有效和安全；**可能用于训练**；若站点禁止爬取，则相应内容**不应**用于训练（文章转述 OpenAI 说明）。

      **边界**：
      - “禁止训练”需能被 OpenAI 系统识别并生效，文章提示系统更新可能存在延迟。
    sources:
      - { kind: article_quote, at: "store/89-OpenAI爬虫频繁爬取导致人体3D模型网站瘫痪.md L44-L54" }

  - card_id: 089-K-BlockGPTBot_robots
    type: checklist
    title: 网站如何对 GPTBot 声明“不要爬”？仅服务条款够吗？
    tags: [robots.txt, 行业惯例, 技术措施]
    scenarios: [站长手册, 法务给研发的需求]
    confidence: high
    content: |
      **动作清单**：
      - [ ] 在 **robots.txt** 增加 `User-agent: GPTBot` 与 `Disallow: /`（或更细粒度规则）以符合行业惯例层面的可识别信号；
      - [ ] 了解：仅服务条款声明禁止，可能**无法**被爬虫侧有效识别（文章以 Triplegangers 为例说明后果）；
      - [ ] 更新 robots 后预留**约 24 小时**量级的系统识别延迟预期（文章提示）。

      **依据**：
      - 文章对 robots 作为惯例与 OpenAI 更新机制的说明。
    sources:
      - { kind: article_quote, at: "store/89-OpenAI爬虫频繁爬取导致人体3D模型网站瘫痪.md L58-L70" }

  - card_id: 089-L-ResponsibilityShift
    type: lesson
    title: 为什么文章认为“用 robots 退出训练”会把责任转嫁给网站运营者？
    tags: [责任分配, 合规成本]
    scenarios: [公共政策讨论, 产品条款]
    confidence: medium
    content: |
      **风险点**：
      - CEO 观点被引用：AI 公司把可选择退出机制交给网站侧，运营者必须了解如何屏蔽不同爬虫，否则可能承担瘫痪与账单损失。

      **规避建议**：
      - 将 robots/访问日志监控/速率限制纳入标准运维；对高价值数据库站点预设爬虫治理策略。
    sources:
      - { kind: article_quote, at: "store/89-OpenAI爬虫频繁爬取导致人体3D模型网站瘫痪.md L74-L75" }

  - card_id: 089-R-TrainingScrape_LegalRisk_CN
    type: rule
    title: 未经许可爬取训练数据在中国法下可能踩哪些红线？
    tags: [著作权, 个人信息, 商业秘密, 不正当竞争]
    scenarios: [数据采购, 爬虫合规评估]
    confidence: medium
    content: |
      **规则（文章归纳）**：
      - 可能涉及侵犯著作权、个人信息权益等；
      - 将数据用于 AI 训练是否构成不正当竞争，仍待理论与实务进一步探讨。

      **合规做法**：
      - 关注来源合法性、授权链条、robots 与行业惯例、以及对平台与个人的权益影响评估。
    sources:
      - { kind: article_quote, at: "store/89-OpenAI爬虫频繁爬取导致人体3D模型网站瘫痪.md L85-L89" }
---

**一句话结论**：想挡训练爬取，服务条款不如 robots 硬；挡完还要接受“规则识别延迟 + 责任在站方”的现实。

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
