# AI 合规圈 · 开源卡库与问答 Skill

本仓库包含 `cards/` + `store/` 结构化知识卡与原文，以及可安装的 Claude Skill **`ai-compliance-qa`**（目录 `skills/ai-compliance-qa/`），用于「不杜撰、强溯源」的合规问答。

## 一键安装

在仓库根目录执行：

```bash
bash install.sh
```

安装脚本会：创建 `~/.claude/skills/`（若不存在）、将 `skills/ai-compliance-qa` **软链**到 `~/.claude/skills/ai-compliance-qa`，并运行一次索引构建。若 `config.yaml` 中缺失 `contact.wechat_id`，会打印提示。

**依赖**：需要 **PyYAML**（`python3 -c "import yaml"` 应成功）。本仓库若已配置 `.venv`，`install.sh` 会优先使用 `.venv/bin/python`；否则请自行 `pip install pyyaml`（建议在虚拟环境中安装）。

**仅预览将执行的命令（不创建软链）**：

```bash
DRY_RUN=1 bash install.sh
```

## 目录结构

```text
.
├── cards/                      # 原子卡（CC BY-NC 4.0，见 LICENSE-DATA）
├── store/                      # 原文存档（同上）
├── skills/
│   └── ai-compliance-qa/
│       ├── SKILL.md            # Skill 入口
│       ├── config.yaml         # 微信联系方式（wechat_id）、SLA、检索与品牌路径
│       ├── index.json          # 派生索引（build_index 生成）
│       ├── prompts/            # 分阶段提示模板
│       ├── views/              # 输出结构样板
│       ├── brand/              # 品牌简介与二维码（可替换）
│       └── scripts/
│           ├── build_index.py
│           └── check_links.py
├── install.sh
├── LICENSE                     # MIT（Skill 代码）
├── LICENSE-DATA                # 卡库与 store 使用 CC BY-NC 4.0 说明
└── README.md
```

## 如何替换品牌文案（3 步速查）

1. 编辑 `skills/ai-compliance-qa/brand/intro.md`，写入你的机构介绍与服务边界（避免超范围承诺）。
2. 在 `skills/ai-compliance-qa/config.yaml` 中把 `contact.wechat_id` / `contact.display_name` 改成你们真实的人工通道（升级页会直接把该微信号写入输出文本，**不再**依赖图片展示）。
3. （可选）把公众号二维码图片替换 `skills/ai-compliance-qa/brand/qr.png`，供用户在 `brand/intro.md` 中自行提示关注；注意 CLI/终端通常**不会内联渲染 PNG**，二维码只作为仓库内静态资源使用。

## 如何让卡库支持新文章

新增或更新文章时，请严格按 **`cards/_EXTRACTION_GUIDE.md`** 的 7 步流程从 `store/` 萃取为 `cards/` 下的原子卡包；完成后在仓库根目录运行 `python3 skills/ai-compliance-qa/scripts/build_index.py` 重建 `index.json`，并运行 `python3 skills/ai-compliance-qa/scripts/check_links.py` 校验 `sources.at` 行号是否仍指向 `store/` 中的真实行。

## 许可

- **`skills/ai-compliance-qa/`** 内脚本与 Skill 定义：见根目录 **`LICENSE`**（MIT）。
- **`cards/`** 与 **`store/`**：**CC BY-NC 4.0**，见 **`LICENSE-DATA`** 与文末说明。

---

**数据许可**：`cards/` 与 `store/` 采用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)，非商业使用需保留署名；商业用途请自行取得权利人授权。
