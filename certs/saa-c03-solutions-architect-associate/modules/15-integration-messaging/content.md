# Integration & Messaging: SQS, SNS, Kinesis, Amazon MQ

SAA-C03 · Module 15 · questions in [questions.md](questions.md) · answers in [answers.md](answers.md)

## Exam relevance

| Task | What the exam tests here |
|---|---|
| 2.1 Design scalable and loosely coupled architectures | Using a queue to decouple tiers, fan-out with SNS + SQS, FIFO vs standard, dead-letter queues, picking SQS vs SNS vs Kinesis vs Amazon MQ |
| 3.2 Design high-performing and elastic compute solutions | Scaling consumers (EC2 Auto Scaling, Lambda, ECS) on queue depth, visibility timeout tuning, long polling, batching |
| 3.5 Determine high-performing data ingestion and transformation solutions | Kinesis Data Streams shards and capacity modes, Amazon Data Firehose delivery to S3/Redshift/OpenSearch, format conversion, near-real-time vs real-time |

Typical exam signals: "decouple", "spikes in traffic", "orders must be processed exactly once and in order",
"one event must reach several systems", "real-time analytics with replay", "load streaming data into S3
with the least operational overhead", "migrate an on-premises application that uses AMQP / JMS / MQTT".

## Core concepts

### Synchronous vs asynchronous communication

- Synchronous (service calls service directly) breaks when one side is slow, down, or overwhelmed by a spike.
- Asynchronous messaging puts a managed buffer between producer and consumer so each side scales and
  fails independently. Three models: **queue** (SQS), **pub/sub** (SNS), **stream** (Kinesis).

### Amazon SQS (Simple Queue Service)

Fully managed, serverless queue. Producers send, consumers **poll** (pull), process, then **delete**.

| Property | Standard queue | FIFO queue |
|---|---|---|
| Throughput | Nearly unlimited | 300 API calls/s per action (3,000 msg/s with batches of 10); high-throughput mode goes much higher (tens of thousands of TPS in large Regions) |
| Delivery | At least once (occasional duplicates) | Exactly-once processing (deduplication within a 5-minute window) |
| Ordering | Best effort | Strict, per **message group ID** |
| Name | Any | Must end in `.fifo` |

Key numbers and settings:

- **Message size**: up to **1 MiB** (raised from 256 KiB in August 2025). Bigger payloads: store in S3 and send a
  pointer (SQS Extended Client Library).
- **Retention**: default 4 days, configurable 60 seconds to **14 days**.
- **ReceiveMessage** returns up to **10 messages** per call. Batch APIs (SendMessageBatch, DeleteMessageBatch) take up to 10.
- **Visibility timeout**: default **30 s**, max **12 hours**. A received message is hidden from other consumers
  until it is deleted or the timeout expires. Too short = duplicates; too long = slow retry after a crash.
  A consumer that needs more time calls **ChangeMessageVisibility**.
- **Long polling**: `WaitTimeSeconds` 1 to **20 s** (per call, or `ReceiveMessageWaitTimeSeconds` on the queue).
  Fewer empty responses, fewer API calls, lower cost and latency. Short polling (0) samples a subset of servers.
- **Delay queue**: postpone delivery of new messages 0 to **15 minutes** (queue default or per-message timer on standard queues).
- **Dead-letter queue (DLQ)**: after `maxReceiveCount` failed receives, a message moves to the DLQ for analysis.
  DLQ type must match the source (FIFO DLQ for a FIFO queue). Use **DLQ redrive** to move messages back
  after fixing the bug. Set the DLQ retention longer than the source queue.
- **FIFO deduplication**: explicit `MessageDeduplicationId` or **content-based deduplication** (SHA-256 of body).
- **Message group ID**: ordering scope. Different groups can be processed in parallel by different consumers,
  so use many group IDs (for example one per customer) to scale a FIFO queue.
- **Fair queues** (July 2025, standard queues): send a message group ID as a tenant ID and SQS reduces
  "noisy neighbour" dwell time for other tenants. No ordering is implied.
