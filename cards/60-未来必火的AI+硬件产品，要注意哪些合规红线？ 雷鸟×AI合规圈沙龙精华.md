<!-- markdownlint-disable -->
---
id: "60"
archetype: lesson_roundup
title: 未来必火的AI+硬件产品，要注意哪些合规红线？ 雷鸟×AI合规圈沙龙精华
source_url: https://mp.weixin.qq.com/s/X30DzJTTZ8wossMDI2HF3w
source_file: store/60-未来必火的AI+硬件产品，要注意哪些合规红线？ 雷鸟×AI合规圈沙龙精华.md
date_published: unknown
as_of: 2026-04-21

industries: [AI硬件, 智能眼镜, AI玩具, AI陪伴]
laws: [生成式人工智能服务管理暂行办法, 未成年人网络保护条例, 个人信息保护法]
jurisdictions: [CN]

primary_scenarios:
  - AI硬件（眼镜/玩具/挂件等）上线前合规体检
  - 未成年人模式、实名认证与年龄验证方案设计
  - 设备采集音视频/语音数据的授权、标识与最小必要落地

cross_refs: []
cards:
  - card_id: 60-C-regulatory-focus
    type: concept
    title: 清朗行动等监管观察要点：重点行业（医金教涉未成年）+重点事项（内容安全、标识、备案）
    tags: [清朗行动, 监管重点, 内容安全, 标识, 备案]
    scenarios: [监管跟踪, 风险评估, 合规路线图]
    confidence: medium
    content: |
      结论：监管力度加大，重点行业包括医疗、金融、教育以及涉未成年人等；重点事项涵盖生成内容安全、AI生成内容标识，以及算法备案/大模型备案等。
    sources:
      - { kind: article_quote, at: "store/60-未来必火的AI+硬件产品，要注意哪些合规红线？ 雷鸟×AI合规圈沙龙精华.md L31-L34" }

  - card_id: 60-R-minor-protection
    type: rule
    title: AI陪伴产品需做未成年人保护：内容安全严控 + 未成年人模式/年龄验证 + 防沉迷
    tags: [未成年人保护, 内容安全, 未成年人模式, 防沉迷]
    scenarios: [陪伴产品合规, 上线门禁, 整改方案]
    confidence: high
    content: |
      规则一句话：AI陪伴类产品应严禁低俗色情、暴力、诱导自残等内容，并落实未成年人模式与年龄验证机制，同时采取防沉迷措施防止过度依赖或沉迷。
      适用前提：产品面向公众提供情感陪伴或智能体对话，可能触达未成年人。
      合规做法：强化审核机制；年龄验证（身份证/人脸/声明弹窗等）与功能/时长限制；按暂行办法落实防沉迷。
      不做的后果：易触发约谈、整改与高强度监管关注。
    sources:
      - { kind: article_quote, at: "store/60-未来必火的AI+硬件产品，要注意哪些合规红线？ 雷鸟×AI合规圈沙龙精华.md L38-L45" }

  - card_id: 60-R-minor-mode-and-age-verification
    type: rule
    title: 未成年人模式的前置难点是年龄验证：身份证号、身份证+人脸、或声明弹窗是常见路径
    tags: [未成年人模式, 年龄验证, 实名认证, 人脸识别]
    scenarios: [产品设计评审, 身份体系建设, 合规整改]
    confidence: medium
    content: |
      规则一句话：若产品需设置未成年人模式，核心难点在于身份与年龄核验；实践中常见方案包括身份证号核验、身份证号+人脸识别、以及用户声明弹窗。
      适用前提：产品提供网络社交/陪伴等服务并可能面向未成年用户。
      合规做法：按产品类型选择核验强度；未成年人自动开启青少年模式；成年用户可走实名路径。
      不做的后果：无法有效区分年龄将导致未成年人模式形同虚设。
    sources:
      - { kind: article_quote, at: "store/60-未来必火的AI+硬件产品，要注意哪些合规红线？ 雷鸟×AI合规圈沙龙精华.md L49-L54" }

  - card_id: 60-R-ai-toy-voice-rights
    type: rule
    title: AI玩具/挂件的声音合规：未经授权复刻配音演员等声音用于商业用途可能侵害声音权，授权应包含“AI化”范围
    tags: [声音权, 授权, AI玩具, 配音演员, AI化]
    scenarios: [供应链审查, 合作谈判, 上线门禁]
    confidence: high
    content: |
      规则一句话：AI玩具若复刻他人声音并用于商业用途，存在声音权侵权风险；应确保声音素材来源合法，取得明确授权并在授权中包含“AI化用途”等表述，第三方声音需签完整授权协议并明确范围与期限。
      适用前提：硬件或App提供TTS/仿声/克隆声音能力，并用于产品商业化。
      合规做法：授权链条前置；协议明确用途、范围、期限；留存授权与素材来源凭证。
      不做的后果：可能触发人格权侵权纠纷与赔偿责任。
    sources:
      - { kind: article_quote, at: "store/60-未来必火的AI+硬件产品，要注意哪些合规红线？ 雷鸟×AI合规圈沙龙精华.md L58-L65" }

  - card_id: 60-R-smart-glasses-privacy
    type: rule
    title: 智能眼镜隐私合规：训练用语音/图像需明确授权+最小必要；拍摄录制要可感知提示；提供本地与云端删除能力
    tags: [智能眼镜, 授权, 最小必要, 提示灯, 删除云端]
    scenarios: [硬件合规评审, 隐私设计, 上线门禁]
    confidence: high
    content: |
      规则一句话：智能眼镜使用语音/图像训练模型需明确授权且遵循最小必要；拍摄录制应通过提示灯/提示音告知他人；并提供设备端、应用端与云端数据删除能力保障控制权。
      适用前提：设备具备录音、拍摄、识别或云端同步能力。
      合规做法：授权清单与用途说明；提示灯防遮挡；提供“删除云端音频记录”等功能。
      不做的后果：易引发未经授权采集、过度收集与“暗拍暗录”争议。
    sources:
      - { kind: article_quote, at: "store/60-未来必火的AI+硬件产品，要注意哪些合规红线？ 雷鸟×AI合规圈沙龙精华.md L69-L76" }

  - card_id: 60-K-ai-hardware-compliance
    type: checklist
    title: AI+硬件合规红线清单（内容安全/标识备案/未成年/声音授权/拍摄提示/数据删除）
    tags: [AI硬件, 合规红线, 未成年人, 声音授权, 拍摄提示]
    scenarios: [上线门禁, 合规整改, 投资尽调]
    confidence: medium
    content: |
      适用场景：AI玩具、智能眼镜、陪伴类硬件等“AI+硬件”创业项目落地。
      动作清单：
      - [ ] 监管重点对齐：内容安全、AIGC标识、算法/模型备案事项
      - [ ] 未成年人保护：内容严控 + 未成年人模式 + 年龄验证 + 防沉迷
      - [ ] 声音合规：素材来源合法、授权含“AI化”、第三方授权协议完整
      - [ ] 眼镜录制合规：提示灯/提示音可感知；遮挡提示；反“暗拍暗录”
      - [ ] 数据合规：训练授权明确、最小必要；本地/云端删除能力保障控制权
      每项依据：
      - [ ] 文中对五个主题问答要点的归纳
    sources:
      - { kind: article_quote, at: "store/60-未来必火的AI+硬件产品，要注意哪些合规红线？ 雷鸟×AI合规圈沙龙精华.md L31-L76" }
