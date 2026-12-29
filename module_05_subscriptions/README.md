# Module 5: Subscriptions

A Pulsar subscription is the broker-side delivery contract for a topic. A producer publishes messages; a subscription decides how those messages are distributed to consumers.

- [Detailed theory](theory/README.md)
- [Runnable examples](examples/README.md)

## Learning objectives

By the end of this module you can:

1. Explain Exclusive, Shared, Failover, and Key_Shared subscriptions.
2. Distinguish a subscription from a consumer and a topic.
3. Choose a subscription by delivery and ordering requirements.
4. Control cursor position with Earliest and Latest initial positions.
5. Configure acknowledgment timeout and observe redelivery behavior.
6. Explain Durable and NonDurable subscription modes.
7. Design a real-time worker topology for a practical event system.

## Topic setup

```sh
docker compose up -d
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/orders/events -p 3
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/payments/processor-events -p 3
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/support/tickets -p 3
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/jobs/redelivery-demo -p 1
```

Run all Python scripts inside the `app` tool container so they use the internal broker address:

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_01_exclusive_and_shared/publisher.py
```
