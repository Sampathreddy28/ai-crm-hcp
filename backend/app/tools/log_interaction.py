import json
import re
from app.services.llm import get_llm
from app.services.db import SessionLocal
from app.models.interaction import Interaction

llm = get_llm()

def extract_json(text):
    match = re.search(r'\{.*\}', text, re.DOTALL)
    return match.group(0)


def log_interaction(data: str):
    prompt = f"""
    Extract structured CRM interaction details from:
    "{data}"

    Return ONLY JSON:
    {{
        "hcp_name": "",
        "specialty": "",
        "interaction_type": "",
        "summary": "",
        "follow_up_date": ""
    }}
    """

    response = llm.invoke(prompt).content

    structured = json.loads(extract_json(response))

    db = SessionLocal()

    new_entry = Interaction(
        hcp_name=structured["hcp_name"],
        specialty=structured["specialty"],
        interaction_type=structured["interaction_type"],
        summary=structured["summary"],
        follow_up_date=structured["follow_up_date"]
    )

    db.add(new_entry)
    db.commit()
    db.close()

    return f"✅ Interaction saved for {structured['hcp_name']}"