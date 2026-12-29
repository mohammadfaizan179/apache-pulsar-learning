"""Consume keyed ride events with a Key_Shared subscription."""

import os
import sys

import pulsar

TOPIC = "persistent://public/default/support-tickets"
SUBSCRIPTION = "module-05-key-shared-rides"


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else os.getenv("CONSUMER_NAME", "rider-worker")
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    consumer = client.subscribe(
        TOPIC,
        subscription_name=SUBSCRIPTION,
        consumer_name=name,
        consumer_type=pulsar.ConsumerType.KeyShared,
        initial_position=pulsar.InitialPosition.Earliest,
    )

    print(f"{name} attached using Key_Shared")
    try:
        while True:
            try:
                message = consumer.receive(timeout_millis=1000)
            except pulsar.Timeout:
                continue

            key = message.partition_key() if message.partition_key() else "none"
            print(f"[{name}] key={key} {message.data().decode('utf-8')}")
            consumer.acknowledge(message)
    except KeyboardInterrupt:
        print(f"Stopping {name}")
    finally:
        consumer.close()
        client.close()


if __name__ == "__main__":
    main()
