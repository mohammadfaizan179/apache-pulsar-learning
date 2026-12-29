# Example 5: Custom routing

## Real-life scenario

A global media platform groups uploads by region. This example adds application-defined routing keys: the producer chooses a region, while the application maps regions to partition families.

Create the topic:

```sh
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/media/upload-events -p 4
```

Start a consumer:

```sh
docker compose run --rm app python module_04_topics_and_partitions/examples/example_05_custom_routing/consumer.py
```

Publish uploads:

```sh
docker compose run --rm app python module_04_topics_and_partitions/examples/example_05_custom_routing/publish.py
```

The application explicitly selects routing keys. Because this Python example
uses Pulsar's stable partition-key routing, the application is responsible for
choosing the key mapping; a language-specific custom router may add more logic.

- `eu-west` and `eu-central` use the `region-europe` routing key.
- `us-east` and `us-west` use the `region-americas` routing key.
- `ap-south` uses the `region-asia-pacific` routing key.

Change the `REGION_TO_KEY` mapping in `publish.py` and observe that the custom
routing policy follows your stable business key rather than a blind round-robin
sequence.
