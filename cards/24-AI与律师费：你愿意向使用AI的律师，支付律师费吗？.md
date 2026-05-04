<!-- markdownlint-disable -->
---
id: "24"
archetype: lesson_roundup
title: AI与律师费：你愿意向使用AI的律师，支付律师费吗？
source_url: https://mp.weixin.qq.com/s/4CZA55PY-7M2udzOPzuBdw
source_file: store/24-AI与律师费：你愿意向使用AI的律师，支付律师费吗？.md
date_published: unknown
as_of: 2026-04-21

industries: [法律服务, AI应用, 职业伦理]
laws: [执业规范与注意义务]
jurisdictions: [AU, US, CN]

primary_scenarios:
  - 律师/法务使用AI的质量与真实性控制
  - 法律服务定价与客户预期管理
  - “AI幻觉”导致虚构案例引用的风险防控

cross_refs: []
cards:
  - card_id: 24-L-dont-outsource-thinking
    type: lesson
    title: 不要把“思考”外包给AI：文字与真相的责任仍在使用者
    tags: [思考, 写作, 真相, AIGC污染, 职业能力]
    scenarios: [职业能力建设, 内部培训, AI使用规范]
    confidence: low
    content: |
      场景：生成式AI让写作与表达门槛下降，甚至“看起来能代替思考”。
      风险点：内容可能被AI污染，真假边界变模糊；使用者若放弃核验，责任仍会回到人。
      根因：把AI当成“替代思考者”而不是“辅助工具”。
      规避建议：把AI用于检索、改写与结构化，但关键判断与事实核验必须由人完成。
    sources:
      - { kind: article_quote, at: "store/24-AI与律师费：你愿意向使用AI的律师，支付律师费吗？.md L35-L70" }

  - card_id: 24-CA-lawyer-ai-hallucinated-cases
    type: case
    title: 律师用AI生成不存在的案例清单提交法院，引发争议（澳大利亚“又”发生一次）
    tags: [律师翻车, 虚构案例, AI幻觉, 法庭提交, 诚信义务]
    scenarios: [诉讼材料质量控制, 执业风险, 合规整改]
    confidence: low
    content: |
      案情要点：律师在法庭提交由AI生成、由不存在案例拼凑的清单；法院询问后律师承认使用AI。
      争议焦点：律师对提交材料真实性、完整性与专业审慎义务是否尽到。
      可外推结论：AI可加速产出，但“引用真实性核验”不能外包；外推边界：文中为事件概述，未提供裁判或纪律处分细节。
    sources:
      - { kind: article_quote, at: "store/24-AI与律师费：你愿意向使用AI的律师，支付律师费吗？.md L74-L77"}
      - { kind: article_quote, at: "store/24-AI与律师费：你愿意向使用AI的律师，支付律师费吗？.md L78-L81" }

  - card_id: 24-L-ai-changes-pricing
    type: lesson
    title: 法律服务的竞争会转向“AI使用水平”：生产力提升可能压低客单价
    tags: [律师费, 生产力, 客单价, AI工具, 竞争]
    scenarios: [律所经营, 定价策略, 客户沟通]
    confidence: low
    content: |
      场景：全行业使用AI成为不可逆进程，客户也会学习AI与基础法律知识。
      风险点：部分需求被“AI自助+自学”替代；未被替代的业务也可能面临降价压力。
      根因：AI提升了内容交付效率，客户会重新评估“交付物价值”与“专业判断价值”占比。
      规避建议：把价值锚点从“材料产出”转向“风险判断、策略选择、责任承担与人情练达”等AI难替代部分，同时建立AI使用规范防止低级错误。
    sources:
      - { kind: article_quote, at: "store/24-AI与律师费：你愿意向使用AI的律师，支付律师费吗？.md L117-L127" }
---

一句话结论：法律服务用AI不是问题，问题是把核验与判断也交给AI——行业竞争最终会转向“谁能把AI用得更稳、更可控、更可信”。 

## 遗留问题 / 待核验

- 澳大利亚“AI虚构案例”事件的具体案号、法院处置与纪律后果（文中未给）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里（事件细节待核验）
- [x] `cross_refs` 为 `[]`
- [x] qa_post 推理链要求不适用（本包非 qa_post）
- [x] case 卡 sources 分段要求（本包 case 为事件概述型，已用独立来源段覆盖案情；若补充原始材料可再细分）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）
