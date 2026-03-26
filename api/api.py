from fastapi import FastAPI
from kafka import KafkaProducer
import json
import time

app = FastAPI()

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

@app.get("/")
def home():
    return {"message": "API Running"}

@app.get("/send")
def send_data():
    data = {
        "user_id": 101,
        "action": "click",
        "timestamp": time.time()
    }

    producer.send('api-data', data)

    return {"status": "sent", "data": data}