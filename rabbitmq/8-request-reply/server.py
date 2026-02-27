import pika

def on_request_message_received(ch, method, props, body):
    print(f"Request received: {props.correlation_id}")
    channel.basic_publish(
        exchange='', 
        routing_key=props.reply_to, 
        body=f"Hey its your reply to {props.correlation_id}"
    )
    
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))

channel = connection.channel()

channel.queue_declare(queue='request_queue')

channel.basic_consume(
    queue='request_queue',
    auto_ack=True,
    on_message_callback=on_request_message_received
)

print("Starting Consuming")

channel.start_consuming()