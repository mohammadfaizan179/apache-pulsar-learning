"""Publish durable order events and ephemeral live activity for Module 2."""

import json
import os
import time
from datetime import UTC, datetime

import pulsar

PERSISTENT_TOPIC = "persistent://public/default/checkout/order-events"
NON_PERSISTENT_TOPIC = "non-persistent://public/default/checkout/live-activity"

ORDERS = [
    {"order_id": "order-2001", "customer": "Aisha", "total": 42.50},
    {"order_id": "order-2002", "customer": "Noah", "total": 18.00},
    {"order_id": "order-2003", "customer": "Mina", "total": 73.25},
]


def main() -> None:
    service_url = os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650")
    client = pulsar.Client(service_url)
    durable_producer = None
    live_producer = None

    try:
        durable_producer = client.create_producer(PERSISTENT_TOPIC)
        live_producer = client.create_producer(NON_PERSISTENT_TOPIC)

        for index, order in enumerate(ORDERS, start=1):
            event = {
                "event_type": "order.placed",
                **order,
                "created_at": datetime.now(UTC).isoformat(),
            }
            durable_producer.send(json.dumps(event).encode("utf-8"))
            print(f"[durable] Published {event['order_id']} to {PERSISTENT_TOPIC}")

            activity = {
                "event_type": "cart.activity",
                "session_id": f"session-{index:04d}",
                "action": "checkout_viewed",
                "occurred_at": datetime.now(UTC).isoformat(),
            }
            live_producer.send(json.dumps(activity).encode("utf-8"))
            print(f"[ephemeral] Published {activity['session_id']} to {NON_PERSISTENT_TOPIC}")
            time.sleep(0.5)
    finally:
        if durable_producer is not None:
            durable_producer.close()
        if live_producer is not None:
            live_producer.close()
        client.close()


if __name__ == "__main__":
    main()
