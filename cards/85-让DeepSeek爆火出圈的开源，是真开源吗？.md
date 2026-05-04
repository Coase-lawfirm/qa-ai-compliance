<!-- markdownlint-disable -->
---
id: "085"
archetype: concept_explainer
title: 让DeepSeek爆火出圈的开源，是真开源吗？
source_url: https://mp.weixin.qq.com/s/ruwLerYb4u8vpguYAd_3Rg
source_file: store/85-让DeepSeek爆火出圈的开源，是真开源吗？.md
as_of: 2026-04-21

industries: [开源大模型, 合规披露, 欧盟AI法]
laws: [OSI开源AI定义, 欧盟人工智能法案, 人工智能示范法2.0专家建议稿]
jurisdictions: [US, EU, CN]

primary_scenarios:
  - 开源披露边界沟通
  - 训练数据合规叙事
  - 欧盟开源豁免条款理解

cross_refs: []

cards:
  - card_id: 085-C-DeepSeek_OpennessDebate
    type: concept
    title: 市场争议里，“DeepSeek 是否完全开源”通常卡在什么点？
    tags: [权重开源, 训练数据, MIT]
    scenarios: [开源治理, 社区沟通]
    confidence: high
    content: |
      **定义**：
      - DeepSeek-R1 发布时开源了模型权重、参数、训练框架；部分观点认为未公开训练数据因此“不够完全开源”；
      - 同时其技术报告披露算法细节，并采用 MIT License 等宽松许可降低商用门槛（文章叙述）。

      **边界**：
      - “开源”在软件传统语义与“开源 AI”新定义之间可能存在落差。
    sources:
      - { kind: article_quote, at: "store/85-让DeepSeek爆火出圈的开源，是真开源吗？.md L15-L19" }

  - card_id: 085-R-OSI_DataInfo_NotDataset
    type: rule
    title: OSI 的“开源 AI 定义”是否要求公开训练数据集本体？
    tags: [OSI, 数据信息, OSAID]
    scenarios: [开源合规清单, 技术披露包]
    confidence: high
    content: |
      **规则**：
      - 文章认为：OSI 并未要求提供训练数据集本身，而要求提供“足够详细的数据信息”，使技术人员可构建基本等效系统；
      - 数据信息至少包括：训练数据完整描述（含不可共享数据的来源/范围/特征/获取选择/标注与过滤方法）、公开数据列表及获取位置、第三方数据列表及获取来源（含收费）等（文章列举）。

      **合规做法**：
      - 用“数据说明书 + 可复现路径”替代“裸数据全量公开”的预期管理（在合法前提下）。
    sources:
      - { kind: article_quote, at: "store/85-让DeepSeek爆火出圈的开源，是真开源吗？.md L56-L71" }

  - card_id: 085-CP-EUAIAct_OpenSourceException
    type: comparison
    title: 欧盟人工智能法案对“免费且开源”AI组件的适用除外，关键限制是什么？
    tags: [开源例外, 高风险, GPAI]
    scenarios: [欧盟产品策略, 开源发布形态]
    confidence: high
    content: |
      **对比维度**：
      - **除外范围**：条例义务不适用于根据免费且开源许可发布的人工智能系统，**除非**其作为高风险系统或落入禁止性活动/特定透明度条款等情形而被投放市场或投入使用（文章转述第2条结构）。

      **“免费”边界（背景介绍转述）**：
      - 有偿提供或货币化、为改善安全性兼容性互操作性以外原因使用个人数据等，可能不享受例外（微型企业间交易除外等细节见原文）。

      **“开源透明度”示例（背景介绍转述）**：
      - 在开源许可下发布的通用人工智能模型：参数（含权重）、架构信息、使用信息公开，可被视作高透明度；许可需允许运行、复制、分发、研究、更改和改进，并满足署名与类似分发条款等条件（文章转述）。
    sources:
      - { kind: article_quote, at: "store/85-让DeepSeek爆火出圈的开源，是真开源吗？.md L87-L100" }

  - card_id: 085-L-ChinaExpertDraft_LiabilityRelief
    type: lesson
    title: 《人工智能示范法2.0（专家建议稿）》对开源责任减免提出了什么方向？
    tags: [示范法, 责任减免, 合规体系]
    scenarios: [政策跟踪, 立法讨论素材]
    confidence: medium
    content: |
      **信息点**：
      - 文章引用建议稿第七十一条方向性条文：以免费开源方式提供部分代码模块并清晰说明功能与安全风险的责任减免思路，以及建立国家标准合规治理体系可减轻/免责的讨论（条文协调性问题文章亦提示）。

      **边界**：
      - 专家建议稿不等同于生效法律。
    sources:
      - { kind: article_quote, at: "store/85-让DeepSeek爆火出圈的开源，是真开源吗？.md L108-L114" }
---

**一句话结论**：OSI 路线更强调“数据信息可复现”，不是“把训练集硬盘寄给你”；欧盟开源例外则永远让高风险/禁止类场景悬在头上。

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
