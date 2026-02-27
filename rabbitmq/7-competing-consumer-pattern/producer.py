import pika, time, random

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.queue_declare(queue='letterbox')

message_id = 1

while(True):
    message = f"Sending message ID: {message_id}"

    channel.basic_publish(
        exchange='',
        routing_key='letterbox',
        body=message
    )

    print(f"Sent message: {message}")
    
    time.sleep(random.randint(1, 3))
    
    message_id += 1