"""
Milestone 1 - Agent Foundation Development
-------------------------------------------
Defines the foundational AI agents used by the AI Agent Coordination &
Decision Engine. Each agent is a thin wrapper around an LLM call with its
own role-specific prompt template.
"""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# ---------------------------------------------------------------------------
# Shared LLM instance (all agents use the same underlying model, but with
# different prompts / roles). Uses Google Gemini's free-tier API.
# ---------------------------------------------------------------------------
def get_llm(temperature: float = 0.3):
    """Creates and returns the shared LLM used by all agents."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY not found. Please add it to your .env file "
            "(see .env.example). Get a free key at https://aistudio.google.com/apikey"
        )
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", temperature=temperature, google_api_key=api_key
    )



class BaseAgent:
    """Base class for all foundational agents."""

    def __init__(self, name: str, system_role: str, template: str, llm=None):
        self.name = name
        self.system_role = system_role
        self.llm = llm or get_llm()
        self.prompt = PromptTemplate.from_template(template)
        # Chain: prompt -> llm -> parse output as plain string
        self.chain = self.prompt | self.llm | StrOutputParser()

    def run(self, **kwargs) -> str:
        """Executes the agent's prompt template with the given inputs."""
        return self.chain.invoke(kwargs)


# ---------------------------------------------------------------------------
# 1. Planner Agent - breaks down the user's request into clear sub-steps
# ---------------------------------------------------------------------------
class PlannerAgent(BaseAgent):
    def __init__(self, llm=None):
        template = (
            "You are the Planner Agent in a multi-agent business workflow system.\n"
            "Your job is to break the user's request into a short, numbered list of "
            "clear sub-steps that other agents can execute.\n\n"
            "User request: {user_request}\n\n"
            "Return only the numbered plan, nothing else."
        )
        super().__init__("Planner Agent", "planner", template, llm)


# ---------------------------------------------------------------------------
# 2. Research Agent - gathers/summarizes information relevant to the plan
# ---------------------------------------------------------------------------
class ResearchAgent(BaseAgent):
    def __init__(self, llm=None):
        template = (
            "You are the Research Agent in a multi-agent business workflow system.\n"
            "Given the plan below, provide the key information/facts needed to "
            "carry it out. Be concise and factual.\n\n"
            "Plan:\n{plan}\n\n"
            "Return your findings as short bullet points."
        )
        super().__init__("Research Agent", "research", template, llm)


# ---------------------------------------------------------------------------
# 3. Response Agent - produces the final, user-facing answer
# ---------------------------------------------------------------------------
class ResponseAgent(BaseAgent):
    def __init__(self, llm=None):
        template = (
            "You are the Response Agent in a multi-agent business workflow system.\n"
            "Combine the plan, research findings, and any actions taken below into "
            "one clear, well-written final answer for the user.\n\n"
            "Original request: {user_request}\n"
            "Plan:\n{plan}\n"
            "Research findings:\n{research}\n"
            "Actions taken (tool results, if any):\n{execution_result}\n\n"
            "Write the final response now."
        )
        super().__init__("Response Agent", "response", template, llm)
