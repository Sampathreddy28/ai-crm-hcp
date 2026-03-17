from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import chat
from app.services.db import engine
from app.models.interaction import Interaction

# Create app ONCE
app = FastAPI()

# Add CORS middleware (IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables
Interaction.metadata.create_all(bind=engine)

# Include routes
app.include_router(chat.router)

# Root endpoint
@app.get("/")
def root():
    return {"message": "AI CRM Backend Running"}