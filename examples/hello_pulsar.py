"""Send and receive one message using the official Pulsar Python client."""

import os

import pulsar


def main() -> None:
    service_url = os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650")
    client = pulsar.Client(service_url)
    consumer = None
    producer = None

    try:
        consumer = client.subscribe(
            "learning-hello",
            subscription_name="learning-subscription",
        )
        producer = client.create_producer("learning-hello")
        producer.send(b"Hello, Apache Pulsar!")

        message = consumer.receive(timeout_millis=10_000)
        print(f"Received: {message.data().decode('utf-8')}")
        consumer.acknowledge(message)
    finally:
        if producer is not None:
            producer.close()
        if consumer is not None:
            consumer.close()
        client.close()


if __name__ == "__main__":
    main()