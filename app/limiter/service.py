from app.limiter.redis_lua import RedisRateLimiter

class RateLimiterService:
    def __init__(self, redis_client):
        self.limiter = RedisRateLimiter(
            redis_client=redis_client
        )

    def is_allowed(self, client_id):
        """
        Simple wrapper so middleware doesn't touch Redis or Lua
        """
        return self.limiter.is_allowed(client_id)