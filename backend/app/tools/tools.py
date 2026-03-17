from langchain.tools import tool

@tool
def log_interaction(data: str) -> str:
    """Use this tool when user describes a meeting or interaction with a doctor (HCP)."""
    return f"Interaction logged: {data}"


@tool
def edit_interaction(data: str) -> str:
    """Use this tool when user wants to update or modify an existing interaction."""
    return f"Interaction updated: {data}"


@tool
def hcp_insights(hcp_name: str) -> str:
    """Use this tool when user asks for past interaction insights of a doctor."""
    return f"Insights for {hcp_name}"


@tool
def schedule_followup(data: str) -> str:
    """Use this tool when user wants to schedule or change a follow-up."""
    return f"Follow-up scheduled: {data}"


@tool
def sales_recommendation(specialty: str) -> str:
    """Use this tool when user asks for product suggestions based on specialty."""
    return f"Recommended products for {specialty}"