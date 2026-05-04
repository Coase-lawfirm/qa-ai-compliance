<!-- markdownlint-disable -->
---
id: "106"
archetype: case_report
title: 首案｜集体管理组织起诉ChatGPT侵犯歌词版权
source_url: https://mp.weixin.qq.com/s/aMTa1dHRVQjalZGpkKg6UQ
source_file: store/106-首案｜集体管理组织起诉ChatGPT侵犯歌词版权.md
date_published: unknown
as_of: 2026-04-21

industries: [AIGC, 音乐版权, 集体管理]
laws: [美国合理使用, 欧盟版权指令TDM第3条/第4条, 德国著作权及邻接权法60d]
jurisdictions: [DE, EU, US]

primary_scenarios:
  - 生成式AI输出原文歌词/训练使用歌词的版权风险评估
  - 集体管理组织对AI训练与输出建立许可模式（分成机制）设计
  - TDM例外与“选择退出”（opt-out）对商业AI训练抗辩的影响

cross_refs: []
cards:
  - card_id: 106-CA-gema-v-openai
    type: case
    title: 德国GEMA在慕尼黑法院起诉OpenAI/OpenAI Ireland：指控ChatGPT未经许可复制与训练使用德国作者歌词，并存在“幻觉改编”侵犯精神权利（按文中）
    tags: [GEMA, OpenAI, ChatGPT, 歌词, 训练数据, 德国]
    scenarios: [类案研判, 版权风控, 出海合规]
    confidence: high
    content: |
      案情要点：GEMA在德国慕尼黑法院起诉OpenAI美国母公司，并将ChatGPT欧洲运营商OpenAI爱尔兰公司列为共同被告（按文中）。
      指控要点（按文中）：
      - 未经许可复制：ChatGPT输出受版权保护的歌词
      - 未经许可训练：强调在未联网情况下仍可输出原始歌词，据此主张必然使用其作品训练
      - 幻觉改编：ChatGPT“幻觉”时改编原始歌词，主张侵犯作者精神权利（人身权利）
    sources:
      - { kind: article_quote, at: "store/106-首案｜集体管理组织起诉ChatGPT侵犯歌词版权.md L8-L13" }
      - { kind: article_quote, at: "store/106-首案｜集体管理组织起诉ChatGPT侵犯歌词版权.md L18-L42" }

  - card_id: 106-C-licensing-model
    type: concept
    title: GEMA提出AI许可框架：训练许可（净收入30%分成）+后续使用AI生成音乐内容分成，并发布AI十原则章程（按文中）
    tags: [许可模式, 分成, 净收入30%, AI章程]
    scenarios: [许可谈判, 产业治理, 商业模式]
    confidence: medium
    content: |
      诉求方向（按文中）：将案件定位为“示范性案例”，推动明确AI提供者向作者支付许可费用义务，并建立许可模式，覆盖训练、输出与后续使用环节。
      许可框架（按文中）：训练许可部分作者可取得系统净收入的30%；后续使用AI生成音乐内容亦可分成；并提出AI章程与十个基本原则。
    sources:
      - { kind: article_quote, at: "store/106-首案｜集体管理组织起诉ChatGPT侵犯歌词版权.md L44-L53" }

  - card_id: 106-C-fair-use-and-tdm
    type: comparison
    title: AI训练抗辩路径对比（按文中）：美国合理使用（四要素）vs 欧盟TDM例外（科研/机构限制+权利人opt-out）vs 德国60d（非商业科研TDM）
    tags: [合理使用, TDM, opt-out, 四要素, 60d]
    scenarios: [诉讼策略, 合规评估, 出海法务]
    confidence: medium
    content: |
      美国：合理使用常按四要素综合考量（目的性质、作品性质、使用数量重要性、对潜在市场影响）（按文中）。
      欧盟：版权指令第3条TDM例外偏向科研机构/文化遗产机构且目的限于科学研究；第4条赋予权利人“选择退出”（opt-out）（按文中）。
      德国：60d款规定为非商业科研目的TDM例外；文中以LAION案件说明其适用逻辑，并指出OpenAI可能难以落入“非商业科研”。
      关键点：若权利人已适当方式opt-out，商业AI更难主张TDM免责（按文中对GEMA表述）。
    sources:
      - { kind: article_quote, at: "store/106-首案｜集体管理组织起诉ChatGPT侵犯歌词版权.md L57-L91" }
---

一句话结论：GEMA诉OpenAI的关键不只在“是否训练使用歌词”，更在“集体管理组织如何用opt-out与许可框架把AI训练与输出纳入付费体系”，并在欧洲法域内测试TDM例外的边界。

## 遗留问题 / 待核验

- 诉状具体请求、证据清单与法院后续裁判进展（本文为概述）
- “未联网仍可输出原始歌词”对事实推定与法官心证的实际影响（需看庭审与判决）

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡（允许同一段作为比较卡依据引用）
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里
- [x] `cross_refs` 为 `[]`
- [x] 当 archetype 是 `qa_post` 时，rule 卡需含推理链（不适用：本包为 case_report）
- [x] case 卡 sources 至少 2 条并覆盖案情与要旨/焦点（已满足：2条来源覆盖案情与侵权点）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）

