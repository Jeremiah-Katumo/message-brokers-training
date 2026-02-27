import redis
from redis.cache import CacheConfig

redis_con = redis.Redis(
    protocol=3,  # You must pass a value of 3 here because client-side caching requires the RESP3 protocol.
    cache_config=CacheConfig(),  # Pass cache_config=CacheConfig() here to enable client-side caching.
    decode_responses=True
)

redis_con.set("city", "New York")
cityNameAttempt1 = redis_con.get("city")    # Retrieved from Redis server and cached
cityNameAttempt2 = redis_con.get("city")    # Retrieved from cache


redis_con.hget("person:1", "name") # Read from the server
redis_con.hget("person:1", "name") # Read from the cache

redis_con.hget("person:2", "name") # Read from the server
redis_con.hget("person:2", "name") # Read from the cache

cache = redis_con.get_cache()
cache.delete_by_redis_keys(["person:1"])

redis_con.hget("person:1", "name") # Read from the server
redis_con.hget("person:1", "name") # Read from the cache

redis_con.hget("person:2", "name") # Still read from the cache


redis_con.hget("person:1", "name") # Read from the server
redis_con.hget("person:1", "name") # Read from the cache

redis_con.hget("person:2", "name") # Read from the cache
redis_con.hget("person:2", "name") # Read from the cache

cache = redis_con.get_cache()
cache.flush()

redis_con.hget("person:1", "name") # Read from the server
redis_con.hget("person:1", "name") # Read from the cache

redis_con.hget("person:2", "name") # Read from the server
redis_con.hget("person:2", "name") # Read from the cache
