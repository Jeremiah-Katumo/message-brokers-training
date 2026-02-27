import pika, time

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.queue_declare(queue='task_queue', durable=True)  # durable arg is for ensuring the queues and messages are not forgotten

def callback(ch, method, properties, body):
    print(f" [x] Received {body}")
    time.sleep(body.count(b'.'))
    print(f" [x] Done")
    ch.basic_ack(delivery_tag=method.delivery_tag)
    
channel.basic_qos()   # give more than one message to a worker at a time, or, in other words, don't dispatch a new message to a worker until it has processed and acknowledged the previous one
channel.basic_consume(
    queue='task_queue',
    # auto_ack=True,   # set to True for turning off message acknowledgements
    on_message_callback=callback
)
print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()