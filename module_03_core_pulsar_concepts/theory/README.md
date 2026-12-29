# Module 3: Core Pulsar Concepts — Theory

Pulsar organizes resources into administrative scopes and delivery scopes. Understanding the tenant, namespace, topic, subscription, key, property, and message metadata hierarchy helps prevent ambiguous names and incorrect security or routing decisions.

## 1. Tenant

A tenant is the top-level administrative ownership boundary in Pulsar. It often represents a company division, platform customer, product family, or environment. This repository uses the built-in `public` tenant.

A tenant contains namespaces, and namespaces contain topics. Permissions can be assigned around tenants, namespaces, or topics. This allows an operator to grant a producer access to publish in one namespace without granting access to unrelated namespaces.

Example hierarchy:

```text
retail-payments tenant
  retail namespace
    payments topic
  audit namespace
    payment-audit topic
```

A tenant is not only a name. In a real deployment it implies ownership and should be included in security, resource quota, billing, and operational decisions.

## 2. Namespace

A namespace is a grouping layer beneath a tenant. It combines policy and resource organization. Topics inside a namespace can share settings such as retention, message TTL, anti-affinity, or replication policy.

The default namespace in this repository is:

```text
public/default
```

A namespace can represent a team or business domain:

```text
public/retail-production
public/retail-staging
retail-team/orders
```

Namespaces help answer “who owns these topics?” and “what defaults apply?” They are administrative units used for permissions and policies. Topic names should remain descriptive while namespaces separate environment or ownership boundaries.

## 3. Topic

A topic is a named destination and data stream. Producers publish messages to it, and consumers receive messages through subscriptions on it.

A full persistent topic name includes three layers:

```text
persistent://public/default/checkout/order-events
```

- `public` is the tenant.
- `default` is the namespace.
- `checkout/order-events` is the topic name.

One topic can have many subscriptions. Each subscription represents a separate delivery view. An inventory subscription and an analytics subscription can read the same order stream independently.

## 4. Partitioned Topic

A partitioned topic is a logical topic divided into multiple internal partition topics. The partitions provide parallelism and are a storage/ordering boundary.

For a topic with three partitions:

```text
persistent://public/default/rides/trip-events
```

Pulsar may manage:

```text
trip-events-partition-0
trip-events-partition-1
trip-events-partition-2
```

A producer routes each message to a partition. A consumer can receive from multiple partitions, and more partitions can allow more consumers to process independently.

Partitioned topics improve throughput and entity ordering but increase operations and complicate ordering. The partition count should match workload demand rather than be chosen as an arbitrary large number.

## 5. Non-Partitioned Topic

A non-partitioned topic has a single partition and is simpler than a partitioned topic. It has one main ordering stream and fewer partition resources.

It is appropriate for low-volume topics, small applications, workloads that do not need partition-level parallelism, and experiments where routing complexity would obscure the learning objective.

A non-partitioned topic can still support multiple consumers and subscriptions. The limitation is partition-level parallelism, not a lack of subscriptions. If throughput grows or independent partitions are required, a partitioned topic may become necessary.

## 6. Subscription

A subscription is a named delivery state attached to a topic. It tells Pulsar what messages to deliver and tracks acknowledgment progress.

A subscription name might represent `inventory-service`, `analytics-service`, `email-workers`, or `module-03-message-observer`.

Subscription types control distribution:

- Exclusive allows one active consumer.
- Shared distributes messages among consumers.
- Failover selects an active consumer with standby consumers.
- Key_Shared distributes by key while preserving key consistency.

A message acknowledged on `inventory-service` is not necessarily acknowledged on `analytics-service`. Each subscription has independent cursor and backlog state.

## 7. Producer

A producer is a Pulsar client object that publishes to a topic. It can be configured with batching, compression, routing mode, partition key, send timeout, and access mode.

The lifecycle is:

1. Create the Pulsar client.
2. Create or obtain the producer.
3. Send messages.
4. Wait for send completion or handle exceptions.
5. Close the producer.
6. Close the client.

A producer should not be recreated for every message in a high-throughput application. Reusing one producer avoids connection and internal-producer setup overhead.

## 8. Consumer

A consumer is a Pulsar client object that receives messages from a subscription. It maintains a connection to the broker and receives dispatched messages.

A consumer application decides subscription name, whether consumers share work or receive independent copies, receive and timeout behavior, acknowledgment strategy, and reconnection and shutdown behavior.

Closing a consumer does not delete the subscription or necessarily discard the backlog. Durable subscription progress can remain until messages are acknowledged or policies cause removal.

## 9. Message

A Pulsar message contains a payload and metadata. The payload should represent a meaningful business event or task. Metadata controls routing or helps consumers identify context.

Example payload:

