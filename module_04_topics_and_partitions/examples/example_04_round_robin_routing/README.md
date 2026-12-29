# Example 4: Round-robin routing

## Real-life scenario

A smart-building system receives unrelated temperature readings. No reading depends on another reading, so the producer distributes measurements across partitions for throughput.

Create the topic:

```sh
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/buildings/temperature-readings -p 3
```

Start a consumer:

```sh
docker compose run --rm app python module_04_topics_and_partitions/examples/example_04_round_robin_routing/consumer.py
```

Publish readings:

```sh
docker compose run --rm app python module_04_topics_and_partitions/examples/example_04_round_robin_routing/publish.py
```

The sequence `0, 1, 2, 0, 1, 2...` demonstrates round-robin distribution. It is good for independent records, not a workflow that requires strict per-record ordering when later messages must observe earlier state.
