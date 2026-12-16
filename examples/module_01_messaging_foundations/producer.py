"""Publish sample order events for the Module 1 learning exercise."""

import json
import os
from datetime import UTC, datetime

import pulsar


TOPIC = "persistent://public/default/orders"
ORDERS = [
    {"order_id": "order-1001", "item": "coffee", "quantity": 2},
    {"order_id": "order-1002", "item": "tea", "quantity": 1},
    {"order_id": "order-1003", "item": "coffee", "quantity": 3},
]


def main() -> None:
    service_url = os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650")
    client = pulsar.Client(service_url)
    producer = None

    try:
        producer = client.create_producer(TOPIC)
        for order in ORDERS:
            event = {
                **order,
                "event_type": "order.placed",
                "created_at": datetime.now(UTC).isoformat(),
            }
            message_id = producer.send(json.dumps(event).encode("utf-8"))
            print(f"Published {event['order_id']} (message ID: {message_id})")
    finally:
        if producer is not None:
            producer.close()
        client.close()


if __name__ == "__main__":
    main()
