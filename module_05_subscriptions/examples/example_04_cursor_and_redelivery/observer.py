"""Observe a topic from Earliest or Latest initial position."""

import os
import sys

import pulsar

TOPIC = "persistent://public/default/jobs/redelivery-demo"


def main() -> None:
    position_name = sys.argv[1] if len(sys.argv) > 1 else "earliest"
    if position_name not in {"earliest", "latest"}:
        raise SystemExit("Usage: observer.py earliest | latest")

    position = pulsar.InitialPosition.Earliest if position_name == "earliest" else pulsar.InitialPosition.Latest
    subscription = f"module-05-observer-{position_name}"

    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    consumer = client.subscribe(
        TOPIC,
        subscription_name=subscription,
        consumer_name=f"observer-{position_name}",
        subscription_initial_position=position,
    )

    print(f"{position_name.title()} observer started")
    try:
        while True:
            try:
                message = consumer.receive(timeout_millis=1000)
            except pulsar.Timeout:
                continue
            print(f"[{position_name}] {message.data().decode('utf-8')}")
            consumer.acknowledge(message)
    except KeyboardInterrupt:
        print("Stopping observer")
    finally:
        consumer.close()
        client.close()


if __name__ == "__main__":
    main()
