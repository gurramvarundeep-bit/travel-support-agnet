from langgraph.types import interrupt, Command
from typing import TypedDict


class ReviewState(TypedDict):
    messages: list
    user_info: str


def human_confirmation_node(state: ReviewState):
    """Interrupts to ask the user for confirmation before proceeding."""
    confirmation = interrupt({
        "instruction": "A tool action was just executed. Please confirm to continue (yes/no):",
        "content": str(state.get("messages", ""))
    })

    # Check user confirmation
    user_reply = confirmation.get("response", "").strip().lower()
    if user_reply not in ["yes", "y"]:
        return Command("halt")  # Stops graph execution

    return state
