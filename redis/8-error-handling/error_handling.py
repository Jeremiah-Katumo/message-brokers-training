import redis, logging

redis_con = redis.Redis()
logger = logging.getLogger(__name__)

key = 'name'
value = "john_doe"

## 1. Fail First
try:
    result = redis_con.get(key)
except redis.ResponseError:
    # This indicates a bug in the code
    raise

# 2. Gracefully Degradation
try:
    cached_value = redis_con.get(key)
    if cached_value:
        return cached_value
except redis.ConnectionError:
    logger.warning("Cache unavailable, using database")

    # Fallback to database
    return database.get(key)

## 4. Log and Continue
try:
    redis_con.setex(key, 3600, value)
except redis.ConnectionError:
    logger.warning(f"Failed to cache {key}, continuing without cache")
    # Application continues normally


## Async Error Handling
import redis.asyncio as redis

async def get_with_fallback(key):
    r = await redis.from_url("redis://localhost")
    try:
        return await r.get(key)
    except redis.ConnectionError:
        logger.warning("Cache unavailable")
        return await database.get(key)
    finally:
        await r.close()
