"""
Milestone 1 + 2 - Web UI
--------------------------
A simple Streamlit interface for the AI Agent Coordination & Decision
Engine. Lets you type a request and see the full agent pipeline run,
step by step, in the browser instead of the terminal:

    Planner -> Research -> Execution (tools) -> Response

Run with:
    streamlit run app.py
"""

import streamlit as st
from orchestrator import Orchestrator

st.set_page_config(
    page_title="AI Agent Coordination & Decision Engine",
    page_icon="🤖",
    layout="centered",
)

st.title("🤖 AI Agent Coordination & Decision Engine")
st.caption("Milestone 1+2 Demo — Planner → Research → Execution (tools) → Response")

# Cache the orchestrator so the LLM connection isn't rebuilt on every click
@st.cache_resource
def get_orchestrator():
    return Orchestrator()

# Session state to keep history across reruns
if "history" not in st.session_state:
    st.session_state.history = []

user_request = st.text_area(
    "Your request",
    placeholder=(
        "e.g. Check the inventory for inverters, or look up customer C001, "
        "or calculate ROI for an investment of 50000 with returns of 65000"
    ),
    height=100,
)

col1, col2 = st.columns([1, 5])
with col1:
    run_clicked = st.button("Run", type="primary")

if run_clicked:
    if not user_request.strip():
        st.warning("Please type a request first.")
    else:
        try:
            orchestrator = get_orchestrator()
            with st.spinner("Agents are working..."):
                result = orchestrator.run(user_request)
            st.session_state.history.insert(0, result)
        except ValueError as e:
            st.error(str(e))
        except Exception as e:
            st.error(f"Something went wrong: {e}")

# Display results (most recent first)
for i, result in enumerate(st.session_state.history):
    with st.container(border=True):
        st.markdown(f"**Request:** {result['user_request']}")

        with st.expander("🧭 Planner Agent output"):
            st.write(result["plan"])

        with st.expander("🔎 Research Agent output"):
            st.write(result["research"])

        with st.expander("🛠️ Execution Agent output (tools used)"):
            st.write(result["execution_result"])

        st.markdown("**✅ Final Response**")
        st.write(result["final_response"])

if not st.session_state.history:
    st.info("Type a request above and click **Run** to see the agents work.")
