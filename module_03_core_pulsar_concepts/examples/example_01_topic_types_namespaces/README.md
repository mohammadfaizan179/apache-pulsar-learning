# Example 1: Persistent and non-persistent topics

## Real-life scenario

An online checkout publishes two kinds of information:

- **Order events** must survive until the audit service processes them. They use a
  persistent topic under the checkout namespace.
- **Live cart activity** is useful only while a dashboard is connected. It uses a
  non-persistent topic and may be missed when no consumer is listening.

## Topic names

The full topic name is:

```text
<persistence>://<tenant>/<namespace>/<topic>
```

This example uses:

```text
persistent://public/default/checkout/order-events
non-persistent://public/default/checkout/live-activity
```

Here `public` is the tenant, `default` is the namespace, and `checkout` is a
logical part of the topic name. For a larger deployment, team and environment
isolation could use namespaces such as `public/retail-prod` or a separate tenant.

## Run it

Start Pulsar and Dekaf:

```sh
docker compose up -d
```

Start the durable order-audit consumer:

```sh
docker compose run --rm app python module_03_core_pulsar_concepts/examples/example_01_topic_types_namespaces/consumer.py
```

Publish both types of events from another terminal:

```sh
docker compose run --rm app python module_03_core_pulsar_concepts/examples/example_01_topic_types_namespaces/publish.py
```

The audit consumer receives every `order.placed` event. Stop it with Ctrl+C,
then publish again. Restart the same consumer and observe that the new messages
remain available for the durable subscription. This is the persistent-topic
behavior used for orders that must not be lost.

## Compare live activity

Start the live dashboard consumer:

```sh
docker compose run --rm -e TOPIC_KIND=live app python module_03_core_pulsar_concepts/examples/example_01_topic_types_namespaces/consumer.py
```

Keep it running and publish again:

```sh
docker compose run --rm app python module_03_core_pulsar_concepts/examples/example_01_topic_types_namespaces/publish.py
```

Stop the live consumer, publish another batch, then restart it. Live activity
published while it was offline will not be replayed. It is appropriate only
for information that is transient by design, such as current dashboard gauges.

## Inspect in Dekaf

Open [http://localhost:8090](http://localhost:8090) and inspect:

- the `public/default` namespace,
- `persistent://public/default/checkout/order-events`,
- `non-persistent://public/default/checkout/live-activity`,
- and the `module-02-order-audit` subscription.

Compare the persistent and non-persistent topic states before and after stopping
consumers.

## Decision notes

- Use `persistent://` for orders, invoices, inventory updates, and audit events.
- Use `non-persistent://` for optional real-time signals when losing a sample is
  acceptable.
- Use namespaces to organize data by business domain or environment; use clear
  topic names that describe the event, for example `checkout/order-events`.
