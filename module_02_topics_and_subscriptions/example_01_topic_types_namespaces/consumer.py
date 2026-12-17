"""Consume a persistent audit event or an ephemeral live activity topic."""

import json
import os

import pulsar

PERSISTENT_TOPIC = "persistent://public/default/checkout/order-events"
NON_PERSISTENT_TOPIC = "non-persistent://public/default/checkout/live-activity"


def main() -> None:
    mode = os.getenv("TOPIC_KIND", "persistent").lower()
    if mode == "live":
        topic = NON_PERSISTENT_TOPIC
        subscription = "module-02-live-dashboard"
        label = "ephemeral live activity"
    else:
        topic = PERSISTENT_TOPIC
        subscription = "module-02-order-audit"
        label = "durable order audit"

    service_url = os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650")
    client = pulsar.Client(service_url)
    consumer = None

    try:
        consumer = client.subscribe(topic, subscription_name=subscription)
        print(f"Listening for {label} on {topic}")
        print(f"Subscription: {subscription}. Press Ctrl+C to stop.")

        while True:
            try:
                message = consumer.receive(timeout_millis=1_000)
            except pulsar.Timeout:
                continue

            event = json.loads(message.data().decode("utf-8"))
            if event["event_type"] == "order.placed":
                print(
                    f"Auditing {event['order_id']} for {event['customer']}: "
                    f"${event['total']:.2f}"
                )
            else:
                print(
                    f"Dashboard update: {event['session_id']} "
                    f"performed {event['action']}"
                )
            consumer.acknowledge(message)
    except KeyboardInterrupt:
        print("\nStopping consumer.")
    finally:
        if consumer is not None:
            consumer.close()
        client.close()


if __name__ == "__main__":
    main()
