<!-- markdownlint-disable -->
---
id: "29"
archetype: product_breakdown
title: 帮你写简历？LinkedIn是如何使用你的个人信息的
source_url: https://mp.weixin.qq.com/s/qWj2Y3Z7ZsXs2sljnPvX1Q
source_file: store/29-帮你写简历？LinkedIn是如何使用你的个人信息的.md
date_published: unknown
as_of: 2026-04-21

industries: [社交平台, 职场与招聘, 大模型]
laws: [GDPR]
jurisdictions: [EU, EEA, UK, CH, US]

primary_scenarios:
  - 平台用用户内容训练大模型的合规策略（默认/退出）
  - 不同法域下的训练范围隔离与配置
  - 生成式功能（简历建议等）对个人数据处理的边界说明

cross_refs: []
cards:
  - card_id: 29-CA-linkedin-training-policy-update
    type: case
    title: LinkedIn更新隐私政策：将使用用户数据训练生成式AI，并提供Opt-out；但对欧盟/英国/瑞士默认不训练
    tags: [LinkedIn, 用户数据训练, Opt-out, EEA, 隐私政策更新]
    scenarios: [出海合规, 平台政策设计, 风险沟通]
    confidence: medium
    content: |
      案情要点：媒体与用户发现LinkedIn使用用户数据训练AI并更新用户协议与隐私政策；LinkedIn顾问称提供退出设置，并澄清不会对欧洲经济区、瑞士和英国用户数据进行生成式AI训练。
      争议焦点：是否“未经同意”训练；不同法域对训练的合法性与监管压力差异。
      可外推结论：平台可能通过“法域隔离+默认不训练+其他地区可退出”的组合来降低合规摩擦；外推边界：具体合法基础与监管处置需回到各法域规则。
    sources:
      - { kind: article_quote, at: "store/29-帮你写简历？LinkedIn是如何使用你的个人信息的.md L12-L22" }
      - { kind: article_quote, at: "store/29-帮你写简历？LinkedIn是如何使用你的个人信息的.md L16-L17" }

  - card_id: 29-R-region-based-defaults
    type: rule
    title: 训练策略可按法域差异配置：部分地区默认不训练，其他地区提供退出选项并说明“不影响已训练”
    tags: [法域隔离, 默认策略, 退出机制, 已训练不回滚]
    scenarios: [合规策略设计, 隐私政策撰写, 产品设置页]
    confidence: medium
    content: |
      规则一句话：对用户数据用于训练的策略可按地区分层：在高监管压力地区默认不训练；其他地区允许用户通过设置退出，并明确退出不影响已经完成的训练。
      适用前提：平台拟使用用户个人数据/用户内容训练或微调生成式模型。
      合规做法：设置地区默认策略；提供可见可操作的退出入口；清晰披露数据类型、目的与范围；解释退出的时间效力边界。
      不做的后果：易触发监管投诉与用户信任危机。
    sources:
      - { kind: article_quote, at: "store/29-帮你写简历？LinkedIn是如何使用你的个人信息的.md L40-L45" }

  - card_id: 29-C-what-data-used
    type: concept
    title: 生成式功能会处理哪些个人数据：交互输入/输出、使用信息、语言偏好与反馈等
    tags: [交互数据, 输入输出, 语言偏好, 反馈, 简历建议]
    scenarios: [隐私评估, 数据清单梳理, 用户告知]
    confidence: medium
    content: |
      数据范围（文中举例）：用户对AI功能的使用情况、帖子/文章、使用频率、语言偏好、提交的反馈；以及使用生成式功能时的输入与输出内容。
      功能例子：简历撰写建议会处理个人档案数据生成建议文本，用户可查看编辑并决定是否写入档案。
      启示：生成式功能会引入“输入/输出可包含个人信息”的新处理链路，需要单独识别与治理。
    sources:
      - { kind: article_quote, at: "store/29-帮你写简历？LinkedIn是如何使用你的个人信息的.md L28-L33" }
      - { kind: article_quote, at: "store/29-帮你写简历？LinkedIn是如何使用你的个人信息的.md L48-L51" }

  - card_id: 29-R-privacy-enhancing-tech
    type: rule
    title: 训练时应尽量减少个人数据：用隐私增强技术编辑/删除训练数据集中的个人信息
    tags: [隐私增强技术, 数据最小化, 训练数据, 去标识化]
    scenarios: [训练管线设计, 合规整改, 内控治理]
    confidence: low
    content: |
      规则一句话：训练生成式模型时，应尽量减少训练数据集中包含的个人数据，并通过技术手段编辑或删除个人数据。
      适用前提：训练数据源包含用户生成内容、交互数据或档案信息，存在天然个人数据混入。
      合规做法：训练前脱敏与过滤；对个人标识字段做删除/替换；建立抽检与审计机制验证效果。
      不做的后果：个人数据泄露与越界使用风险上升，且更难向监管与用户解释“必要性与边界”。
    sources:
      - { kind: article_quote, at: "store/29-帮你写简历？LinkedIn是如何使用你的个人信息的.md L34-L37" }

  - card_id: 29-K-user-data-training-checklist
    type: checklist
    title: 平台使用用户数据训练AI的合规动作清单（分区策略/退出/保存/访问）
    tags: [用户数据训练, 退出机制, 数据访问, 保存期限, 分区策略]
    scenarios: [隐私合规整改, 产品上线门禁, 监管应对]
    confidence: medium
    content: |
      适用场景：平台计划用用户内容与交互数据训练/微调生成式模型，并提供生成式功能。
      动作清单：
      - [ ] 明确哪些数据会被用于训练与用于功能运行（数据清单化）
      - [ ] 按法域设置默认策略（如部分地区默认不训练）
      - [ ] 提供可操作的退出（Opt-out），并说明退出不影响已训练内容
      - [ ] 训练侧做数据最小化与隐私增强处理（删除/编辑个人数据）
      - [ ] 明确对话与生成内容的保存规则（保存至用户删除；提供数据访问工具与删除/请求删除）
      每项依据：
      - [ ] 文中对LinkedIn FAQ与政策更新的条目化说明
    sources:
      - { kind: article_quote, at: "store/29-帮你写简历？LinkedIn是如何使用你的个人信息的.md L28-L55" }
      - { kind: article_quote, at: "store/29-帮你写简历？LinkedIn是如何使用你的个人信息的.md L40-L45" }
---

一句话结论：用户数据训练的合规抓手正在收敛为“法域隔离+显式退出+训练侧最小化+可访问可删除”，否则很难在监管与舆论双重压力下维持信任。

## 遗留问题 / 待核验

- LinkedIn在各法域的具体合法基础（同意/合法利益等）与监管沟通细节（文中未展开）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里（合法基础待核验）
- [x] `cross_refs` 为 `[]`
- [x] qa_post 推理链要求不适用（本包非 qa_post）
- [x] 每张 case 卡的 `sources` 至少 2 条 `at`，分别覆盖案情与要旨/焦点（已满足）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）
