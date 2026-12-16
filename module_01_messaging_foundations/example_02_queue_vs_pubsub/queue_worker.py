"""Compete with other workers on one shared subscription."""

import os
import time

import pulsar

TOPIC = "persistent://public/default/module-01-jobs"
SUBSCRIPTION = "module-01-work-queue"


def main() -> None:
    service_url = os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650")
    client = pulsar.Client(service_url)
    consumer = None

    try:
        consumer = client.subscribe(
            TOPIC,
            subscription_name=SUBSCRIPTION,
            consumer_type=pulsar.ConsumerType.Shared,
        )
        print(
            f"Queue worker ready on {TOPIC} (shared subscription: {SUBSCRIPTION}). "
            "Press Ctrl+C to stop."
        )

        while True:
            try:
                message = consumer.receive(timeout_millis=1_000)
            except pulsar.Timeout:
                continue

            print(f"{SUBSCRIPTION} processed {message.data().decode('utf-8')}")
            time.sleep(0.3)
            consumer.acknowledge(message)
    except KeyboardInterrupt:
        print("\nStopping queue worker.")
    finally:
        if consumer is not None:
            consumer.close()
        client.close()


if __name__ == "__main__":
    main()