- **Security**: HTTPS in transit; at rest with **SSE-SQS** (SQS-managed keys, default for new queues) or
  **SSE-KMS**; client-side encryption if required. Access with IAM policies plus **SQS access policies**
  (resource policies) for cross-account access and to let SNS, S3 or EventBridge send to the queue.
  Use a VPC interface endpoint to reach SQS without internet access.

Scaling consumers:

- **EC2 Auto Scaling**: scale on the CloudWatch metric `ApproximateNumberOfMessagesVisible`, ideally as a
  custom "backlog per instance" metric with target tracking.
- **Lambda event source mapping**: Lambda polls the queue for you, scales pollers automatically, deletes
  messages on success, supports partial batch responses. For FIFO, Lambda scales up to the number of active message groups.
- **ECS service auto scaling** on queue depth (see Module 16).
- SQS as a **write buffer** in front of a database: the front end enqueues, workers insert at a steady rate, no lost writes during spikes.

### Amazon SNS (Simple Notification Service)

Pub/sub. A publisher sends one message to a **topic**; SNS **pushes** a copy to every subscription.

- Subscribers: SQS, Lambda, Amazon Data Firehose, HTTP/S endpoints, email, SMS, mobile push (APNs, FCM, ADM via
  platform applications and endpoints).
- Up to **12,500,000 subscriptions per standard topic**, **100,000 standard topics** per account (default).
- Many AWS services publish to SNS: CloudWatch alarms, AWS Budgets, S3 event notifications, Auto Scaling,
  CloudFormation, RDS event subscriptions, AWS DMS, and so on.
- **Message filtering**: a JSON **filter policy** on a subscription (on message attributes or message body)
  so each subscriber receives only matching messages. No filter policy = receives everything.
- **Delivery retries** and per-subscription **DLQ** (an SQS queue) for undeliverable messages.
- **Message size**: 256 KiB by default; since September 2026 a topic can opt in to payloads up to 1 MiB via
  the `MaximumMessageSize` attribute. Larger: Extended Client Library with S3.
- **Security**: HTTPS, SSE with KMS, IAM policies and **SNS access policies** (topic resource policies)
  for cross-account publishing and to let services such as S3 publish.
- SNS does not store messages for later reading. If a subscriber is down, retries apply, then the DLQ.
  For durability and replay, subscribe an SQS queue (or Firehose to S3).

**FIFO topics**: ordering by message group ID and deduplication, like SQS FIFO. Subscribers can be SQS
FIFO or standard queues only (no Lambda/HTTP/email directly). Default 300 msg/s per message group and
3,000 msg/s per topic; **high-throughput mode** (January 2025, `FifoThroughputScope=MessageGroup`) gives
standard-topic-like throughput with deduplication scoped per message group.
FIFO topics also support **message archiving and replay** (archive policy up to 365 days; a subscription
replay policy redelivers archived messages, for example to a newly added queue).

### Fan-out pattern (SNS + SQS)

Publish once to SNS, subscribe several SQS queues. Each queue gets its own copy and its own consumers,
retries and persistence. Add new consumers later by adding queues. The **SQS queue access policy must
allow the SNS topic to send**. Works cross-account and cross-Region.

- **S3 event fan-out**: an S3 event notification can have only one destination per event type + prefix
  combination (that does not overlap). To feed several queues from the same event, send it to SNS (or to
  EventBridge) and fan out.
- **SNS + Firehose**: SNS can deliver to Amazon Data Firehose, which then lands data in S3 or any Firehose destination (archive every notification).
- **SNS FIFO + SQS FIFO**: fan-out with ordering and deduplication.

### Amazon Kinesis Data Streams (KDS)

Real-time streaming storage. Producers put **records** (partition key + data blob) into **shards**;
many consumers read the same data independently.

- **Retention**: 24 hours default, up to **365 days**. Data is immutable until it expires (cannot delete
  individual records). Consumers can **replay** from any point in the retention window.
- **Ordering**: per **partition key** within a shard. A "hot" partition key overloads one shard.
- **Record size**: up to 1 MiB by default; since October 2025 a stream can be configured for records
  up to **10 MiB** (meant for occasional large records; per-shard limits unchanged).
