"""Publish payment processor events to a failover subscription topic."""

import json
import os
import time

import pulsar

TOPIC = "persistent://public/default/payments-processor-events"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producer = client.create_producer(TOPIC)
    try:
        for number in range(1, 16):
            event = {"payment_id": f"pay-{number:04d}", "amount": number * 10}
            producer.send(json.dumps(event).encode("utf-8"))
            print(f"Published {event['payment_id']}")
            time.sleep(0.5)
    finally:
        producer.close()
        client.close()


if __name__ == "__main__":
    main()
