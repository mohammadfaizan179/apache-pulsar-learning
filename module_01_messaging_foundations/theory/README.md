# Module 1: Messaging Fundamentals — Theory

Before learning Pulsar commands, it is important to understand the concepts common to every messaging system. Pulsar implements these concepts using brokers, topics, subscriptions, producers, and consumers.

## 1. Message

A message is one piece of information exchanged between applications. It can represent an event, command, notification, or job. For example, `order-1001 was placed` is an order event, while `resize image-42` is work that a worker should perform.

A message normally contains:

- A **payload** containing application data, such as JSON or binary bytes.
- A **key** identifying an entity or influencing partition and ordering behavior.
- **Properties** containing small application attributes such as `region=eu-west`.
- An event or publish timestamp.
- A broker-assigned or broker-exposed message ID.

Do not confuse a message with a database row or API response. An API response is a direct answer to one request. A message describes something that happened or work that should be done. A checkout service may publish an order event, allowing inventory, fraud, analytics, and notification services to react independently.

## 2. Producer

A producer is an application component that creates and publishes messages to a topic. It might belong to a checkout service, payment service, sensor gateway, or data-import process.

A producer can configure batching, compression, routing mode, partition key, send timeout, retry behavior, authentication, and connection settings. It normally waits for the broker to acknowledge that the message was accepted. This producer acknowledgment is different from the acknowledgment sent later by a consumer.

After a payment succeeds, for example, the checkout service publishes `payment.approved`. Its work is complete once the message is safely sent. Separate fraud, invoice, and notification services can then process the event independently.

## 3. Consumer

A consumer receives messages from a subscription attached to a topic. It does not pull directly from an unrelated producer. The subscription records acknowledgement and delivery progress.

A consumer should:

1. Receive and validate the message.
2. Perform the required business operation.
3. If processing succeeds, acknowledge the message.
4. If processing fails or is uncertain, use redelivery or a negative acknowledgment.

An inventory consumer receives `order.placed`, reserves stock, updates inventory, and acknowledges only after the update succeeds. If the database is unavailable, it should not acknowledge the event before completing the reservation.

## 4. Topic

A topic is a named stream or destination used by producers and subscriptions. It gives an application a stable address for publishing and consuming events.

A full topic name has this structure:

```text
persistent://public/default/orders
```

- `persistent` selects durable topic behavior.
- `public` is the tenant.
- `default` is the namespace.
- `orders` is the topic name.

A topic does not itself decide that every consumer receives a copy. Delivery depends on subscriptions. Consumers in one Shared subscription compete for work, while consumers in separate subscriptions receive independent progress and copies. This separation makes the topic a routing and storage boundary rather than a single queue or subscriber-specific stream.

## 5. Queue vs Pub/Sub

In a **queue-like** pattern, multiple consumers belong to the same work-sharing subscription. Each message is delivered to one available consumer in the group. This pattern is useful for image resizing, email sending, or video transcoding. Scaling the worker group increases processing capacity.

In a **publish/subscribe** pattern, separate subscriptions receive their own copy of the stream. The inventory and analytics services can consume the same `order.placed` event independently. Delivery to analytics does not depend on inventory acknowledging first.

Pulsar implements both patterns through subscriptions:

- One Shared subscription with several consumers behaves like a work queue.
- Several independent subscriptions behave like fan-out publish/subscribe.

Neither pattern is automatically better. Queue behavior reduces duplicate work by delivering each message once to a consumer group. Pub/sub behavior lets independent systems react to the same event without coordinating delivery acknowledgments.

## 6. Message Broker

A Pulsar broker is a server process that receives client connections and routes messages. It accepts producers, creates and serves subscriptions, dispatches messages to consumers, tracks cursor positions, and coordinates with storage and metadata services.

A broker does not necessarily store every message permanently in process memory. Persistent messages are coordinated with BookKeeper. The broker manages topic serving and subscriptions while storage components hold message data.

In this local environment, `pulsar://pulsar:6650` is the broker address for Python clients. The HTTP admin endpoint on port `8080` provides management operations, and Dekaf provides a browser interface.

