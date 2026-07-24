"""
Milestone 1 + 2 - Interaction Workflow
---------------------------------------
An orchestrator that runs the agent pipeline in sequence:

    Planner -> Research -> Execution (tools) -> Response

Each agent's output feeds into the next. The Execution Agent (Milestone 2)
is what lets the system actually DO things (look up a customer, check
inventory, calculate ROI, send a notification) instead of only talking
about them.
"""

from agents import PlannerAgent, ResearchAgent, ResponseAgent, get_llm
from execution_agent import ExecutionAgent


class Orchestrator:
    def __init__(self):
        # All agents share one LLM instance for efficiency.
        llm = get_llm()
        self.planner = PlannerAgent(llm)
        self.research = ResearchAgent(llm)
        self.execution = ExecutionAgent(llm)
        self.response = ResponseAgent(llm)

    def run(self, user_request: str) -> dict:
        """
        Runs the full agent pipeline for a single user request.
        Returns a dict with each agent's output, so you can inspect every
        step (useful for testing/demoing during your milestone review).
        """
        plan = self.planner.run(user_request=user_request)
        research = self.research.run(plan=plan)
        execution_result = self.execution.run(plan=plan, research=research)
        final_response = self.response.run(
            user_request=user_request,
            plan=plan,
            research=research,
            execution_result=execution_result,
        )

        return {
            "user_request": user_request,
            "plan": plan,
            "research": research,
            "execution_result": execution_result,
            "final_response": final_response,
        }
