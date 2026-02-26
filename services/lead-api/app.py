from fastapi import FastAPI
from pydantic import BaseModel
import os

app = FastAPI()

class Lead(BaseModel):
    name: str
    email: str
    phone: str
    interested_in: str

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/leads")
def submit_lead(lead: Lead):
    # In reality, this would write to Redis queue
    # For now, just acknowledge receipt
    print(f"Received lead: {lead.name} - {lead.email}")
    return {
        "message": "Lead received successfully",
        "lead_id": "temp-123"
    }

@app.get("/")
def root():
    environment = os.getenv("ENVIRONMENT", "unknown")
    return {
        "service": "Lead Intake API",
        "version": "1.0.0",
        "environment": environment
    }
