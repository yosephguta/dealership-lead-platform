from fastapi import FastAPI
from pydantic import BaseModel
import os
import logging
from datetime import datetime

# Configure structured logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI()

class Lead(BaseModel):
    name: str
    email: str
    phone: str
    interested_in: str

@app.on_event("startup")
async def startup_event():
    logger.info(f"Lead API starting up in {os.getenv('ENVIRONMENT', 'unknown')} environment")
    logger.info(f"Redis URL: {os.getenv('REDIS_URL', 'not configured')}")
    logger.info(f"Database URL: {'configured' if os.getenv('DATABASE_URL') else 'not configured'}")

@app.get("/health")
def health_check():
    logger.debug("Health check called")
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "environment": os.getenv("ENVIRONMENT", "unknown")
    }

@app.post("/leads")
def submit_lead(lead: Lead):
    logger.info(f"Lead received: {lead.name} ({lead.email}) - Interested in: {lead.interested_in}")
    
    # TODO: In reality, this would write to Redis queue
    # For now, just log and acknowledge
    
    logger.info(f"Lead {lead.email} processed successfully")
    return {
        "message": "Lead received successfully",
        "lead_id": f"lead-{datetime.now().timestamp()}",
        "status": "queued"
    }

@app.get("/")
def root():
    environment = os.getenv("ENVIRONMENT", "unknown")
    logger.info(f"Root endpoint accessed - Environment: {environment}")
    return {
        "service": "Lead Intake API",
        "version": "1.0.0",
        "environment": environment,
        "timestamp": datetime.now().isoformat()
    }

@app.get("/metrics")
def metrics():
    """Basic metrics endpoint for monitoring"""
    logger.debug("Metrics endpoint called")
    return {
        "service": "lead-api",
        "uptime": "available",
        "requests_total": "available",
        "environment": os.getenv("ENVIRONMENT", "unknown")
    }