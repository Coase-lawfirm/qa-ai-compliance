<!-- markdownlint-disable -->
---
id: "077"
archetype: product_breakdown
title: “少年自杀案”风波后，Character.AI推出家长监管功能
source_url: https://mp.weixin.qq.com/s/CowhKeZ79ZRRFFZ6Z80LdQ
source_file: store/77-“少年自杀案”风波后，Character.AI推出家长监管功能.md
as_of: 2026-04-21

industries: [AI陪伴, 未成年人保护, 家长监护产品]
laws: [未成年人保护法, 未成年人网络保护条例, GB/T35273-2020]
jurisdictions: [US, CN]

primary_scenarios:
  - 青少年模式与家长报告
  - 监护人数据权利与聊天记录边界
  - 应用商店年龄分级联动

cross_refs: []

cards:
  - card_id: 077-CA-Character_ParentalInsights
    type: case
    title: Character.AI 的 Parental Insights：向家长披露什么、刻意不披露什么？
    tags: [家长监管, 使用时长, 角色排行]
    scenarios: [青少年安全功能设计]
    confidence: high
    content: |
      **案情要点**：
      - 面向 18 岁以下用户推出家长监管功能，帮助监护人了解使用情况，包括：网页端与移动端日均使用时长；一周内互动最频繁的 AI 角色等。

      **关键边界**：
      - 文章多次强调：报告**不包括**用户与 AI 角色的聊天内容；
      - 未成年用户需先将监护人邮箱加入账户后，平台才发送每周报告（文章转述产品机制）。

      **其他安全措施（文章列举）**：
      - 长会话时长提醒、免责声明强化、对特定职业角色名添加额外提示、输出与输入侧过滤器、自杀自残语言弹窗引导热线等（见原文分段）。
    sources:
      - { kind: article_quote, at: "store/77-“少年自杀案”风波后，Character.AI推出家长监管功能.md L16-L34"}
      - { kind: article_quote, at: "store/77-“少年自杀案”风波后，Character.AI推出家长监管功能.md L35-L52" }

  - card_id: 077-L-AppStorePressure_17Plus
    type: lesson
    title: 监管与分发渠道如何倒逼平台提高年龄分级与过滤？
    tags: [苹果, 谷歌, 年龄分级17+]
    scenarios: [应用上架策略]
    confidence: medium
    content: |
      **风险点**：
      - 文章提及：在相关诉讼风波后，苹果与谷歌曾向 Character.AI 发警告，敦促加强内容过滤并提高应用商店年龄分级至 17+（文章叙述）。

      **规避建议**：
      - 将应用商店合规要求与模型安全策略联动版本管理，避免“产品改了但商店信息滞后”。
    sources:
      - { kind: article_quote, at: "store/77-“少年自杀案”风波后，Character.AI推出家长监管功能.md L10-L10" }

  - card_id: 077-R-Guardian_Obligation_NotOnlyRight
    type: rule
    title: 家长对未成年人网络行为的“知情权”在法律上如何既是权利也是义务？
    tags: [未成年人网络保护条例第十九条, 监护]
    scenarios: [家长端产品设计, 教育提示]
    confidence: high
    content: |
      **规则**：
      - 文章指出：家长知情权不仅是权利，也是履行监护职责的要求；《未成年人网络保护条例》第十九条要求家长通过网络保护软件等技术手段创造良好网络家庭环境，是监管体系一环。

      **合规做法**：
      - 平台可提供“家长教育模块+工具接入指引”，与单纯数据披露功能相区分。
    sources:
      - { kind: article_quote, at: "store/77-“少年自杀案”风波后，Character.AI推出家长监管功能.md L62-L66" }

  - card_id: 077-R-ChatLogAccess_CN_Analysis
    type: rule
    title: 家长是否有权查阅未成年人在 AI 聊天软件中的聊天记录？文章如何在中国法语境下拼接结论？
    tags: [未保法第六十三条, 未网保护条例第三十四条, 个人信息]
    scenarios: [数据主体请求, 诉讼取证]
    confidence: medium
    content: |
      **规则（文章观点）**：
      - 一方面，《未成年人保护法》第六十三条第二款对开拆、查阅未成年人网络通讯内容设有限制与例外；
      - 另一方面，《未成年人网络保护条例》第三十四条赋予监护人查阅、复制、更正、删除未成年人个人信息的权利；依 GB/T 35273-2020，个人上网记录亦属个人信息。

      **结论型表述（文章）**：
      - 在维护未成年人合法权益或涉诉等情形下，家长有权请求查阅使用记录，运营方应配合合理请求，不应不当限制监护人（文章观点，需结合个案与最新立法解释）。

      **推理链**：
      - **文义**：通信秘密保护与个人信息保护规则并存；
      - **目的**：保障未成年人安全与监护履职；
      - **外部材料**：国标对上网记录属性界定。
    sources:
      - { kind: article_quote, at: "store/77-“少年自杀案”风波后，Character.AI推出家长监管功能.md L70-L87" }
---

**一句话结论**：海外产品用“不给聊天记录”降风险，中国法语境下家长数据权利与通信保护仍需分场景论证，不能一键抄作业。

## 遗留问题 / 待核验

- 国内法下“查阅聊天记录”与平台合同条款、加密架构、最小必要原则的冲突需个案论证。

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
