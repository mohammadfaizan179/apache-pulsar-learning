# Module 4: Topics & Partitions — Examples

1. `example_01_partition_and_non_partition_topics/`: compare topic types.
2. `example_02_partition_routing/`: single-partition routing.
3. `example_03_key_based_routing/`: stable trip-key ordering.
4. `example_04_round_robin_routing/`: independent temperature readings.
5. `example_05_custom_routing/`: application-selected regional keys.

Create each partitioned topic before running its publisher:

```sh
docker compose up -d
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/payments/transactions-partitioned -p 3
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/delivery/route-updates -p 3
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/rides/trip-events -p 3
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/buildings/temperature-readings -p 3
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/media/upload-events -p 4
```

Start a consumer and publisher in separate terminals. Inspect partition and subscription data in Dekaf at <http://localhost:8090>.
