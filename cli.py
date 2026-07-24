"""
Milestone 1 + 2 - Basic Testing Interface
--------------------------------------------
Run this file to test the agent pipeline from the command line.

Usage:
    python cli.py
"""

from orchestrator import Orchestrator


def main():
    print("=" * 60)
    print("AI Agent Coordination & Decision Engine - Milestone 1+2 Demo")
    print("=" * 60)
    print("Type your request below (or 'exit' to quit).")
    print("Tip: try asking about customer C001, inventory of 'inverter',")
    print("ROI on an investment, or sending a notification.\n")

    orchestrator = Orchestrator()

    while True:
        user_request = input("Your request: ").strip()
        if user_request.lower() in ("exit", "quit"):
            print("Goodbye!")
            break
        if not user_request:
            continue

        result = orchestrator.run(user_request)

        print("\n--- Planner Agent Output ---")
        print(result["plan"])

        print("\n--- Research Agent Output ---")
        print(result["research"])

        print("\n--- Execution Agent Output (tools used) ---")
        print(result["execution_result"])

        print("\n--- Final Response ---")
        print(result["final_response"])
        print("\n" + "-" * 60 + "\n")


if __name__ == "__main__":
    main()
