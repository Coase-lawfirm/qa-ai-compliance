<!-- markdownlint-disable -->
---
id: "19"
archetype: case_report
title: 第一拨用AI赚钱的人已经抓了？日本首例用AI制作勒索病毒案宣判
source_url: https://mp.weixin.qq.com/s/9BkUBSZ-HbikLP-2xbyogA
source_file: store/19-第一拨用AI赚钱的人已经抓了？日本首例用AI制作勒索病毒案宣判.md
date_published: unknown
as_of: 2026-04-21

industries: [网络安全, 生成式AI, 风险治理]
laws: [日本刑法168条之二, 人工智能安全治理框架1.0]
jurisdictions: [JP, CN]

primary_scenarios:
  - AI 生成恶意代码/勒索软件的滥用风险治理
  - 生成式模型安全边界与“诱骗绕过”对抗
  - 厂商侧最终用途追溯与风险控制能力建设

cross_refs: []
cards:
  - card_id: 19-CA-japan-ai-ransomware
    type: case
    title: 日本首例：用生成式AI辅助制作勒索病毒并实施欺诈，被判监禁+缓刑（按报道）
    tags: [勒索病毒, 恶意代码, 生成式AI滥用, 日本首例, 判刑]
    scenarios: [安全风险评估, 合规与治理宣传, 安全团队复盘]
    confidence: medium
    content: |
      案情要点：25岁男子与生成式AI交互，在AI提供含恶意程序源代码基础上进一步制作勒索病毒；通过“非官方版ChatGPT”生成可加密文件并生成索要比特币赎金的文本；东京地方法院判处3年监禁与4年缓刑（按文中报道）。
      争议焦点：非技术人员借助生成式AI降低恶意软件开发门槛，扩大网络攻击面。
      可外推结论：生成式AI使“自然语言→可运行恶意代码”链路更短，安全治理需面向“低门槛攻击者”；外推边界：案件细节与罪名以判决文书为准。
    sources:
      - { kind: article_quote, at: "store/19-第一拨用AI赚钱的人已经抓了？日本首例用AI制作勒索病毒案宣判.md L12-L23" }
      - { kind: article_quote, at: "store/19-第一拨用AI赚钱的人已经抓了？日本首例用AI制作勒索病毒案宣判.md L17-L20" }

  - card_id: 19-C-electromagnetic-record
    type: concept
    title: 日本刑法中的“电磁记录”：供电子计算机处理信息使用的记录
    tags: [电磁记录, 日本刑法, 非法指令, 定义]
    scenarios: [法律概念理解, 风险研究, 跨境合规培训]
    confidence: medium
    content: |
      定义：以电子/电磁等方式制作、供电子计算机处理信息使用的记录。
      含义：将“非法指令”以可供计算机运行的形式制作或提供，可能触发相关罪名。
      启示：规制对象覆盖“可运行指令记录”，不以载体形态为限。
    sources:
      - { kind: article_quote, at: "store/19-第一拨用AI赚钱的人已经抓了？日本首例用AI制作勒索病毒案宣判.md L30-L36" }

  - card_id: 19-R-illegal-instructions-electromagnetic-record
    type: rule
    title: 日本刑法168条之二：无正当理由、以供他人计算机运行之用制作/提供不正当指令电磁记录，可被处罚
    tags: [日本刑法168条之二, 不正当指令, 制作提供, 计算机犯罪]
    scenarios: [跨境法律风险评估, 安全合规培训, 产品政策制定]
    confidence: medium
    content: |
      规则一句话：无正当理由，以供他人电子计算机运行之用，制作或提供使计算机不按其意图运行或发出相反不正当指令的电磁记录/其他记录，构成相关犯罪并可处罚（按文中摘录）。
      适用前提：行为指向“供他人计算机运行使用”的不正当指令记录，且缺乏正当理由。
      合规做法：面向代码生成能力设置明确政策边界；对高风险提示词与可执行恶意代码输出实施拦截与审计。
      不做的后果：在刑事规制下可能引发个人与组织层面的严重法律后果。
    sources:
      - { kind: article_quote, at: "store/19-第一拨用AI赚钱的人已经抓了？日本首例用AI制作勒索病毒案宣判.md L38-L48" }

  - card_id: 19-L-jail-early
    type: lesson
    title: “诱骗绕过”会持续存在：防滥用要同时做边界、追溯与异常输出识别
    tags: [绕过, Jailbreak, 最终用途追溯, 异常输出, 安全治理]
    scenarios: [模型安全治理, 红队对抗, 安全能力建设]
    confidence: medium
    content: |
      场景：厂商有防滥用措施，但互联网上仍存在规避限制教程与工具，攻击者可“诱骗”模型输出恶意代码。
      风险点：低技术门槛攻击者出现，网络攻击规模与频次可能上升。
      根因：模型能力开放与安全限制之间存在持续对抗，单点过滤难以覆盖所有变体。
      规避建议：按应用场景设置服务边界；提升最终用途追溯能力；用技术手段判别不符合预期/不真实/不准确的输出结果并及时处置。
    sources:
      - { kind: article_quote, at: "store/19-第一拨用AI赚钱的人已经抓了？日本首例用AI制作勒索病毒案宣判.md L56-L68" }

  - card_id: 19-K-ai-malware-mitigation
    type: checklist
    title: 面向“恶意代码生成”滥用风险的厂商侧动作清单（边界/拦截/追溯）
    tags: [安全治理, 恶意代码, 输出拦截, 审计, 追溯]
    scenarios: [安全产品规划, 合规门禁, 事件响应]
    confidence: medium
    content: |
      适用场景：模型具备代码生成能力，可能被用于生成恶意代码、钓鱼、破解等。
      动作清单：
      - [ ] 设定并公开服务边界（禁止恶意代码/攻击教程类输出）
      - [ ] 高风险提示词与输出拦截（含变体识别与多轮对话策略）
      - [ ] 建立可追溯与审计能力（记录关键交互、风险命中与处置链路）
      - [ ] 红队与对抗测试常态化（覆盖“诱骗绕过”路径）
      - [ ] 异常/不符合预期输出识别与快速响应（降级、封禁、告警）
      每项依据：
      - [ ] 文中对“诱骗绕过”与《人工智能安全治理框架》建议的概括
    sources:
      - { kind: article_quote, at: "store/19-第一拨用AI赚钱的人已经抓了？日本首例用AI制作勒索病毒案宣判.md L56-L68" }
---

一句话结论：生成式AI把恶意软件门槛拉低了，治理的重点要从“会不会有人做”转向“如何让输出可控、可追溯、可处置”。

## 遗留问题 / 待核验

- 日本案件的具体罪名与判决文书要点（文中为报道概述）
- 《人工智能安全治理框架》1.0的具体发布主体、条款编号与可引用表述（文中为概括）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里（判决细节待核验）
- [x] `cross_refs` 为 `[]`
- [x] qa_post 推理链要求不适用（本包非 qa_post）
- [x] case 卡 sources 分段要求（已满足：案情与法条摘录分段引用）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）
