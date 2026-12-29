# Example 3: Key-based routing

## Real-life scenario

A ride-sharing app publishes rider trip events. Events for the same trip must remain ordered, even if the topic has many partitions.

Create the topic:

```sh
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/rides/trip-events -p 3
```

Start a consumer:

```sh
docker compose run --rm app python module_04_topics_and_partitions/examples/example_03_key_based_routing/consumer.py
```

Publish events:

```sh
docker compose run --rm app python module_04_topics_and_partitions/examples/example_03_key_based_routing/publish.py
```

Repeated events with key `trip-101` use the same partition. `trip-102` and `trip-103` use other stable partitions. Publish the script repeatedly and verify each trip's sequence never moves to a random partition.
