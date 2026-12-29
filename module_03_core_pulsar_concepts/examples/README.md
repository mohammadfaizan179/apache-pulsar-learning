# Module 3: Core Pulsar Concepts — Examples

## Persistent and non-persistent topics

```sh
docker compose up -d
docker compose run --rm app python module_03_core_pulsar_concepts/examples/example_01_topic_types_namespaces/consumer.py
docker compose run --rm app python module_03_core_pulsar_concepts/examples/example_01_topic_types_namespaces/publish.py
```

For live activity, run:

```sh
docker compose run --rm -e TOPIC_KIND=live app python module_03_core_pulsar_concepts/examples/example_01_topic_types_namespaces/consumer.py
```

## Message metadata lab

```sh
docker compose exec pulsar bin/pulsar-admin namespaces list public
docker compose run --rm app python module_03_core_pulsar_concepts/examples/message_metadata_lab.py
```

This lab demonstrates keys, properties, message IDs, acknowledgment, and negative acknowledgment through the Python client.
