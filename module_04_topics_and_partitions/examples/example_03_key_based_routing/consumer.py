"""Observe trip events grouped by partition key."""

import os

import pulsar

TOPIC = "persistent://public/default/rides/trip-events"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    consumer = client.subscribe(TOPIC, subscription_name="module-05-trip-observer")
    try:
        print(f"Listening on {TOPIC}")
        while True:
            try:
                message = consumer.receive(timeout_millis=1000)
            except pulsar.Timeout:
                continue
            print(
                f"{message.topic_name()} key={message.partition_key().decode('utf-8')} "
                f"{message.data().decode('utf-8')}"
            )
            consumer.acknowledge(message)
    except KeyboardInterrupt:
        print("Stopping observer")
    finally:
        consumer.close()
        client.close()


if __name__ == "__main__":
    main()
