<!-- markdownlint-disable -->
# 卡库质量扫描 (_AUDIT_FINDINGS.md)

as_of: scanned by `cards/_scripts/audit_scan.py`；共扫描 120 份卡。

## R1 [P0] case 卡 `at` 异常（数量<2 或最长跨度<4 行——即无 at 能充分覆盖裁判要旨）

- （无）

## R2 [P0] qa_post 的 rule 卡缺少“推理链”

- （无）

## R3 [P1] 第 6 步自检 `[x]` 条目数 < 9

- （无）

## R4 [P1] 一张 case 卡 content 中出现 ≥ 2 个案件名

- （无）

## R5 [P2] 卡 title 未用问句/判断句（纯名词短语嫌疑）

共 205 张卡（样例前 20 张）：

| 文件 | card_id | title |
|------|---------|-------|
| 01-乐天AI“翻车”启示：企业如何正确使用开源模型？.md | `01-K-open-source-model-usage-checklist` | 企业合规使用开源模型的最小动作清单 |
| 02-Moltbook新协议：AI捅的娄子，你就背了吧｜附原文.md | `02-C-no-legal-personhood-ai-agent` | 用用户协议“定调”：AI Agent 无法律资格，责任回到用户 |
| 03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md | `03-R-user-consent-not-platform-authorization` | AI 代理“代登录”第三方平台：用户同意 ≠ 平台授权；平台发停止函后继续访问风险陡增 |
| 03-AI代理第一案：Amazon胜诉，AI代理购物需要平台批准？.md | `03-K-agent-team-compliance-checklist` | AI 代理访问第三方平台的合规评审清单（代登录场景） |
| 05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md | `05-R-sensitive-topics-no-ads` | 涉健康、心理健康、政治等敏感话题的对话，建议设置“禁投广告”策略 |
| 05-当ChatGPT开始卖广告，咱家AI产品跟不跟？怎么跟？.md | `05-K-ai-ads-compliance-checklist` | AI 产品植入广告的合规动作清单（标识/隐私/自动化决策） |
| 07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md | `07-CA-alien-chat-obscene-criminal` | Alien Chat 涉黄案：法院将涉黄聊天记录认定为“淫秽电子文章”，并以制作淫秽物品牟利罪定罪 |
| 07-AI聊黄，一名用户和两名开发者被抓，AI陪伴的红线在哪？.md | `07-K-companion-ai-redline-checklist` | AI陪伴/虚拟角色产品的涉黄合规红线清单（最小化刑事风险视角） |
| 08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md | `08-CA-hangzhou-ai-hallucination-tort` | 杭州互联网法院“AI幻觉侵权案”：AI承诺“赔10万”不当然构成侵权 |
| 08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md | `08-C-why-model-curses` | 模型“突然骂人/情绪化输出”常见成因：数据污染、交互复杂度、安全对齐失效 |
| 08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md | `08-R-basic-duty-of-care` | 基本注意义务的底线：采取行业通行技术措施，让服务达到市场平均水平 |
| 08-腾讯元宝叫我滚，AI承诺赔十万：AI负责发疯，用户只管认栽？.md | `08-K-abnormal-output-response-checklist` | 模型异常输出（辱骂/不当）事件的处置与整改清单 |
| 09-入局GEO？在把流量玩明白之前，你得先看看这个判决.md | `09-CA-wuxi-ai-eval-articles-unfair-competition` | 无锡新吴法院：AI批量生成友商测评文章并嵌推广信息截流，构成不正当竞争 |
| 09-入局GEO？在把流量玩明白之前，你得先看看这个判决.md | `09-K-geo-compliance-checklist` | GEO/SEO 服务的合规自查清单（竞品内容与引流风险） |
| 100-“小作坊用料就是猛”，针对AI魔改短视频的监管来了？.md | `100-K-platform-playbook` | 短视频平台治理AI“魔改”行动清单：排查清理、标识核验、准入监看、推荐治理、投诉处置与用户约束 |
| 101-出海企业参考 Bluesky用户数据被爬，对平台用户数据管理有何启发？.md | `101-CA-hf-dataset` | Bluesky公开帖子通过firehose API被收集成数据集上传到Hugging Face，含元数据与个人/敏... |
| 101-出海企业参考 Bluesky用户数据被爬，对平台用户数据管理有何启发？.md | `101-K-platform-lessons` | Bluesky事件对出海平台的三条启发（按文中）：欧盟披露、第三方数据集尽调、开放API配套合规措施 |
| 102-GPT两周年｜盘点那些使用AI生成内容被“公开处刑”的法律人.md | `102-CA-fake-case-us-2023` | 2023年美国律师向法庭提交ChatGPT编造的虚假判例被处罚并罚款（按文中） |
| 102-GPT两周年｜盘点那些使用AI生成内容被“公开处刑”的法律人.md | `102-CA-cohen-bard-mistake` | 2023年底：律师动议引用AI生成虚假判例，法官认为系失误未处罚（按文中） |
| 102-GPT两周年｜盘点那些使用AI生成内容被“公开处刑”的法律人.md | `102-CA-fake-citations-against-deepfake` | 2024年11月：反深度伪造诉讼材料中出现不存在的参考文献，被质疑为AI生成（按文中） |

…（共 205 条，已截断）

---

### 汇总
- R1: 0
- R2: 0
- R3: 0
- R4: 0
- R5: 205
