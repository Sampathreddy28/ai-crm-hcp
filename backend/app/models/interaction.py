from sqlalchemy import Column, Integer, String, Text
from app.services.db import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)

    hcp_name = Column(String(255))         
    specialty = Column(String(255))         
    interaction_type = Column(String(100)) 

    summary = Column(Text)                

    follow_up_date = Column(String(100))   