A broker is a failure domain. Standalone mode combines components for learning; a production cluster separates and duplicates infrastructure for availability and scalability.

## 7. Message Acknowledgment

Acknowledgment is a consumer-to-Pulsar signal that an individual message has been processed successfully for a subscription. Pulsar can then advance the subscription cursor and avoid delivering that message again in normal successful processing.

Acknowledgment is not immediate deletion from every possible view. Retention, topic configuration, and other subscriptions affect whether the message remains available for replay or inspection.

Acknowledge only after the real processing result is complete:

- Writing inventory data succeeds, then acknowledge.
- Publishing a follow-up event succeeds, then acknowledge according to the intended consistency boundary.
- A downstream call times out with an uncertain result, so do not acknowledge until retry or recovery is defined.

Pulsar supports cumulative acknowledgment, where a consumer acknowledges all messages up to a position, and individual acknowledgment, where one message is acknowledged independently.

## 8. Message Ordering

Ordering means that messages are delivered in a particular sequence relative to each other. Pulsar does not provide one simple global order for every message in every topic. The correct ordering scope is usually the entity being changed, such as an order, account, device, or customer trip.

A partition provides a useful ordering boundary. Messages assigned to the same partition preserve the broker's sequence. Using a stable key routes related messages to the same partition.

For ride-trip events, use `trip-101` as the key:

- `trip.requested`
- `trip.accepted`
- `trip.pickup_started`
- `trip.completed`

Using different keys can distribute the lifecycle across partitions and no longer provide one global trip sequence.

## 9. Message Delivery Semantics

Delivery semantics describe what happens under success and failure:

- **At-most-once:** each message is attempted, but may be lost.
- **At-least-once:** a message is retried until acknowledged, so duplicates are possible.
- **Exactly-once processing:** duplicate delivery does not cause duplicate business effects.

Pulsar can provide at-least-once delivery with acknowledgments and redelivery. Exactly-once behavior may require Pulsar transactions and external idempotency or transaction coordination.

A broker delivery guarantee is not necessarily a guarantee of every external side effect. If a duplicate message calls a payment provider or sends an email, the external system must also support safe deduplication.

## 10. At-most-once Delivery

At-most-once delivery favors low duplicate risk over guaranteed arrival. It is appropriate for replaceable live information such as a wallboard or latest temperature reading.

A consumer may receive a message and crash before processing or acknowledgment. It may also acknowledge immediately after receiving, before its database write succeeds. Acknowledge-before-process makes Pulsar consider delivery successful even if processing fails.

Use at-most-once only when missing or replacing a message is acceptable. It is usually unsuitable for payments, inventory reservations, legal records, or audit events.

## 11. At-least-once Delivery

At-least-once delivery means the system does not give up after a message is received but not acknowledged. Pulsar may deliver it again, making duplicates possible.

A typical workflow is:

1. The consumer receives an order event.
2. It writes an inventory reservation.
3. It acknowledges the event.

If the process crashes after writing inventory but before acknowledgment, Pulsar can redeliver the order. The handler must recognize that the reservation already exists and avoid reducing stock twice. A database unique constraint or processed-message table can provide idempotency.

At-least-once is common in business systems because it protects against lost work under failures. The cost is duplicate delivery and additional retry-safe code.

## 12. Exactly-once Processing

Exactly-once processing means that an operation has the same business result whether Pulsar delivers its message once or more than once.

Pulsar transactions can atomically acknowledge consumed messages and publish output messages. This prevents a consumer from acknowledging input and losing output as separate outcomes. Transactions cannot control every external system. A payment provider, email API, or third-party database needs an idempotency key or deduplication mechanism.

A complete design can combine Pulsar transactions, unique business IDs, idempotent database writes, retry handling, and dead-letter topics.

## Learning sequence

Read the order-event example to connect producers, topics, brokers, subscriptions, and acknowledgment. Run the queue/pub-sub example to observe Shared subscriptions and independent subscriptions. Finally use the delivery lab to connect acknowledgment choices with at-most-once and at-least-once behavior.
