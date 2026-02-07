import redis
from app.core.config import settings
import json
from typing import Optional, Any

class RedisClient:
    def __init__(self):
        self.client = redis.Redis.from_url(
            settings.REDIS_URL,
            decode_responses=True
        )
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        value = self.client.get(key)
        if value:
            return json.loads(value)
        return None
    
    def set(self, key: str, value: Any, expire: int = None) -> bool:
        """Set value in cache"""
        if expire is None:
            expire = settings.CACHE_EXPIRE_SECONDS
        return self.client.setex(
            key,
            expire,
            json.dumps(value)
        )
    
    def delete(self, key: str) -> bool:
        """Delete key from cache"""
        return self.client.delete(key)
    
    def exists(self, key: str) -> bool:
        """Check if key exists"""
        return self.client.exists(key)
    
    def increment(self, key: str, amount: int = 1) -> int:
        """Increment counter"""
        return self.client.incr(key, amount)
    
    def expire(self, key: str, seconds: int) -> bool:
        """Set expiration on key"""
        return self.client.expire(key, seconds)

# Global Redis client instance
redis_client = RedisClient()
