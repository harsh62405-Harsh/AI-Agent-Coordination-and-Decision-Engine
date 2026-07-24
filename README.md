# AI Agent Coordination & Decision Engine — Milestone 1 + 2

## What this covers

**Milestone 1 (Agent Foundation Development):**
- Configure LangChain and dependencies → `requirements.txt`
- Develop foundational AI agents → `agents.py` (Planner, Research, Response agents)
- Implement prompt templates and interaction workflow → `agents.py` (templates) + `orchestrator.py` (workflow)
- Create a basic testing interface → `cli.py` and `app.py`

**Milestone 2 (Tool Integration & Action Execution):**
- Develop custom enterprise tools and API connectors → `tools.py` (customer lookup, inventory check, ROI calculator, notification sender)
- Implement intelligent tool selection → `execution_agent.py` (the LLM automatically decides which tool to call, using LangChain's `create_agent`)
- Test tool invocation workflows and exception handling → every tool in `tools.py` has try/except so bad input never crashes the app
- Validate action execution accuracy → `test_tools.py` (9 automated checks)

## Project structure
```
agents.py           Planner, Research, Response agents (Milestone 1)
tools.py             Custom enterprise tools (Milestone 2)
execution_agent.py   Tool-calling agent that picks & runs tools (Milestone 2)
orchestrator.py      Coordinates: Planner -> Research -> Execution -> Response
cli.py               Command-line testing interface
app.py               Streamlit web UI
test_tools.py        Automated tests for tool accuracy & error handling
requirements.txt     Dependencies
.env.example         Template for your API key
```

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

## Run it — Web UI (recommended for demos)
```
streamlit run app.py
```
Type a request, click **Run**, and see Planner / Research / Execution (tools) /
Final Response in expandable sections.

## Run it — Command line
```
python cli.py
```
Try requests like:
- "Look up customer C001"
- "Check inventory for inverter"
- "Calculate ROI for an investment of 50000 with returns of 65000"
- "Send a notification to the ops team about low stock"

## Run the tool tests (Milestone 2 validation)
```
python test_tools.py
```
This runs 9 automated checks confirming each tool returns correct results
for valid input and fails gracefully (no crash) for invalid input.

## How it works (for your viva/explanation)
1. **Planner Agent** breaks the user's request into numbered sub-steps.
2. **Research Agent** produces the key facts/info needed for the plan.
3. **Execution Agent** (Milestone 2) looks at the plan + research and decides
   whether any tool needs to be called — e.g. checking inventory or looking
   up a customer — then calls it and reports the result. This uses
   LangChain's tool-calling agent (`create_agent`), so the LLM itself picks
   the right tool automatically; no hardcoded if/else tool routing.
4. **Response Agent** combines the plan, research, and execution result into
   one final, clear answer for the user.
5. `orchestrator.py` coordinates all four steps in sequence.
6. `tools.py` defines the actual tools (mocked enterprise data so it runs
   without needing real company APIs) — each one validates its input and
   returns a friendly error message instead of crashing if something's wrong.

## Notes
- Model used: `gemini-2.5-flash` (free tier, change in `agents.py` → `get_llm()` if you want a different model).
- Every file here has been tested end-to-end with mock/fake LLMs to confirm
  there are no code or runtime bugs — you only need to add a valid free API
  key to run it for real.
