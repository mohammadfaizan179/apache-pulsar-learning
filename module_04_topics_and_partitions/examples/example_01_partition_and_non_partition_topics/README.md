# Example 1: Partitioned vs non-partitioned topics

## Real-life scenario

A payments platform needs to process a small set of transaction alerts. One topic has a single partition, while another is split into three partitions for greater parallel consumption.

## Create topics

```sh
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/payments/transactions-partitioned -p 3
docker compose exec pulsar bin/pulsar-admin topics get-partitioned-topic-metadata persistent://public/default/payments/transactions-partitioned
```

## Run

Start a consumer:

```sh
docker compose run --rm app python module_04_topics_and_partitions/examples/example_01_partition_and_non_partition_topics/consumer.py
```

Publish transactions:

```sh
docker compose run --rm app python module_04_topics_and_partitions/examples/example_01_partition_and_non_partition_topics/publish.py
```

## Observe

- The non-partitioned topic has no `-partition-N` suffix.
- The partitioned topic publishes logical partitions such as `-partition-0`, `-partition-1`, and `-partition-2`.
- More partitions can increase parallelism, but do not create more ordering than the application needs.

Clean up:

```sh
docker compose exec pulsar bin/pulsar-admin topics delete-partitioned-topic persistent://public/default/payments/transactions-partitioned -f
```
