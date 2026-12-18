# 第 2 课 · 调用模型 API（流式）

> 这是第一次真正“摸到”大模型：不用框架、不用 SDK，直接用 `fetch` 调 OpenAI 兼容接口，看懂请求体、流式响应和 token。

## 1. 先明确一件事：调用模型 API 到底在调什么

所有“OpenAI 兼容”的接口（DeepSeek、通义千问、OpenAI 等）核心都是同一个端点：

```
POST {base_url}/chat/completions
Authorization: Bearer <你的 API Key>
Content-Type: application/json
```

请求体的三要素：

```json
{
  "model": "deepseek-chat",
  "messages": [
    { "role": "system", "content": "你是..." },
    { "role": "user", "content": "..." }
  ],
  "temperature": 0.7,
  "stream": true
}
```

**记住：模型没有记忆，`messages` 里的内容就是它这次能看到的全部。** 这就是“上下文（Context）”的物理形态——一个数组。

## 2. 三个参数，先说人话

| 参数 | 是什么 | 实战含义 |
| --- | --- | --- |
| `system` 消息 | 给模型的“岗位说明” | 定角色、定边界、定输出格式 |
| `temperature` | 随机程度（0~2） | 低=稳定/保守，高=发散/有创意；写代码、抽取事实用低值 |
| `max_tokens` | 最多生成多少 token | 防止失控和烧钱，输出被截断的元凶 |
| `stream` | 是否流式 | 打开后模型逐字返回，是聊天体验的基础 |

## 3. 流式响应长什么样（SSE）

打开 `stream: true` 后，服务端用 **Server-Sent Events** 一段段推数据，每段一行，形如：

```
data: {"choices":[{"delta":{"content":"你"}}]}
data: {"choices":[{"delta":{"content":"好"}}]}
data: {"choices":[{"delta":{"content":"，"}}]}
data: [DONE]
```

两个关键细节，面试和实际开发都会被问到：

1. **一行不一定一次到齐**：网络可能把一行拆成两半。所以要“按行缓冲”——先 `buffer += 本次收到的数据`，再 `split('\n')`，最后一段可能不完整，留到下次拼。
2. **用量可能不在最后一个 delta 里**：DeepSeek 在流式下用 `stream_options: { include_usage: true }`，用量在 `data: [DONE]` 之前的最后一个块里；不同服务商略有差异，所以代码里要判空。

## 4. 对照代码读

打开 `../02-first-agent/llm_demo.mjs`，按三步看：

| 步骤 | 代码位置 |
| --- | --- |
| 构造请求体 | `const body = {...}`（system + user + temperature + stream） |
| 发请求 | `await fetch(`${BASE_URL}/chat/completions`, {...})` |
| 流式解析 | `while (true) { reader.read(); ... }` 里的 `data:` 解析 |
| token 统计 | `if (chunk.usage) usage = chunk.usage;` |

## 5. 本课任务（动手）

**准备：**

1. 注册一个模型服务，拿到 API Key。DeepSeek 的 base_url 是 `https://api.deepseek.com`，模型名 `deepseek-chat`；通义千问的兼容地址是 `https://dashscope.aliyuncs.com/compatible-mode/v1`。任选一个。
2. 设置环境变量（PowerShell）：

```powershell
$env:LLM_API_KEY = "sk-..."
# 可选
$env:LLM_BASE_URL = "https://api.deepseek.com"
$env:LLM_MODEL = "deepseek-chat"
```

3. 跑通：

```powershell
node ../02-first-agent/llm_demo.mjs "用一句话介绍 AI Agent"
```

4. **改一改**，每改一处都跑一遍，观察输出变化：
   - 把 `temperature` 改成 0 和 1.8，各问同一个问题 3 次，看回答的稳定程度；
   - 把 `stream` 改成 `false`，改成一次性读 `await res.json()`，体验“不流式”的差别；
   - 把 `system` 内容换成“你只能用一句话回答，且必须以感叹号结尾”，看输出格式是否被约束住；
   - 加一个 `max_tokens: 10`，观察回答被截断的样子。

## 6. 验收标准

- [ ] 能不看代码，写出一个最小请求体（model / messages / stream）并说出每个字段的作用；
- [ ] 能解释 SSE 里“按行缓冲”为什么必须做；
- [ ] 能说出 temperature 高低对输出的实际影响（用你跑出来的结果举例）；
- [ ] 你的脚本能稳定打印出 `total=` 的 token 统计。

## 7. 本课为什么这样安排

- 不用 SDK：后面的 RAG、Agent 课程里所有“魔法”最终都落到这个 HTTP 请求上，手写一次心里才有底；
- 先用 Node 原生 `fetch`、ESM（`.mjs`），和课程约定的 TypeScript 路线一脉相承，且不需要任何依赖；
- 流式解析是本课唯一容易翻车的点，单独练透。

## 8. 下一课预告

第 3 课：**Node.js + TypeScript 服务端骨架**。把你刚才手写的调用逻辑包进一个 HTTP 服务，暴露 `/chat` 接口，浏览器或前端能直接访问——这是你第一次写服务端代码。
