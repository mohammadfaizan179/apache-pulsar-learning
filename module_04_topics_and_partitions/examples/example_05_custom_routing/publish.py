"""Apply application-defined custom routing keys to regional uploads."""

import json
import os

import pulsar

TOPIC = "persistent://public/default/media/upload-events"
REGION_TO_KEY = {
    "eu-west": "region-europe",
    "eu-central": "region-europe",
    "us-east": "region-americas",
    "us-west": "region-americas",
    "ap-south": "region-asia-pacific",
}


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producer = client.create_producer(TOPIC)
    try:
        for sequence, region in enumerate(("eu-west", "eu-central", "us-east", "us-west", "ap-south", "eu-west"), 1):
            routing_key = REGION_TO_KEY[region]
            upload = {"upload_id": f"upload-{sequence:04d}", "region": region, "format": "mp4"}
            producer.send(
                json.dumps(upload).encode("utf-8"),
                partition_key=routing_key,
                properties={"region": region},
            )
            print(f"Published {upload['upload_id']} from {region} using key {routing_key}")
    finally:
        producer.close()
        client.close()


if __name__ == "__main__":
    main()
