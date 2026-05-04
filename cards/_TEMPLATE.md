---
schema: ai_compliance_cards_bundle_v1
bundle_type: per_article
as_of: 2026-04-20
required_fields:
  - id
  - archetype
  - title
  - source_url
  - source_file
  - as_of
  - cards
recommended_fields:
  - date_published
  - authors
  - industries
  - laws
  - jurisdictions
  - primary_scenarios
  - cross_refs
---

# 卡片包模板（每篇文章一包）

> 用途：把单篇文章拆成可复用的“原子卡”，同时保留“面向 AI 创业者的 Q&A”入口。

---

## Frontmatter（示例）

```yaml
---
id: 039
archetype: concept_explainer
title: 写给法律人/程序员：与AI“开源协议”有关的5个核心问题
source_url: https://mp.weixin.qq.com/s/...
source_file: store/39-写给法律人程序员：与AI“开源协议”有关的5个核心问题.md
date_published: 2024-xx-xx
authors: [陈焕, 李琪瑶, 唐卌贰]
as_of: 2026-04-20

industries: [人工智能, 数据合规, 开源]
laws: [开源定义(OSD), GPL, MIT, Apache-2.0, 著作权法, 反不正当竞争法]
jurisdictions: [CN, US, EU]

primary_scenarios:
  - 开源模型使用
  - AI产品合规自查

cross_refs:
  - { article_id: "001", relation: "同主题/开源合规" }
  - { article_id: "085", relation: "同主题/开源真实性争议" }

cards:
  - card_id: 039-C-OSD
    type: concept
    title: OSD（开源定义）是什么？
    tags: [开源, OSD, OSI]
    scenarios: [开源合规, 开源协议选型]
    confidence: high
    content: |
      ...
    sources:
      - { kind: article_quote, at: "store/39 L36-L54" }
      - { kind: external_link, url: "https://opensource.org/osd" }
    see_also: [039-K-OSD10]
---
```

---

## 0. 一句话结论（≤60字）

- **一句话结论**：用一句话概括本文最可复用的结论（不是摘要）。

---

## 1. 原子卡（Cards）

> 原子卡不是为了“读完文章”，而是为了“在别的场景里直接复用”。每张卡都要能独立成立。

### 1.1 卡片字段（统一要求）

- **card_id**：`<文章id>-<类型首字母>-<短slug>`，如 `039-C-OSD`
- **type**：`concept | rule | case | checklist | comparison | lesson`
- **title**：卡片标题（尽量“问题式/判断式”）
- **tags**：用于检索与聚合（关键词/法域/主题）
- **scenarios**：面向未来 skill 的典型触发场景（如“权限申请”“数据爬取”“开源选型”）
- **confidence**：`high | medium | low`（low 时应写明不确定点）
- **content**：正文（建议结构化小标题）
- **sources**：至少 1 条溯源（优先文章行号范围；必要时给外链）
- **see_also**：可选，指向同包内或跨包卡片（先用 card_id）

---

### 1.2 6 类原子卡模板

#### A. 概念卡（Concept）

```yaml
- card_id: 039-C-ConceptSlug
  type: concept
  title: 概念X是什么？与Y有什么区别？
  tags: [概念, 术语]
  scenarios: [场景1, 场景2]
  confidence: high
  content: |
    **定义**：
    - ...

    **边界/不属于**：
    - ...

    **常见误解**：
    - ...

    **一问一答（可直接复用）**：
    - Q：...
      A：...
  sources:
    - { kind: article_quote, at: "source_file Lx-Ly" }
```

#### B. 规则卡（Rule）

```yaml
- card_id: 011-R-RuleSlug
  type: rule
  title: 在条件A下，是否必须做动作B？
  tags: [规则, 合规要求]
  scenarios: [PIA, 单独同意, 权限申请]
  confidence: medium
  content: |
    **规则**：一句话规则表达（可用于结论）。

    **适用前提**：
    - ...

    **例外/争议点**：
    - ...

    **合规做法（可落地）**：
    - ...

    **不做的后果（风险口径）**：
    - ...
  sources:
    - { kind: article_quote, at: "source_file Lx-Ly" }
```

#### C. 判例卡（Case）

```yaml
- card_id: 080-CA-CaseSlug
  type: case
  title: 某案的裁判要旨是什么？对AI产品有什么启发？
  tags: [判例, 著作权, 平台责任]
  scenarios: [AIGC侵权, 内容平台, 训练数据]
  confidence: high
  content: |
    **案情要点**：
    - ...

    **争议焦点**：
    - ...

    **裁判要旨**：
    - ...

    **可外推的业务结论（谨慎）**：
    - ...
  sources:
    - { kind: article_quote, at: "source_file Lx-Ly" }
```

#### D. 清单卡（Checklist）

```yaml
- card_id: 070-K-ChecklistSlug
  type: checklist
  title: 场景X的合规动作清单（可直接照抄）
  tags: [清单, 落地]
  scenarios: [产品上线, 隐私政策, 权限申请]
  confidence: high
  content: |
    **适用场景**：...

    **动作清单**：
    - [ ] ...
    - [ ] ...

    **每项动作的依据**：
    - 动作1 → 依据（法规/国标/监管规则/判例）
  sources:
    - { kind: article_quote, at: "source_file Lx-Ly" }
```

#### E. 对比卡（Comparison）

```yaml
- card_id: 112-CP-ComparisonSlug
  type: comparison
  title: A vs B：差异点与选择建议
  tags: [对比, 选型]
  scenarios: [开源选型, 管辖判断]
  confidence: high
  content: |
    **对比维度**：
    - 维度1：A... / B...
    - 维度2：A... / B...

    **选择建议**：
    - 如果...选A
    - 如果...选B
  sources:
    - { kind: article_quote, at: "source_file Lx-Ly" }
```

#### F. 风险/经验卡（Lesson）

```yaml
- card_id: 001-L-LessonSlug
  type: lesson
  title: 这个坑为什么会发生？怎么避免？
  tags: [经验, 风险]
  scenarios: [创业风控, 舆情, 合规成本]
  confidence: medium
  content: |
    **场景**：...

    **风险点**：
    - ...

    **根因**：
    - ...

    **规避建议（可执行）**：
    - ...
  sources:
    - { kind: article_quote, at: "source_file Lx-Ly" }
```

---

## 2. 面向 AI 创业者的 Q&A（入口层）

> Q&A 是“场景入口”，答案尽量引用上面原子卡（用 card_id）。

```yaml
qa:
  - q: 我们要上线视频通话功能，权限申请怎么做才不踩雷？
    a: |
      先按 `070-K-Permissions` 清单做最小必要与分步授权；持续采集需做持续提示（见 `070-R-ContinuousCollection`）。
    references: [070-K-Permissions, 070-R-ContinuousCollection]
```

---

## 3. 遗留问题 / 待核验

- **待核验**：凡是涉及“最新草案/征求意见稿/版本号”的，都要列在这里，便于日后统一更新。

