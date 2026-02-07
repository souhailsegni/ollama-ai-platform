from fastapi import APIRouter, HTTPException, status, Depends
from app.models.schemas import ModelListResponse, ModelPullRequest, ModelPullResponse
from app.services.ollama_service import ollama_service
from app.core.security import get_current_user
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.get("/", response_model=ModelListResponse)
async def list_models():
    """
    List all available models
    """
    try:
        models = ollama_service.list_models()
        return ModelListResponse(models=models)
    except Exception as e:
        logger.error(f"Error listing models: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to list models: {str(e)}"
        )

@router.post("/pull", response_model=ModelPullResponse)
async def pull_model(
    request: ModelPullRequest,
    current_user: dict = Depends(get_current_user)
):
    """
    Pull/download a model from Ollama registry
    """
    try:
        result = ollama_service.pull_model(request.name)
        return ModelPullResponse(
            status="success",
            message=f"Model {request.name} pulled successfully"
        )
    except Exception as e:
        logger.error(f"Error pulling model: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to pull model: {str(e)}"
        )

@router.delete("/{model_name}")
async def delete_model(
    model_name: str,
    current_user: dict = Depends(get_current_user)
):
    """
    Delete a model
    """
    # Check if user is admin
    if not current_user.get('is_admin', False):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can delete models"
        )
    
    try:
        result = ollama_service.delete_model(model_name)
        return {"message": f"Model {model_name} deleted successfully"}
    except Exception as e:
        logger.error(f"Error deleting model: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete model: {str(e)}"
        )
