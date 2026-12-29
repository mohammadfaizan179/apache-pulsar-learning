# Apache Pulsar Roadmap

Work through the modules in order. For each module, use a small runnable example,
record observations, and change one variable at a time.

## 1. Messaging Fundamentals

1. Message
2. Producer
3. Consumer
4. Topic
5. Queue vs Pub/Sub
6. Message Broker
7. Message Acknowledgment
8. Message Ordering
9. Message Delivery Semantics
10. At-most-once Delivery
11. At-least-once Delivery
12. Exactly-once Processing

**Coding examples:** `module_01_messaging_foundations/`

## 2. Apache Pulsar Basics

1. What is Apache Pulsar
2. Pulsar Architecture
3. Pulsar Components
4. Pulsar vs Kafka
5. Pulsar Use Cases
6. Pulsar Concepts
7. Pulsar Terminology
8. Pulsar Installation
9. Pulsar Standalone Mode
10. Pulsar Cluster Mode
11. Pulsar CLI
12. Pulsar Admin CLI
13. Pulsar Manager

**Theory and coding examples:** `module_02_apache_pulsar_basics/`

## 3. Core Pulsar Concepts

1. Tenant
2. Namespace
3. Topic
4. Partitioned Topic
5. Non-Partitioned Topic
6. Subscription
7. Producer
8. Consumer
9. Message
10. Message ID
11. Schema
12. Key
13. Properties
14. Metadata
15. Acknowledgment
16. Negative Acknowledgment
17. Retention
18. TTL

**Coding examples:** `module_03_core_pulsar_concepts/examples/example_01_topic_types_namespaces/`

## 4. Topics & Partitions

1. Topic Naming
2. Persistent Topics
3. Non-Persistent Topics
4. Partitioned Topics
5. Partition Routing
6. Message Keys
7. Key-Based Routing
8. Round-Robin Routing
9. Custom Routing
10. Partition Scaling
11. Partitioned Topic Management

**Theory and coding examples:** `module_04_topics_and_partitions/`

## 5. Subscriptions

1. Subscription Types
2. Exclusive Subscription
3. Shared Subscription
4. Failover Subscription
5. Key_Shared Subscription
6. Subscription Cursor
7. Subscription Position
8. Subscription Initial Position
9. Subscription Modes
10. Subscription Redelivery

**Theory and coding examples:** `module_05_subscriptions/`

## 6. Message Processing

1. Acknowledgment
2. Cumulative Acknowledgment
3. Individual Acknowledgment
4. Negative Acknowledgment
5. Redelivery
6. Retry Messages
7. Dead Letter Topics
8. Acknowledgment Timeout
9. Message Deduplication
10. Message Ordering
11. Delayed Message Delivery

## 7. Pulsar Clients

1. Pulsar Client Architecture
2. Producer API
3. Consumer API
4. Reader API
5. Consumer Configuration
6. Producer Configuration
7. Batch Messaging
8. Compression
9. Asynchronous Messaging
10. Synchronous Messaging
11. Connection Management
12. Reconnection
13. Backoff Policies

## 8. Schemas & Serialization

1. Serialization
2. Deserialization
3. Pulsar Schema
4. JSON Schema
5. Avro
6. Protobuf
7. Protobuf Native
8. Schema Registry
9. Schema Compatibility
10. Schema Evolution
11. Schema Validation

## 9. Storage Architecture

1. Apache BookKeeper
2. Bookie
3. Ledger
4. Entry
5. Journal
6. Entry Log
7. Managed Ledger
8. Cursor
9. Storage Separation
10. Segment Management
11. Data Replication
12. Storage Durability

## 10. Pulsar Architecture Internals

1. Broker
2. BookKeeper
3. ZooKeeper / Metadata Store
4. Metadata Store
5. Proxy
6. Topic Ownership
7. Bundle
8. Namespace Bundle
9. Bundle Assignment
10. Load Balancing
11. Ownership Transfer
12. Broker Discovery
13. Service Discovery

## 11. Apache BookKeeper

1. BookKeeper Architecture
2. Bookie Architecture
3. Ledger Creation
4. Ledger Replication
5. Ensemble Size
6. Write Quorum
7. Ack Quorum
8. Ledger Recovery
9. Bookie Failure
10. Ledger Metadata
11. Bookie Storage
12. Journal
13. Entry Log
14. Garbage Collection
15. Disk Failure Handling

## 12. Pulsar Clustering

1. Cluster Architecture
2. Multi-Broker Deployment
3. Multi-Bookie Deployment
4. Metadata Store
5. Cluster Configuration
6. Broker Discovery
7. Load Balancing
8. Failure Detection
9. Failover
10. Cluster Expansion
11. Cluster Shrinking

## 13. Multi-Tenancy

1. Tenants
2. Namespaces
3. Namespace Policies
4. Resource Quotas
5. Namespace Isolation
6. Tenant Permissions
7. Tenant Administration
8. Namespace Administration

## 14. Security

