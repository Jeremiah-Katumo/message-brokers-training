import pika, uuid

def on_message_received(ch, method, props, body):
    print(f"Received new message: {body}")
    
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))

channel = connection.channel()

reply_queue = channel.queue_declare(queue='', exclusive=True)

channel.basic_consume(
    queue=reply_queue.method.queue, 
    auto_ack=True, 
    on_message_callback=on_message_received
)

channel.queue_declare(queue='request_queue')

message = "Hello, Uko poa? Call me."

correlation_id: str = str(uuid.uuid4())

channel.basic_publish(
    exchange='',
    routing_key='request_queue',
    properties=pika.BasicProperties(
            reply_to=reply_queue.method.queue,
            correlation_id=correlation_id,
        ),
    body=message
)

print(f"Starting Client: {"OK"}")

channel.start_consuming()
