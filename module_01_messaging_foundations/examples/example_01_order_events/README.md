# Example 1: Order events

## Scenario

A small shop publishes `order.placed` events. An inventory-service consumer
receives each order, prints the items it should reserve, and acknowledges the
message. Pulsar is the broker between the two independent programs.

## Run it

Start Pulsar and Dekaf from the repository root:

```sh
docker compose up -d
```

In a second terminal, start the consumer and leave it running:

```sh
docker compose run --rm app python module_01_messaging_foundations/examples/example_01_order_events/consumer.py
```

In a third terminal, publish the sample orders:

```sh
docker compose run --rm app python module_01_messaging_foundations/examples/example_01_order_events/producer.py
```

Watch the consumer print orders as they arrive. Open [Dekaf](http://localhost:8090)
and inspect the `public/default` tenant/namespace and the `orders` topic.
Stop the consumer with Ctrl+C. The broker and UI can stay running for the next
exercise.

## Connect the concepts

- **Producer:** `producer.py`, acting as the shop's order service.
- **Topic:** `persistent://public/default/orders`, where order events are sent.
- **Message:** JSON data describing one placed order.
- **Broker:** the Pulsar service; it receives and routes messages for the topic.
- **Subscription:** `inventory-service`, which tracks this consumer's delivery
  progress.
- **Consumer:** `consumer.py`, acting as the inventory service.
- **Acknowledgment:** sent after the event is processed, so Pulsar can record it
  as handled for this subscription.

Try publishing again while the consumer is running. Then stop the consumer,
publish another batch, and restart the consumer to observe its durable
subscription. Use Dekaf to compare the topic and subscription state.
