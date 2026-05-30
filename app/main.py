from fastapi import FastAPI
from app.limiter.service import RateLimiterService  # if you have it
import redis

app = FastAPI()

# temporary example setup
redis_client = redis.Redis(
    host="redis",   # IMPORTANT for docker-compose
    port=6379,
    decode_responses=True
)

limiter = RateLimiterService(
    redis_client=redis_client
)

@app.get("/check/{client_id}")
def check(client_id: str):
    return {
        "allowed": limiter.is_allowed(client_id)
    }