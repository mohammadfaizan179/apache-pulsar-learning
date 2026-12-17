# Apache Pulsar Learning Roadmap

Work through the stages in order. For each stage, make a small runnable example,
write down what you observed, and change one variable at a time.

## 1. Messaging foundations

- Learn producers, consumers, messages, topics, subscriptions, acknowledgements,
  and brokers.
- Compare queue-based and publish/subscribe messaging.
- Run the separate producer and consumer in
  `module_01_messaging_foundations/example_01_order_events/README.md`; compare
  queue-like work sharing with publish/subscribe in
  `module_01_messaging_foundations/example_02_queue_vs_pubsub/README.md`.
  Inspect the topic and broker in Dekaf at `http://localhost:8090`, through the
  admin endpoint, or with `pulsar-admin` inside the broker container.
- **Milestone:** explain the path a message takes from producer to consumer.

## 2. Topics and subscriptions

- Explore persistent and non-persistent topics, topic naming, and namespaces.
  Start with the real-life checkout example in
  `module_02_topics_and_subscriptions/example_01_topic_types_namespaces/README.md`.
- Compare `Exclusive`, `Shared`, `Failover`, and `Key_Shared` subscriptions.
- Try multiple consumers, subscription names, and subscription initial positions.
- **Milestone:** choose a subscription type for a simple workload and explain why.

## 3. Python client essentials

- Practice client, producer, consumer, and reader lifecycles and clean shutdown.
- Work with message properties, keys, timestamps, batching, compression, and
  send/receive timeouts.
- Handle connection errors, negative acknowledgements, and redelivery safely.
- **Milestone:** build a configurable producer and consumer with predictable
  cleanup and error handling.

## 4. Delivery semantics and reliability

- Study acknowledgements, cumulative acknowledgements, redelivery, and
  at-least-once delivery.
- Use acknowledgements only after successful processing; make handlers
  idempotent where duplicate delivery matters.
- Explore retry-letter and dead-letter topics, acknowledgement timeouts, and
  broker/client reconnect behavior.
- **Milestone:** demonstrate and document what happens when processing fails.

## 5. Ordering, partitioning, and scaling

- Create partitioned topics and learn how keys select partitions.
- Compare ordering guarantees for subscription types and producer modes.
- Scale consumers horizontally and observe how partitions affect parallelism.
- **Milestone:** design a keyed workload that preserves the ordering it needs.

## 6. Schemas and message evolution

- Explore schema-free messages and Pulsar schema types such as JSON, Avro, and
  Protobuf through the Python client.
- Learn schema registration, compatibility strategies, and producer/consumer
  validation.
- Evolve a message schema while keeping older messages readable.
- **Milestone:** document a safe schema change and its compatibility setting.

## 7. Persistence, retention, and replay

- Understand bookies, ledgers, acknowledgements, and durable storage at a
  conceptual level.
- Experiment with retention, message TTL, backlog quotas, and subscriptions.
- Replay messages using seeks or a new subscription and compare behavior.
- **Milestone:** explain how unacknowledged and retained messages differ.

## 8. Multi-tenancy and security

- Learn tenants, namespaces, namespace policies, and resource isolation.
- Review authentication and authorization concepts, TLS, and token-based access.
- Keep credentials out of source control; use environment variables or a secret
  manager for local experiments.
- **Milestone:** describe least-privilege access for a producer and consumer.

## 9. Advanced messaging patterns

- Explore transactions and atomic consume-process-produce workflows.
- Learn Pulsar Functions, IO connectors, and when to use external processing
  instead of broker-side compute.
- Investigate delayed delivery, message deduplication, and compaction.
- **Milestone:** implement or diagram one end-to-end processing pattern and its
  failure boundaries.

## 10. Operations and production architecture

- Study the roles of brokers, BookKeeper bookies, metadata storage, and proxies.
- Learn monitoring, metrics, tracing, load balancing, geo-replication, and
  cluster upgrades.
- Compare standalone development mode with a production deployment; standalone
  is for learning, not production.
- **Milestone:** sketch a production topology and identify its durability,
  availability, security, and observability requirements.

## Capstone

Build a small event-driven application with partitioned topics, a schema,
multiple subscription types, retry/dead-letter handling, and documented
operational assumptions. Add tests for successful processing, duplicate
delivery, and failure recovery.