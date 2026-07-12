# AI Agent Coordination & Decision Engine — Milestone 1

## What this covers
This satisfies all 4 Milestone 1 tasks:
- Configure LangChain and dependencies → `requirements.txt`
- Develop foundational AI agents → `agents.py` (Planner, Research, Response agents)
- Implement prompt templates and interaction workflow → `agents.py` (templates) + `orchestrator.py` (workflow)
- Create a basic testing interface → `cli.py`

## Setup
1. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # Mac/Linux
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add your free Google Gemini API key
   (get one at https://aistudio.google.com/apikey — no card required):
   ```
   GOOGLE_API_KEY=AIzaxxxxxxx
   ```

## Run it
```
python cli.py
```
Type any request (e.g. "Summarize the benefits of solar energy for a small business")
and you'll see the Planner Agent's plan, the Research Agent's findings, and the
final combined Response Agent output — showing the agents working together.

Type `exit` to quit.

## How it works (for your viva/explanation)
1. **Planner Agent** breaks the user's request into numbered sub-steps.
2. **Research Agent** takes that plan and produces the key facts/info needed.
3. **Response Agent** combines the plan + research into one final answer.
4. `orchestrator.py` is the "coordinator" that passes each agent's output to
   the next agent — this is the interaction workflow.
5. `cli.py` is the basic testing interface used to demo the pipeline.

## Notes
- Model used: `gemini-2.0-flash` (free tier, change in `agents.py` → `get_llm()` if you want a different model).
- This has been tested end-to-end with a mock LLM to confirm there are no
  code/runtime bugs — you only need to add a valid free API key to run it for real.