- **Provisioned mode**: you choose the shard count. Per shard: **1 MB/s or 1,000 records/s in**, **2 MB/s out**
  (shared across standard consumers). Pay per shard-hour. Scale by splitting/merging shards (UpdateShardCount).
- **On-demand mode**: no capacity planning. New streams start at 4 MB/s write / 8 MB/s read and
  scale to double the peak of the last 30 days. Pay per stream-hour plus per GB. Since November 2025 an
  account can choose **On-demand Advantage** (warm throughput, different pricing) instead of On-demand Standard.
- **Consumers**: shared throughput (GetRecords, pull, 2 MB/s per shard shared, max 5 GetRecords calls/s/shard),
  or **enhanced fan-out** (push over HTTP/2, **2 MB/s per shard per consumer**, ~70 ms latency).
- Producers: AWS SDK, Kinesis Producer Library (KPL, batching/aggregation), Kinesis Agent, AWS IoT, CloudWatch Logs subscriptions.
- Consumers: Kinesis Client Library (KCL, uses a DynamoDB table for checkpoints), Lambda, Firehose,
  Amazon Managed Service for Apache Flink (formerly Kinesis Data Analytics).
- Security: IAM, KMS encryption at rest, HTTPS, VPC interface endpoints.
- `ProvisionedThroughputExceededException`: retry with exponential backoff, add shards, or use better (higher-cardinality) partition keys.

### Amazon Data Firehose (formerly Kinesis Data Firehose)

Fully managed, serverless **delivery** service. No shards, no consumer code, scales automatically, pay for data processed.

- Sources: Direct PUT (SDK, Kinesis Agent), Kinesis Data Streams, Amazon MSK, CloudWatch Logs, AWS IoT, SNS, EventBridge.
- Destinations: **Amazon S3**, **Amazon Redshift** (via an S3 copy), **Amazon OpenSearch Service** (and Serverless),
  **Apache Iceberg tables** in S3 (2024, including S3 Tables), Snowflake, Splunk and other partners (Datadog,
  New Relic, MongoDB...), and any **custom HTTP endpoint**.
- **Near real time**: buffers by size (1 to 128 MiB) and time (0 to 900 s). Zero buffering (since Dec 2023)
  is possible for several destinations, but Firehose is still described as near real time on the exam.
- Optional **Lambda transformation**, built-in **format conversion** (JSON to **Parquet / ORC** using a Glue
  Data Catalog schema), compression (GZIP, Snappy, ZIP), **dynamic partitioning** into S3 prefixes.
- Failed records or all records can be backed up to an S3 bucket.
- No data storage and **no replay**: once delivered, it is gone from Firehose. Max record 1,000 KiB.

### Amazon MQ

Managed **message broker** for **Apache ActiveMQ** and **RabbitMQ**. Use it when an application already speaks
open protocols (**AMQP, MQTT, OpenWire, STOMP, WSS, JMS**) and you want to migrate without rewriting it for SQS/SNS.

- Runs on broker instances (you pick instance type), so it does not scale like serverless SQS/SNS.
- Provides both queues (point-to-point) and topics (pub/sub) in one broker.
- **High availability**: ActiveMQ **active/standby** broker pair across two AZs with shared durable storage
  (Amazon EFS) and automatic failover (clients use a failover URL). RabbitMQ **cluster deployment**: three nodes across three AZs.
- 2026: RabbitMQ 4.2 and 4.3 supported with in-place upgrade from 3.13, ActiveMQ 5.19; mutual TLS auth for RabbitMQ.

## Decision tables

### Which messaging service?

| Scenario says | Pick |
|---|---|
| Decouple two tiers, absorb spikes, workers pull at their own pace | SQS standard |
| Strict order + no duplicates (payments, ledger, inventory) at moderate rate | SQS FIFO (message group ID per entity) |
| One event must reach many independent consumers | SNS topic fan-out to SQS queues |
| Fan-out with ordering and dedup | SNS FIFO topic + SQS FIFO queues |
| Subscribers want only some messages | SNS subscription filter policy |
| Real-time analytics, multiple consumers reading the same data, replay | Kinesis Data Streams |
| Load streaming data into S3 / Redshift / OpenSearch / Splunk / HTTP with no code | Amazon Data Firehose |
| Convert JSON stream to Parquet in S3 | Firehose record format conversion |
| On-premises app uses AMQP, MQTT, STOMP, OpenWire, JMS; lift and shift | Amazon MQ |
| Push notification to phones, SMS, email | SNS |
| Kafka-compatible | Amazon MSK (distractor territory here) |

