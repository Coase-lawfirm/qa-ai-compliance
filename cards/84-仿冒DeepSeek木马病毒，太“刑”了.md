<!-- markdownlint-disable -->
---
id: "084"
archetype: case_roundup
title: 仿冒DeepSeek木马病毒，太“刑”了
source_url: https://mp.weixin.qq.com/s/wo2xxpIyb0ZLNDdKSBD1Ow
source_file: store/84-仿冒DeepSeek木马病毒，太“刑”了.md
as_of: 2026-04-21

industries: [移动安全, 网络诈骗, 刑事合规]
laws: [刑法第二百五十三条之一, 刑法第二百八十五条, 诈骗罪, 盗窃罪, 破坏计算机信息系统罪]
jurisdictions: [CN]

primary_scenarios:
  - 仿冒热门 App 投毒
  - 供应链与用户教育
  - 刑事风险告知

cross_refs: []

cards:
  - card_id: 084-CA-VirusWarning_Context
    type: case
    title: 国家计算机病毒应急处理中心预警：仿冒 DeepSeek 木马的主要行为模式是什么？
    tags: [木马, 仿冒APP, 无障碍权限]
    scenarios: [安全预警解读, 用户提示文案]
    confidence: high
    content: |
      **案情要点**：
      - 境内捕获针对用户的仿冒“DeepSeek”官方 App 的安卓木马；
      - 诱导“应用更新”，实际安装含恶意代码子包；诱导授予后台运行与无障碍服务等权限（文章对《预警报告》展示流程归纳）。

      **可外推结论（谨慎）**：
      - 热门 AI 应用成为黑灰产仿冒对象，合规与安全团队需联动应用商店与官方下载渠道治理。
    sources:
      - { kind: article_quote, at: "store/84-仿冒DeepSeek木马病毒，太“刑”了.md L14-L28"}
      - { kind: article_quote, at: "store/84-仿冒DeepSeek木马病毒，太“刑”了.md L29-L42" }

  - card_id: 084-R-CriminalMenu_PII_Fraud_Computer
    type: rule
    title: 制作传播该类仿冒 App，文章梳理了哪些刑事风险类型？
    tags: [侵犯公民个人信息罪, 非法控制计算机信息系统罪]
    scenarios: [刑辩要点清单, 企业内训]
    confidence: high
    content: |
      **规则（文章归纳）**：
      - **侵犯公民个人信息罪**：拦截短信、窃取通讯录、应用列表等（《刑法》第二百五十三条之一路径）；
      - **诈骗/盗窃**：金融盗窃类木马新变种，可能用于电诈链条，罪名需结合案情确定；
      - **非法获取计算机信息系统数据、非法控制计算机信息系统罪**：未经授权或超越授权控制手机实施操作、获取存储处理传输数据等（第二百八十五条第二款路径）；
      - **破坏计算机信息系统罪**：故意制作传播病毒等破坏性程序，影响系统正常运行且后果严重（文章提示路径）。

      **合规做法**：
      - 法务与安全联合出具“仿冒渠道监测+应急响应+证据保全” playbook。
    sources:
      - { kind: article_quote, at: "store/84-仿冒DeepSeek木马病毒，太“刑”了.md L48-L80" }

  - card_id: 084-K-OfficialRiskTips
    type: checklist
    title: 官方风险提示里对用户侧有哪些可照抄动作？
    tags: [下载渠道, 安全软件, 卸载异常]
    scenarios: [用户帮助中心, 安全公告]
    confidence: high
    content: |
      **动作清单**：
      - [ ] 避免从非官方渠道下载 App；
      - [ ] 保持系统或第三方安全软件实时防护；
      - [ ] 谨慎处理非主动发起的安装请求；
      - [ ] 安装后无法正常卸载时备份数据并寻求专业检测恢复；
      - [ ] 警惕针对流行 App 的诈骗话术；
      - [ ] 可疑文件上传国家计算机病毒协同分析平台检测（文章列举）。

      **依据**：
      - 官方风险提示汇编（文章末段）。
    sources:
      - { kind: article_quote, at: "store/84-仿冒DeepSeek木马病毒，太“刑”了.md L87-L92" }
---

**一句话结论**：仿冒 AI 应用不只是商标问题，而是“偷数据 + 控手机 + 洗钱诈骗”的刑事打包风险。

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
