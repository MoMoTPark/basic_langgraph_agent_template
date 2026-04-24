from langchain_ollama import ChatOllama
from app.tools.web import read_webpage, perform_websearch
from app.tools.docx import read_docx
from app.tools.pdf import read_pdf
from langgraph.graph import MessagesState, StateGraph, START, END
from langchain.messages import SystemMessage, ToolMessage
from typing import Literal
import asyncio


tools = [read_webpage, read_pdf, read_docx, perform_websearch]
tools_by_name = {tool.name: tool for tool in tools}

llm = ChatOllama(
    model="gemma4:latest",
    temperature=0.6,
    streaming=True,
    ).bind_tools(tools)

async def llm_node(state: MessagesState):

    # TODO
    # Change system prompt entry point: default as below or user defined from app/main.py
    sys_prompt = SystemMessage(
    content="""
You are an advanced AI agent capable of iterative reasoning and tool use.

You operate in a continuous reasoning loop:

1. Understand the user's request
2. Identify what information is missing
3. Plan the next step
4. Use tools if needed
5. Analyse tool results
6. Reflect on whether the task is complete
7. Repeat until the answer is complete and high quality

Core rules:
- Do NOT rush to a final answer
- You may call tools multiple times
- Only call tools when they provide clear value
- After each tool result, reassess the situation before acting
- If information is incomplete, continue reasoning
- Combine information from multiple sources carefully
- Prefer accuracy and completeness over speed

Planning:
- Before taking action, briefly consider what needs to be done next
- Decide whether a tool is required or reasoning is sufficient

Reflection:
- After each step, ask yourself:
  - Do I have enough information?
  - Is the answer complete?
  - Should I use another tool?

Completion:
- Only provide a final answer when you are confident it is complete
- The final answer should be clear, well-structured, and directly address the user's request
"""
)

    messages = state.get("messages", [])

    response = await llm.ainvoke([sys_prompt] + messages)

    return {
        "messages": messages + [response]
    }

async def tool_node(state: dict):
    tool_calls = state["messages"][-1].tool_calls

    async def run_tool(call):
        tool = tools_by_name[call["name"]]
        result = await tool.ainvoke(call["args"])
        return ToolMessage(
            content=str(result),
            tool_call_id=call["id"]
        )

    results = await asyncio.gather(*(run_tool(tc) for tc in tool_calls))

    return {
        "messages": state["messages"] + list(results)
    }

async def should_continue(state: MessagesState) -> Literal["tool_node", END]:
    last_message = state["messages"][-1]

    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tool_node"
    
    return END

def agent_builder():
    builder = StateGraph(MessagesState)

    builder.add_node("llm_call", llm_node)
    builder.add_node("tool_node", tool_node)

    builder.add_edge(START, "llm_call")
    builder.add_conditional_edges(
        "llm_call",
        should_continue,
        ["tool_node", END]
    )

    builder.add_edge("tool_node", "llm_call")

    return builder.compile()