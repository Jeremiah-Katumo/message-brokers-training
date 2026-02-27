import redis
from redis.cluster import RedisCluster

redis_con = redis.Redis(host='localhost', port=6379, decode_responses=True)

redis_con.set('foo', 'bar')
redis_con.get('foo')

redis_con.hset('user-session:123', mapping={
    "name": 'John',
    "surname": 'Smith',
    "company": 'Redis',
    "age": 29
})
redis_con.hgetall('user-session:123')
