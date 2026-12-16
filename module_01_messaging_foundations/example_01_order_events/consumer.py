"""Consume order events as a simple inventory-service simulation."""

import json
import os
import time

import pulsar

TOPIC = "persistent://public/default/orders"
SUBSCRIPTION = "inventory-service"


def main() -> None:
    service_url = os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650")
    client = pulsar.Client(service_url)
    consumer = None

    try:
        consumer = client.subscribe(TOPIC, subscription_name=SUBSCRIPTION)
        print(f"Listening on {TOPIC} (subscription: {SUBSCRIPTION}). Press Ctrl+C to stop.")

        while True:
            try:
                message = consumer.receive(timeout_millis=1_000)
                time.sleep(120)
            except pulsar.Timeout:
                continue

            event = json.loads(message.data().decode("utf-8"))
            print(
                f"Received {event['order_id']}: reserve {event['quantity']} "
                f"x {event['item']}"
            )
            consumer.acknowledge(message)
    except KeyboardInterrupt:
        print("\nStopping inventory-service consumer.")
    finally:
        if consumer is not None:
            consumer.close()
        client.close()


if __name__ == "__main__":
    main()
