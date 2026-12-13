# Apache Pulsar Learning

A hands-on learning repository for Apache Pulsar using the official Python client.
The Python image is based on the locally available `python:3.12.14-slim` image.

## Prerequisites

- Docker Engine with Docker Compose
- The local `python:3.12.14-slim` image (already available when this repository was set up)

## Start the local Pulsar broker

```sh
docker compose up -d pulsar
docker compose ps
```

The broker exposes the Pulsar binary protocol at `localhost:6650` and its HTTP
admin endpoint at `localhost:8080`.

## Run the Python example

```sh
docker compose run --rm app python examples/hello_pulsar.py
```

The example creates a topic, sends a message, consumes it, and acknowledges it.
The Docker Compose service URL is `pulsar://pulsar:6650` inside the app container.

Stop the broker and remove its named data volume when you want a clean reset:

```sh
docker compose down
docker compose down -v
```

## Repository layout

- `examples/` — small runnable learning exercises
- `ROADMAP.md` — staged learning path from fundamentals to advanced operations
- `Dockerfile` and `compose.yaml` — reproducible Python and Pulsar environments
- `requirements.txt` — pinned official Pulsar Python client dependency

## Suggested workflow

1. Follow the stages in [ROADMAP.md](ROADMAP.md).
2. Keep each experiment in its own file under `examples/`.
3. Record observations, trade-offs, and commands in the relevant roadmap stage.
4. Add automated tests as examples grow beyond short demonstrations.
