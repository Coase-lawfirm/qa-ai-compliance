<!-- markdownlint-disable -->
---
id: "108"
archetype: case_report
title: 驳回起诉：OpenAI暂时击败了新闻媒体关于AI训练的版权诉讼｜附原文和翻译
source_url: https://mp.weixin.qq.com/s/2pitR_bKaSouttg8T7nQ6w
source_file: store/108-驳回起诉：OpenAI暂时击败了新闻媒体关于AI训练的版权诉讼｜附原文和翻译.md
date_published: unknown
as_of: 2026-04-21

industries: [AIGC, 媒体版权, 训练数据合规]
laws: [DMCA 1202(b)(1), 美国宪法第三条诉讼资格, 1976版权法（提及）]
jurisdictions: [US]

primary_scenarios:
  - 以DMCA“版权管理信息CMI”路径起诉AI训练的诉讼资格与要件设计
  - AI训练使用新闻内容的诉讼策略对比（DMCA vs 版权法复制/衍生作品 vs 其他损害论证）
  - 禁令救济门槛：未来损害、复制可能性与证明责任

cross_refs: []
cards:
  - card_id: 108-CA-rawstory-alternet
    type: case
    title: Raw Story/AlterNet起诉OpenAI：主张删除CMI并用于训练集违反DMCA 1202(b)(1)，法院以诉讼资格与要件问题驳回（按文中）
    tags: [Raw Story, AlterNet, OpenAI, DMCA, CMI, 训练集]
    scenarios: [类案研判, 诉讼策略, 合规评估]
    confidence: high
    content: |
      案情要点（按文中）：
      - 原告称其新闻作品被抓取，版权管理信息（CMI）被删除后进入训练集（WebText/WebText2/Common Crawl），用于训练ChatGPT，且输出不提供作者/标题/CMI。
      - 诉请：主张DMCA 1202(b)(1)损害赔偿，并请求禁令要求删除原告作品副本。
      法院处理（按文中）：驳回起诉；允许原告提交修正后的起诉书（胜诉为阶段性）。
    sources:
      - { kind: article_quote, at: "store/108-驳回起诉：OpenAI暂时击败了新闻媒体关于AI训练的版权诉讼｜附原文和翻译.md L27-L40" }
      - { kind: article_quote, at: "store/108-驳回起诉：OpenAI暂时击败了新闻媒体关于AI训练的版权诉讼｜附原文和翻译.md L61-L70" }

  - card_id: 108-R-standing-first
    type: rule
    title: 以DMCA主张时需先过“诉讼资格”门槛：仅主张删除CMI不足以证明实际损害，可能被认定缺乏诉讼资格（按文中）
    tags: [诉讼资格, Article III, DMCA, 实际损害]
    scenarios: [诉讼策略, 法务评审, 证据准备]
    confidence: medium
    content: |
      规则一句话：在联邦诉讼中，诉讼资格是门槛；基于DMCA起诉时，原告需主张并证明具体、实际或迫在眉睫的损害；仅有“删除CMI”主张可能被法院认为不足以构成实际损害，从而缺乏诉讼资格（按文中）。
    sources:
      - { kind: article_quote, at: "store/108-驳回起诉：OpenAI暂时击败了新闻媒体关于AI训练的版权诉讼｜附原文和翻译.md L48-L53" }

  - card_id: 108-C-dmca-purpose
    type: concept
    title: DMCA 1202偏向保护CMI完整性与电子市场诚信，不等同于复制/衍生作品保护；用错条款会导致救济路径偏离（按文中）
    tags: [DMCA 1202, CMI, 立法目的, 条款适配]
    scenarios: [诉讼策略, 法务研判, 合规沟通]
    confidence: medium
    content: |
      观点（按文中法院论述转述）：DMCA 1202条主要保护版权管理信息的完整性，目的在于防止欺诈与错误信息，维护电子市场完整性；而对复制与衍生作品的保护更多在17编106条等体系内。
      启示：若真正争点是“使用作品训练但未补偿”，需要选择更匹配的请求权基础与证据路径。
    sources:
      - { kind: article_quote, at: "store/108-驳回起诉：OpenAI暂时击败了新闻媒体关于AI训练的版权诉讼｜附原文和翻译.md L54-L59" }

  - card_id: 108-R-injunction-burden
    type: rule
    title: 基于“未来可能抄袭”主张禁令救济难度高：需证明现实与迫在眉睫损害，训练量大与输出概率低会削弱禁令请求（按文中）
    tags: [禁令, 未来损害, 证明责任, 抄袭概率]
    scenarios: [诉讼策略, 风险评估, 证据准备]
    confidence: medium
    content: |
      规则一句话：若以“早期版本存在抄袭→未来可能复制作品”为由申请禁令，法院可能认为训练数据量大、直接输出抄袭概率低等因素会削弱“迫在眉睫损害”的证明，从而不支持禁令救济（按文中）。
    sources:
      - { kind: article_quote, at: "store/108-驳回起诉：OpenAI暂时击败了新闻媒体关于AI训练的版权诉讼｜附原文和翻译.md L56-L59" }

  - card_id: 108-K-media-lawsuit-strategy
    type: checklist
    title: 媒体起诉AI训练的策略清单（按文中对比）：别只押DMCA，围绕训练侵权、相似性、流量截取、声誉损害等构建组合主张
    tags: [诉讼策略, 组合主张, DMCA, 证据]
    scenarios: [诉讼策划, 法务研判, 合规对抗]
    confidence: medium
    content: |
      适用场景：媒体机构对AI训练使用新闻内容提起诉讼或制定诉讼策略。

      清单（按文中对比纽约时报诉讼策略抽象）：
      - [ ] 选择匹配条款：不要只押DMCA 1202；评估版权法复制/衍生作品等请求权基础
      - [ ] 证据准备：训练素材使用、输出相似性、流量截取、模型幻觉、声誉损害等证据链
      - [ ] 救济请求：禁令需证明迫在眉睫损害与可执行性；避免只基于猜测
      - [ ] 预留修正空间：预期法院会对要件与资格提出门槛要求，提前准备修正诉状路径
    sources:
      - { kind: article_quote, at: "store/108-驳回起诉：OpenAI暂时击败了新闻媒体关于AI训练的版权诉讼｜附原文和翻译.md L71-L74" }
---

一句话结论：这起“驳回”并未解决AI训练的版权争议本身，而是提示：若把训练争议硬塞进DMCA/CMI路径，可能先在诉讼资格与要件上出局；真正的战场在更匹配的版权与损害论证。

## 遗留问题 / 待核验

- 原告修正后的起诉书内容与后续裁判结果（本文为阶段性解读）
- 其他案件（如纽约时报）在不同请求权基础下的证据采信与裁判趋势（需持续跟踪）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡（允许同一段作为清单依据引用）
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里
- [x] `cross_refs` 为 `[]`
- [x] 当 archetype 是 `qa_post` 时，rule 卡需含推理链（不适用：本包为 case_report）
- [x] case 卡 sources 至少 2 条并覆盖案情与要旨/焦点（已满足：2条覆盖案情与判决结果）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）

