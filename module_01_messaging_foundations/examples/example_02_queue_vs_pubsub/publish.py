"""Publish jobs to a topic used by both delivery-pattern experiments."""

import os

import pulsar

TOPIC = "persistent://public/default/module-01-jobs"


def main() -> None:
    service_url = os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650")
    client = pulsar.Client(service_url)
    producer = None

    try:
        producer = client.create_producer(TOPIC)
        for job_number in range(1, 9):
            job = f"job-{job_number:02d}"
            producer.send(job.encode("utf-8"))
            print(f"Published {job}")
    finally:
        if producer is not None:
            producer.close()
        client.close()


if __name__ == "__main__":
    main()
