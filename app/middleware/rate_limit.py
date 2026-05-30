import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi.responses import JSONResponse
from limiter.redis_lua import RedisRateLimiter


class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, redis_client):
        super().__init__(app)
        self.limiter = RedisRateLimiter(
            redis_client=redis_client
        )

    async def dispatch(self, request: Request, call_next):

        # STEP 1: identify user (simple version)
        client_id = request.headers.get("x-api-key") or request.client.host

        # STEP 2: check rate limit
        allowed = self.limiter.is_allowed(client_id)

        # STEP 3: block or continue
        if not allowed:
            return JSONResponse(
                status_code=429,
                content={
                    "detail": "Too Many Requests"
                }
            )

        # STEP 4: proceed to actual API
        response = await call_next(request)
        return response