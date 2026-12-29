# Module 5: Subscriptions — Theory

## 1. Subscription types

A **subscription** is a named cursor on a topic. It represents a consumer group and tracks which messages have been acknowledged. Producers do not choose which subscription receives a message; every durable subscription independently receives every retained message.

A **consumer** is a network client attached to a subscription. One or many consumers can belong to a subscription, depending on its type.

| Type | Consumers | Delivery | Ordering | Typical use |
|---|---:|---|---|---|
| Exclusive | 1 active consumer | One consumer only | Strongest | Ordered, single processor |
| Shared | Many | Round-robin or load-based | Per partition not guaranteed | Stateless horizontal workers |
| Failover | Many, one active | Primary plus standby consumers | Active consumer ordering | Hot standby / leader election |
| Key_Shared | Many | Messages with the same key stay with one consumer | Ordering within a key | Per-account or per-entity processing |

## 2. Exclusive subscription

Only one consumer may attach to an exclusive subscription. If it disconnects, Pulsar does not normally fail over to a replacement unless the subscription is in failover mode.

Use it when:

- one process must consume a stream;
- a single writer consumes input; or
- ordering is more important than throughput scaling.

## 3. Shared subscription

Any number of consumers can attach. Messages are distributed among active consumers, allowing horizontal scaling.

Trade-offs:

- throughput scales with workers;
- processing order is not guaranteed across workers;
- one slow or crashed worker is handled by distributing to remaining workers.

Use a shared subscription for independent jobs, such as image resizing or notification delivery.

## 4. Failover subscription

One consumer is active and receives all messages. Standby consumers wait for the active consumer to fail or disconnect. Pulsar assigns a priority so failover is predictable.

Use it when:

- only one active processor is allowed;
- standby capacity should remain available; or
- leader/primary semantics are needed.

## 5. Key_Shared subscription

The Key_Shared type distributes messages according to their key. All messages for a key are routed to the same consumer, while different keys can use different consumers.

Use it for:

- customer state updates;
- ride/trip event sequences;
- account balances; or
- per-entity aggregation.

This improves ordering for a single entity without restricting processing across unrelated entities.

## 6. Subscription cursor

A cursor is the broker's position marker for a subscription. It remembers the last acknowledged position and controls replay and redelivery.

Important cursor characteristics:

- acknowledgments move or allow progress of the cursor;
- unacknowledged messages remain pending;
- adding a new durable subscription starts from its configured initial position;
- deleting a subscription removes its cursor.

## 7. Initial position

When a durable subscription is created, `Earliest` starts from the first retained message and `Latest` starts from newly arriving messages only.

Choose Earliest when replay/backfill is required. Choose Latest for real-time-only processing and when historical messages are deliberately ignored.

## 8. Subscription modes

A **Durable** subscription remains after all consumers disconnect. Its cursor retains progress and receives no duplicate data for already acknowledged messages after reconnecting.

A **NonDurable** subscription exists only while consumers are attached. It is useful for temporary streaming or monitoring.

## 9. Redelivery

A message can be redelivered after an explicit negative acknowledgment, an acknowledgment timeout, or consumer disconnect in some modes.

Redelivery is not the same as replay:

- replay reads the cursor/retention history;
- redelivery attempts a previously delivered but uncompleted message again.

## 10. Real-time design decisions

Use this decision guide:

- One ordered consumer: Exclusive.
- Independent work queue: Shared.
- One active processor with hot standby: Failover.
- Ordered processing per entity and parallel processing between entities: Key_Shared.
- Start from old retained events: Earliest.
- Start after the consumer is created: Latest.
- Temporary live monitoring: NonDurable.
- Recover from failed processing: negative acknowledgment, retry topic, or dead-letter topic.
