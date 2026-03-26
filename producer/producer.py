from kafka import KafkaProducer
import json
import time
import random

print("🚀 Starting Producer...")

try:
    producer = KafkaProducer(
        bootstrap_servers='localhost:9092',
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )
    print("✅ Connected to Kafka!")

except Exception as e:
    print("❌ Error connecting to Kafka:", e)
    exit()

while True:
    data = {
        "user_id": random.randint(1, 100),
        "action": random.choice(["click", "scroll", "purchase"]),
        "timestamp": time.time()
    }

    try:
        producer.send('api-data', data)
        producer.flush()
        print("📤 Sent:", data)
    except Exception as e:
        print("❌ Send failed:", e)

    time.sleep(2)