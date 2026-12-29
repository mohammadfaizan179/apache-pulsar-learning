# Module 1: Messaging Fundamentals — Examples

1. `example_01_order_events/`: order event producer and inventory consumer.
2. `example_02_queue_vs_pubsub/`: Shared work queue and independent pub/sub listeners.
3. `delivery_lab.py`: a compact example of acknowledgment and at-least-once behavior.

Run from the repository root:

```sh
docker compose up -d
docker compose run --rm app python module_01_messaging_foundations/examples/delivery_lab.py
```

Set `FAIL_ONCE=true` to simulate one failed delivery. Set `ACK_AFTER_PROCESS=true`
or `false` to compare explicit acknowledgment behavior.
