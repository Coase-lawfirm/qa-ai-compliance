<!-- markdownlint-disable -->
---
id: "083"
archetype: regulation_explainer
title: 当村口大爷都在聊Deepseek的时候，这个部门就该出手了
source_url: https://mp.weixin.qq.com/s/Mjn3wyq1DUSGSWWiCAigDA
source_file: store/83-当村口大爷都在聊Deepseek的时候，这个部门就该出手了.md
as_of: 2026-04-21

industries: [平台治理, 清朗行动, AIGC标识]
laws: [网络安全法, 互联网用户公众账号信息服务管理规定, 网络信息内容生态治理规定]
jurisdictions: [CN]

primary_scenarios:
  - 监管专项行动对齐
  - 平台黑灰产治理公告
  - AI 仿冒名人内容治理

cross_refs: []

cards:
  - card_id: 083-R-QingLang2025_AI_Abuse
    type: rule
    title: 2025“清朗”行动对“AI 技术滥用乱象”整治重点是什么？
    tags: [网信办, 清朗, 虚假合成]
    scenarios: [合规月报, 平台治理 OKR]
    confidence: high
    content: |
      **规则**：
      - 中央网信办发布 2025“清朗”专项行动重点，其中包含整治 **AI 技术滥用乱象**；
      - 任务表述包括：突出 AI 技术管理与信息内容管理，强化生成合成内容标识，打击借 AI 生成虚假信息、网络水军等，规范 AI 类应用网络生态（文章归纳）。

      **关联重点**：
      - 未成年人网络环境：净化儿童智能设备、强化不良内容治理与未成年人模式/专区等环节（文章并列提及）。
    sources:
      - { kind: article_quote, at: "store/83-当村口大爷都在聊Deepseek的时候，这个部门就该出手了.md L14-L21" }

  - card_id: 083-L-PriorYear_AI_Labeling_Expectation
    type: lesson
    title: 2024 年清朗对“AI 生成信息标注”已释放过什么监管信号？
    tags: [来源标注, 深度合成标注]
    scenarios: [内容审核策略沿革]
    confidence: high
    content: |
      **信息点**：
      - 文章回顾：2024 清朗提到督促平台做好涉公共议题等领域信息来源标注、**AI 生成信息标注**以及虚构摆拍内容标注等。

      **可执行启发**：
      - 将“来源标注 + 深度合成标识 + 摆拍标注”作为内容安全同一套治理框架的分支能力规划。
    sources:
      - { kind: article_quote, at: "store/83-当村口大爷都在聊Deepseek的时候，这个部门就该出手了.md L23-L27" }

  - card_id: 083-CA-XHS_BlackGray_Campaign
    type: case
    title: 小红书黑灰产治理公告：与 AIGC 相关的打击点是什么？
    tags: [养号, 矩阵, AIGC]
    scenarios: [社区风控, 反作弊]
    confidence: high
    content: |
      **案情/监管动作要点**：
      - 开展黑灰产账号治理专项；重点之一为打击利用 **AIGC 大模型或热点跟风**进行大规模矩阵养号等行为（文章转述公告内容）。

      **可外推结论（谨慎）**：
      - AIGC 能力可被用于养号/虚假营销，平台规则与模型使用条款需联动治理。
    sources:
      - { kind: article_quote, at: "store/83-当村口大爷都在聊Deepseek的时候，这个部门就该出手了.md L35-L38"}
      - { kind: article_quote, at: "store/83-当村口大爷都在聊Deepseek的时候，这个部门就该出手了.md L39-L42" }

  - card_id: 083-R-Platform_Obligation_AI_Deepfake
    type: rule
    title: 微信“AI 李鬼”案例稿对平台义务引用到哪些规范层级？
    tags: [视频号标识, 网络安全法第47条]
    scenarios: [深度伪造治理, 投诉入口]
    confidence: medium
    content: |
      **规则**：
      - 文章引用《网络安全法》第四十七条：网络运营者应加强对用户发布信息的管理；
      - 并提及公众账号服务平台监督管理义务的方向性要求（《互联网用户公众账号信息服务管理规定》）。

      **产品提示**：
      - 微信侧呼吁视频号发布 AI 视频需明确标注“AI 技术生成”，标识在视频底部展示（文章转述）。
    sources:
      - { kind: article_quote, at: "store/83-当村口大爷都在聊Deepseek的时候，这个部门就该出手了.md L48-L66" }
---

**一句话结论**：2025 清朗把“AI 滥用”单列整治，平台侧要把标识、养号矩阵、仿冒名人三条线一起算账。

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
