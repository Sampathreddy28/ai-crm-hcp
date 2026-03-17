from app.services.db import SessionLocal
from app.models.interaction import Interaction

def edit_interaction(data: str):
    db = SessionLocal()

    last = db.query(Interaction).order_by(Interaction.id.desc()).first()

    if not last:
        return "No interaction found"

    last.follow_up_date = data  # simple for now
    db.commit()
    db.close()

    return f"✏️ Updated follow-up to {data}"