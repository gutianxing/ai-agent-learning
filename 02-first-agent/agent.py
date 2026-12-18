"""最小 AI Agent 演示：不依赖第三方库，用模拟 LLM 展示 Agent Loop。

四个组成部分对应关系：
- LLM：FakeLLM.decide()   —— 决定直接回答还是调用哪个工具
- Tools：TOOLS 字典      —— 真正执行动作的函数
- Memory：Agent.history  —— 保存对话与工具调用记录
- Loop：Agent.run()      —— 思考 → 行动 → 观察，循环直到结束
"""

from __future__ import annotations

import ast
import operator
import re
import sys
from dataclasses import dataclass, field
from typing import Any, Callable


# ---------------------------------------------------------------------------
# Tools（工具）：每个工具接收参数字典，返回字符串结果
# ---------------------------------------------------------------------------

def calculator(expression: str) -> str:
    """安全计算四则运算表达式。"""
    allowed_ops = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    def eval_node(node: ast.AST) -> float:
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in allowed_ops:
            return allowed_ops[type(node.op)](eval_node(node.left), eval_node(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed_ops:
            return allowed_ops[type(node.op)](eval_node(node.operand))
        raise ValueError(f"不支持的表达式: {expression}")

    value = eval_node(ast.parse(expression, mode="eval").body)
    return str(value)


FAKE_WEATHER = {
    "北京": "晴 12°C",
    "上海": "多云 16°C",
    "深圳": "小雨 22°C",
    "杭州": "晴 15°C",
}


def weather(city: str) -> str:
    """查询天气（这里用模拟数据代替真实 API）。"""
    return FAKE_WEATHER.get(city, f"暂无 {city} 的天气数据")


TODO_LIST: list[str] = []


def todo(action: str, text: str = "") -> str:
    """管理待办：action 支持 add / list / clear。"""
    if action == "add":
        TODO_LIST.append(text)
        return f"已添加待办：{text}（共 {len(TODO_LIST)} 条）"
    if action == "list":
        if not TODO_LIST:
            return "当前没有待办"
        return "待办列表：\n" + "\n".join(f"- {item}" for item in TODO_LIST)
    if action == "clear":
        TODO_LIST.clear()
        return "已清空待办"
    return f"不支持的操作: {action}"


TOOLS: dict[str, Callable[..., str]] = {
    "calculator": calculator,
    "weather": weather,
    "todo": todo,
}


# ---------------------------------------------------------------------------
# LLM（决策核心）：这里用规则模拟，替换成真实大模型时只改这一部分
# ---------------------------------------------------------------------------

@dataclass
class Decision:
    """一次决策：要么是 tool_call（调用工具），要么是 final（最终回答）。"""
    kind: str  # "tool_call" 或 "final"
    tool: str = ""
    args: dict[str, Any] = field(default_factory=dict)
    content: str = ""


class FakeLLM:
    """用简单规则模拟大模型：根据任务文本决定调用哪些工具。

    真实大模型会根据对话历史和工具描述自行决策，这里只是为了让
    学习者能在不配置 API Key 的情况下跑通整个 Agent Loop。
    """

    def decide(self, task: str, history: list[dict[str, Any]], pending: list[Decision]) -> Decision:
        if pending:
            return pending.pop(0)

        tool_events = [h for h in history if h["role"] == "tool"]
        if not tool_events:
            pending.extend(self._plan(task))
            if pending:
                return pending.pop(0)
            return Decision(kind="final", content=f"好的，我已理解你的问题：{task}")

        # 工具已执行完毕，根据历史给出最终回答
        summary = "；".join(f"{r['tool']} 返回：{r['result']}" for r in tool_events)
        return Decision(kind="final", content=f"任务完成。{summary}")

    def _plan(self, task: str) -> list[Decision]:
        plan: list[Decision] = []

        # 1) 数学表达式（必须包含运算符，避免把普通数字当成表达式）
        expr_match = re.search(
            r"(?<![A-Za-z0-9_])(\(*\s*\d+(?:\.\d+)?\s*(?:[-+*/%]\s*\(*\s*\d+(?:\.\d+)?\s*\)*)+)",
            task,
        )
        if expr_match:
            expr = expr_match.group(0).strip()
            plan.append(Decision(kind="tool_call", tool="calculator", args={"expression": expr}))

        # 2) 天气查询
        for city in re.findall(r"(?:查一下|查询|看看)?([\u4e00-\u9fa5]{2,4})(?:的)?天气", task):
            for prefix in ("查一下", "查询", "看看"):
                city = city.removeprefix(prefix)
            if city:
                plan.append(Decision(kind="tool_call", tool="weather", args={"city": city}))

        # 3) 待办
        todo_match = re.search(r"添加待办\s*(.+)", task)
        if todo_match:
            plan.append(Decision(kind="tool_call", tool="todo", args={"action": "add", "text": todo_match.group(1).strip()}))
        if "查看待办" in task or "待办列表" in task:
            plan.append(Decision(kind="tool_call", tool="todo", args={"action": "list"}))

        return plan


# ---------------------------------------------------------------------------
# Memory + Loop（上下文与循环）
# ---------------------------------------------------------------------------

class Agent:
    def __init__(self, llm: FakeLLM, max_steps: int = 8):
        self.llm = llm
        self.max_steps = max_steps
        self.history: list[dict[str, Any]] = []

    def run(self, task: str) -> str:
        self.history.append({"role": "user", "content": task})
        self.pending: list[Decision] = []

        for step in range(1, self.max_steps + 1):
            decision = self.llm.decide(task, self.history, self.pending)

            if decision.kind == "final":
                self.history.append({"role": "assistant", "content": decision.content})
                print(f"[第 {step} 步] 最终回答：{decision.content}")
                return decision.content

            # Act
            print(f"[第 {step} 步] 思考：调用工具 {decision.tool}，参数 {decision.args}")
            func = TOOLS.get(decision.tool)
            if func is None:
                result = f"错误：工具 {decision.tool} 不存在"
            else:
                try:
                    result = func(**decision.args)
                except Exception as exc:  # 工具出错也要把错误反馈给 LLM
                    result = f"错误：{exc}"

            # Observe
            print(f"          观察：{result}")
            self.history.append({
                "role": "tool",
                "tool": decision.tool,
                "args": decision.args,
                "result": result,
            })

        return "达到最大步数限制，任务未完成。"


def main() -> None:
    task = " ".join(sys.argv[1:]) or "帮我算一下 (12+8)*3，顺便查一下北京天气，并添加待办 学习 AI Agent"
    print(f"用户任务：{task}\n")
    agent = Agent(FakeLLM())
    agent.run(task)
    print("\n--- 完整历史 ---")
    for item in agent.history:
        print(item)


if __name__ == "__main__":
    main()
