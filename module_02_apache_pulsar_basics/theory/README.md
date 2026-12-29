# Module 2: Apache Pulsar Basics — Theory

This module provides the architecture and operational vocabulary needed to understand the examples in later modules. The goal is to see how a producer reaches a broker, how data is stored, and how a browser or CLI exposes the same cluster resources.

## 1. What is Apache Pulsar

Apache Pulsar is a distributed messaging and streaming platform. It supports publish/subscribe delivery, queue-like work distribution through subscriptions, partitioned topics, durable message storage, geo-replication, and multiple client languages.

Pulsar separates topic serving from durable storage. Brokers handle client connections and message dispatch. BookKeeper bookies retain persistent messages. A metadata store records cluster and namespace information. This architecture differs from systems that combine serving and storage responsibilities in each broker's local replicated data.

Pulsar is useful when an application needs real-time delivery and independent consumers. For example, a checkout event can be delivered to inventory, analytics, fraud detection, and notification services. Each subscription tracks its own progress, so analytics can be behind or offline without preventing inventory processing.

## 2. Pulsar Architecture

The basic flow is:

1. A producer connects to a broker through the Pulsar protocol.
2. The broker determines the destination topic and partition.
3. Persistent messages are written to BookKeeper ledgers.
4. A consumer connects through a subscription.
5. The broker dispatches messages and tracks acknowledgment progress.

For a partitioned topic, the client can connect to internal partition producers and publish to multiple partition topics. Consumers subscribe to the logical topic and receive from partitions according to consumer configuration.

Pulsar also contains a metadata store, proxy support for deployments that require stable external routing, and management interfaces. Standalone mode combines several functions for development. Cluster mode distributes brokers, bookies, and metadata services across machines.

The architecture separates concerns so each component can scale or fail independently. However, separating components also means the operations team must understand the relationship between broker load, bookie storage, metadata, networking, and client behavior.

## 3. Pulsar Components

The main components are:

- **Broker:** accepts client connections, owns topic serving, dispatches messages, and manages subscriptions.
- **BookKeeper ensemble:** stores persistent message data in ledgers.
- **Bookie:** an individual BookKeeper storage node.
- **Metadata store:** stores cluster configuration and ownership metadata.
- **Proxy:** provides a stable external entry point in deployments that hide broker addresses.
- **Producer:** application component that publishes to a topic.
- **Consumer:** application component that receives through a subscription.
- **Topic:** logical routing and storage address.
- **Subscription:** named cursor and delivery policy for a consumer group.

The components serve different failure and scaling concerns. An application may not interact with BookKeeper directly; it uses the Pulsar client and broker. Operations teams monitor broker, bookie, metadata, network, and client metrics to diagnose end-to-end behavior.

## 4. Pulsar vs Kafka

Pulsar and Kafka are both distributed event platforms, but their concepts and operational models differ.

| Area | Pulsar | Kafka |
|---|---|---|
| Delivery unit | Topics and independent subscriptions | Topics and consumer groups |
| Partition order | Ordered within a partition/key | Ordered within a partition |
| Independent consumers | Each subscription has independent cursor progress | Separate consumer groups use separate offsets |
| Storage model | Brokers plus separate BookKeeper storage | Brokers store partition logs |
| Organization | Tenant, namespace, topic hierarchy | Cluster and topic |

Pulsar subscriptions can represent independent application groups even when they consume the same topic. Kafka consumer groups provide parallel consumers and independent offsets, but ecosystem-specific terminology and operational behavior differ.

Neither system is universally better. Pulsar may be attractive for queue semantics, independent subscriptions, namespace policies, and multi-tenant organization. Kafka may be attractive for organizations already standardized on its ecosystem and operational tooling. Selection should consider ecosystem support, operations skill, retention/replay, ordering, scaling, security, and deployment model.

## 5. Pulsar Use Cases

Pulsar is commonly used for:

- **Event-driven microservices:** publish domain events such as `order.placed` and let multiple services react.
- **Work queues:** distribute image processing, notification, or report-generation jobs among workers.
- **Streaming ingestion:** collect sensor or application activity and process it continuously.
- **Real-time communication:** send live updates to dashboards or connected applications.
- **Geo-distributed applications:** replicate topics and process data across regions.
- **Audit and replay:** retain or replay events for recovery and later processing.

A common production design might publish a checkout event once, deliver it to an inventory subscription, a fraud subscription, and an analytics subscription, and use separate retry and dead-letter handling for each processing group.

## 6. Pulsar Concepts

The central concepts form a hierarchy:

```text
tenant
  namespace
    topic
      partitioned topic
        partition topics
      subscriptions
        cursors and consumers
```

