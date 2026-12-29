"""Publish ride trip events using stable partition keys."""

import json
import os

import pulsar

TOPIC = "persistent://public/default/rides/trip-events"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producer = client.create_producer(TOPIC)
    trips = ("trip-101", "trip-102", "trip-103")
    try:
        for trip in trips:
            for step in ("requested", "accepted", "pickup", "completed"):
                event = {"trip_id": trip, "step": step}
                producer.send(json.dumps(event).encode("utf-8"), partition_key=trip)
                print(f"Published {trip} event {step}")
    finally:
        producer.close()
        client.close()


if __name__ == "__main__":
    main()
