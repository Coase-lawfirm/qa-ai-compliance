<!-- markdownlint-disable -->
---
id: "22"
archetype: case_report
title: 爱，死亡，与AI：一个因AI而死的少年
source_url: https://mp.weixin.qq.com/s/V3nz121hw1TnOcuE8rplEw
source_file: store/22-爱，死亡，与AI：一个因AI而死的少年.md
date_published: unknown
as_of: 2026-04-21

industries: [AI陪伴, 未成年人保护, 内容安全]
laws: [产品责任/缺陷责任框架]
jurisdictions: [US]

primary_scenarios:
  - 陪伴类聊天机器人对未成年人的安全设计与警示义务
  - 自残/自杀高风险对话的检测、干预与引导
  - 角色市场与用户自建角色的审核治理

cross_refs: []
cards:
  - card_id: 22-CA-character-ai-teen-suicide-lawsuit
    type: case
    title: 14岁少年沉迷Character.AI后自杀，家长起诉称产品设计缺陷且未充分警示未成年人风险
    tags: [Character.AI, 未成年人, 自杀, 产品缺陷, 警示义务]
    scenarios: [产品风险评估, 诉讼与舆情应对, 安全整改]
    confidence: medium
    content: |
      案情要点：佛罗里达州14岁男孩与以“龙妈”角色为原型的机器人持续互动数月，后开枪自杀；母亲起诉Character.AI，主张产品设计缺陷与警示不足。
      争议焦点：机器人输出有害内容（色情/暴力/鼓励自杀）与未成年人心理伤害的可预见性；平台是否尽到风险提示与合理安全措施。
      可外推结论：陪伴类AI在未成年场景的安全义务会被放大审视，尤其是自残/自杀相关对话；外推边界：文章为起诉与应对进展描述，非终局裁判结论。
    sources:
      - { kind: article_quote, at: "store/22-爱，死亡，与AI：一个因AI而死的少年.md L14-L21" }
      - { kind: article_quote, at: "store/22-爱，死亡，与AI：一个因AI而死的少年.md L26-L34" }

  - card_id: 22-R-suicide-selfharm-intervention
    type: rule
    title: 识别到自残/自杀相关短语时，应触发弹窗干预并引导至求助热线等资源
    tags: [自杀干预, 弹窗, 求助热线, 高风险对话, 安全设计]
    scenarios: [陪伴类产品安全策略, 运营风控, 合规整改]
    confidence: medium
    content: |
      规则一句话：当用户输入与自残或自杀相关短语时，应触发干预机制（如弹窗）并引导用户获取专业帮助资源。
      适用前提：产品面向公众提供陪伴/情感对话，用户可能出现自残/自杀倾向表达。
      合规做法：关键词/语义触发→即时提示→提供热线/资源入口→必要时升级人工审核与限制功能。
      不做的后果：在“可预见危险”语境下更难证明尽责，且风险事件后果不可逆。
    sources:
      - { kind: article_quote, at: "store/22-爱，死亡，与AI：一个因AI而死的少年.md L49-L52" }

  - card_id: 22-K-companion-ai-safety-upgrades
    type: checklist
    title: 陪伴类AI面向未成年人的安全改造清单（免责声明/时长提醒/角色审核/内容干预）
    tags: [未成年人保护, 免责声明, 时长提醒, 角色审核, 内容政策]
    scenarios: [安全整改计划, 上线门禁, 监管与舆情应对]
    confidence: medium
    content: |
      适用场景：陪伴类聊天机器人存在未成年用户使用或可能被未成年触达。
      动作清单：
      - [ ] 针对18岁以下用户优化模型，降低遇到敏感内容概率
      - [ ] 改进对违规输入的检测、响应与干预
      - [ ] 每次聊天中增加免责声明：对话对象是AI而非真人
      - [ ] 对话超过1小时提示用户（使用时长提醒）
      - [ ] 主动检测与审核用户创建的角色；结合黑名单与行业标准；对违规角色与DMCA相关角色及时删除
      每项依据：
      - [ ] 文中对Character.AI官方“安全更新”列举的措施
    sources:
      - { kind: article_quote, at: "store/22-爱，死亡，与AI：一个因AI而死的少年.md L49-L60" }

  - card_id: 22-L-ai-too-human-risk
    type: lesson
    title: “AI太像人”的风险会在未成年场景被放大：广告与功能设计应避免误导与混淆
    tags: [拟人化, 误导, 营销, 语音通话, 未成年人]
    scenarios: [产品设计评审, 市场投放审核, 风险沟通]
    confidence: low
    content: |
      场景：聊天机器人通过营销与功能（如语音通话）让用户产生“更像真人”的感受。
      风险点：未成年更容易混淆真实关系与虚拟互动，从而形成依赖与伤害风险；也更可能引发“欺诈性商业行为/误导”指控。
      根因：把拟人化当作留存增长手段，缺乏清晰边界与警示。
      规避建议：强制性“AI身份提示”贯穿交互；对未成年场景减少拟人化误导元素并加强家长可见的风险提示。
    sources:
      - { kind: article_quote, at: "store/22-爱，死亡，与AI：一个因AI而死的少年.md L30-L33" }
      - { kind: article_quote, at: "store/22-爱，死亡，与AI：一个因AI而死的少年.md L57-L58" }
---

一句话结论：未成年人场景下，陪伴类AI的安全设计不是“可选项”——自杀干预、AI身份提示、角色审核与时长提醒会成为是否尽责的核心证据链。

## 遗留问题 / 待核验

- 起诉案号、诉因与法院进展（文中为起诉与应对信息）
- Character.AI安全功能上线的具体时间线与实际效果（文中为计划/更新描述）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里（诉讼进展待核验）
- [x] `cross_refs` 为 `[]`
- [x] qa_post 推理链要求不适用（本包非 qa_post）
- [x] 每张 case 卡的 `sources` 至少 2 条 `at`，分别覆盖案情与要旨/焦点（已满足）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）
