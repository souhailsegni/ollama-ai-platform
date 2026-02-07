import ollama
from typing import List, Dict, Optional, AsyncGenerator
from app.core.config import settings
from app.core.redis_client import redis_client
import logging
import time
import hashlib
import json

logger = logging.getLogger(__name__)

class OllamaService:
    def __init__(self):
        self.client = ollama.Client(host=settings.OLLAMA_URL)
        self.default_model = settings.DEFAULT_MODEL
    
    def _generate_cache_key(self, model: str, messages: List[Dict]) -> str:
        """Generate a cache key for the request"""
        content = f"{model}:{json.dumps(messages, sort_keys=True)}"
        return f"chat:{hashlib.md5(content.encode()).hexdigest()}"
    
    async def chat(
        self,
        model: str,
        messages: List[Dict],
        stream: bool = False,
        temperature: float = 0.7,
        use_cache: bool = True
    ) -> Dict:
        """Send chat request to Ollama"""
        try:
            # Check cache for non-streaming requests
            if not stream and use_cache:
                cache_key = self._generate_cache_key(model, messages)
                cached_response = redis_client.get(cache_key)
                if cached_response:
                    logger.info(f"Cache hit for model {model}")
                    return cached_response
            
            # Track time
            start_time = time.time()
            
            # Make request to Ollama
            response = self.client.chat(
                model=model,
                messages=messages,
                stream=stream,
                options={
                    'temperature': temperature,
                    'num_predict': settings.MAX_TOKENS
                }
            )
            
            elapsed_time = time.time() - start_time
            
            # For non-streaming, cache the response
            if not stream and use_cache:
                cache_key = self._generate_cache_key(model, messages)
                redis_client.set(cache_key, response)
            
            logger.info(
                f"Chat completed - Model: {model}, "
                f"Time: {elapsed_time:.2f}s, "
                f"Stream: {stream}"
            )
            
            return response
            
        except Exception as e:
            logger.error(f"Error in chat: {str(e)}")
            raise
    
    async def chat_stream(
        self,
        model: str,
        messages: List[Dict],
        temperature: float = 0.7
    ) -> AsyncGenerator:
        """Stream chat responses from Ollama"""
        try:
            stream = self.client.chat(
                model=model,
                messages=messages,
                stream=True,
                options={
                    'temperature': temperature,
                    'num_predict': settings.MAX_TOKENS
                }
            )
            
            for chunk in stream:
                yield chunk
                
        except Exception as e:
            logger.error(f"Error in streaming chat: {str(e)}")
            raise
    
    def list_models(self) -> List[Dict]:
        """List available models"""
        try:
            response = self.client.list()
            return response.get('models', [])
        except Exception as e:
            logger.error(f"Error listing models: {str(e)}")
            raise
    
    def pull_model(self, model_name: str) -> Dict:
        """Pull/download a model"""
        try:
            logger.info(f"Pulling model: {model_name}")
            response = self.client.pull(model_name)
            logger.info(f"Model {model_name} pulled successfully")
            return {"status": "success", "model": model_name}
        except Exception as e:
            logger.error(f"Error pulling model {model_name}: {str(e)}")
            raise
    
    def delete_model(self, model_name: str) -> Dict:
        """Delete a model"""
        try:
            logger.info(f"Deleting model: {model_name}")
            self.client.delete(model_name)
            logger.info(f"Model {model_name} deleted successfully")
            return {"status": "success", "model": model_name}
        except Exception as e:
            logger.error(f"Error deleting model {model_name}: {str(e)}")
            raise
    
    def generate(
        self,
        model: str,
        prompt: str,
        temperature: float = 0.7
    ) -> Dict:
        """Simple text generation"""
        try:
            response = self.client.generate(
                model=model,
                prompt=prompt,
                options={'temperature': temperature}
            )
            return response
        except Exception as e:
            logger.error(f"Error in generation: {str(e)}")
            raise
    
    def is_connected(self) -> bool:
        """Check if Ollama server is reachable"""
        try:
            self.client.list()
            return True
        except Exception:
            return False

# Global Ollama service instance
ollama_service = OllamaService()
