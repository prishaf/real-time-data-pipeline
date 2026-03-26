from kafka import KafkaConsumer
import json
import boto3

consumer = KafkaConsumer(
    'api-data',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='earliest',
    enable_auto_commit=True
)

# AWS S3 setup
s3 = boto3.client('s3', region_name='eu-north-1')
BUCKET = "real-time-data-pipeline-prish"

for message in consumer:
    data = message.value
    print("📥 Received:", data)

    # Upload to S3
    s3.put_object(
        Bucket=BUCKET,
        Key=f"data/{data['timestamp']}.json",
        Body=json.dumps(data)
    )