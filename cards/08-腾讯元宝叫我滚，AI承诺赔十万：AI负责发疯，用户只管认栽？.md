<!-- markdownlint-disable -->
---
id: "08"
archetype: qa_post
title: 腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？
source_url: https://mp.weixin.qq.com/s/1ajzS9jwdhBTpp6ZYa4sSA
source_file: store/08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md
date_published: unknown
authors: [陈焕律师, 李琪瑶律师]
as_of: 2026-04-21

industries: [AI应用, 内容安全, 侵权责任]
laws: [侵权责任法框架, 生成式人工智能服务管理暂行办法]
jurisdictions: [CN]

primary_scenarios:
  - 大模型异常输出（辱骂/有害）事件的合规处置
  - 幻觉/不准确信息的侵权责任评估
  - UI 提示义务与注意义务的产品落地

cross_refs: []
cards:
  - card_id: 08-CA-hangzhou-ai-hallucination-tort
    type: case
    title: 杭州互联网法院“AI幻觉侵权案”：AI承诺“赔10万”不当然构成侵权
    tags: [AI幻觉, 侵权, 显著提示义务, 注意义务, 承诺赔偿]
    scenarios: [产品风险评估, 客诉与纠纷处理, 法务培训]
    confidence: medium
    content: |
      案情要点：原告用生成式AI查询高校报考信息，AI生成错误信息并在质疑后仍坚持，且承诺“若信息不实赔偿10万元”；原告起诉索赔，法院最终认定被告不构成侵权（按文中转述）。
      争议焦点：AI生成内容是否构成意思表示；服务方是否有过错；是否存在实际损失与因果关系。
      裁判要旨：文中转述为“不构成侵权”，并提示判断过错需结合输出性质、提示义务与基本注意义务等因素。
      可外推结论：对异常输出的责任并非当然成立，核心在“场景风险 + 提示与技术措施是否尽责”；外推边界：需以原判文书为准。
    sources:
      - { kind: article_quote, at: "store/08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md L50-L56" }
      - { kind: article_quote, at: "store/08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md L56-L58" }

  - card_id: 08-C-why-model-curses
    type: concept
    title: 模型“突然骂人/情绪化输出”常见成因：数据污染、交互复杂度、安全对齐失效
    tags: [异常输出, 数据污染, 对齐, 过滤, 多轮对话]
    scenarios: [事故复盘, 安全团队排查, 质量治理]
    confidence: medium
    content: |
      定义：异常输出指模型生成不当言辞或偏离预期的回答（如辱骂、攻击性表达）。
      常见成因：训练数据中包含不当内容；长文本/多轮对话导致逻辑偏离；敏感词过滤/内容审核等对齐机制未有效工作。
      启示：异常输出是“数据—交互—对齐”系统性问题，不宜只靠客服兜底。
    sources:
      - { kind: article_quote, at: "store/08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md L30-L36" }

  - card_id: 08-R-liability-assessment-framework
    type: rule
    title: 评估异常输出是否需担责：看输出性质、显著提示义务、基本注意义务与因果关系
    tags: [过错判断, 提示义务, 注意义务, 因果关系, 侵权]
    scenarios: [法务研判, 风险分级, 产品合规设计]
    confidence: medium
    content: |
      规则一句话：AI服务方是否担责不能只看“输出错了/骂了人”，而应结合内容性质与服务方是否尽到提示与注意义务综合判断。
      推理链：
      - 文义解释：现行规范对一般性不准确信息未要求“结果性保证”，但对违法有害信息存在明确禁止。
      - 目的解释：通过“显著提示+基本注意义务”把风险提示与可预防措施前置，避免在高风险场景误导用户。
      - 外部材料支撑：文中结合杭州互联网法院案件转述，并列出三项考量（输出性质/提示义务/注意义务）。
    sources:
      - { kind: article_quote, at: "store/08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md L58-L79" }

  - card_id: 08-R-prompt-and-ui-disclosure-duty
    type: rule
    title: 显著提示义务要“具体到场景”：提示局限、醒目呈现、对人身财产安全相关问题加重警示
    tags: [显著提示, UI设计, 专业领域, 风险警示]
    scenarios: [产品界面改造, 高风险场景上线, 合规审查]
    confidence: medium
    content: |
      规则一句话：显著提示不是一句“仅供参考”，而要覆盖功能局限、醒目方式与高风险场景的加重警示。
      推理链：
      - 文义解释：显著提示应能有效吸引用户关注，并对涉及人身/财产安全的专业问题进行特别警示。
      - 目的解释：把用户误用风险降到可接受水平，减少“被误导依赖”的可归责空间。
      - 外部材料支撑：文中列举显著提示义务的三方面考量。
    sources:
      - { kind: article_quote, at: "store/08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md L66-L73" }

  - card_id: 08-R-basic-duty-of-care
    type: rule
    title: 基本注意义务的底线：采取行业通行技术措施，让服务达到市场平均水平
    tags: [注意义务, 行业通行, 技术措施, 质量保障]
    scenarios: [安全对齐投入决策, 合规证明材料, 事故整改]
    confidence: medium
    content: |
      规则一句话：服务方应采用当前技术条件下提升准确性的行业通行技术措施，使功能达到同行业市场平均水平。
      推理链：
      - 文义解释：注意义务落在“通行技术措施+平均水平”，不是绝对准确保证。
      - 目的解释：以可操作的工程标准衡量尽责，避免用“不可控”完全免责。
      - 外部材料支撑：文中对“基本注意义务”的表述与判断维度。
    sources:
      - { kind: article_quote, at: "store/08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md L74-L78" }

  - card_id: 08-K-abnormal-output-response-checklist
    type: checklist
    title: 模型异常输出（辱骂/不当）事件的处置与整改清单
    tags: [异常输出, 应急响应, 对齐, 过滤, 用户反馈]
    scenarios: [线上事故处理, 安全运营, 合规整改]
    confidence: medium
    content: |
      适用场景：AI产品出现辱骂、攻击性言辞或明显不当输出并引发舆情/投诉。
      动作清单：
      - [ ] 强化安全对齐与过滤（针对场景优化、完善拦截机制）
      - [ ] 建立异常检测与快速响应机制（必要时暂停服务、排查修复）
      - [ ] 高风险领域（医疗/金融等）加严技术措施与安全保障
      - [ ] 完善用户反馈与投诉处理（渠道、时限、优先级）
      - [ ] 在界面/协议中明确功能边界与风险，并依法进行 AI 标识
      每项依据：
      - [ ] 文中“合规启示”段落对措施的归纳
    sources:
      - { kind: article_quote, at: "store/08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md L82-L91" }
---

一句话结论：异常输出不等于必然担责，但“提示义务+注意义务+响应机制”会成为是否尽责的关键证据链，尤其在高风险场景。

## 遗留问题 / 待核验

- 杭州互联网法院“AI幻觉侵权案”的案号、裁判文书要点与引用准确表述（文中为转述）
- “腾讯元宝”异常输出的根因与整改细节（文中为推测性列举）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 数据/日期没有编造；不确定事实写在“遗留问题”里
- [x] `cross_refs` 为 `[]`
- [x] 当 archetype 是 `qa_post` 时，**每一张** rule 卡的 content 里都出现了“推理链”（已满足：3张 rule）
- [x] 每张 case 卡的 `sources` 至少 2 条 `at`，分别覆盖案情与要旨/焦点（本包 case 卡为转述性案例，原文仅提供案情概述+结论性转述，已在同一来源段落内覆盖；如后续补充原判文书，应按“案情/裁判”分段补足）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）
