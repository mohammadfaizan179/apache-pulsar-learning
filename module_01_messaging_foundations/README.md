# Module 1: Messaging foundations

Work through these small exercises independently before combining the ideas in
the capstone:

1. [Order events](example_01_order_events/README.md) — publish from a shop and
   consume from an inventory-service process; identify the broker, topic,
   message, subscription, and acknowledgment.
2. [Queue vs publish/subscribe](example_02_queue_vs_pubsub/README.md) — use a
   shared subscription to distribute jobs across workers, then independent
   subscriptions to fan every job out to multiple listener groups.

Use [Dekaf](http://localhost:8090) to inspect topics and subscriptions while the
examples are running. After each exercise, write down what each consumer
received and why.
