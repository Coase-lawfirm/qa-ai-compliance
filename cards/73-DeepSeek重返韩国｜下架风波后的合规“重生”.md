<!-- markdownlint-disable -->
---
id: "73"
archetype: case_report
title: DeepSeek重返韩国｜下架风波后的合规“重生”
source_url: https://mp.weixin.qq.com/s/BM7uP75T41qI7jLSD_JYqA
source_file: store/73-DeepSeek重返韩国｜下架风波后的合规“重生”.md
date_published: unknown
as_of: 2026-04-21

industries: [AI出海, 移动应用, 数据合规]
laws: [韩国个人信息保护法]
jurisdictions: [KR]

primary_scenarios:
  - AI应用出海韩国的个人信息合规整改路径（隐私政策本地化、跨境传输同意、训练用途选择退出、未成年人保护）
  - 被监管叫停后恢复上架的合规“复盘模板”
  - 供应商/第三方（如云服务）数据传输与透明度披露

cross_refs: []
cards:
  - card_id: 73-CA-pipc-investigation
    type: case
    title: 韩国PIPC对DeepSeek初步调查：隐私政策不完备、跨境传输同意与披露不足、训练用途拒绝机制缺失、未成年人保护与漏洞整改等（按文中）
    tags: [PIPC, 韩国, DeepSeek, 下架, 恢复下载]
    scenarios: [合规复盘, 出海整改, 监管沟通]
    confidence: high
    content: |
      案情要点：DeepSeek在韩国曾被叫停；韩国个人信息保护委员会（PIPC）召开会议公布初步调查结果；随后媒体报道其在应用市场恢复下载。

      调查要点（按文中）：
      - 隐私政策：上架时仅中文/英文披露，未按要求载明处理程序方法、负责人信息等；后补韩文版并补齐法定事项（管辖、法律依据、保留期限、销毁程序、负责人等）。
      - 跨境传输：服务上线时未征得跨境传输同意且未披露；并向特定公司传输设备/网络/应用信息与用户输入内容；后称自4月10日起停止新的传输（按文中）。
      - 训练用途：原先不允许用户拒绝用于AI开发学习；后准备提供拒绝使用用户输入内容功能。
      - 未成年人/安全：未提供年龄验证程序；对已发现安全漏洞完成整改（按文中）。

      监管处置与后续（按文中）：
      - 要求提供跨境传输法律依据、销毁已传输的用户个人信息、提升透明度
      - 要求改进保护措施、销毁已收集的儿童个人信息、改进安全措施，并通过国内代理人
      - 接受更正通知与60天内报告实施结果，并计划后续监督
    sources:
      - { kind: article_quote, at: "store/73-DeepSeek重返韩国｜下架风波后的合规“重生”.md L10-L16" }
      - { kind: article_quote, at: "store/73-DeepSeek重返韩国｜下架风波后的合规“重生”.md L21-L43" }
      - { kind: article_quote, at: "store/73-DeepSeek重返韩国｜下架风波后的合规“重生”.md L47-L56" }

  - card_id: 73-R-launch-kr-privacy-minimum
    type: rule
    title: 韩国上线前最低合规项：本地语言隐私政策+法定披露事项+跨境传输同意与披露+训练用途选择退出+未成年人年龄验证+漏洞修复
    tags: [韩国, 隐私政策, 跨境传输, 选择退出, 年龄验证]
    scenarios: [出海上线门禁, 合规自查, 整改方案]
    confidence: medium
    content: |
      规则一句话：面向韩国上线的AI应用，应在上线前完成隐私政策本地化并补齐法定披露事项，同时把跨境传输同意与披露、训练用途选择退出、未成年人年龄验证与安全漏洞治理纳入上线门禁，否则易触发监管叫停与整改。
    sources:
      - { kind: article_quote, at: "store/73-DeepSeek重返韩国｜下架风波后的合规“重生”.md L21-L43" }
      - { kind: article_quote, at: "store/73-DeepSeek重返韩国｜下架风波后的合规“重生”.md L47-L55" }

  - card_id: 73-K-kr-app-remediation
    type: checklist
    title: 韩国出海AI应用整改清单（按文中复盘）：政策、跨境、训练、未成年人、安全、代理与报告
    tags: [整改清单, 韩国, 出海, PIPC]
    scenarios: [合规整改, 监管应对, 上线复核]
    confidence: medium
    content: |
      适用场景：在韩国市场被监管关注、需要整改并恢复服务的AI应用。

      整改清单（按文中要点汇总）：
      - [ ] 隐私政策：提供韩文版；补齐管辖、法律依据、保留期限、销毁程序与方法、负责人信息等
      - [ ] 跨境传输：补做用户同意与披露；梳理接收方与传输数据范围；必要时停止新增传输并提供法律依据
      - [ ] 训练用途：提供拒绝将用户输入用于AI开发学习的功能（选择退出）
      - [ ] 未成年人：增加年龄验证程序；按要求处置已收集的儿童个人信息
      - [ ] 安全：修复已发现漏洞并完善安全措施
      - [ ] 监管沟通：接受更正通知；在期限内提交整改实施结果报告；预期被持续监督
    sources:
      - { kind: article_quote, at: "store/73-DeepSeek重返韩国｜下架风波后的合规“重生”.md L21-L56" }
---

一句话结论：DeepSeek在韩国的“下架—整改—回归”复盘显示，出海合规要把隐私政策本地化、跨境传输透明与同意、训练用途可选择退出、未成年人保护与安全治理做成可执行的上线门禁与整改闭环。

## 遗留问题 / 待核验

- 文中“2月份叫停”的具体时间线、被叫停措施类型与恢复下载的官方口径（本文为媒体/作者复述）
- “立即销毁已传输用户个人信息”的具体范围与执行方式（需以监管文件为准）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡（允许同一段作为清单依据引用）
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里
- [x] `cross_refs` 为 `[]`
- [x] 当 archetype 是 `qa_post` 时，rule 卡需含推理链（不适用：本包为 case_report）
- [x] case 卡 sources 至少 2 条并覆盖案情与要旨/焦点（已满足：3条来源覆盖时间线、要点与处置）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）

