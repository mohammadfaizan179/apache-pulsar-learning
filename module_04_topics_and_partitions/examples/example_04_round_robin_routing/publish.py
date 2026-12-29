"""Publish smart-building readings using round-robin routing."""

import json
import os

import pulsar

TOPIC = "persistent://public/default/buildings/temperature-readings"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producer = client.create_producer(
        TOPIC,
        message_routing_mode=pulsar.PartitionsRoutingMode.RoundRobinDistribution,
    )
    try:
        for sequence in range(1, 13):
            reading = {"building": "north-tower", "sequence": sequence, "celsius": 20 + sequence % 5}
            producer.send(json.dumps(reading).encode("utf-8"))
            print(f"Published temperature reading {sequence}")
    finally:
        producer.close()
        client.close()


if __name__ == "__main__":
    main()
