import pika
from pika.exchange_type import ExchangeType

def on_message_received(ch, method, props, body):
    print(f"Received new message: {body}")
    ch.basic_ack(delivery_tag=method.delivery_tag)
    print(f"Analytic Service - finished processing the analytic.")
    
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.exchange_declare(exchange='topic_exchange', exchange_type=ExchangeType.topic)

queue = channel.queue_declare(queue='', exclusive=True)

channel.queue_bind(
    exchange='topic_exchange', 
    queue=queue.method.queue, 
    routing_key='*.africa.*'
)
# channel.queue_bind(exchange='routing', queue=queue.method.queue, routing_key='both')

channel.basic_qos(prefetch_count=1)

channel.basic_consume(
    queue=queue.method.queue,
    auto_ack=True,
    on_message_callback=on_message_received
)

print("Starting consuming")

channel.start_consuming()