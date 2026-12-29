"""Publish job events for initial-position and redelivery experiments."""

import json
import os

import pulsar

TOPIC = "persistent://public/default/jobs/redelivery-demo"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producer = client.create_producer(TOPIC)
    try:
        number = int(os.getenv("JOB_NUMBER", "1"))
        job = {"job_id": f"job-{number:04d}", "operation": "resize-image", "attempt": 1}
        message_id = producer.send(json.dumps(job).encode("utf-8"))
        print(f"Published {job['job_id']} message_id={message_id}")
    finally:
        producer.close()
        client.close()


if __name__ == "__main__":
    main()
