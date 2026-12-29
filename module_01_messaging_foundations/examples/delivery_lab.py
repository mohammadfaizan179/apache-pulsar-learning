"""Demonstrate acknowledgment versus automatic redelivery behavior."""

import os
import time

import pulsar

TOPIC = "persistent://public/default/module-01-delivery-lab"
SUBSCRIPTION = "module-01-delivery-observer"


def main() -> None:
    fail_once = os.getenv("FAIL_ONCE", "false").lower() == "true"
    ack_after_process = os.getenv("ACK_AFTER_PROCESS", "true").lower() == "true"

    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producer = client.create_producer(TOPIC)
    consumer = client.subscribe(TOPIC, subscription_name=SUBSCRIPTION)

    try:
        producer.send(b"payment-approved:payment-9001")
        print("Published payment-9001")

        message = consumer.receive(timeout_millis=3000)
        print("Processing payment-9001")

        if fail_once:
            fail_once = False
            print("Simulated processing failure; message will not be acknowledged")
            consumer.negative_acknowledge(message)
            time.sleep(1)
            message = consumer.receive(timeout_millis=3000)

        print("Payment effect completed" if ack_after_process else "Payment effect skipped")
        if ack_after_process:
            consumer.acknowledge(message)
            print("Acknowledged; Pulsar can remove this message from the subscription backlog")
        else:
            consumer.negative_acknowledge(message)
            print("Not acknowledged positively; later redelivery remains possible")
    except pulsar.Timeout:
        print("No message available for the subscription")
    finally:
        producer.close()
        consumer.close()
        client.close()


if __name__ == "__main__":
    main()