```json
{
  "order_id": "order-3001",
  "stage": "packed",
  "quantity": 2
}
```

Example metadata:

```text
partition key: order-3001
properties: tenant=retail, region=eu-west
```

Avoid duplicating large business data in properties. Properties are for small lookup metadata. Avoid placing dynamic business values in the topic name. Topic names describe a stable stream, while payload and properties describe the event.

## 10. Message ID

A Pulsar Message ID identifies a published or received message in the broker. It does not need to be a human-friendly application identifier.

A Message ID can help diagnose persistence and partition placement. It may contain ledger and entry components for a stored message and partition information for a partitioned topic. The application should usually use a separate business ID such as `order-3001` for duplicate detection and processing logic.

Important distinction:

- `order-3001` is a business key and may appear repeatedly for one order lifecycle.
- The Message ID identifies an individual delivered message instance in Pulsar.

Log the Message ID for debugging and store the business key for idempotency or audit tracing.

## 11. Schema

A schema describes the structure and type of a message payload. Schema support helps producers and consumers agree on format before data is exchanged.

Pulsar supports bytes with no semantic validation and typed JSON, Avro, or Protobuf schemas. A schema is useful when multiple teams consume the same data, fields are expected to be stable, validation should happen at the client boundary, or schema evolution must be controlled.

A JSON payload with no schema may still parse correctly, but the producer and consumer rely on application convention. A typed schema provides stronger validation and compatibility rules.

These introductory examples use JSON bytes intentionally so routing and subscription behavior remain visible.

## 12. Key

A key is an application-defined routing or ordering value attached to a message. It is commonly used for entity IDs such as an order, ride, account, or device.

Given a stable key:

```text
order-3001
order-3001
order-3001
```

Pulsar can place all lifecycle events on the same partition. This allows related events to maintain sequence while unrelated orders may be distributed elsewhere.

A key does not mean every key gets a dedicated partition. The number of partitions is fixed, and multiple keys can hash to the same partition.

## 13. Properties

Properties are application-defined string key/value metadata attached to a message. They are useful for lookup context or debugging delivery without parsing the full payload.

Example:

```text
region=eu-west
tenant=retail
priority=normal
```

Properties are visible to the consumer and can be logged or used in routing policies. They should not contain secrets. For nested structured data or schema evolution requirements, put the data in a typed payload instead.

## 14. Metadata

Metadata describes the message or routing context. It can include message ID, publish timestamp, event timestamp, partition key, ordering key, properties, replication state, and topic name.

Not all metadata is business content. A publish timestamp represents when Pulsar or the producer published it, while an event timestamp represents when the application event occurred.

Correct metadata design makes tracing, partitioning, filtering, and debugging easier. Incorrect metadata can create hot partitions or expose sensitive information in logs.

## 15. Acknowledgment

Acknowledgment means the consumer successfully processed a message for a subscription. Pulsar can advance the cursor and avoid delivering that message again in normal successful processing.

The acknowledgment should follow the business operation. If the operation is a database write, acknowledge after the database commit. If the operation publishes a follow-up event, acknowledge according to the intended consistency boundary.

Multiple consumers can connect to a subscription, but each acknowledgment applies to the subscription view rather than to a separate consumer instance.

## 16. Negative Acknowledgment

Negative acknowledgment tells the broker that the message should be retried without waiting for the acknowledgment timeout. It does not guarantee immediate redelivery and does not remove the message for every subscriber.

Use negative acknowledgment for recoverable failures such as a temporarily unavailable downstream service or a rolled-back database transaction. For permanent invalid data, continuing to redeliver immediately can create an infinite loop. Use validation, retry limits, retry topics, or dead-letter topics.

## 17. Retention

Retention determines how long a topic may retain messages and whether acknowledged messages remain available for replay. Unacknowledged messages remain for subscription delivery, while retained messages may be available after acknowledgment according to policy.

Retention is useful for replay, missed processing recovery, auditing, and rebuilding derived data stores. It is not unlimited and consumes storage and cost. Set retention according to recovery, audit, compliance, and replay requirements.

## 18. TTL

Time to live specifies how long a message remains eligible for a consumer. Once TTL expires, Pulsar can prevent the expired message from being delivered according to the policy.

TTL is suitable for temporary authentication challenges, short-lived cache refresh commands, or real-time activity updates that become useless after a few minutes.

TTL is not a replacement for acknowledgment. A message can be permanently important for an audit even if its delivery window is short. Retention governs stored availability, while TTL governs delivery lifetime.

## Example connection

The checkout example creates a persistent topic beneath `public/default/checkout`. It demonstrates durable order events versus ephemeral live activity. The metadata lab demonstrates keys, properties, message IDs, acknowledgment, and negative acknowledgment.
