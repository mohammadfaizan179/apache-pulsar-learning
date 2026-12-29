# Example 2: Queue-based work sharing vs publish/subscribe

## Goal

Compare two messaging patterns using the same Pulsar topic and job messages:

- **Queue-like work sharing:** multiple consumers use the same `Shared`
  subscription. Each message is delivered to one worker in that group.
- **Publish/subscribe fan-out:** each listener has its own subscription. Each
  subscription receives its own copy of every published message.

Pulsar implements both patterns with topics and subscriptions. The key
comparison is **same subscription** (share the work) versus **different
subscriptions** (each group gets all messages).

## Start the broker

From the repository root:

```sh
docker compose up -d
```

## Experiment A: Queue-like work sharing

In two terminals, start two workers with the same subscription name:

```sh
docker compose run --rm app python module_01_messaging_foundations/examples/example_02_queue_vs_pubsub/queue_worker.py
```

Start that same command in the second terminal, then publish jobs in another:

```sh
docker compose run --rm app python module_01_messaging_foundations/examples/example_02_queue_vs_pubsub/publish.py
```

The workers compete on the shared subscription `module-01-work-queue`. Across
the two workers, each job is delivered once under normal successful processing;
which worker gets which job can vary. A `Shared` subscription does not guarantee
ordering across multiple consumers.

## Experiment B: Publish/subscribe fan-out

Start two independent listeners, using different subscription names:

```sh
docker compose run --rm -e LISTENER_NAME=inventory app python module_01_messaging_foundations/examples/example_02_queue_vs_pubsub/pubsub_listener.py
```

```sh
docker compose run --rm -e LISTENER_NAME=analytics app python module_01_messaging_foundations/examples/example_02_queue_vs_pubsub/pubsub_listener.py
```

Publish jobs from another terminal:

```sh
docker compose run --rm app python module_01_messaging_foundations/examples/example_02_queue_vs_pubsub/publish.py
```

Both listeners should receive every newly published job because each uses an
independent subscription. The listeners do not compete with each other for one
shared copy; each subscription tracks its own progress.

## Reset between runs

For a clean comparison, stop the listeners and delete only this exercise's
subscriptions before re-running the experiments:

```sh
docker compose exec pulsar bin/pulsar-admin topics delete-subscription \
  persistent://public/default/module-01-jobs -s module-01-work-queue

docker compose exec pulsar bin/pulsar-admin topics delete-subscription \
  persistent://public/default/module-01-jobs -s module-01-inventory

docker compose exec pulsar bin/pulsar-admin topics delete-subscription \
  persistent://public/default/module-01-jobs -s module-01-analytics
```

Use [Dekaf](http://localhost:8090) to inspect the topic and subscriptions.
Answer in your notes: which pattern fits distributing image-resize jobs across
workers? Which fits sending the same order event to inventory and analytics?
