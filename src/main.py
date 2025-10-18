from .agent_data import make_data_agent
from .runner_helpers import run_adk_agent_interaction

def interactive_demo():
    agent = make_data_agent()

    print("ADK Data Agent (CSV). Type 'quit' to exit.")
    print("Try:")
    print("  load data/sample.csv")
    print("  columns")
    print("  summary")
    print("  mean of price\n")

    while True:
        user_text = input("> ")
        if user_text.strip().lower() in {"quit", "exit"}:
            break
        out = run_adk_agent_interaction(agent, user_text)
        print(out, "\n")

if __name__ == "__main__":
    interactive_demo()
