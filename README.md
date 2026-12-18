# AI Agent 学习资料

本目录用于系统学习 AI Agent（目标岗位：**AI 应用开发 / Agent 开发工程师**），采用“先概念、再动手、后工程化”的顺序。

## 目录结构

```
ai-agent-learning/
├── README.md                 # 学习路线与目录说明（本文件）
├── 01-concepts.md            # 核心概念：LLM、Tool、Agent Loop
├── 02-first-agent/           # 第 1、2 课配套代码
│   ├── README.md
│   ├── agent.py              # 零依赖的最小 Agent 演示（模拟 LLM）
│   └── llm_demo.mjs          # 第 2 课：调用真实模型 API（流式 + token）
├── 03-roadmap.md             # 后续学习路线与推荐资源
├── 04-learning-plan.md       # 13 课课程表与验收标准
├── 05-target-role-research.md# 目标岗位与依据（JD + 行业数据）
└── lessons/                  # 每课讲义
    ├── 01-agent-and-llm-basics.md
    └── 02-calling-llm-api.md
```

## 学习顺序

1. **读 `01-concepts.md`**：理解 Agent 是什么、由哪些部分组成、一次 Agent 调用如何循环。
2. **读 `lessons/01-agent-and-llm-basics.md`**：对照 `02-first-agent/agent.py` 找到 LLM、工具、记忆、循环四块。
3. **读 `lessons/02-calling-llm-api.md`**：跑 `02-first-agent/llm_demo.mjs`，亲手调用真实模型 API。
4. **按 `04-learning-plan.md` 往下学**：每课都有讲义、代码任务、验收标准。

## 运行环境

- Node.js 18+（当前环境 v24，内置 fetch，无需依赖）
- Python 3.10+（仅 `02-first-agent/agent.py` 用到）

```powershell
python .\02-first-agent\agent.py
node .\02-first-agent\llm_demo.mjs "用一句话介绍 AI Agent"
```

调用真实模型前需要设置：

```powershell
$env:LLM_API_KEY = "sk-..."      # 必填
$env:LLM_BASE_URL = "https://api.deepseek.com"   # 可选
$env:LLM_MODEL = "deepseek-chat"                 # 可选
```

## 学习建议

- 每学一个概念，先自己用一句话解释清楚，再看是否和文档一致。
- 重点是理解 **Agent Loop（循环）**：LLM 负责决策，工具负责执行，结果回传给 LLM，直到任务完成。
- 动手优先级：先写一个能跑的最小版本，再逐步增加能力。
