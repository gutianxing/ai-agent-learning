# 03 · 后续学习路线

## 阶段一：基础（1~2 周）

- [ ] 理解 LLM 的基本调用方式（messages、system prompt、temperature）
- [ ] 理解 Tool Calling / Function Calling 的请求与响应格式
- [ ] 跑通 `02-first-agent/agent.py`，并脱离模拟 LLM 手写一次工具调用循环
- [ ] 自己设计 3 个以上工具（搜索、计算、文件读写、HTTP 请求等）

## 阶段二：用真实模型（2~3 周）

- [ ] 接入一个真实大模型 API（OpenAI 兼容接口：DeepSeek、Qwen、OpenAI 等）
- [ ] 用 JSON Schema 描述工具，处理模型返回的 tool_calls
- [ ] 加入循环上限、错误处理、日志和重试
- [ ] 用框架实现同样的 Agent，对比手写版本的差异（如 LangGraph、OpenAI Agents SDK、CrewAI、AutoGen、Semantic Kernel 等）

## 阶段三：进阶主题（按兴趣选学）

- **RAG**：文档切分 → 向量化 → 向量检索 → 拼接上下文 → 生成
- **Memory**：短期对话摘要、长期记忆存储与召回
- **Planning**：任务分解、ReAct、Plan-and-Execute
- **Multi-Agent**：角色分工、通信机制、编排器
- **MCP（Model Context Protocol）**：标准化连接外部工具与数据源
- **评测（Eval）**：任务成功率、工具调用正确率、轨迹评测
- **安全与成本**：提示注入、工具权限、沙箱、Token 成本控制

## 阶段四：做一个完整项目

挑选一个真实场景，例如：

- 个人研究助手：搜索 + 网页读取 + 总结 + 保存笔记
- 代码助手：读代码 + 改代码 + 跑测试 + 提交
- 自动化办公助手：读取表格 + 分析 + 生成报告

要求：可观测（有日志与轨迹）、可控（权限与上限）、可评测（有测试用例）。

## 推荐资源

- Anthropic：Building Effective Agents（agent 与 workflow 的区别）
- OpenAI：Agents SDK 文档
- LangChain / LangGraph 官方文档：Agents、Tools 章节
- MCP 官方文档：工具与上下文协议
- 经典论文：ReAct（Reasoning + Acting）、Reflexion、Toolformer

## 下一步

完成基础阶段后，把你改过的 `agent.py`（接入真实 API 的版本）放到 `02-first-agent/` 下，或新建 `04-real-agent/`。
