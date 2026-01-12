from fastapi import FastAPI
import pika, json

app = FastAPI()

# RabbitMQ Connection
def get_channel():
    connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
    return connection.channel()

@app.get("/")
def home():
    return {"service": "Booking-Python", "status": "Ready"}

@app.post("/book")
def book_ticket(ticket_name: str):
    channel = get_channel()
    channel.queue_declare(queue='tickets')
    
    message = json.dumps({'ticket': ticket_name, 'status': 'pending'})
    channel.basic_publish(exchange='', routing_key='tickets', body=message)
    
    return {"message": "Ticket sent to queue!", "data": ticket_name}