# Module 5: Subscription Examples

## Shared setup

```sh
docker compose up -d
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/orders/events -p 3
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/payments/processor-events -p 3
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/support/tickets -p 3
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic persistent://public/default/jobs/redelivery-demo -p 1
```

Open a terminal for each process. Every command below runs from the repository root.

## 1. Exclusive vs Shared

Publisher:

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_01_exclusive_and_shared/publisher.py
```

Exclusive consumer:

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_01_exclusive_and_shared/consumer.py exclusive
```

A second Exclusive consumer for the same subscription should be rejected.

Shared workers:

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_01_exclusive_and_shared/consumer.py shared worker-A
```

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_01_exclusive_and_shared/consumer.py shared worker-B
```

Observe that workers share the stream and stop them independently.

## 2. Failover

Start the standby and active consumers in separate terminals:

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_02_failover/consumer.py standby-A
```

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_02_failover/consumer.py active-B
```

Publish:

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_02_failover/publisher.py
```

Stop the active terminal with `Ctrl+C`, then observe whether standby-A takes over. Consumer priorities are the consumers' names: the script defines standby-A priority 1 and active-B priority 0, so active-B is initially selected.

## 3. Key_Shared

Start two workers:

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_03_key_shared/consumer.py rider-A
```

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_03_key_shared/consumer.py rider-B
```

Publish keyed ride events:

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_03_key_shared/publisher.py
```

The producer uses rider IDs as keys. For repeated key values, the consumer should maintain key affinity. In Dekaf, inspect the partition and subscription distribution.

## 4. Cursor and redelivery

Start a redelivery-demo consumer:

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_04_cursor_and_redelivery/consumer.py
```

Start Earliest and Latest observers in separate terminals:

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_04_cursor_and_redelivery/observer.py earliest
```

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_04_cursor_and_redelivery/observer.py latest
```

Publish one event at a time:

```sh
docker compose run --rm app python module_05_subscriptions/examples/example_04_cursor_and_redelivery/publisher.py
```

Before publishing, start the Earliest observer and Latest observer. The Earliest observer can receive old retained messages; Latest ignores retained history and waits for new messages.

Try another run that fails the first two deliveries by setting `FAIL_FIRST_DELIVERIES=2` when starting the redelivery consumer:

```sh
docker compose run --rm app -e FAIL_FIRST_DELIVERIES=2 python module_05_subscriptions/examples/example_04_cursor_and_redelivery/consumer.py
```

The script also exposes `REDELIVERY_MODE=negative` or `timeout`.

## Practice checklist

- Start one and then two shared consumers; publish while changing worker membership.
- Compare one exclusive consumer with a second consumer attempting to join.
- Stop a failover active consumer and verify standby promotion.
- Repeat a Key_Shared run and verify that each key stays attached to one worker.
- Publish before Earliest and Latest consumers are started.
- Observe negative acknowledgment and acknowledgment timeout redelivery.
- Change `ACK_TIMEOUT_SECONDS` and compare pending behavior.
