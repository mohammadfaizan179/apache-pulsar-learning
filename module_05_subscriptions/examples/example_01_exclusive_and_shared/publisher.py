"""Publish order events for exclusive and shared subscription experiments."""

import json
import os
import time

import pulsar

TOPIC = "persistent://public/skillhub/orders-events"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producer = client.create_producer(TOPIC)
    try:
        for number in range(1, 21):
            event = {
                "order_id": f"ord-{number:04d}",
                "status": "created",
                "event_number": number,
            }
            producer.send(json.dumps(event).encode("utf-8"))
            print(f"Published {event['order_id']}")
            time.sleep(0.25)
    finally:
        producer.close()
        client.close()


if __name__ == "__main__":
    main()
