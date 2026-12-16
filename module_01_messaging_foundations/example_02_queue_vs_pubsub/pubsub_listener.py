"""Give each listener an independent subscription to receive every job."""

import os
import time

import pulsar

TOPIC = "persistent://public/default/module-01-jobs"


def main() -> None:
    listener_name = os.getenv("LISTENER_NAME", "listener-1")
    subscription = f"module-01-{listener_name}"
    service_url = os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650")
    client = pulsar.Client(service_url)
    consumer = None

    try:
        consumer = client.subscribe(TOPIC, subscription_name=subscription)
        print(
            f"{listener_name} ready on {TOPIC} (independent subscription: {subscription}). "
            "Press Ctrl+C to stop."
        )

        while True:
            try:
                message = consumer.receive(timeout_millis=1_000)
            except pulsar.Timeout:
                continue

            print(f"{listener_name} received {message.data().decode('utf-8')}")
            time.sleep(0.3)
            consumer.acknowledge(message)
    except KeyboardInterrupt:
        print(f"\nStopping {listener_name}.")
    finally:
        if consumer is not None:
            consumer.close()
        client.close()


if __name__ == "__main__":
    main()
