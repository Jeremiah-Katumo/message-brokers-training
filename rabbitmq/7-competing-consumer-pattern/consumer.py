import pika, time, random

def on_message_received(ch, method, props, body):
    processing_time = random.randint(1, 6)
    print(f"Received new message: {body}, will take {processing_time} to process.")
    time.sleep(processing_time)
    ch.basic_ack(delivery_tag=method.delivery_tag)
    print(f"Finished processing the message.")
    
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.queue_declare(
    queue='letterbox',
)

channel.basic_qos(prefetch_count=1)

channel.basic_consume(
    queue='letterbox',
    # auto_ack=True,
    on_message_callback=on_message_received
)

print("Starting consuming")

channel.start_consuming()