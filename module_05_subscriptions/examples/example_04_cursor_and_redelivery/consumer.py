"""Demonstrate negative-acknowledge and acknowledgment-timeout redelivery."""

import os

import pulsar

TOPIC = "persistent://public/default/jobs/redelivery-demo"
SUBSCRIPTION = "module-05-redelivery-jobs"


def main() -> None:
    mode = os.getenv("REDELIVERY_MODE", "negative").lower()
    fail_deliveries = int(os.getenv("FAIL_FIRST_DELIVERIES", "2"))
    ack_timeout_seconds = int(os.getenv("ACK_TIMEOUT_SECONDS", "3"))

    if mode not in {"negative", "timeout"}:
        raise SystemExit("REDELIVERY_MODE must be 'negative' or 'timeout'")

    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    consumer = client.subscribe(
        TOPIC,
        subscription_name=SUBSCRIPTION,
        consumer_name="redelivery-worker",
        initial_position=pulsar.InitialPosition.Earliest,
        ack_timeout_millis=ack_timeout_seconds * 1000,
    )

    print(f"Redelivery consumer mode={mode}, fail_first={fail_deliveries}, "
          f"ack_timeout={ack_timeout_seconds}s")

    try:
        while True:
            try:
                message = consumer.receive(timeout_millis=1000)
            except pulsar.Timeout:
                continue

            try:
                redelivery_count = message.redelivery_count()
            except AttributeError:
                redelivery_count = 0

            print(f"Received {message.data().decode('utf-8')} "
                  f"redelivery_count={redelivery_count}")

            if mode == "negative" and redelivery_count <= fail_deliveries:
                print(f"Negative acknowledging delivery {redelivery_count}")
                consumer.negative_acknowledge(message)
            elif mode == "timeout":
                print("Leaving message unacknowledged; waiting for acknowledgment timeout")
            else:
                print("Acknowledging message")
                consumer.acknowledge(message)
    except KeyboardInterrupt:
        print("Stopping redelivery consumer")
    finally:
        consumer.close()
        client.close()


if __name__ == "__main__":
    main()
