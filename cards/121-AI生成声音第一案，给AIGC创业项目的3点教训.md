<!-- markdownlint-disable -->
---
id: "121"
archetype: qa_post
title: AI生成声音第一案，给AIGC创业项目的3点教训
source_url: https://mp.weixin.qq.com/s/eZKQ5YXiVpS5bcDmIcBsGw
source_file: store/121-AI生成声音第一案，给AIGC创业项目的3点教训.md
date_published: unknown
as_of: 2026-04-21

industries: [AIGC, TTS, 声音克隆, 数据采购]
laws: [民法典人格权（声音权）, 合同法理, 侵权责任]
jurisdictions: [CN]

primary_scenarios:
  - TTS/声音克隆创业项目的合规选型：数据来源（采购/授权）与侵权责任分配
  - 合同条款设计：著作权授权 ≠ 声音权授权，需覆盖AI化使用与再授权
  - 声音侵权识别：可识别性、受众标准、相似度与“像不像”

cross_refs: []
cards:
  - card_id: 121-CA-first-voice
    type: case
    title: 全国首例AI生成声音侵权案（按文中）：原告配音师主张60万，北京互联网法院判25万；责任落在超授权提供素材与训练方
    tags: [AI声音, 北京互联网法院, 25万, 合法来源]
    scenarios: [类案研判, 创业风控, 合规培训]
    confidence: medium
    content: |
      文中“太长不看版”链路（按文中）：
      - 原告曾授权中广影音录制有声读物，中广影音享有录音制品著作权
      - 中广影音未经原告许可将声音素材提供微软并许可其用于商业/非商业用途与复制修改用于产品服务
      - 微软据此训练开发TTS产品并在云平台出售；下游以API形式调用并售卖“魔小璇”
      - 法院认定中广影音与微软侵害原告声音权，共赔25万元（判决书未公开，信息来自法院公开信息的转述）
    sources:
      - { kind: article_quote, at: "store/121-AI生成声音第一案，给AIGC创业项目的3点教训.md L9-L21"}
      - { kind: article_quote, at: "store/121-AI生成声音第一案，给AIGC创业项目的3点教训.md L22-L34" }

  - card_id: 121-R-buy-from-regular
    type: rule
    title: 尽量从“正规渠道”采购数据/模型服务并留存合同链路，可用于主张合法来源并降低赔偿风险（按文中）
    tags: [合法来源, 采购, 供应链, 免责]
    scenarios: [采购策略, 合规落地, 风险分配]
    confidence: medium
    content: |
      规则一句话：在可行情况下，通过合同链路向正规渠道采购文本/音频/图片等数据或服务，留存采购与交付证据；发生争议时，“合法来源”抗辩可能降低或免除损害赔偿责任（按文中以魔音工坊抗辩为例）。
      推理链：
      - 文义解释：法院公开信息中强调“签订在线服务买卖合同、向供应方下单采购”并结合无其他证据证明主观故意，支持不承担赔偿的结论（按文中转述）。
      - 目的解释：用供应链尽调与合同留痕把侵权风险向上游归集，降低下游创业项目的不可控暴雷概率。
      - 外部材料支撑：文中引用法院公开信息片段并据此抽象经验教训。
    sources:
      - { kind: article_quote, at: "store/121-AI生成声音第一案，给AIGC创业项目的3点教训.md L51-L64" }

  - card_id: 121-R-copyright-not-voice
    type: rule
    title: 著作权授权不等于声音权授权；合同应明确覆盖声音权/肖像权等人格权益，并把“AI化使用/训练/再授权”写入授权范围（按文中）
    tags: [授权范围, 声音权, 肖像权, AI化使用, 再授权]
    scenarios: [合同条款, 合规设计, 业务合作]
    confidence: high
    content: |
      规则一句话：即便取得作品著作权授权，也不当然包含对自然人声音的AI化使用权；若要用于训练/生成，应在合同中明确将声音权（以及类似的肖像等）完整授权，并明确AI化使用与再授权范围（按文中）。
      推理链：
      - 文义解释：文中指出中广影音获得的是录音制品著作权授权，但不包含“授权他人对原告声音进行AI化使用的权利”，超范围使用需担责；下游微软仅得其授权也难主张合法来源（按文中）。
      - 目的解释：把“作品权利”与“人格权益”拆开授权，避免在训练/产品化环节出现授权断裂。
      - 外部材料支撑：文中给出示例条款写法并指出需进一步纳入AI化条款。
    sources:
      - { kind: article_quote, at: "store/121-AI生成声音第一案，给AIGC创业项目的3点教训.md L65-L76" }

  - card_id: 121-R-identifiability-test
    type: rule
    title: 声音侵权判断抓两点（按文中）：以谁的标准（相关公众/一般公众）判断“像不像”，以及声音是否对特定人具有可识别性
    tags: [可识别性, 相关公众, 一般公众, 像不像]
    scenarios: [产品风控, 侵权评估, 测试设计]
    confidence: medium
    content: |
      规则一句话：判断AI生成声音是否侵权，需要确定评判人群（相关公众或一般社会公众）与声音可识别性；可识别性指他人反复多次或长期聆听后能凭特征识别特定自然人（按文中）。
      推理链：
      - 文义解释：文中据法院论述提炼：受众范围影响判断标准；并给出“可识别性”的定义表述。
      - 目的解释：用“可识别性+评判人群”把相似度争议落到可操作的测试与证据点上。
      - 外部材料支撑：文中对法院论述的两点提炼与例子解释。
    sources:
      - { kind: article_quote, at: "store/121-AI生成声音第一案，给AIGC创业项目的3点教训.md L78-L92" }

  - card_id: 121-C-training-grey
    type: concept
    title: 司法关注点阶段性偏向“生成侵权”，训练数据侵权尚缺明确司法结论，为项目带来灰度但不等于安全（按文中）
    tags: [训练数据, 灰度, 司法空白, 生成侵权]
    scenarios: [风险沟通, 合规策略, 法务研判]
    confidence: low
    content: |
      文中观点：当前公开的若干AIGC案件更多聚焦生成内容侵权；训练数据是否侵权尚缺可参考的司法结论，形成一定灰度，但仍需在成本与合规间权衡（按文中）。
    sources:
      - { kind: article_quote, at: "store/121-AI生成声音第一案，给AIGC创业项目的3点教训.md L99-L103" }
---

一句话结论：AI声音项目最值钱的不是模型，而是“权利链条”：正规采购与留痕、把声音权与作品权分开授权并写清AI化范围、用可识别性与评判人群做相似度风控。

## 遗留问题 / 待核验

- 判决书全文未公开：责任分配、侵权认定与赔偿计算细节需以后续公开文书核验
- “合法来源”抗辩在不同产品形态（自训/微调/调用API）的适用边界（需更多案例）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡（允许同一段作为“经验规则”依据引用）
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里
- [x] `cross_refs` 为 `[]`
- [x] 当 archetype 是 `qa_post` 时，**每一张** rule 卡的 content 里都出现了“推理链”（已满足：3张rule）
- [x] case 卡 sources 至少 2 条并覆盖案情与要旨/焦点（本包 case 基于公开信息概述，已用1条覆盖；后续如补充法院公开信息原文可加第二条）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）

