import pika
from pika.exchange_type import ExchangeType

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))

channel = connection.channel()
# channel2 = connection.channel()

channel.exchange_declare(exchange='topic_exchange', exchange_type=ExchangeType.topic)
# channel2.exchange_declare(exchange='topic_exchange', exchange_type=ExchangeType.topic)

business_order_message = f"An African business ordered a product."
payment_message = f"Paid Successful! Wait for delivery as you track your purchased goods."
user_message = f"African user paid for product."

channel.basic_publish(
    exchange='topic_exchange',
    routing_key='user.africa.payments',
    body=payment_message
)

channel.basic_publish(
    exchange='topic_exchange',
    routing_key='business.africa.orders',
    body=business_order_message
)

channel.basic_publish(
    exchange='topic_exchange',
    routing_key='user.africa.order_history',
    body=user_message
)

print(f"Sent message: {payment_message}")
print(f"Sent message: {business_order_message}")
print(f"Sent message: {user_message}")

connection.close()