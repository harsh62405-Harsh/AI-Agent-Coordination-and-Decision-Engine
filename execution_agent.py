"""
Milestone 2 - Execution Agent
------------------------------
This agent sits between the Research Agent and the Response Agent in the
pipeline. Given the plan + research findings, it decides WHICH tool(s) (if
any) are needed to actually carry out the request, calls them, and reports
back what it did (including handling any tool errors gracefully instead of
crashing the whole pipeline).

This satisfies Milestone 2's requirements:
  - Custom enterprise tools & API connectors      -> tools.py
  - Intelligent tool selection                    -> create_agent() lets the
                                                       LLM choose the right
                                                       tool automatically
  - Tool invocation workflow + exception handling  -> try/except inside each
                                                       tool (tools.py) plus a
                                                       safety try/except here
  - Action execution validation                    -> see test_tools.py
"""

from langchain.agents import create_agent
from tools import ALL_TOOLS


EXECUTION_SYSTEM_PROMPT = (
    "You are the Execution Agent in a multi-agent business workflow system. "
    "You have access to enterprise tools (customer lookup, inventory check, "
    "ROI calculator, and notification sender). Given the plan and research "
    "findings below, decide if any tool needs to be called to complete the "
    "user's request. If a tool is relevant, call it with the correct "
    "arguments. If no tool is needed, simply say so. Always summarize what "
    "action (if any) was taken."
)


class ExecutionAgent:
    """Wraps a LangChain tool-calling agent for intelligent tool selection
    and invocation."""

    def __init__(self, llm):
        # create_agent builds a graph that loops: LLM decides -> call tool(s)
        # -> feed result back to LLM -> repeat until a final answer is ready.
        self.agent = create_agent(
            model=llm,
            tools=ALL_TOOLS,
            system_prompt=EXECUTION_SYSTEM_PROMPT,
        )

    def run(self, plan: str, research: str) -> str:
        """Runs the execution agent and returns its final text response."""
        user_content = (
            f"Plan:\n{plan}\n\nResearch findings:\n{research}\n\n"
            "Take any necessary action using the available tools, then "
            "summarize what was done."
        )
        try:
            result = self.agent.invoke(
                {"messages": [{"role": "user", "content": user_content}]}
            )
            final_message = result["messages"][-1]
            return getattr(final_message, "content", str(final_message))
        except Exception as e:
            # Never let a tool/agent failure crash the whole pipeline.
            return f"Execution Agent could not complete the action: {e}"
