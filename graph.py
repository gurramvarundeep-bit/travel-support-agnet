from langgraph.prebuilt import tools_condition
from schema import State
from langgraph.graph import StateGraph, END
from nodes.assistant import Assistant, part_1_runnable, part_1_tools
from utils import create_tool_node_with_fallback
from nodes.human_confirmation import human_confirmation_node
from langgraph.checkpoint.memory import InMemorySaver

# Define constants
ASSISTANT = "ASSISTANT"
TRAVEL_TOOLS = "tools"
CONFIRM = "HUMAN_CONFIRM"

# Build the graph
flow = StateGraph(State)

# Add nodes
flow.add_node(ASSISTANT, Assistant(part_1_runnable))
flow.add_node(TRAVEL_TOOLS, create_tool_node_with_fallback(part_1_tools))
flow.add_node(CONFIRM, human_confirmation_node)

# Entry point
flow.set_entry_point(ASSISTANT)

# Flow: Assistant → Tool → Human confirm → Assistant
flow.add_conditional_edges(ASSISTANT, tools_condition)
flow.add_edge(TRAVEL_TOOLS, CONFIRM)
flow.add_edge(CONFIRM, ASSISTANT)

# Checkpoint system
memory = InMemorySaver()

# Compile the flow
part_1_graph = flow.compile(checkpointer=memory)
