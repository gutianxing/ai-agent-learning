// 第 2 课配套脚本：不依赖任何第三方库，直接调用 OpenAI 兼容的 Chat Completions 接口。
// 用法：
//   node llm_demo.mjs "用一句话介绍你自己"
// 环境变量：
//   LLM_BASE_URL  默认 https://api.deepseek.com
//   LLM_API_KEY   必填
//   LLM_MODEL     默认 deepseek-chat
//
// 注意：这份脚本是“离线可读”的参考实现——没有 API key 时它会报错退出，
// 但代码本身就是第 2 课要你理解的东西：请求体、流式解析、token 统计。

const BASE_URL = (process.env.LLM_BASE_URL || 'https://api.deepseek.com').replace(/\/+$/, '');
const API_KEY = process.env.LLM_API_KEY || '';
const MODEL = process.env.LLM_MODEL || 'deepseek-chat';

const prompt = process.argv.slice(2).join(' ') || '用一句话介绍 AI Agent。';

if (!API_KEY) {
  console.error('请先设置环境变量 LLM_API_KEY（例如 $env:LLM_API_KEY="sk-..."）。');
  process.exit(1);
}

/** 1. 构造请求体 —— 这就是模型能“看到”的全部内容 */
const body = {
  model: MODEL,
  messages: [
    { role: 'system', content: '你是一个简洁的中文助手，回答不超过两句话。' },
    { role: 'user', content: prompt },
  ],
  temperature: 0.7,
  stream: true,                // 让模型一个字一个字地返回
  stream_options: { include_usage: true }, // 流式模式下也返回 token 用量
};

/** 2. 发请求 */
const res = await fetch(`${BASE_URL}/chat/completions`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    Authorization: `Bearer ${API_KEY}`,
  },
  body: JSON.stringify(body),
});

if (!res.ok || !res.body) {
  console.error(`请求失败: HTTP ${res.status}`);
  console.error(await res.text());
  process.exit(1);
}

/** 3. 流式解析：SSE 数据按行到达，每行形如 data: {...}，最后是 data: [DONE] */
const reader = res.body.getReader();
const decoder = new TextDecoder();
let buffer = '';
let answer = '';
let usage = null;

while (true) {
  const { done, value } = await reader.read();
  if (done) break;
  buffer += decoder.decode(value, { stream: true });

  // 一个 chunk 可能包含多行，甚至一行被拆成两半，所以按行缓冲再解析
  const lines = buffer.split('\n');
  buffer = lines.pop() ?? '';

  for (const line of lines) {
    const text = line.trim();
    if (!text.startsWith('data:')) continue;
    const data = text.slice(5).trim();
    if (data === '[DONE]') continue;

    const chunk = JSON.parse(data);
    const delta = chunk.choices?.[0]?.delta?.content ?? '';
    if (delta) {
      answer += delta;
      process.stdout.write(delta); // 边收边打印
    }
    if (chunk.usage) usage = chunk.usage;
  }
}

console.log('\n');
console.log('--- 本次统计 ---');
console.log('回答全文长度:', answer.length, '字符');
if (usage) {
  console.log(`tokens: prompt=${usage.prompt_tokens} completion=${usage.completion_tokens} total=${usage.total_tokens}`);
} else {
  console.log('本次响应没有返回 usage（不同服务商实现略有差异）');
}
