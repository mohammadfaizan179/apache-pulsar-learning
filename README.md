# Apache Pulsar Learning

A hands-on learning repository for Apache Pulsar using the official Python client.
The Python image is based on the locally available `python:3.12.14-slim` image.

## Prerequisites

- Docker Engine with Docker Compose
- The local `python:3.12.14-slim` image (already available when this repository was set up)

## Start Pulsar and Dekaf UI

```sh
docker compose up -d
docker compose ps
```

Compose starts the standalone Pulsar broker and Dekaf UI. Dekaf waits until
Pulsar passes its health check, then connects to the broker over the internal
Compose network. Open [http://localhost:8090](http://localhost:8090) to browse
and manage the local Pulsar instance. The broker exposes the Pulsar binary
protocol at `localhost:6650` and its HTTP admin endpoint at `localhost:8080`.

Follow the UI and broker logs when troubleshooting:

```sh
docker compose logs -f dekaf pulsar
```

## Start learning

Start with [Module 1: Messaging foundations](module_01_messaging_foundations/README.md).
Its examples include run instructions for the Python producer and consumer
containers, and use `pulsar://pulsar:6650` to connect to the broker.

Continue with [Module 2: Apache Pulsar Basics](module_02_apache_pulsar_basics/README.md)
for architecture, standalone mode, CLI, and local setup concepts.

Continue with [Module 3: Core Pulsar Concepts](module_03_core_pulsar_concepts/README.md)
for topic types, naming, and namespaces.

Learn [Module 4: Topics & Partitions](module_04_topics_and_partitions/README.md)
for partitioned topics and routing examples.

Continue with [Module 5: Subscriptions](module_05_subscriptions/README.md)
for Exclusive, Shared, Failover, Key_Shared, cursor position, and redelivery examples.

The full 28-module learning path is in [ROADMAP.md](ROADMAP.md).

Stop the broker and remove its named data volume when you want a clean reset:

```sh
docker compose down
docker compose down -v
```

`docker compose down` stops both services while preserving their named data
volumes. `docker compose down -v` also removes the Pulsar data and Dekaf browse
session library.

## Repository layout

- `module_*/` — roadmap modules, each containing independent runnable examples
- `ROADMAP.md` — staged learning path from fundamentals to advanced operations
- `Dockerfile` and `compose.yaml` — reproducible Python and Pulsar environments
- `requirements.txt` — pinned official Pulsar Python client dependency

## Suggested workflow

1. Follow the stages in [ROADMAP.md](ROADMAP.md).
2. Keep each experiment in its own folder under the relevant `module_*/` directory.
3. Record observations, trade-offs, and commands in the relevant roadmap stage.
4. Add automated tests as examples grow beyond short demonstrations.
