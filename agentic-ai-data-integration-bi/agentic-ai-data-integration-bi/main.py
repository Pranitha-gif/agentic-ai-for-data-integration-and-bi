from pathlib import Path

from agent import bi
from agent.core import DataAgent

BASE = Path(__file__).parent


def main():
    agent = DataAgent(BASE / "data")
    agent.integrate()
    print(f"Report written to {agent.report(BASE / 'output' / 'report.html')}")
    print("Ask about revenue by region, product, month, customer or total. Type 'exit' to quit.")
    while True:
        try:
            goal = input("\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if goal.lower() in ("exit", "quit"):
            break
        results = agent.ask(goal)
        if not results:
            print("I can't answer that yet. Try: 'revenue by region' or 'monthly trend'.")
        for result in results:
            print(bi.to_text(*result))
    print("\nAgent log:", *agent.log, sep="\n- ")


if __name__ == "__main__":
    main()
