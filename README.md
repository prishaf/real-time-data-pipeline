# Real-Time Data Pipeline using Apache Kafka and Amazon S3

## Abstract

This project presents the design and implementation of a real-time data pipeline that enables continuous ingestion, processing, and storage of streaming data. The system leverages Apache Kafka as a distributed messaging system for real-time data streaming and Amazon S3 as a scalable cloud-based storage solution. The architecture follows an event-driven model, ensuring decoupled, fault-tolerant, and scalable data flow.

---

## System Architecture

The following diagram illustrates the overall architecture and data flow of the system:

![System Architecture](architecture.png)

### Data Flow Overview

The pipeline follows a structured flow:

**User Request → API Layer → Kafka Producer → Kafka Broker → Kafka Consumer → Amazon S3**

* The API layer generates real-time event data.
* The Kafka Producer publishes data to a Kafka topic.
* Kafka Broker manages and distributes the data stream.
* Kafka Consumer processes incoming messages.
* Processed data is persisted in Amazon S3.

---

## Technologies Used

| Component            | Technology Used |
| -------------------- | --------------- |
| Programming Language | Python          |
| API Framework        | FastAPI         |
| Message Broker       | Apache Kafka    |
| Containerization     | Docker          |
| Cloud Storage        | Amazon S3       |

---

## System Design and Working

The system is designed using a producer-consumer architecture:

1. **Data Generation (API Layer)**
   A FastAPI-based service simulates real-time user activity and generates structured JSON data.

2. **Data Ingestion (Kafka Producer)**
   The generated data is sent to a Kafka topic by the producer component.

3. **Message Queueing (Kafka Broker)**
   Kafka ensures reliable and asynchronous data transmission between producer and consumer.

4. **Data Processing (Kafka Consumer)**
   The consumer continuously listens to the Kafka topic, retrieves messages, and processes them.

5. **Cloud Storage (Amazon S3)**
   The processed data is stored in Amazon S3 as JSON files with timestamp-based naming for uniqueness.

---

## Implementation Details

* Kafka is deployed locally using Docker containers.
* The API is built using FastAPI for lightweight and high-performance data generation.
* Kafka Producer and Consumer are implemented using Python.
* AWS S3 is integrated using the boto3 SDK for object storage.
* Data is stored in structured JSON format to ensure compatibility and ease of analysis.

---

## Execution Steps

### Step 1: Start Kafka Services

```bash
docker-compose up -d
```

### Step 2: Run the API Server

```bash
uvicorn kafka_api:app --reload
```

### Step 3: Start the Consumer

```bash
python consumer/consumer.py
```

### Step 4: Trigger Data Generation

Open the following endpoint in a browser:

```
http://127.0.0.1:8000/send
```

---

## Output

The processed streaming data is stored in Amazon S3. Each event is saved as an individual JSON file.

![AWS S3 Output](s3_aws.png)

### Output Characteristics

* Data is stored in real time
* Each file contains structured JSON
* File names are timestamp-based
* Storage is scalable and durable

---

## Results and Observations

* Successfully implemented a real-time data pipeline using Kafka
* Achieved asynchronous and decoupled communication between system components
* Demonstrated seamless integration with AWS S3 for cloud storage
* Ensured reliable and scalable data handling

---

## Advantages of the System

* Real-time data processing capability
* Scalable architecture using distributed systems
* Fault tolerance through Kafka messaging
* Cost-effective storage using Amazon S3
* Modular and extensible design

---

## Future Enhancements

* Migration to AWS Managed Streaming for Kafka (MSK)
* Deployment using AWS Lambda and ECS for serverless processing
* Integration with AWS Glue for data transformation
* Development of a real-time monitoring dashboard
* Implementation of data analytics pipelines

---

## Conclusion

This project demonstrates a robust and scalable approach to building real-time data pipelines using modern distributed technologies. By combining Apache Kafka with AWS S3, the system achieves efficient data streaming, processing, and storage, making it suitable for real-world applications involving high-volume data ingestion.

---

## Author

GitHub: https://github.com/prishaf
