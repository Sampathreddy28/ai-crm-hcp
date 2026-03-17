from app.services.db import SessionLocal
from app.models.interaction import Interaction

def hcp_insights(hcp_name: str):
    db = SessionLocal()

    records = db.query(Interaction).filter(
        Interaction.hcp_name.ilike(f"%{hcp_name}%")
    ).all()

    db.close()

    if not records:
        return "No data found"

    summary = "\n".join([r.summary for r in records])

    return f"Insights:\n{summary}"