### SQS vs SNS vs Kinesis

| | SQS | SNS | Kinesis Data Streams |
|---|---|---|---|
| Model | Queue, consumer pulls | Pub/sub, SNS pushes | Stream, consumers pull (or EFO push) |
| After consumption | Message deleted | Not stored | Stays until retention expires; replay |
| Consumers of one message | One (per queue) | All subscribers | Many applications |
| Ordering | FIFO queues only | FIFO topics only | Per shard (partition key) |
| Capacity | No provisioning | No provisioning | Provisioned shards or on-demand |
| Max retention | 14 days | none | 365 days |

### Kinesis Data Streams vs Amazon Data Firehose

| | Kinesis Data Streams | Amazon Data Firehose |
|---|---|---|
| Purpose | Collect and store streams for custom processing | Deliver streams to destinations |
| Latency | Real time (~200 ms; ~70 ms with EFO) | Near real time (buffered) |
| Code | You write producers and consumers | Configuration only, optional Lambda |
| Scaling | Shards or on-demand | Automatic |
| Storage / replay | 1 to 365 days, replay | None, no replay |

### SQS tuning symptoms

| Symptom | Fix |
|---|---|
| Messages processed twice because processing takes longer than 30 s | Raise visibility timeout (or ChangeMessageVisibility heartbeat) |
| Many empty ReceiveMessage responses, high cost | Long polling (WaitTimeSeconds up to 20) |
| Poison message keeps failing and blocking | Dead-letter queue with maxReceiveCount |
| Need to delay processing of each new message by a few minutes | Delay queue / message timer (max 15 min) |
| Payload larger than 1 MiB | Store in S3, send pointer (Extended Client Library) |
| FIFO queue too slow | Batching, high-throughput mode, more message group IDs |
| Workers fall behind during peaks | Auto Scaling on queue depth (backlog per instance) |

## Architecture patterns

```
Web tier (ASG) --SendMessage--> SQS queue --poll--> Worker tier (ASG scaled on backlog per instance) --> RDS
                                   |
                                   +--> DLQ after N failed receives
```

```
           +--> SQS (fraud)     --> Lambda
Order -->  SNS topic --> SQS (shipping)  --> ECS service
           +--> SQS (analytics, filter: state=placed) --> EC2 workers
           +--> Firehose --> S3 archive
```

```
Clickstream --> Kinesis Data Streams --+--> Lambda (real-time alerts)
                                       +--> Managed Service for Apache Flink (windowed aggregates)
                                       +--> Firehose --> S3 (Parquet, partitioned) --> Athena
```

```
On-prem app (JMS/AMQP) --> Amazon MQ (active broker, AZ-a) <== shared EFS ==> (standby broker, AZ-b)
```

## Recent changes

- **Amazon Data Firehose** is the current name of Kinesis Data Firehose (renamed Feb 2024).
  **Amazon Managed Service for Apache Flink** replaced Kinesis Data Analytics (Aug 2023).
- **SQS max message size 1 MiB** (Aug 2025, previously 256 KiB). The slide figure of 1,024 KB matches this.
- **SQS fair queues** for multi-tenant standard queues (Jul 2025).
- **SQS FIFO high-throughput** quotas raised several times (up to 70,000 TPS per API action in the largest Regions).
- **SNS FIFO** default raised to 3,000 msg/s per topic (Nov 2023) and **high-throughput mode** (Jan 2025).
  The slide statement that FIFO topics have the "same throughput as SQS FIFO" is now an oversimplification.
- **SNS FIFO message archiving and replay** (Oct 2023).
- **SNS 1 MiB payloads** as an opt-in per topic (Sep 2026); default remains 256 KiB.
- **Kinesis Data Streams**: records up to 10 MiB (Oct 2025), on-demand streams can scale to 10 GB/s
  write in large Regions, **On-demand Advantage** mode with warm throughput (Nov 2025).
