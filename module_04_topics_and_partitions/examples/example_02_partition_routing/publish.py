"""Demonstrate single-partition routing for delivery updates."""

import json
import os

import pulsar

TOPIC = "persistent://public/default/delivery/route-updates"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producer = client.create_producer(
        TOPIC,
        message_routing_mode=pulsar.PartitionsRoutingMode.UseSinglePartition,
    )
    try:
        for sequence in range(1, 7):
            update = {"route": "DLV-42", "sequence": sequence, "status": "in_transit"}
            producer.send(json.dumps(update).encode("utf-8"))
            print(f"Published route update sequence {sequence}")
    finally:
        producer.close()
        client.close()


if __name__ == "__main__":
    main()
