# 02 · 第一个最小 Agent

`agent.py` 是一个**不依赖第三方库、不调用真实 API** 的最小 Agent 演示：

- 用“模拟 LLM”（内置规则）代替真实大模型，方便观察流程；
- 实现 Think → Act → Observe 循环；
- 带一个最小 **记忆**：`agent.history` 记录用户任务、工具调用和观察结果；
- 内置三个工具：`calculator`（计算）、`weather`（模拟天气查询）、`todo`（管理待办）。
- 默认任务一次演示“计算 + 查天气 + 加待办”三个工具调用。

## 运行

```powershell
python .\agent.py
```

也可以直接传入任务：

```powershell
python .\agent.py "帮我算一下 (12+8)*3，顺便查一下北京天气，并添加待办 学习 AI Agent"
```

## 学习任务

1. 对照 `01-concepts.md`，在 `agent.py` 中找到 LLM、Tool、Memory、Loop 四部分。
2. 运行后观察每一步的 `思考 / 调用工具 / 观察` 输出。
3. 新增一个工具（例如 `time` 查询当前时间），并让模拟 LLM 能调用它。
4. 把 `FakeLLM` 换成真实大模型 API（见 `03-roadmap.md`）。