- **Firehose**: zero buffering option (Dec 2023), Apache Iceberg tables destination (2024).
- **Amazon MQ**: RabbitMQ 4.2/4.3, in-place upgrade from 3.13 (2026), ActiveMQ 5.19.

Exam-lag note: the exam guide in force is v1.1 (Oct 2026), and exam items are written months earlier.
Features from roughly mid-2026 on (SNS 1 MiB opt-in, RabbitMQ 4.3) are listed here for awareness only; no
question in this module depends on them, and questions about message size work with both the old and new limits.

## Exam traps

- **Visibility timeout vs delay queue vs retention**: visibility hides a message *after* it is received;
  delay hides it *before* first delivery; retention is how long it can sit unconsumed.
- **Long polling** reduces empty responses and cost; it is not the same as a longer visibility timeout.
- **FIFO limits** quoted on the exam are usually "300 msg/s, 3,000 with batching". If a scenario needs more
  and does not need ordering, standard queue + idempotent consumers is the answer.
- **SNS alone is not durable storage**. If subscribers may be offline, put SQS behind SNS.
- **Fan-out access**: forgetting the SQS queue policy that allows `sns.amazonaws.com` to SendMessage is a classic misconfiguration.
- **Firehose is not real time** and cannot replay; **Kinesis Data Streams** is not a delivery service to S3 by itself.
- Kinesis ordering is per **shard/partition key**, not global. Throttling with a few hot keys = fix the partition key, not just add shards.
- **Amazon MQ** answers only when the scenario mentions existing protocols (AMQP, MQTT, JMS...) or migrating
  an existing broker. For new cloud-native designs, SQS/SNS scale better with less overhead.
- Lambda consuming SQS: set the queue visibility timeout to at least **6x the function timeout**
  (AWS recommendation) to avoid duplicate processing.
- EventBridge is also a pub/sub bus (Module 22); the exam picks SNS for high fan-out notifications, mobile/SMS/email,
  and EventBridge for event routing with rules from AWS services and SaaS.

## Key takeaways

- SQS = queue, pull, delete after processing, 14-day max retention, 1 MiB max message.
- Standard = at least once, best-effort order, unlimited throughput. FIFO = order per group, exactly-once, 300/3,000 msg/s baseline.
- Visibility timeout default 30 s (max 12 h); ChangeMessageVisibility to extend.
- Long polling up to 20 s cuts empty receives and cost.
- DLQ after maxReceiveCount; redrive back to source when fixed.
- Delay queues up to 15 minutes.
- Scale workers on queue depth (backlog per instance) with target tracking.
- SNS = push to many subscribers; filter policies; up to 12.5 million subscriptions per topic.
- SNS + SQS fan-out needs an SQS access policy allowing the topic.
- S3 event to many consumers = S3 -> SNS (or EventBridge) -> many SQS.
- SNS FIFO topics deliver only to SQS queues.
- KDS: shards 1 MB/s in, 2 MB/s out; retention up to 365 days; replay; ordering per partition key.
- On-demand KDS for unpredictable traffic; provisioned for steady, predictable throughput.
- Enhanced fan-out = 2 MB/s per shard per consumer, push, lower latency.
- Firehose = serverless delivery to S3/Redshift/OpenSearch/Splunk/HTTP, buffered, Parquet/ORC conversion, Lambda transform, no replay.
- Amazon MQ = managed ActiveMQ/RabbitMQ for open protocols; active/standby across AZs for HA.

## Further reading

- SQS Developer Guide: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html
- SQS quotas: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html
- SNS Developer Guide: https://docs.aws.amazon.com/sns/latest/dg/welcome.html
- SNS fan-out to SQS: https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html
- Kinesis Data Streams: https://docs.aws.amazon.com/streams/latest/dev/introduction.html
- KDS quotas: https://docs.aws.amazon.com/streams/latest/dev/service-sizes-and-limits.html
- Amazon Data Firehose: https://docs.aws.amazon.com/firehose/latest/dev/what-is-this-service.html
- Amazon MQ: https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/welcome.html
- SQS FAQ: https://aws.amazon.com/sqs/faqs/
