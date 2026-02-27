import redis

redis_con = redis.Redis(decode_responses=True)

## Set Operations: Membership:
# Create a bloom filter using bf()
res1 = redis_con.bf().madd("recorded_users", "andy", "cameron", "david", "michelle")
print(res1)  # >>> [1, 1, 1, 1]

res2 = redis_con.bf().exists("recorded_users", "cameron")
print(res2)  # >>> 1

res3 = redis_con.bf().exists("recorded_users", "kaitlyn")
print(res3)  # >>> 0

# Create a cuckoo filter using cf()
res4 = redis_con.cf().add("other_users", "paolo")
print(res4)  # >>> 1

res5 = redis_con.cf().add("other_users", "kaitlyn")
print(res5)  # >>> 1

res6 = redis_con.cf().add("other_users", "rachel")
print(res6)  # >>> 1

res7 = redis_con.cf().mexists("other_users", "paolo", "rachel", "andy")
print(res7)  # >>> [1, 1, 0]

res8 = redis_con.cf().delete("other_users", "paolo")
print(res8)  # >>> 1

res9 = redis_con.cf().exists("other_users", "paolo")
print(res9)  # >>> 0

## Set Operations: Set the Cardinality
res10 = redis_con.pfadd("group:1", "andy", "cameron", "david")
print(res10)  # >>> 1

res11 = redis_con.pfcount("group:1")
print(res11)  # >>> 3

res12 = redis_con.pfadd("group:2", "kaitlyn", "michelle", "paolo", "rachel")
print(res12)  # >>> 1

res13 = redis_con.pfcount("group:2")
print(res13)  # >>> 4

res14 = redis_con.pfmerge("both_groups", "group:1", "group:2")
print(res14)  # >>> True

res15 = redis_con.pfcount("both_groups")
print(res15)  # >>> 7


## Statics
# Frequency

# Specify that you want to keep the counts within 0.01
# (1%) of the true value with a 0.005 (0.5%) chance
# of going outside this limit.
res16 = redis_con.cms().initbyprob("items_sold", 0.01, 0.005)
print(res16)  # >>> True

# The parameters for `incrby()` are two lists. The count
# for each item in the first list is incremented by the
# value at the same index in the second list.
res17 = redis_con.cms().incrby(
    "items_sold",
    ["bread", "tea", "coffee", "beer"],  # Items sold
    [300, 200, 200, 100]
)
print(res17)  # >>> [300, 200, 200, 100]

res18 = redis_con.cms().incrby(
    "items_sold",
    ["bread", "coffee"],
    [100, 150]
)
print(res18)  # >>> [400, 350]

res19 = redis_con.cms().query("items_sold", "bread", "tea", "coffee", "beer")
print(res19)  # >>> [400, 200, 350, 100]

# Quantiles
res20 = redis_con.tdigest().create("male_heights")
print(res20)  # >>> True

res21 = redis_con.tdigest().add(
    "male_heights",
    [175.5, 181, 160.8, 152, 177, 196, 164]
)
print(res21)  # >>> OK

res22 = redis_con.tdigest().min("male_heights")
print(res22)  # >>> 152.0

res23 = redis_con.tdigest().max("male_heights")
print(res23)  # >>> 196.0

res24 = redis_con.tdigest().quantile("male_heights", 0.75)
print(res24)  # >>> 181

# Note that the CDF value for 181 is not exactly
# 0.75. Both values are estimates.
res25 = redis_con.tdigest().cdf("male_heights", 181)
print(res25)  # >>> [0.7857142857142857]

res26 = redis_con.tdigest().create("female_heights")
print(res26)  # >>> True

res27 = redis_con.tdigest().add(
    "female_heights",
    [155.5, 161, 168.5, 170, 157.5, 163, 171]
)
print(res27)  # >>> OK

res28 = redis_con.tdigest().quantile("female_heights", 0.75)
print(res28)  # >>> [170]

res29 = redis_con.tdigest().merge(
    "all_heights", 2, "male_heights", "female_heights"
)
print(res29)  # >>> OK

res30 = redis_con.tdigest().quantile("all_heights", 0.75)
print(res30)  # >>> [175.5]

# Ranking

# The `reserve()` method creates the Top-K object with
# the given key. The parameters are the number of items
# in the ranking and values for `width`, `depth`, and
# `decay`, described in the Top-K reference page.
res31 = redis_con.topk().reserve("top_3_songs", 3, 7, 8, 0.9)
print(res31)  # >>> True

# The parameters for `incrby()` are two lists. The count
# for each item in the first list is incremented by the
# value at the same index in the second list.
res32 = redis_con.topk().incrby(
    "top_3_songs",
    [
        "Starfish Trooper",
        "Only one more time",
        "Rock me, Handel",
        "How will anyone know?",
        "Average lover",
        "Road to everywhere"
    ],
    [
        3000,
        1850,
        1325,
        3890,
        4098,
        770
    ]
)
print(res32)
# >>> [None, None, None, 'Rock me, Handel', 'Only one more time', None]

res33 = redis_con.topk().list("top_3_songs")
print(res33)
# >>> ['Average lover', 'How will anyone know?', 'Starfish Trooper']

res34 = redis_con.topk().query(
    "top_3_songs", "Starfish Trooper", "Road to everywhere"
)
print(res34)  # >>> [1, 0]
