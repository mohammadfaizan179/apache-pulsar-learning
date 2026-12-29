"""Consume transaction alerts from either topic type."""

import os

import pulsar

NON_PARTITIONED = "persistent://public/default/payments/transactions"
PARTITIONED = "persistent://public/default/payments/transactions-partitioned"


def main() -> None:
    kind = os.getenv("TOPIC_KIND", "partitioned")
    topic = PARTITIONED if kind == "partitioned" else NON_PARTITIONED
    subscription = f"module-05-{kind}-observer"
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    consumer = client.subscribe(topic, subscription_name=subscription)

    try:
        print(f"Listening on {topic}")
        while True:
            try:
                message = consumer.receive(timeout_millis=1000)
            except pulsar.Timeout:
                continue
            print(f"Received on {message.topic_name()}: {message.data().decode('utf-8')}")
            consumer.acknowledge(message)
    except KeyboardInterrupt:
        print("Stopping observer")
    finally:
        consumer.close()
        client.close()


if __name__ == "__main__":
    main()