1. Authentication
2. Authorization
3. TLS
4. mTLS
5. JWT Authentication
6. OAuth 2.0
7. Authentication Providers
8. Authorization Policies
9. Role-Based Access
10. Tenant-Level Security
11. Namespace-Level Security
12. Topic-Level Security

## 15. Performance

1. Throughput
2. Latency
3. Producer Batching
4. Consumer Batching
5. Compression
6. Message Size
7. Partition Count
8. Bookie Performance
9. Broker Performance
10. Network Performance
11. Disk Performance
12. Memory Management
13. JVM Tuning
14. Load Testing
15. Benchmarking

## 16. Reliability & Fault Tolerance

1. Broker Failure
2. Bookie Failure
3. Metadata Store Failure
4. Network Failure
5. Message Redelivery
6. Data Replication
7. Quorum
8. Failover
9. Recovery
10. Disaster Recovery
11. Data Loss Scenarios
12. High Availability

## 17. Replication

1. Geo-Replication
2. Cluster Replication
3. Replication Policies
4. Replication Metrics
5. Replication Backlog
6. Replication Failures
7. Cross-Region Replication
8. Disaster Recovery Architecture

## 18. Advanced Messaging

1. Transactions
2. Pulsar Transactions
3. Transaction Coordinator
4. Transaction Log
5. Atomic Message Processing
6. Exactly-Once Processing
7. Transactional Acknowledgments
8. Transactional Consumption
9. Transactional Production
10. Transaction Timeout

## 19. Advanced Features

1. Functions
2. Pulsar Functions
3. Function Workers
4. Sources
5. Sinks
6. Connectors
7. Pulsar IO
8. Tiered Storage
9. Offloading
10. Compaction
11. Topic Compaction
12. Key-Based Compaction
13. Delayed Delivery
14. Message Deduplication

## 20. Pulsar Functions

1. Function Architecture
2. Function Runtime
3. Function Workers
4. Function Deployment
5. Function Configuration
6. Function State
7. Function Processing Guarantees
8. Function Scaling
9. Function Monitoring

## 21. Pulsar IO

1. Source Connectors
2. Sink Connectors
3. Connector Architecture
4. Connector Configuration
5. Connector Deployment
6. Connector Scaling
7. Custom Connectors
8. Database Connectors
9. Kafka Connectors
10. Cloud Storage Connectors

## 22. Tiered Storage

1. Storage Offloading
2. Offload Policies
3. S3 Storage
4. GCS Storage
5. Azure Blob Storage
6. Offload Thresholds
7. Offload Deletion
8. Long-Term Message Retention

## 23. Operations

1. Pulsar Configuration
2. Broker Configuration
3. BookKeeper Configuration
4. Metadata Store Configuration
5. Namespace Policies
6. Resource Management
7. Cluster Management
8. Topic Management
9. Subscription Management
10. Partition Management
11. Broker Maintenance
12. Bookie Maintenance

## 24. Monitoring & Observability

1. Pulsar Metrics
2. Prometheus
3. Grafana
4. Broker Metrics
5. Bookie Metrics
6. Topic Metrics
7. Producer Metrics
8. Consumer Metrics
9. Subscription Metrics
10. Backlog Monitoring
11. Latency Monitoring
12. Error Monitoring
13. Distributed Tracing
14. Logging

## 25. Kubernetes

1. Pulsar on Kubernetes
2. Kubernetes Operator
3. Apache Pulsar Helm Charts
4. StatefulSets
5. Persistent Volumes
6. Storage Classes
7. Kubernetes Networking
8. Pulsar Cluster Scaling
9. Rolling Upgrades
10. Pulsar on Kubernetes Production Architecture

## 26. Advanced Architecture

1. Large-Scale Pulsar Architecture
2. Multi-Cluster Architecture
3. Multi-Region Architecture
4. Active-Active Architecture
5. Active-Passive Architecture
6. Disaster Recovery
7. Capacity Planning
8. Failure Domain Design
9. Storage Architecture
10. Network Architecture
11. Scaling Strategies
12. Cost Optimization

## 27. Internals & Source Code

1. Pulsar Broker Internals
2. Topic Ownership Internals
3. Managed Ledger Internals
4. Cursor Internals
5. Dispatcher Internals
6. Consumer Flow Control
7. Producer Flow Control
8. BookKeeper Internals
9. Replication Internals
10. Transaction Internals
11. Metadata Store Internals
12. Pulsar Source Code Architecture
13. Pulsar Protocol
14. Binary Wire Protocol
15. Performance-Critical Code Paths

## 28. Production-Level Expertise

1. Capacity Planning
2. Performance Tuning
3. Cluster Sizing
4. Failure Analysis
5. Incident Response
6. Data Recovery
7. Disaster Recovery
8. Zero-Downtime Upgrades
9. Security Hardening
10. Observability Architecture
11. Cost Optimization
12. Production Troubleshooting
13. Architecture Design
14. Pulsar vs Kafka Architecture Decisions
15. Pulsar Production Best Practices

**Milestone:** present a production-ready architecture with durability, availability,
security, observability, scaling, recovery, and operational runbooks.