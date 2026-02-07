from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from typing import List
import json
import logging

from app.models.schemas import ChatRequest, ChatResponse, ChatMessage
from app.models.database import Conversation, Message, User
from app.core.database import get_db
from app.core.security import get_current_user
from app.services.ollama_service import ollama_service
from datetime import datetime

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Send a chat message and get a response
    """
    try:
        # Convert messages to dict format for Ollama
        messages_dict = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        
        # Get response from Ollama
        if request.stream:
            async def generate():
                async for chunk in ollama_service.chat_stream(
                    model=request.model,
                    messages=messages_dict,
                    temperature=request.temperature
                ):
                    yield f"data: {json.dumps(chunk)}\n\n"
            
            return StreamingResponse(generate(), media_type="text/event-stream")
        else:
            response = await ollama_service.chat(
                model=request.model,
                messages=messages_dict,
                temperature=request.temperature
            )
            
            # Extract the assistant's message
            assistant_message = response.get('message', {})
            
            return ChatResponse(
                message=ChatMessage(
                    role=assistant_message.get('role', 'assistant'),
                    content=assistant_message.get('content', '')
                ),
                model=request.model,
                created_at=datetime.utcnow(),
                tokens=response.get('eval_count')
            )
            
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Chat error: {str(e)}"
        )

@router.post("/conversations/{conversation_id}/messages")
async def add_message_to_conversation(
    conversation_id: int,
    request: ChatRequest,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Add a message to an existing conversation and get AI response
    """
    # Get conversation
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id,
        Conversation.user_id == current_user['user_id']
    ).first()
    
    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found"
        )
    
    # Get all previous messages
    previous_messages = db.query(Message).filter(
        Message.conversation_id == conversation_id
    ).order_by(Message.created_at).all()
    
    # Build message history
    messages_dict = [
        {"role": msg.role, "content": msg.content}
        for msg in previous_messages
    ]
    
    # Add new user message
    user_message = request.messages[-1]
    messages_dict.append({"role": user_message.role, "content": user_message.content})
    
    # Save user message to database
    db_user_message = Message(
        conversation_id=conversation_id,
        role=user_message.role,
        content=user_message.content
    )
    db.add(db_user_message)
    db.commit()
    
    # Get AI response
    response = await ollama_service.chat(
        model=conversation.model,
        messages=messages_dict,
        temperature=request.temperature
    )
    
    assistant_message = response.get('message', {})
    
    # Save assistant message to database
    db_assistant_message = Message(
        conversation_id=conversation_id,
        role=assistant_message.get('role', 'assistant'),
        content=assistant_message.get('content', ''),
        tokens=response.get('eval_count')
    )
    db.add(db_assistant_message)
    
    # Update conversation timestamp
    conversation.updated_at = datetime.utcnow()
    
    db.commit()
    db.refresh(db_assistant_message)
    
    return db_assistant_message

@router.get("/conversations")
async def list_conversations(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 50
):
    """
    List all conversations for the current user
    """
    conversations = db.query(Conversation).filter(
        Conversation.user_id == current_user['user_id']
    ).order_by(
        Conversation.updated_at.desc()
    ).offset(skip).limit(limit).all()
    
    return conversations

@router.get("/conversations/{conversation_id}")
async def get_conversation(
    conversation_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get a specific conversation with all messages
    """
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id,
        Conversation.user_id == current_user['user_id']
    ).first()
    
    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found"
        )
    
    return conversation

@router.delete("/conversations/{conversation_id}")
async def delete_conversation(
    conversation_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete a conversation
    """
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id,
        Conversation.user_id == current_user['user_id']
    ).first()
    
    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found"
        )
    
    db.delete(conversation)
    db.commit()
    
    return {"message": "Conversation deleted successfully"}
