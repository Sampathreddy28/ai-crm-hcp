import json
import re
from typing import TypedDict, List, Dict

from langgraph.graph import StateGraph, END
from app.services.llm import get_llm
from app.tools.tools import (
    log_interaction,
    edit_interaction,
    hcp_insights,
    schedule_followup,
    sales_recommendation
)

# Initialize LLM
llm = get_llm()

# -------------------------------
# Define Agent State
# -------------------------------
class AgentState(TypedDict):
    input: str
    decision: str
    output: str
    history: List[Dict]


# -------------------------------
# Utility: Extract JSON safely
# -------------------------------
def extract_json(text: str):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group(0)
    raise ValueError("No JSON found in LLM response")


# -------------------------------
# Available Tools
# -------------------------------
tools = [
    log_interaction,
    edit_interaction,
    hcp_insights,
    schedule_followup,
    sales_recommendation
]


# -------------------------------
# Agent Node (Decision Maker)
# -------------------------------
def agent_node(state: AgentState):
    user_input = state["input"]
    history = state.get("history", [])

    tool_descriptions = "\n".join(
        [f"{tool.name}: {tool.description}" for tool in tools]
    )

    prompt = f"""
You are an AI-powered CRM assistant for pharma field representatives.

Your responsibilities:
- Understand user intent
- Select the correct tool
- Extract clean input for that tool

Rules:
- If user mentions meeting, visit, or discussion → use log_interaction
- If user says update/change/edit → use edit_interaction
- If user asks insights/history → use hcp_insights
- If user mentions schedule/follow-up → use schedule_followup
- If user asks product suggestions → use sales_recommendation

Conversation history:
{history}

Available tools:
{tool_descriptions}

User input:
{user_input}

Return ONLY JSON:
{{
    "tool": "tool_name",
    "input": "clean_input_for_tool"
}}
"""

    response = llm.invoke(prompt).content

    return {
        "decision": response,
        "history": history + [{"user": user_input}]
    }


# -------------------------------
# Tool Execution Node
# -------------------------------
def tool_node(state: AgentState):
    try:
        decision_json = extract_json(state["decision"])
        decision = json.loads(decision_json)

        tool_name = decision.get("tool")
        tool_input = decision.get("input")

        for tool in tools:
            if tool.name == tool_name:
                result = tool.invoke(tool_input)

                return {
                    "output": result,
                    "history": state["history"] + [{"ai": result}]
                }

        return {
            "output": "❌ No matching tool found",
            "history": state["history"]
        }

    except Exception as e:
        return {
            "output": f"⚠️ Error: {str(e)}",
            "history": state["history"]
        }


# -------------------------------
# Build LangGraph Workflow
# -------------------------------
def build_agent():
    graph = StateGraph(AgentState)

    graph.add_node("agent", agent_node)
    graph.add_node("tool", tool_node)

    # Flow
    graph.set_entry_point("agent")
    graph.add_edge("agent", "tool")
    graph.add_edge("tool", END)

    return graph.compile()