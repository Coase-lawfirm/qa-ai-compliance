<!-- markdownlint-disable -->
---
id: "03"
archetype: case_report
title: AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？
source_url: https://mp.weixin.qq.com/s/fYFueGKKF2mcW9vFWO-qqw
source_file: store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md
date_published: 2026-03-09
as_of: 2026-04-21

industries: [AI代理, 电商平台, AI搜索/浏览器]
laws: [CFAA, California Penal Code 502, Facebook v. Power Ventures]
jurisdictions: [US, CN]

primary_scenarios:
  - AI Agent 代用户登录第三方平台的合规评估
  - 收到平台停止函后的风险处置
  - 平台对抗未授权自动化访问的策略

cross_refs: []
cards:
  - card_id: 03-CA-amazon-v-perplexity-comet
    type: case
    title: Amazon v. Perplexity（Comet）：用户授权不能替代平台授权，访问密码保护区可触发“未授权访问”
    tags: [CFAA, 未授权访问, 临时禁令, 密码保护, 平台授权]
    scenarios: [GUI/Browser Agent 产品设计, 法务风险评估, 诉讼与禁令应对]
    confidence: high
    content: |
      案情要点：Perplexity 的 Comet 浏览器在“获得用户许可但未经 Amazon 授权”的情况下，使用 AI 代理访问 Amazon 受密码保护的账户区域并获取信息；法院发布临时禁令并要求销毁已获取数据。
      争议焦点：用户是否有权授权第三方 AI 以其凭证访问平台受保护系统；平台明确反对后访问是否仍“有授权”。
      裁判要旨：平台授权与用户同意是两个独立层面；平台撤销许可/发出停止函后继续访问可被认定为“未经授权”；持续性未授权访问侵害平台的访问控制权，构成不可弥补损害的理由之一。
      可外推结论：涉及“越过密码屏障”的代理访问风险显著高于公开网页抓取；外推边界：该裁定为临时禁令阶段，非终局判决。
    sources:
      - { kind: article_quote, at: "store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md L10-L15" }
      - { kind: article_quote, at: "store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md L32-L39" }
      - { kind: article_quote, at: "store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md L66-L74" }

  - card_id: 03-R-user-consent-not-platform-authorization
    type: rule
    title: AI 代理“代登录”第三方平台：用户同意 ≠ 平台授权；平台发停止函后继续访问风险陡增
    tags: [平台授权, 停止函, 代登录, 账号凭证, 未授权访问]
    scenarios: [产品合规门禁, 收到律师函/停止函处置, 业务模式评审]
    confidence: high
    content: |
      规则一句话：只拿到用户账号凭证与同意，并不能自动获得平台准入许可；平台明确撤销许可/发停止函后继续访问，极易被认定为未授权访问。
      适用前提：AI 代理访问的是第三方平台“受密码保护的部分”，并通过登录态获取信息/执行操作。
      合规做法：建立“两重授权”评估（用户授权 + 平台授权/许可）；收到平台警告后立即停止相关访问路径并评估数据处置义务。
      不做的后果：可能面临禁令（立即停止、销毁数据）与侵入类指控带来的诉讼成本与业务中断。
    sources:
      - { kind: article_quote, at: "store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md L12-L15" }
      - { kind: article_quote, at: "store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md L54-L58" }
      - { kind: article_quote, at: "store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md L114-L117" }

  - card_id: 03-C-injunction-what-it-means
    type: concept
    title: 为什么法院会在终局判决前发“临时禁令”：把“访问控制权丧失”视为不可弥补损害
    tags: [临时禁令, 不可弥补损害, 访问控制权, 衡平法]
    scenarios: [诉讼策略理解, 风险沟通, 合规培训]
    confidence: medium
    content: |
      定义：临时禁令是终局判决前的紧急救济，前提是申请方显示“很可能胜诉”并面临不可弥补损害等要素。
      关键点：持续性未授权访问即使可用金钱赔偿，也会损害系统所有者对其系统的“访问控制权”，该损害可被法院视为不可弥补。
      补充：法院还会权衡双方利益，并可能认为“非法行为导致的投资损失”不值得衡平法保护。
    sources:
      - { kind: article_quote, at: "store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md L66-L83" }

  - card_id: 03-K-agent-team-compliance-checklist
    type: checklist
    title: AI 代理访问第三方平台的合规评审清单（代登录场景）
    tags: [合规评审, 代登录, 密码保护, 数据销毁, 访问控制]
    scenarios: [产品立项评审, 上线前门禁, 事故应急处置]
    confidence: medium
    content: |
      适用场景：Browser/GUI Agent 代表用户访问第三方平台并执行操作（购物、下单、读取账户信息等）。
      动作清单：
      - [ ] 识别访问对象：是否进入“密码保护区域”，是否绕过/突破访问控制
      - [ ] 授权链条：用户授权是否明确；平台条款/robots/API政策是否允许该类自动化访问
      - [ ] 停止函预案：收到平台停止函/警告后，能否快速关停访问路径与账号行为
      - [ ] 数据处置：如被要求，是否能定位并销毁/隔离已获取数据并出具合规声明
      - [ ] 业务替代：是否可转为官方 API、生态内整合或公开网页信息抓取（风险分级）
      每项依据：
      - [ ] 密码保护区域是风险跃迁点；停止函会改变“授权”认定
      - [ ] 禁令可能包含“停止访问+销毁数据+合规证明”义务
    sources:
      - { kind: article_quote, at: "store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md L90-L99" }
      - { kind: article_quote, at: "store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md L112-L117" }

  - card_id: 03-L-public-scrape-vs-authenticated-access
    type: lesson
    title: 公开网页抓取与“登录态访问”是两条风险曲线：一旦涉及密码屏障，法律风险陡升
    tags: [风险分级, 公开网页, 登录态, 密码屏障, 代理访问]
    scenarios: [技术路线选型, 商业模式评审, 对外合规沟通]
    confidence: medium
    content: |
      场景：AI 代理从“信息检索”升级为“代办事务”，开始代表用户登录第三方平台完成比价/下单等。
      风险点：登录态访问可能触发“未授权访问”与数据销毁等强制义务，业务中断成本高。
      根因：把“用户给了账号密码”误当作“平台也同意第三方进入”的准入许可。
      规避建议：优先采用官方接口/生态内整合；确需代登录则建立平台侧许可策略与可随时关停的控制面。
    sources:
      - { kind: article_quote, at: "store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md L12-L15" }
      - { kind: article_quote, at: "store/03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md L114-L117" }
---

一句话结论：这起“AI 代理第一案”把行业误区钉死了——用户授权只是起点，平台授权才是准入门槛，且停止函会显著改变法律风险曲线。

## 遗留问题 / 待核验

- 本案后续是否进入终局判决、是否上诉以及最终责任认定（文章写作时点未覆盖）
- “损失超过 $5,000”证据细节与计算口径（如需引用应回原始裁定核验）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 数据/日期没有编造；不确定事实写在“遗留问题”里
- [x] `cross_refs` 为 `[]`
- [x] 当 archetype 是 `qa_post` 时每张 rule 必有推理链（本包非 qa_post）
- [x] 每张 case 卡的 `sources` 至少 2 条 `at`，分别覆盖案情与要旨/焦点（已满足）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）
