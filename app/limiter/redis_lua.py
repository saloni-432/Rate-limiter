LUA_SCRIPT = """
local key = KEYS[1]

local capacity = tonumber(ARGV[1])
local now = tonumber(ARGV[3])
local window_size = tonumber(ARGV[2])
local count = 0
local valid_tokens = {}

local data = redis.call("HMGET", key, "tokens")

local tokens = data[1]

-- initialize if new user
if not tokens then
    tokens = {}
else
    tokens = cjson.decode(tokens)
end

-- refill logic
local window_start = now - window_size
for _, timestamp in ipairs(tokens) do
    if timestamp > window_start then
        table.insert(valid_tokens, timestamp)  -- keep only recent ones
        count = count + 1
    end
end
tokens = valid_tokens
-- check
if count >= capacity then
    return 0
end

-- consume
count = count + 1
table.insert(tokens, now)

-- update state
redis.call("HSET", key,
    "tokens", cjson.encode(tokens)
)
redis.call("EXPIRE", key, window_size)
return 1
"""

import time
from app.core.config import CAPACITY, WINDOW_SIZE

class RedisRateLimiter:
    def __init__(self, redis_client):
        self.redis = redis_client
        self.capacity = CAPACITY
        # compile script once (important optimization)
        self.script = self.redis.register_script(LUA_SCRIPT)

    async def is_allowed(self, client_id):
        key = client_id

        now = int(time.time())

        result = await self.script(
            keys=[key],
            args=[
                self.capacity,
                WINDOW_SIZE,
                now
            ]
        )

        return result == 1