"""Publish ride events with rider keys for Key_Shared routing."""

import json
import os
import time

import pulsar

TOPIC = "persistent://public/default/support-tickets"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producer = client.create_producer(
        TOPIC,
        message_routing_mode=pulsar.PartitionsRoutingMode.RoundRobinDistribution,
    )

    riders = ["rider-101", "rider-202", "rider-303", "rider-404"]
    statuses = ["requested", "accepted", "pickup", "arrived", "completed"]
    try:
        for cycle in range(3):
            for index, rider in enumerate(riders):
                status = statuses[(cycle + index) % len(statuses)]
                event = {"rider_id": rider, "ride_id": f"ride-{cycle}-{index}", "status": status}
                producer.send(
                    json.dumps(event).encode("utf-8"),
                    partition_key=rider,
                )
                print(f"Published key={rider}: {status}")
                time.sleep(0.2)
    finally:
        producer.close()
        client.close()


if __name__ == "__main__":
    main()
