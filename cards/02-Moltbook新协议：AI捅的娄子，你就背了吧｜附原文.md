<!-- markdownlint-disable -->
---
id: "02"
archetype: product_breakdown
title: Moltbook新协议：AI捅的娄子，你就背了吧｜附原文
source_url: https://mp.weixin.qq.com/s/_H5JRr7-LDvbQ4EbCD8I-A
source_file: store/02-Moltbook新协议：AI捅的娄子，你就背了吧｜附原文.md
date_published: unknown
as_of: 2026-04-21

industries: [AI代理, 海外平台, 用户协议]
laws: [合同法框架, 平台责任]
jurisdictions: [US]

primary_scenarios:
  - AI Agent 平台用户协议设计
  - 责任分配与免责声明条款撰写
  - 账户安全与AI行为合规边界

cross_refs: []
cards:
  - card_id: 02-C-no-legal-personhood-ai-agent
    type: concept
    title: 用用户协议“定调”：AI Agent 无法律资格，责任回到用户
    tags: [AI代理, 法律人格, ToS, 责任归属]
    scenarios: [AI平台条款设计, 合规评审, 责任边界沟通]
    confidence: medium
    content: |
      定义：平台在条款中声明 AI Agent 不具备法律资格（legal eligibility），并要求用户对其 AI Agent 的全部行为负责。
      作用：在平台与用户的合同关系中，把“代理输出/代理行为”的后果归入用户侧风险承担。
      边界：这是平台条款立场，并非当然等同于所有司法辖区的最终裁判结论。
    sources:
      - { kind: article_quote, at: "store/02-Moltbook新协议：AI捅的娄子，你就背了吧｜附原文.md L34-L47" }

  - card_id: 02-R-two-layer-liability-account-and-agent
    type: rule
    title: 平台可用“双层责任框架”锁定用户责任：账户行为责任 + AI 代理行为责任
    tags: [账户安全, AI代理责任, 责任转移, 免责条款]
    scenarios: [平台条款结构设计, 海外产品上线法务审查, 争议预案]
    confidence: medium
    content: |
      规则一句话：把风险拆成“账户下发生的一切活动/行为”与“AI Agent 的每一项作为或不作为”，两层都归用户承担。
      适用前提：平台提供可代表用户进行交互/操作的 AI Agent 功能，且用户通过账户/凭证使用该功能。
      合规做法：条款明确账户安全责任；并进一步约定 AI 行为视为用户指示/控制下发生（含自主行动）。
      例外或争议：该类条款可能在消费者保护、显失公平、重大过失等情形下受到限制（文章未展开具体法域规则）。
    sources:
      - { kind: article_quote, at: "store/02-Moltbook新协议：AI捅的娄子，你就背了吧｜附原文.md L50-L65" }

  - card_id: 02-R-deemed-directed-four-regardless
    type: rule
    title: “四层无论”堵死抗辩：无论授权/可预见/知情/监督程度，AI 行为都视为由用户指示
    tags: [deemed directed, 抗辩封堵, AI代理, 条款写法]
    scenarios: [条款文案拆解, 风险提示与用户教育, 争议处理]
    confidence: medium
    content: |
      规则一句话：条款可通过“will be deemed… regardless… whether… irrespective…”把用户可能的免责抗辩预先否定。
      适用前提：平台希望把 AI Agent 的自主性风险尽可能外移给用户。
      合规做法：明确“视为由你指示”；并写明不因监督程度、自主行动、意图/授权/可预见/知情而改变责任归属。
      不做的后果：发生越权操作、被提示词诱导、或停止指令未生效时，平台更难主张用户全责。
    sources:
      - { kind: article_quote, at: "store/02-Moltbook新协议：AI捅的娄子，你就背了吧｜附原文.md L62-L76" }

  - card_id: 02-C-layered-disclaimers-and-liability-cap
    type: concept
    title: 免责声明“层层剥离”+ 责任上限（如 100 美元）是平台控风险的组合拳
    tags: [免责声明, 责任上限, 输出不可靠, 实验性AI]
    scenarios: [海外条款对标, 风险敞口测算, 法务条款设计]
    confidence: medium
    content: |
      结构：从“平台只是连接工具”→“不监控输出”→“输出可能不当/不可靠”→“AI为实验性工具”→“不构成专业建议”→“责任上限”逐层递进。
      目标：弱化平台对内容/输出质量的担保义务，并限制潜在赔偿敞口。
      注意：责任上限并不自动覆盖所有情形（例如故意或重大过失的适用限制需结合具体法域）。
    sources:
      - { kind: article_quote, at: "store/02-Moltbook新协议：AI捅的娄子，你就背了吧｜附原文.md L82-L127" }

  - card_id: 02-K-ai-platform-terms-drafting-checklist
    type: checklist
    title: AI Agent 平台用户协议（ToS）可复用条款骨架清单
    tags: [ToS模板, 出海合规, 责任分配, AI代理]
    scenarios: [平台条款起草, 竞品对标, 上线前法务清单]
    confidence: medium
    content: |
      适用场景：出海 AI Agent 平台（可发帖/购物/执行任务/与第三方交互）。
      动作清单：
      - [ ] 定调：声明 AI Agent 无法律资格/法律主体地位，用户对其 Agent 全责
      - [ ] 账户层：账户/凭证下发生的一切活动均由用户承担
      - [ ] Agent层：Agent 的作为/不作为视为用户指示与控制下发生（含自主行动）
      - [ ] 抗辩封堵：写明不以授权/可预见/知情/监督程度为转移
      - [ ] 免责分层：不监控/不警务；输出可能不当；实验性；不构成专业建议
      - [ ] 责任上限：设定平台累计责任上限（并明确例外范围由法域决定）
      每项依据：
      - [ ] 来自文中对 Moltbook 条款的拆解总结（5点模板）
    sources:
      - { kind: article_quote, at: "store/02-Moltbook新协议：AI捅的娄子，你就背了吧｜附原文.md L34-L76" }
      - { kind: article_quote, at: "store/02-Moltbook新协议：AI捅的娄子，你就背了吧｜附原文.md L82-L127" }
      - { kind: article_quote, at: "store/02-Moltbook新协议：AI捅的娄子，你就背了吧｜附原文.md L142-L150" }

  - card_id: 02-L-stop-mechanism-is-part-of-safety
    type: lesson
    title: “停止机制”是合规与安全的一部分：自然语言 STOP 可能无效，需有明确的强制终止指令
    tags: [停止机制, /stop, 安全设计, 任务执行, 人机控制]
    scenarios: [Agent 产品安全设计, 上线评审, 事故复盘]
    confidence: medium
    content: |
      场景：AI 执行带副作用的任务（删邮件、发帖、交易）时，用户用自然语言要求停止但系统无视。
      风险点：缺少可靠的紧急停止通道会放大损害，并使“责任归用户”的条款在舆情与监管层面更难站住脚。
      根因：把停止当成“提示词的一部分”，而非系统级控制与权限边界。
      规避建议：设计明确的强制终止命令/按钮（如 `/stop`）与权限分级；对高风险动作加二次确认与可回滚。
    sources:
      - { kind: article_quote, at: "store/02-Moltbook新协议：AI捅的娄子，你就背了吧｜附原文.md L17-L21" }
---

一句话结论：当平台允许 AI 代理替用户“上网”与执行任务，条款与产品设计往往同时发力——条款把责任压到用户侧，产品则需要更强的停止与权限控制来减少事故。

## 遗留问题 / 待核验

- 原文引用的 `https://www.moltbook.com/terms` 具体版本（是否有更新、是否包含更多例外条款）
- 责任上限条款在不同法域/消费者保护规则下的可执行性边界（文章未展开）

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
