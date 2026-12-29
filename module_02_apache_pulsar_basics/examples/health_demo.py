"""Demonstrate standalone broker connectivity and basic Pulsar resources."""

import os
from datetime import UTC, datetime

import pulsar

TOPIC = "persistent://public/default/module-02-basics"
SUBSCRIPTION = "module-02-health-demo"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producer = None
    consumer = None

    try:
        producer = client.create_producer(TOPIC)
        consumer = client.subscribe(TOPIC, subscription_name=SUBSCRIPTION)

        payload = f"health-check:{datetime.now(UTC).isoformat()}".encode()
        message_id = producer.send(payload)
        print(f"Connected to broker and created topic: {TOPIC}")
        print(f"Subscription active: {SUBSCRIPTION}")
        print(f"Published message: {payload.decode()} (ID: {message_id})")

        received = consumer.receive(timeout_millis=3000)
        print(f"Received message: {received.data().decode()}")
        consumer.acknowledge(received)
        print("Acknowledged successfully")
    except pulsar.Timeout:
        print("Broker connected, but no message was received before timeout")
    finally:
        if consumer is not None:
            consumer.close()
        if producer is not None:
            producer.close()
        client.close()


if __name__ == "__main__":
    main()
