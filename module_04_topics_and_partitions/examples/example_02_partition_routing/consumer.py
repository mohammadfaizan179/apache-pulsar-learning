"""Observe delivery updates and their destination partitions."""

import os

import pulsar

TOPIC = "persistent://public/default/delivery/route-updates"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    consumer = client.subscribe(TOPIC, subscription_name="module-05-route-observer")
    try:
        print(f"Listening on {TOPIC}")
        while True:
            try:
                message = consumer.receive(timeout_millis=1000)
            except pulsar.Timeout:
                continue
            print(f"{message.topic_name()}: {message.data().decode('utf-8')}")
            consumer.acknowledge(message)
    except KeyboardInterrupt:
        print("Stopping observer")
    finally:
        consumer.close()
        client.close()


if __name__ == "__main__":
    main()
