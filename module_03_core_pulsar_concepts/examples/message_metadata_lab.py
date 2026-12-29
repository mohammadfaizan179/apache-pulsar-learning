"""Demonstrate core message metadata and acknowledgment concepts."""

import json
import os

import pulsar

TOPIC = "persistent://public/default/core/message-lab"
SUBSCRIPTION = "module-03-message-observer"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producer = client.create_producer(TOPIC)
    consumer = client.subscribe(TOPIC, subscription_name=SUBSCRIPTION)

    try:
        event = {"order_id": "order-3001", "stage": "packed", "quantity": 2}
        properties = {"tenant": "retail", "region": "eu-west"}
        message_id = producer.send(
            json.dumps(event).encode("utf-8"),
            partition_key="order-3001",
            properties=properties,
        )
        print(f"Produced key=order-3001 properties={properties} message_id={message_id}")

        received = consumer.receive(timeout_millis=3000)
        print(
            f"Received key={received.partition_key().decode()} "
            f"properties={received.properties()} payload={received.data().decode()}"
        )
        consumer.acknowledge(received)

        retry = producer.send(b"retryable-event", partition_key="order-3002")
        print(f"Produced retryable event message_id={retry}")
        retry_message = consumer.receive(timeout_millis=3000)
        consumer.negative_acknowledge(retry_message)
        print("Sent negative acknowledgment; redelivery policy may deliver the message again")
    except pulsar.Timeout:
        print("No message available before the receive timeout")
    finally:
        producer.close()
        consumer.close()
        client.close()


if __name__ == "__main__":
    main()