---

一句话结论：AI硬件的合规边界不是“写个隐私政策”——未成年、内容安全、拍摄提示、授权链条与数据删除能力，都会直接决定产品能不能长期跑。

## 遗留问题 / 待核验

- 文中提及的具体约谈/整改案例细节与监管文书（本文为要点化转述）
- 不同硬件形态（眼镜/玩具/挂件）在“提示可感知”上的行业最佳实践与可测试指标

## 第 6 步自检

- [x] frontmatter 的 `id / archetype / title / source_file / as_of / cards` 齐全
- [x] 每张卡都有 `card_id / type / title / tags / scenarios / confidence / content / sources`
- [x] 每张卡的 `sources.at` 行号范围在 `store/xxx.md` 里真实存在
- [x] 没有同一原句被塞进两张卡
- [x] 每张卡都能脱离原文被人读懂（不出现“本文”“上文”等）
- [x] 不确定事实写在“遗留问题”里
- [x] `cross_refs` 为 `[]`
- [x] qa_post 推理链要求不适用（本包非 qa_post）
- [x] 每张 case 卡的 `sources` 至少 2 条 `at`，分别覆盖案情与要旨/焦点（本包无 case 卡，不适用）
- [x] 每张卡 content 的一级小段落均可由 sources 支撑（已满足）

