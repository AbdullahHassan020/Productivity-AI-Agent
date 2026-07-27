from langgraph.graph import StateGraph

from src.state import AgentState

from src.nodes import chatbot

builder = StateGraph(AgentState)

builder.add_node(
    "chatbot",
    chatbot
)

builder.set_entry_point(
    "chatbot"
)

builder.set_finish_point(
    "chatbot"
)

graph = builder.compile()