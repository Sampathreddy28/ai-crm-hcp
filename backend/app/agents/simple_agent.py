from app.services.llm import get_llm

llm = get_llm()

def process_input(user_input: str):
    prompt = f"""
    Extract structured CRM interaction details from:
    "{user_input}"

    Return JSON with:
    - hcp_name
    - specialty
    - interaction_type
    - summary
    - follow_up_date
    """

    response = llm.invoke(prompt)
    return response.content