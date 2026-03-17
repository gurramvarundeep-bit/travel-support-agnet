import uuid

from graph import part_1_graph
from utils import _print_event

thread_id = str(uuid.uuid4())

config = {
    "configurable": {
        # The passenger_id is used in our flight tools to
        # fetch the user's flight information
        "passenger_id": "2125 227779",
        # Checkpoints are accessed by thread_id
        "thread_id": thread_id,
    }
}

def run_cli():
    print("Travel Assistant CLI. Type 'exit' to quit.")
    _printed = set()
    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not question:
            continue
        if question.lower() in {"exit", "quit", "q"}:
            break
        events = part_1_graph.stream(
            {"messages": ("user", question)}, config, stream_mode="values"
        )
        for event in events:
            _print_event(event, _printed)


if __name__ == "__main__":
    run_cli()