<!-- markdownlint-disable -->
---
id: "05"
archetype: product_breakdown
title: 当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？
source_url: https://mp.weixin.qq.com/s/lI6irUoQhB3OIhXt4Ta74Q
source_file: store/05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md
date_published: unknown
authors: [陈焕律师, 李琪瑶律师]
as_of: 2026-04-21

industries: [AI应用, 广告合规, AI搜索/问答]
laws: [互联网广告管理办法, 个人信息保护法, 生成式人工智能服务管理暂行办法, 人工智能生成合成内容标识办法, 广告法]
jurisdictions: [CN]

primary_scenarios:
  - 在 AI 问答/搜索产品中植入广告或赞助推荐
  - AI 生成广告与广告标识/AI标识合规
  - 个性化/自动化决策广告推送的关闭与拒绝机制

cross_refs: []
cards:
  - card_id: 05-CP-openai-ads-plan-free-vs-paid
    type: comparison
    title: ChatGPT 广告测试：哪些版本投放、哪些版本不投放？
    tags: [ChatGPT, 广告模式, 订阅分层, 赞助推荐]
    scenarios: [商业化方案对标, 竞品分析, 产品定价与权益设计]
    confidence: medium
    content: |
      对比维度：投放范围
      - 免费版/Go：测试广告
      - Plus/Pro/Business：不展示广告（按文中描述）
      对比维度：展示形态
      - 在回答内容下方提供酒店/调料等赞助推荐（示例）
    sources:
      - { kind: article_quote, at: "store/05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md L22-L38" }

  - card_id: 05-R-ad-identifiability-required
    type: rule
    title: AI 输出里嵌广告，必须显著标明“广告”并与自然结果区分
    tags: [广告标识, 可识别性, 竞价排名, 互联网广告]
    scenarios: [AI搜索/问答广告产品设计, 合规评审, 运营投放规范]
    confidence: high
    content: |
      规则一句话：互联网广告必须具有可识别性；AI 场景的赞助推荐也要显著标注“广告”，与自然内容明显区分。
      适用前提：你的 AI 产品在回答/搜索结果中展示商业推广信息（含竞价排名或赞助推荐）。
      合规做法：界面显著标识；在 AI 搜索涉及竞价排名时，与自然结果做清晰区隔。
      不做的后果：可能触发广告监管处罚与用户误导风险。
    sources:
      - { kind: article_quote, at: "store/05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md L56-L61" }

  - card_id: 05-R-ai-generated-ad-needs-ai-label
    type: rule
    title: 广告内容若由 AI 生成/合成，应同步满足 AI 生成内容标识要求
    tags: [AIGC标识, AI广告, 合成内容, 用户知情]
    scenarios: [AIGC广告投放, 合规策略, 标识体系建设]
    confidence: medium
    content: |
      规则一句话：当广告本身属于 AI 生成/合成内容时，除“广告”标识外，还应按 AIGC 标识要求添加 AI 标识。
      适用前提：平台用生成式 AI 生成广告文案/素材，或在 AI 搜索/内容生成中插入 AI 生成的推广内容。
      合规做法：建立“广告标识 + AI标识”双标识；在平台规范中明确触发条件与展示位置。
      例外或争议：具体标识形态与粒度需结合适用规则与监管口径（文章未展开技术细则）。
    sources:
      - { kind: article_quote, at: "store/05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md L64-L69" }

  - card_id: 05-R-automated-decision-ad-optout
    type: rule
    title: 以自动化决策进行个性化广告推送，应提供关闭/拒绝选项
    tags: [自动化决策, 个性化推荐, 拒绝方式, 个保法24条]
    scenarios: [广告个性化投放, 隐私合规评审, 产品设置页设计]
    confidence: high
    content: |
      规则一句话：通过自动化决策推送商业营销时，应提供“不针对个人特征的选项”或便捷拒绝方式。
      适用前提：基于行为习惯、兴趣偏好、健康/信用等信息做自动分析评估，并据此推送广告/营销。
      合规做法：提供一键关闭个性化推送/拒绝营销入口；默认设置与提示应足够醒目。
      不做的后果：可能构成对个人选择权的侵害并触发个保法合规风险。
    sources:
      - { kind: article_quote, at: "store/05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md L72-L77" }

  - card_id: 05-R-sensitive-topics-no-ads
    type: rule
    title: 涉健康、心理健康、政治等敏感话题的对话，建议设置“禁投广告”策略
    tags: [敏感话题, 广告禁投, 用户安全, 风险控制]
    scenarios: [广告投放策略, 风险控制, 审核规则配置]
    confidence: medium
    content: |
      规则一句话：在敏感话题对话中展示广告会放大误导与伤害风险，宜设定禁投或更严格的投放门槛。
      适用前提：AI 产品可识别对话主题并在输出区域呈现赞助推荐。
      合规做法：对健康/心理健康/政治等主题配置禁投；对医疗药品等特殊行业广告执行更严格审核与资质校验。
      不做的后果：引发用户信任流失与监管关注，尤其在医疗等领域更易触发合规争议。
    sources:
      - { kind: article_quote, at: "store/05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md L32-L38" }
      - { kind: article_quote, at: "store/05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md L84-L88" }

  - card_id: 05-K-ai-ads-compliance-checklist
    type: checklist
    title: AI 产品植入广告的合规动作清单（标识/隐私/自动化决策）
    tags: [广告合规, AIGC标识, 对话隐私, 个性化推荐, 敏感领域]
    scenarios: [产品上线前检查, 广告产品需求评审, 合规门禁]
    confidence: medium
    content: |
      适用场景：AI 问答、AI 搜索、内容生成产品引入赞助推荐/商业推广。
      动作清单：
      - [ ] 显著标注“广告”，并与自然内容/搜索结果明显区分
      - [ ] 若广告由 AI 生成/合成，补充 AI 生成内容标识
      - [ ] 明确“广告不影响回答独立性”的产品机制与对外口径（避免误导）
      - [ ] 明确对话隐私边界：不向广告商提供用户对话数据（按文中口径）
      - [ ] 采用自动化决策做广告推送时，提供关闭/拒绝与“非个性化选项”
      - [ ] 医疗、药品等敏感领域广告额外审慎（避免功效保证等红线）
      每项依据：
      - [ ] 可识别性与“广告”标注要求
      - [ ] AIGC 内容标识要求
      - [ ] 个保法对自动化决策营销的拒绝/关闭要求
    sources:
      - { kind: article_quote, at: "store/05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md L32-L38" }
      - { kind: article_quote, at: "store/05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md L56-L77" }
      - { kind: article_quote, at: "store/05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md L84-L88" }
---

一句话结论：AI 产品做广告商业化时，别只盯收入——“广告可识别+AI标识+隐私边界+自动化决策可关闭”是合规底盘。

## 遗留问题 / 待核验

- OpenAI 最终广告上线与适用版本范围是否调整（文中为计划描述）
- “人工智能生成合成内容标识办法”等具体实施细则与展示口径（如需落地需回源核验）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 数据/日期没有编造；不确定事实写在“遗留问题”里
- [x] `cross_refs` 为 `[]`
- [x] 当 archetype 是 `qa_post` 时每张 rule 必有推理链（本包非 qa_post）
- [x] case 卡 sources 分段要求（本包无 case 卡）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）
