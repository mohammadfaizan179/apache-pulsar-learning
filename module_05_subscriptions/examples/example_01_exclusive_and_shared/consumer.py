"""Consume order events using Exclusive or Shared subscription semantics."""

import os
import sys

import pulsar

TOPIC = "persistent://public/skillhub/orders-events"


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "shared"
    worker = sys.argv[2] if len(sys.argv) > 2 else "worker-1"

    if mode not in {"exclusive", "shared"}:
        raise SystemExit("Usage: consumer.py exclusive | shared [worker-name]")

    subscription = "module-05-exclusive-orders" if mode == "exclusive" else "module-05-shared-orders"
    consumer_type = pulsar.ConsumerType.Exclusive if mode == "exclusive" else pulsar.ConsumerType.Shared

    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    consumer = client.subscribe(
        TOPIC,
        subscription_name=subscription,
        consumer_name=worker,
        consumer_type=consumer_type,
        initial_position=pulsar.InitialPosition.Earliest,
    )

    print(f"{worker} attached to {mode} subscription '{subscription}'")
    try:
        while True:
            try:
                message = consumer.receive(timeout_millis=1000)
            except pulsar.Timeout:
                continue

            print(f"[{worker}] {message.data().decode('utf-8')} "
                  f"partition={message.topic_name()} message_id={message.message_id()}")
            consumer.acknowledge(message)
    except KeyboardInterrupt:
        print(f"Stopping {worker}")
    finally:
        consumer.close()
        client.close()


if __name__ == "__main__":
    main()
