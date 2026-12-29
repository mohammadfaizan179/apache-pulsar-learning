# Example 2: Partition routing

## Scenario

A delivery platform receives package location updates. The producer uses the
`UseSinglePartition` routing mode, so unkeyed messages are placed in one
partition consistently.

Create the topic:

```sh
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/delivery/route-updates -p 3
```

Start a consumer:

```sh
docker compose run --rm app python module_04_topics_and_partitions/examples/example_02_partition_routing/consumer.py
```

Publish updates:

```sh
docker compose run --rm app python module_04_topics_and_partitions/examples/example_02_partition_routing/publish.py
```

All six updates should arrive through the producer's selected partition. Observe
that this routing mode preserves the order of unkeyed updates, but it does not
use all partitions for throughput.
