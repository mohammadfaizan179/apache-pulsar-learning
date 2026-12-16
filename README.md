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

## Run the Python example

```sh
docker compose run --rm app python examples/hello_pulsar.py
```

The example creates a topic, sends a message, consumes it, and acknowledges it.
The Docker Compose service URL is `pulsar://pulsar:6650` inside the app container.

For the roadmap exercises, start with [Module 1: Messaging foundations](examples/module_01_messaging_foundations/README.md).
The [examples guide](examples/README.md) lists the module-organized examples.

Stop the broker and remove its named data volume when you want a clean reset:

```sh
docker compose down
docker compose down -v
```

`docker compose down` stops both services while preserving their named data
volumes. `docker compose down -v` also removes the Pulsar data and Dekaf browse
session library.

## Repository layout

- `examples/` — module-organized runnable exercises; see [the examples guide](examples/README.md)
- `ROADMAP.md` — staged learning path from fundamentals to advanced operations
- `Dockerfile` and `compose.yaml` — reproducible Python and Pulsar environments
- `requirements.txt` — pinned official Pulsar Python client dependency

## Suggested workflow

1. Follow the stages in [ROADMAP.md](ROADMAP.md).
2. Keep each experiment in its own file under `examples/`.
3. Record observations, trade-offs, and commands in the relevant roadmap stage.
4. Add automated tests as examples grow beyond short demonstrations.
