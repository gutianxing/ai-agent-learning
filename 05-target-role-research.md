# 05 · 目标岗位与依据（调研笔记）

> 结论先行：目标岗位是 **AI 应用开发工程师 / Agent 开发工程师**（同一岗位的两层能力：AI 应用 = 把模型用起来；Agent = 在它之上加自主决策、工具调用、循环）。
> 本文记录这个结论的依据，方便面试前复查。

## 1. 行业数据

来源：[《脉脉 2026 年度新经济人才趋势报告》报道](https://wap.yzwb.net/wap/news//5028222.html)（2026 年 1–10 月数据）

- AI 岗位量同比增长 **173.1%**，占新经济行业新发岗位的 **41.6%**（约每 5 个新岗位 2 个是 AI）。
- AI 岗位内部结构：**AI 应用开发 63.1%**（招聘主体）、AI 技术底座 21.4%、AI 业务效能 15.5%。
- 三类岗位的人才供需比分别为 1.32、0.71、3.09 —— 底座缺口大但门槛高。
- **Agent 开发是热招技术岗第一名**，Agent 开发、Agent 记忆岗位分别增长 397.7%、378.7%。
- 深圳、上海 2026 年新发 AI 岗位量同比增幅分别 262.7%、251.8%。

## 2. 真实岗位 JD 的关键词

| 来源 | 岗位 | 高频要求 |
| --- | --- | --- |
| [腾讯招聘](https://careers.tencent.com/jobdesc.html?postId=2061654749729608640) | Agent 方向 | 模型调用、工具调用、任务执行、上下文管理、日志 Trace、结果收集、评估逻辑，沉淀可复用框架组件 |
| [美团 · Agent 开发工程师](https://zhaopin.meituan.com/web/position/detail?jobUnionId=4869620081) | Agent 开发 | MCP、ReAct / Plan-and-Execute、上下文工程、记忆与知识库、工具体系、观测和评测系统 |
| [美团 · AI Agent 开发工程师](https://zhaopin.meituan.com/web/position/detail?jobUnionId=4683368013) | AI Agent 开发 | Prompt 工程、Function Calling、RAG、Agent 编排、上下文管理，有实际落地案例 |
| [同方数科 · AI 应用工程师](https://cnnc.zhiye.com/subcampusxq?jobId=561225370) | AI 应用（LLM 与 Agent） | Prompt 工程、RAG 系统搭建、解决模型幻觉、API 调用大模型经验 |
| [OPPO · 应用工程师](https://career.oppo.com/official/oppo/recruitment/post/2087840952728477697) | AI 应用 | 多模态大模型接入、AI Agent 开发、RAG 优化、流程编排、MCP 及工具开发、AI 可观测性 |
| [兆易创新](https://app.mokahr.com/social-recruitment/gigadevice/100227) | AI 应用能力要求 | LLM 应用开发、RAG、Agent、Tool Calling、Workflow、效果评估及优化 |

**汇总出的核心能力清单（反复出现）：**
模型调用 / Function Calling、RAG、上下文工程、Agent 编排（ReAct、Plan-and-Execute）、评测与可观测性、记忆与知识库、MCP 与工具体系。

→ 与 `04-learning-plan.md` 的 13 课逐项对应，没有另起一套。

## 3. 为什么是这个岗位，而不是别的

1. **量最大**：AI 应用开发占 AI 岗位 63.1%，Agent 开发增速第一；底座/预训练需要算法研究背景，门槛不对等，不作为目标。
2. **前端经验能直接复用**：行业分析（[ai-agent-role-and-skills-guide](https://github.com/BakerSean168/memoflow/blob/88d452338bfc2430befd88f4db523e61bf454d20/docs/guides/ai/ai-agent-role-and-skills-guide.md)）指出需求正在外溢到"Agent 产品化、AI 应用工程化、评测与可观测性、AI-native 前端体验"，对话、工作流、工具调用、状态管理做得稳正是前端出身的人的优势区。
3. **学习路线能落地**：每一课都有可运行的代码和验收标准，对应 JD 关键词而不是空谈概念。

## 4. 要注意的点

- 多个岗位要求"3 年以上后端或 AI 工程经验"→ 第一学期之后必须补后端能力（第 3 课起写 Node.js/TypeScript 服务端就是这个用意）。
- 不同公司侧重点不同：大厂偏平台化、评测、观测；创业/行业公司更看重"把业务需求翻译成方案、快速落地"。因此第一学期主攻 AI 应用，第二学期再分叉。
- 数据来自国内市场抽样报道，城市、公司规模会影响待遇和门槛。

## 5. 面试前复查清单

- [ ] 能用一句话说清"AI 应用开发"和"Agent 开发"的区别与关系；
- [ ] 能结合实际项目讲清：RAG 怎么做、评测怎么做、工具调用怎么设计；
- [ ] 能说出自己在前端经验上的差异化优势。
