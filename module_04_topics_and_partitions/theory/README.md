# Module 4: Topics & Partitions — Theory

Partitions are one of the main mechanisms Pulsar uses for throughput and ordering. A partitioned topic is still a logical topic to the application, but its messages are stored in several internal partition topics. Routing decisions determine which partition receives each message.

## 1. Topic Naming

A topic name identifies the tenant, namespace, and topic. Pulsar supports full names such as:

```text
persistent://public/default/payments/transactions
non-persistent://public/default/buildings/live-readings
```

The structure is:

```text
<persistence>://<tenant>/<namespace>/<topic-name>
```

Topic names should be stable and descriptive. A good name identifies the business stream without including message-specific values:

```text
Good: payments/transactions
Good: rides/trip-events
Avoid: payments/transaction-1234
Avoid: rides/trip-events-2026-12-29
```

Renaming an existing topic creates a new stream contract. Producers and consumers may need migration, replay, and duplicate-suppression planning before an application changes the name.

## 2. Persistent Topics

A persistent topic stores messages in BookKeeper through ledgers and entries. It is the appropriate default for business events and work that must remain available for delivery or replay.

Persistent topics support durable subscriptions, backlog tracking, retention policies, replay with a new subscription or seek behavior, and replication depending on cluster configuration.

An order event is persistent because an inventory service should not lose it while offline. A payment, reservation, invoice, or audit event should normally use a persistent topic.

Persistence means the message has a durable storage path. It does not mean every system operation is exactly once or that all output side effects are transactional. Applications still need acknowledgment and idempotency design.

## 3. Non-Persistent Topics

A non-persistent topic does not use durable storage for every message. It serves messages while clients and brokers are available and is intended for replaceable real-time information.

It is appropriate for latest-value dashboards, acceptable telemetry loss, live updates that do not need replay, and events reconstructed from another source.

A consumer offline when a non-persistent live activity message is sent will not receive it later. This is by design. Use persistent topics for business state transitions and audit records.

## 4. Partitioned Topics

A partitioned topic is a logical topic backed by several partitions. Partitions improve throughput and allow consumers to process independent streams concurrently.

Example:

```text
persistent://public/default/rides/trip-events - 3 partitions
```

The logical topic is `rides/trip-events`, while partitions are internal physical topics:

```text
trip-events-partition-0
trip-events-partition-1
trip-events-partition-2
```

The producer routes a message to one partition. The consumer subscription can receive from all partitions unless subscription or consumer configuration limits it.

Partition count affects maximum practical parallelism, key distribution, broker and storage resource use, subscription cursor behavior, ordering boundaries, scaling, and migration complexity.

A partition is not an application queue and should not be treated as a separate business stream without careful design.

## 5. Partition Routing

Partition routing decides which partition receives a message. Pulsar supports single-partition, round-robin, and key-based routing.

A routing decision can be expressed as:

```text
message + routing configuration -> partition number
```

This choice affects message sequence, load across partitions, consumer parallelism, hot partition risk, and which consumer can process in sequence.

Use single-partition routing when an unkeyed stream must stay in one sequence and one partition is sufficient. Use round-robin routing for independent records that can be distributed evenly. Use key-based routing for entity lifecycle events.

The routing mode is producer behavior. The consumer later sees the partition from the delivered message metadata or topic name.

## 6. Message Keys

A message key is a stable application identifier used for routing and entity grouping. It answers “which ordered entity owns this message?”

Examples include trip `trip-101`, order `order-2001`, account `account-7001`, or sensor `sensor-lobby-01`.

The key is not unique per message. Multiple events for the same trip use the same key. Unrelated trips use different keys and can be distributed across partitions.

A poor key choice creates hotspots. Using `customer-region=eu` for all European trips may concentrate traffic in one partition. Using a random key for an order lifecycle may split one order across partitions and prevent sequence processing.

Choose a key that represents the smallest entity unit that must preserve ordering and that can distribute useful traffic.

## 7. Key-Based Routing

Key-based routing hashes a partition key and selects a partition. The same key normally selects the same partition whenever partition count and hashing configuration remain stable.

For a ride trip:

```text
trip-101: requested -> accepted -> pickup -> completed
trip-102: requested -> accepted
trip-103: requested
```

Messages for `trip-101` use one partition and maintain trip sequence. `trip-102` and `trip-103` may use other partitions. This allows different trips to process in parallel while one trip's events stay ordered.

Key-based routing is useful for order state transitions, account updates, device telemetry, inventory changes for a SKU, and customer session events.

Changing partition count or key hash behavior can move key placement. Applications may need a migration plan when scaling partition count.

## 8. Round-Robin Routing

Round-robin routing distributes unkeyed messages across partition producers in a repeating order. Twelve messages over three partitions can be distributed as:

```text
partition-0, partition-1, partition-2,
partition-0, partition-1, partition-2...
```

This mode is useful for independent messages that do not require state to be processed in a particular sequence. Temperature readings from unrelated devices or independent analytics records can use round-robin distribution.

Round-robin should not be used for a stream where later events depend on earlier events under the same entity key.

## 9. Custom Routing

Custom routing means the application chooses a mapping or routing key based on business rules instead of relying only on default producer behavior.

A regional example can map:

```text
eu-west -> region-europe
eu-central -> region-europe
us-east -> region-americas
us-west -> region-americas
ap-south -> region-asia-pacific
```

Two EU regions share a key because they should use the same routing family. A custom router can add more complex logic, but the mapping must be predictable and compatible across producer versions.

Document mapping rules, expected key distribution, hot partition controls, partition migration behavior, and fail-safe behavior for unknown regions or keys.

In the Python client, application-defined partition keys provide the portable routing mechanism demonstrated in this repository.

## 10. Partition Scaling

Partition scaling increases or changes the number of partitions for a partitioned topic. More partitions can improve consumer parallelism and producer throughput, but only if the rest of the system supports the extra load.

Before scaling, measure throughput and peak throughput, message size, producer and consumer connection count, subscription backlog, partition distribution, hot partitions, and broker or BookKeeper resource use.

Adding partitions does not make every workload faster. A single hot key can keep one partition busy while others remain underused. Adding partitions can also change key-to-partition placement and require consumers or processing assumptions to be adjusted.

Start with a small measured partition count, load-test representative traffic, and change one variable at a time.

## 11. Partitioned Topic Management

Partitioned topics require lifecycle management. Operators use `pulsar-admin` or APIs to create, inspect, update, or delete partitioned topics.

Create:

```sh
docker compose exec pulsar bin/pulsar-admin topics create-partitioned-topic \
  persistent://public/default/rides/trip-events -p 3
```

Inspect:

```sh
docker compose exec pulsar bin/pulsar-admin topics get-partitioned-topic-metadata \
  persistent://public/default/rides/trip-events
```

Delete a topic only after confirming that no producer or consumer needs it and that retention and migration plans are understood.

Management permissions, naming conventions, partition count, and cleanup procedures should be documented alongside application code.

## Choosing the right routing strategy

- **No ordering requirement and independent messages:** round-robin routing.
- **Messages for one entity must remain ordered:** key-based routing using entity ID.
- **Unkeyed messages should remain in one sequence and one partition is sufficient:** single-partition routing.
- **Business regions or groups require custom policy:** application-selected stable routing keys.

The key choice determines sequence, distribution, scalability, and replay behavior—not just which broker receives a message.
