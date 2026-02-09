# /app/node.py
from app.tools import tools
from app.prompt import sys_msg
from app.llm import llm_with_tools
from langgraph.prebuilt import ToolNode
from langgraph.graph import MessagesState


def assistant(state: MessagesState):
    return {
        "messages": [
            llm_with_tools.invoke(
                [sys_msg] + state["messages"])
            ]
        }


tools_node = ToolNode(tools=tools)