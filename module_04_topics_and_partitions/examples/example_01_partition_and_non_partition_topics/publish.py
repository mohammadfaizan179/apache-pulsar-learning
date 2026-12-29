"""Publish transaction alerts to a non-partitioned and partitioned topic."""

import json
import os

import pulsar

NON_PARTITIONED = "persistent://public/default/payments/transactions"
PARTITIONED = "persistent://public/default/payments/transactions-partitioned"


def main() -> None:
    client = pulsar.Client(os.getenv("PULSAR_SERVICE_URL", "pulsar://localhost:6650"))
    producers = {}
    try:
        for topic in (NON_PARTITIONED, PARTITIONED):
            producers[topic] = client.create_producer(
                topic,
                message_routing_mode=pulsar.PartitionsRoutingMode.RoundRobinDistribution,
            )

        for number in range(1, 7):
            transaction = {"transaction_id": f"txn-{number:04d}", "amount": number * 12.5}
            payload = json.dumps(transaction).encode("utf-8")
            producers[NON_PARTITIONED].send(payload)
            producers[PARTITIONED].send(payload)
            print(f"Published {transaction['transaction_id']} to both topic types")
    finally:
        for producer in producers.values():
            producer.close()
        client.close()


if __name__ == "__main__":
    main()
