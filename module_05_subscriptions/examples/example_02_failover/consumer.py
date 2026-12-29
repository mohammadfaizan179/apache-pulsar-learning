"""Run one of the failover processors, with standby-A and active-B examples."""

import os
import sys

import pulsar

TOPIC = "persistent://public/default/payments-processor-events"
SUBSCRIPTION = "module-05-failover-payments"


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: consumer.py <consumer-name>")
    name = sys.argv[1]

    if name == "standby-B":
        priority = 0
    elif name == "active-A":
        priority = 1
    else:
        priority = int(os.getenv("PRIORITY_LEVEL", "10"))

    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    consumer = client.subscribe(
        TOPIC,
        subscription_name=SUBSCRIPTION,
        consumer_name=name,
        consumer_type=pulsar.ConsumerType.Failover,
        initial_position=pulsar.InitialPosition.Earliest,
        # priority_level=priority,
    )

    print(f"{name} started in failover group; priority_level={priority}")
    try:
        while True:
            try:
                message = consumer.receive(timeout_millis=1000)
            except pulsar.Timeout:
                continue
            print(f"ACTIVE PROCESSOR {name}: {message.data().decode('utf-8')}")
            consumer.acknowledge(message)
    except KeyboardInterrupt:
        print(f"Stopping {name}")
    finally:
        consumer.close()
        client.close()


if __name__ == "__main__":
    main()