A tenant provides administrative scope. A namespace contains policies and topics. A topic receives messages. A subscription records consumption progress. A consumer processes messages according to that subscription.

Pulsar also differentiates logical and physical resources. A partitioned topic is one logical topic exposed to clients, while each partition is a separate internal topic. The producer or consumer deals with the logical topic, and partition-specific routing occurs behind the client API.

## 7. Pulsar Terminology

Important terms include:

- **Broker:** serves topic and subscription operations.
- **Topic:** named message stream or destination.
- **Partition:** internal unit of parallelism and ordering for a partitioned topic.
- **Producer:** publishes messages.
- **Consumer:** receives messages through a subscription.
- **Subscription:** named cursor representing one delivery view of a topic.
- **Cursor:** records acknowledged or consumed positions.
- **Ledger:** a unit of persistent data managed by BookKeeper.
- **Tenant:** administrative ownership boundary.
- **Namespace:** policy and topic group beneath a tenant.
- **Backlog:** messages pending for a subscription.

Learning these terms prevents confusion between a topic name, subscription name, partition name, and physical broker resource.

## 8. Pulsar Installation

For this repository, Docker Compose is the recommended local installation. It starts a standalone Pulsar broker and Dekaf, a browser-based management interface.

```sh
docker compose up -d
docker compose ps
docker compose logs -f pulsar dekaf
```

The standalone broker exposes the binary protocol on `localhost:6650`, the HTTP admin endpoint on `localhost:8080`, and Dekaf on `localhost:8090`. Containers on the Compose network use `pulsar://pulsar:6650` instead of `localhost:6650`.

Production installation requires separate topology, monitoring, durable storage, authentication, authorization, backup, upgrades, capacity planning, and network controls. A Docker learning environment should not be assumed to satisfy those requirements.

## 9. Pulsar Standalone Mode

Standalone mode runs a broker and supporting learning components as a convenient local process or container. It is designed for development and experiments rather than multi-node resilience.

It is ideal for learning topic creation, producer APIs, consumers, subscriptions, and partitions. It is not evidence that the application will remain available during broker or disk failure.

The local setup retains data in a named Docker volume. Stopping containers preserves data, while `docker compose down -v` removes it. This makes standalone mode useful for resettable experiments.

## 10. Pulsar Cluster Mode

Cluster mode runs multiple brokers and bookies with a metadata store and supports larger throughput and fault tolerance. Clients are configured with the service URL or discovery mechanism and can connect through brokers or a proxy.

A cluster may provide multiple brokers, multiple bookies, ledger replication, namespace bundle distribution, load balancing, broker ownership and failover, and geo-replication. Adding machines does not automatically provide availability. Each component needs failure isolation, quorum, monitoring, and recovery procedures.

Capacity planning should include throughput, message size, partitions, retention, client connections, network traffic, and disk capacity.

## 11. Pulsar CLI

The `pulsar-client` command communicates with Pulsar using the binary protocol. It is useful for manual produce and consume demonstrations.

Typical use cases include publishing a test message, checking whether a consumer can receive from a topic, and testing connectivity without a custom Python program.

The Python examples in this repository are more suitable for learning application lifecycle and acknowledgment behavior because they demonstrate producer closing, consumer closing, receive timeouts, and exception handling.

## 12. Pulsar Admin CLI

The `pulsar-admin` command performs management operations through Pulsar's HTTP administration API. It can inspect brokers, clusters, tenants, namespaces, topics, subscriptions, and policies.

```sh
docker compose exec pulsar bin/pulsar-admin brokers healthcheck
docker compose exec pulsar bin/pulsar-admin tenants list
docker compose exec pulsar bin/pulsar-admin namespaces list public
docker compose exec pulsar bin/pulsar-admin topics list public/default
```

Management operations require permissions in a secured deployment. Topic or subscription deletion can interrupt consumers or remove state, so automation should include confirmation and cleanup procedures.

## 13. Pulsar Manager

Pulsar Manager is a browser management interface for Pulsar resources. This repository uses Dekaf, exposed at `http://localhost:8090`.

A UI helps view tenants and namespaces, inspect topics and partitions, observe subscriptions and backlog counts, explore messages, and check broker status. It complements the CLI and Python client but does not replace monitoring or application observability.

Use the CLI for repeatable automation, the UI for exploration, and application metrics for ongoing health detection.

## How to study this module

Run `docker compose up -d`, verify broker health, publish through the health-demo script, and inspect the topic in Dekaf. Then repeat the operation with `pulsar-admin` and compare the resource view in each interface.
