from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.schemas import HealthCheckResponse
from app.core.database import get_db
from app.core.redis_client import redis_client
from app.services.ollama_service import ollama_service
from datetime import datetime
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.get("/", response_model=HealthCheckResponse)
async def health_check(db: Session = Depends(get_db)):
    """
    Comprehensive health check for all services
    """
    # Check Ollama
    ollama_connected = ollama_service.is_connected()
    models_available = 0
    if ollama_connected:
        try:
            models = ollama_service.list_models()
            models_available = len(models)
        except:
            pass
    
    # Check Database
    database_connected = False
    try:
        db.execute("SELECT 1")
        database_connected = True
    except:
        pass
    
    # Check Redis
    redis_connected = False
    try:
        redis_client.client.ping()
        redis_connected = True
    except:
        pass
    
    # Determine overall status
    status = "healthy" if (
        ollama_connected and 
        database_connected and 
        redis_connected
    ) else "unhealthy"
    
    return HealthCheckResponse(
        status=status,
        ollama_connected=ollama_connected,
        database_connected=database_connected,
        redis_connected=redis_connected,
        models_available=models_available,
        timestamp=datetime.utcnow()
    )

@router.get("/ping")
async def ping():
    """Simple ping endpoint"""
    return {"message": "pong"}
