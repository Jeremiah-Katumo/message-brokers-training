import redis
from redis.commands.json.path import Path
import redis.commands.search.aggregation as aggregations
import redis.commands.search.reducers as reducers
from redis.commands.search.field import TextField, NumericField, TagField
from redis.commands.search.index_definition import IndexDefinition, IndexType
from redis.commands.search.query import Query
import redis.exceptions

# Create data
user1 = {
    "name": "Paul John",
    "email": "paul.john@example.com",
    "age": 42,
    "city": "London"
}

user2 = {
    "name": "Eden Zamir",
    "email": "eden.zamir@example.com",
    "age": 29,
    "city": "Tel Aviv"
}

user3 = {
    "name": "Paul Zamir",
    "email": "paul.zamir@example.com",
    "age": 35,
    "city": "Tel Aviv"
}

# Create a redis connection
redis_con = redis.Redis(decode_responses=True)

# Add the index
try:
    redis_con.ft("idx:users").dropindex(True)
except redis.exceptions.ResponseError:
    pass

redis_con.delete("user:1", "user:2", "user:3")

schema = (
    TextField("$.name", as_name="name"),
    TagField("$.city", as_name="city"),
    NumericField("$.age", as_name="age")
)

indexCreated = redis_con.ft("idx:users").create_index(
    schema,
    definition=IndexDefinition(
        prefix=["user:"], index_type=IndexType.JSON  # only JSON documents withe key prefix user: are indexed
    )
)

# Add the data
user1Set = redis_con.json().set("user:1", Path.root_path(), user1)
user2Set = redis_con.json().set("user:2", Path.root_path(), user2)
user3Set = redis_con.json().set("user:3", Path.root_path(), user3)

# Query the data
findPaulResult = redis_con.ft("idx:users").search(
    Query("Paul @age:[30 40]")
)

print(f"Find Paul Result: {findPaulResult}")
# >>> Result{1 total, docs: [Document {'id': 'user:3', ...

citiesResult = redis_con.ft("idx:users").search(
    Query("Paul").return_field("$.city", as_field="city")
).docs

print(f"Cities Result: {citiesResult}")
# >>> [Document {'id': 'user:1', 'payload': None, ...

req = aggregations.AggregateRequest("*").group_by(
    '@city', reducers.count().alias('count')
)

aggResult = redis_con.ft("idx:users").aggregate(req).rows
print(f"Aggregate Result: {aggResult}")
# >>> [['city', 'London', 'count', '1'], ['city', 'Tel Aviv', 'count', '2']]

# Differences with Hash DOcuments
# Delete any existing index or documents whose names might conflict with the hash example:
try:
    redis_con.ft("hash-idx:users").dropindex(True)
except redis.exceptions.ResponseError:
    pass

redis_con.delete("huser:1", "huser:2", "huser:3")

hashSchema = (
    TextField("name"),
    TagField("city"),
    NumericField("age")
)

hashIndexCreated = redis_con.ft("hash-idx:users").create_index(
    hashSchema,
    definition=IndexDefinition(
        prefix=["huser:"], index_type=IndexType.HASH
    )
)

huser1Set = redis_con.hset("huser:1", mapping=user1)
huser2Set = redis_con.hset("huser:2", mapping=user2)
huser3Set = redis_con.hset("huser:3", mapping=user3)

findPaulHashResult = redis_con.ft("hash-idx:users").search(
    Query("Paul @age:[30 40]")
)

print(f"Find Paul Hash Result: {findPaulHashResult}")
# >>> Result{1 total, docs: [Document {'id': 'huser:3',
# >>>   'payload': None, 'name': 'Paul Zamir', ...

redis_con.close()
