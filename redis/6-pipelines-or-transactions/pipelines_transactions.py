import redis

redis_con = redis.Redis(decode_responses=True)

pipe = redis_con.pipeline()

for i in range(5):
    pipe.set(f"seat:{i}", f"#{i}")

set_5_result = pipe.execute()
print(f"Five Result: {set_5_result}")  # >>> [True, True, True, True, True]

pipe = redis_con.pipeline()

# "Chain" pipeline commands together.
get_3_result = pipe.get("seat:0").get("seat:3").get("seat:4").execute()
print(f"Three Result: {get_3_result}")  # >>> ['#0', '#3', '#4']


## Watch keys for changes
redis_con.set("shellpath", "/usr/syscmds/")

with redis_con.pipeline() as pipe:
    # Repeat until successful.
    while True:
        try:
            # Watch the key we are about to change.
            pipe.watch("shellpath")

            # The pipeline executes commands directly (instead of
            # buffering them) from immediately after the `watch()`
            # call until we begin the transaction.
            current_path = pipe.get("shellpath")
            new_path = current_path + ":/usr/mycmds/"

            # Start the transaction, which will enable buffering
            # again for the remaining commands.
            pipe.multi()

            pipe.set("shellpath", new_path)

            pipe.execute()

            # The transaction succeeded, so break out of the loop.
            break
        except redis.WatchError:
            # The transaction failed, so continue with the next attempt.
            continue

get_path_result = redis_con.get("shellpath")
print(f"Path Result: {get_path_result}")  # >>> '/usr/syscmds/:/usr/mycmds/'


## Watch keys for changes (Alternative) using transact()
redis_con.set("shellpath", "/usr/syscmds/")

def watched_sequence(pipe):
    current_path = pipe.get("shellpath")
    new_path = current_path + ":/usr/mycmds/"

    pipe.multi()

    pipe.set("shellpath", new_path)

trans_result = redis_con.transaction(watched_sequence, "shellpath")
print(f"Transaction Result: {trans_result}")  # True

get_path_result = redis_con.get("shellpath")
print(get_path_result)  # >>> '/usr/syscmds/:/usr/mycmds/'
