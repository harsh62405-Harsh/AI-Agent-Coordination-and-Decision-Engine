"""
Milestone 1 - Interaction Workflow
----------------------------------
A simple orchestrator that runs the Planner -> Research -> Response agents
in sequence, passing each agent's output as input to the next. This is the
basic "interaction workflow" required for Milestone 1.
"""

from agents import PlannerAgent, ResearchAgent, ResponseAgent, get_llm


class Orchestrator:
    def __init__(self):
        # All agents share one LLM instance for efficiency.
        llm = get_llm()
        self.planner = PlannerAgent(llm)
        self.research = ResearchAgent(llm)
        self.response = ResponseAgent(llm)

    def run(self, user_request: str) -> dict:
        """
        Runs the full agent pipeline for a single user request.
        Returns a dict with each agent's output, so you can inspect every
        step (useful for testing/demoing during your milestone review).
        """
        plan = self.planner.run(user_request=user_request)
        research = self.research.run(plan=plan)
        final_response = self.response.run(
            user_request=user_request, plan=plan, research=research
        )

        return {
            "user_request": user_request,
            "plan": plan,
            "research": research,
            "final_response": final_response,
        }
