"""
Milestone 2 - Tool Integration & Action Execution
--------------------------------------------------
Defines custom "enterprise" tools that agents can call to interact with
external systems. These are mocked/simulated here (in-memory data) so the
project runs without needing real company APIs, but they're structured
exactly like real tool integrations would be (clear inputs, clear outputs,
and safe error handling instead of crashing).

Each tool is wrapped with LangChain's @tool decorator so an LLM-based agent
can automatically discover it, understand what it does (from the docstring),
and decide when to call it.
"""

from langchain_core.tools import tool

# ---------------------------------------------------------------------------
# Mock enterprise data sources (stand-ins for a real CRM / inventory / ERP)
# ---------------------------------------------------------------------------
_CUSTOMER_DB = {
    "C001": {"name": "Rohan Traders", "plan": "Premium", "balance_due": 15000},
    "C002": {"name": "Sharma Textiles", "plan": "Basic", "balance_due": 0},
    "C003": {"name": "Verma Logistics", "plan": "Standard", "balance_due": 4200},
}

_INVENTORY_DB = {
    "solar panel": 120,
    "inverter": 45,
    "battery pack": 0,
    "wiring kit": 300,
}

_NOTIFICATION_LOG = []  # simulated "sent" notifications, kept in memory


# ---------------------------------------------------------------------------
# 1. CRM lookup tool
# ---------------------------------------------------------------------------
@tool
def get_customer_info(customer_id: str) -> str:
    """Look up a customer's account details (name, plan, balance due) by
    their customer ID (e.g. 'C001'). Use this when the user asks about a
    specific customer's account, plan, or dues."""
    try:
        customer_id = customer_id.strip().upper()
        record = _CUSTOMER_DB.get(customer_id)
        if not record:
            return (
                f"No customer found with ID '{customer_id}'. "
                f"Valid IDs are: {', '.join(_CUSTOMER_DB.keys())}."
            )
        return (
            f"Customer {customer_id}: {record['name']}, "
            f"Plan: {record['plan']}, Balance due: ₹{record['balance_due']}"
        )
    except Exception as e:
        return f"Error looking up customer: {e}"


# ---------------------------------------------------------------------------
# 2. Inventory check tool
# ---------------------------------------------------------------------------
@tool
def check_inventory(product_name: str) -> str:
    """Check current stock quantity for a product (e.g. 'solar panel',
    'inverter', 'battery pack'). Use this when the user asks if something
    is in stock or how many units are available."""
    try:
        key = product_name.strip().lower()
        if key not in _INVENTORY_DB:
            return (
                f"'{product_name}' not found in inventory. "
                f"Available products: {', '.join(_INVENTORY_DB.keys())}."
            )
        qty = _INVENTORY_DB[key]
        status = "IN STOCK" if qty > 0 else "OUT OF STOCK"
        return f"{product_name.title()}: {qty} units available ({status})."
    except Exception as e:
        return f"Error checking inventory: {e}"


# ---------------------------------------------------------------------------
# 3. Business calculation tool
# ---------------------------------------------------------------------------
@tool
def calculate_roi(investment: float, returns: float) -> str:
    """Calculate Return on Investment (ROI) percentage given an investment
    amount and the returns/profit earned. Use this for any financial
    calculation involving investment, profit, or ROI."""
    try:
        investment = float(investment)
        returns = float(returns)
        if investment <= 0:
            return "Error: investment amount must be greater than zero."
        roi = ((returns - investment) / investment) * 100
        return f"ROI = {roi:.2f}% (Investment: ₹{investment}, Returns: ₹{returns})"
    except (TypeError, ValueError) as e:
        return f"Error: invalid numeric input for ROI calculation ({e})"


# ---------------------------------------------------------------------------
# 4. Action-execution tool (simulated external action, e.g. send an alert)
# ---------------------------------------------------------------------------
@tool
def send_notification(recipient: str, message: str) -> str:
    """Send a notification/alert message to a recipient (e.g. a team or
    customer). Use this when the user asks to notify, alert, or inform
    someone as part of completing a task. This is simulated for the demo
    (no real message is sent)."""
    try:
        if not recipient.strip() or not message.strip():
            return "Error: both recipient and message are required."
        entry = {"recipient": recipient.strip(), "message": message.strip()}
        _NOTIFICATION_LOG.append(entry)
        return f"Notification sent to {entry['recipient']}: \"{entry['message']}\""
    except Exception as e:
        return f"Error sending notification: {e}"


# All tools available to the Execution Agent
ALL_TOOLS = [get_customer_info, check_inventory, calculate_roi, send_notification]
