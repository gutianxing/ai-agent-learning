# AI Agent 学习资料

本目录用于系统学习 AI Agent，采用“先概念、再动手、后工程化”的顺序。

## 目录结构

```
ai-agent-learning/
├── README.md                 # 学习路线与目录说明（本文件）
├── 01-concepts.md            # 核心概念：LLM、Tool、Agent Loop
├── 02-first-agent/           # 第一个可运行的最小 Agent（Python，零第三方依赖）
│   ├── README.md
│   └── agent.py
└── 03-roadmap.md             # 后续学习路线与推荐资源
```

## 学习顺序

1. **读 `01-concepts.md`**：理解 Agent 是什么、由哪些部分组成、一次 Agent 调用如何循环。
2. **跑 `02-first-agent/agent.py`**：不接 API 也能跑，模拟 LLM 决策，观察“思考 → 调用工具 → 观察结果 → 继续”的完整链路。
3. **改 `agent.py`**：尝试加一个新工具、换一个任务、接入真实大模型 API。
4. **读 `03-roadmap.md`**：按主题继续深入（RAG、多 Agent、评测、安全等）。

## 运行环境

- Python 3.10+（当前环境为 3.14）
- `agent.py` 只用标准库，无需安装依赖

```powershell
python .\02-first-agent\agent.py
```

## 学习建议

- 每学一个概念，先自己用一句话解释清楚，再看是否和文档一致。
- 重点是理解 **Agent Loop（循环）**：LLM 负责决策，工具负责执行，结果回传给 LLM，直到任务完成。
- 动手优先级：先写一个能跑的最小版本，再逐步增加能力。
