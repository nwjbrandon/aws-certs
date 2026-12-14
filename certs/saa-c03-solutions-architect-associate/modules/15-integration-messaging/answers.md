# Answers: Integration & Messaging: SQS, SNS, Kinesis, Amazon MQ

SAA-C03 · Module 15 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** An SQS standard queue buffers orders durably, so the web tier can keep accepting them while the order service catches up at its own pace. SQS is serverless with nearly unlimited throughput, so there is nothing to provision, which gives the least operational overhead.

**Why not the others:**
- A: Kinesis works as a buffer but needs shard capacity planning in provisioned mode and consumer checkpointing, which is more overhead than a queue for simple work distribution.
- C: SNS pushes to the HTTPS endpoint. If the order service is overwhelmed, deliveries fail and are retried for a limited time; SNS is not a buffer that holds work until the consumer is ready.
- D: Keeps the tiers tightly coupled. Bigger instances only raise the ceiling, and a spike above it still drops orders.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html

---

### Q2
**Answer:** A

**Why A:** After a consumer receives a message, it is hidden only for the visibility timeout (default 30 seconds). If processing takes 2 minutes, the message becomes visible again and another worker receives it. Setting the visibility timeout above the maximum processing time (or extending it with ChangeMessageVisibility) prevents this.

**Why not the others:**
- B: Long polling reduces empty responses. It does not change how long a received message stays hidden.
- C: A delivery delay hides messages before their first delivery, not while they are being processed.
- D: Retention controls how long unconsumed messages are kept, which has nothing to do with duplicates.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html

---

### Q3
**Answer:** C

**Why C:** Setting ReceiveMessageWaitTimeSeconds above 0 enables long polling at the queue level. Each ReceiveMessage call waits up to 20 seconds for a message to arrive, which removes most empty responses and the charges for them, without code changes.

**Why not the others:**
- A: Asking for fewer messages per call increases the number of calls, which raises cost.
- B: Visibility timeout affects messages already received, not empty polls.
- D: A delivery delay postpones message availability and slows processing, while consumers keep polling an apparently empty queue.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-short-and-long-polling.html

---

### Q4
**Answer:** D

**Why D:** FIFO queues give strict ordering within a message group and exactly-once processing through deduplication. Using the account ID as the message group ID keeps each account's transactions in order while different accounts are processed in parallel. 200 messages per second is within FIFO limits even without batching.

**Why not the others:**
- A: Standard queues give best-effort ordering, so the order per account is not guaranteed; deduplication in code also adds work.
- B: SNS standard topics provide no ordering or deduplication.
- C: A random partition key spreads one account's records across shards, losing ordering per account. Kinesis also does not deduplicate.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fifo-queues.html

---

### Q5
**Answer:** B, D

**Why B, D:** This is the SNS-to-SQS fan-out pattern. The publisher sends each event once to an SNS topic, and each service gets its own SQS queue subscribed to that topic. The queue stores messages for up to 14 days, so a service that is down for hours loses nothing. A new service only needs a new queue and subscription.

**Why not the others:**
- A: Direct HTTPS subscriptions are retried for a limited period only. A service offline for hours could miss events (unless a DLQ catches them, which is not a normal consumption path).
- C: With one shared queue, each message goes to only one consumer, so each service would see only some of the events.
- E: Firehose delivers to storage and analytics destinations, not to several application services as an event bus.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html

---

### Q6
**Answer:** B

**Why B:** AWS recommends scaling queue workers on a backlog-per-instance metric: the number of visible messages divided by the number of running instances, tracked against a target derived from the acceptable latency and processing time. This scales directly with the work waiting, not with a lagging indicator.

**Why not the others:**
- A: The scenario says CPU does not track queue length, so CPU scaling reacts too late.
- C: Scheduled scaling cannot react to unexpected changes in queue depth.
- D: The workers poll a queue; there is no load balancer in front of them, so request count per target does not apply.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-using-sqs-queue.html

---

### Q7
**Answer:** C

**Why C:** A dead-letter queue with a redrive policy moves a message out of the source queue after it has been received maxReceiveCount times without being deleted. The poison message is isolated for debugging and can be redriven to the source queue after the fix.

**Why not the others:**
- A: A longer retention period keeps the poison message around longer, making the problem worse.
- B: A visibility timeout of 0 makes the message instantly visible again, so it is retried even faster.
- D: A delivery delay applies only when a message is first sent; it does not handle repeated failures.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html

---

### Q8
**Answer:** D

**Why D:** Kinesis Data Streams lets many applications read the same records independently, in real time, and keeps data for the retention period (24 hours by default, up to 365 days). Consumers can re-read from an earlier position to replay 7 days of events.

**Why not the others:**
- A: SQS deletes a message once it is consumed, and each message goes to one consumer, so several applications cannot read the same events or replay them.
- B: SNS can fan out but stores nothing, so there is no replay.
- C: Firehose is a delivery service with near-real-time buffering and no replay or multiple real-time consumers.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/introduction.html

---

### Q9
**Answer:** A

**Why A:** Amazon Data Firehose can convert incoming JSON to Apache Parquet or ORC using a schema from the AWS Glue Data Catalog and deliver it to S3 within its buffering interval. It is serverless and needs no code, so it gives the least operational overhead.

**Why not the others:**
- B: Works, but you must run and scale EC2 consumers and write the Parquet logic yourself.
- C: Requires custom batching and file-writing code; Lambda is not designed to build large columnar files from a queue.
- D: A nightly job does not meet the "within a few minutes" requirement.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/record-format-conversion.html

---

### Q10
**Answer:** C

**Why C:** Amazon MQ is a managed broker for Apache ActiveMQ and RabbitMQ. It supports JMS, OpenWire, AMQP, MQTT, STOMP and WebSocket, so existing applications can move by changing the broker endpoint instead of rewriting messaging code.

**Why not the others:**
- A: SQS uses its own AWS API, so the JMS/OpenWire code would need to be rewritten.
- B: SNS also uses AWS APIs, not OpenWire, and is pub/sub only.
- D: Kinesis is a streaming service with its own API; it is not a JMS broker.

**Ref:** https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/welcome.html

---

### Q11
**Answer:** B

**Why B:** An Amazon MQ for ActiveMQ active/standby deployment runs two brokers in different Availability Zones with shared durable storage. If the active broker or its AZ fails, the standby takes over, and clients using the failover transport reconnect automatically.

**Why not the others:**
- A: Restoring from snapshots is manual and slow, and Amazon MQ does not expose broker EBS volumes for snapshots.
- C: Amazon MQ HA is not built from cross-Region brokers behind an NLB; messages would not be shared between them.
- D: Amazon MQ brokers are managed by the service and cannot be placed in an Auto Scaling group.

**Ref:** https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/amazon-mq-broker-architecture.html

---

### Q12
**Answer:** D

**Why D:** For SNS to deliver to an SQS queue, the queue's resource-based access policy must allow `sqs:SendMessage` from the SNS service principal, usually restricted with an `aws:SourceArn` condition for the topic. Without it, deliveries are denied and nothing arrives.

**Why not the others:**
- A: Long polling only affects how consumers receive; messages would still land in the queue without it.
- B: Visibility timeout applies after a consumer receives a message and does not affect SNS delivery.
- C: Even the minimum retention (60 seconds) would let messages appear briefly; it would not stop every delivery.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/subscribe-sqs-queue-to-sns-topic.html

---

### Q13
**Answer:** C

**Why C:** S3 does not allow overlapping event notification configurations for the same event type and prefix. The standard workaround is to send the event to one SNS topic and fan it out to as many SQS queues as needed. (Sending S3 events to Amazon EventBridge with two rules would also work.)

**Why not the others:**
- A: Filters that both match every object still overlap, so S3 rejects them.
- B: S3 Batch Operations runs bulk jobs on existing objects; it is not an event-driven trigger for new uploads.
- D: Lifecycle rules transition or expire objects; they do not copy objects to another bucket. The design would also double storage.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-filtering.html

---

### Q14
**Answer:** A

**Why A:** SNS subscription filter policies let each subscriber declare which messages it wants, based on message attributes (or the message body). SNS only delivers matching messages, so the publisher stays unchanged and subscribers do no wasted work.

**Why not the others:**
- B: Works but requires changing the publisher, which the company wants to avoid.
- C: Wastes delivery and processing on unwanted messages, which the company wants to minimise.
- D: SQS has no attribute filtering on ReceiveMessage; consumers receive whatever is next in the queue.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-message-filtering.html

---

### Q15
**Answer:** C

**Why C:** Records are assigned to shards by hashing the partition key. With only three distinct keys, all writes land on at most three shards, which hit the 1 MB/s per-shard write limit while the other shards sit idle. A high-cardinality key such as the sensor ID spreads writes across all shards.

**Why not the others:**
- A: Enhanced fan-out improves read throughput; the errors here are on writes.
- B: Retention does not affect write throughput.
- D: Firehose would remove the stream the consumers rely on, and the root cause is a poor partition key, not the service.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/key-concepts.html

---

### Q16
**Answer:** D

**Why D:** On-demand capacity mode needs no shard planning. The stream adjusts capacity automatically based on observed traffic (up to double the peak of the previous 30 days) and you pay per GB and per stream-hour.

**Why not the others:**
- A: A custom resharding Lambda is exactly the capacity management the team wants to avoid.
- B: Scheduled resharding cannot follow unpredictable traffic.
- C: Firehose is a delivery service, not a replacement for a stream that applications read in real time.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/how-do-i-size-a-stream.html

---

### Q17
**Answer:** B

**Why B:** Each provisioned shard supports writes of up to 1 MB per second or 1,000 records per second, and reads of up to 2 MB per second.

**Why not the others:**
- A: 2 MB per second is the shard's read capacity, not its write capacity.
- C: Five transactions per second is the GetRecords read call limit per shard, not the write limit.
- D: 10 MB/s is not a per-shard limit (10 MiB is the maximum record and PutRecords request size).

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/service-sizes-and-limits.html

---

### Q18
**Answer:** A

**Why A:** With shared-throughput consumers, all GetRecords callers split 2 MB/s per shard and 5 calls per second per shard. Enhanced fan-out gives each registered consumer a dedicated 2 MB/s per shard and pushes data over HTTP/2, with latency around 70 ms.

**Why not the others:**
- B: Retention does not add read throughput.
- C: Firehose delivers to storage destinations; it does not serve real-time application consumers.
- D: Partition keys spread writes across shards; they do not increase per-consumer read capacity.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/enhanced-consumers.html

---

### Q19
**Answer:** C, E

**Why C, E:** FIFO ordering is scoped to the message group. With one group ID, everything is serialized. Using the customer ID as the group ID keeps ordering per customer while allowing parallel processing across customers. High throughput mode raises the per-queue quota well beyond the default 300 transactions per second, and it relies on many group IDs to spread load across partitions.

**Why not the others:**
- A: A standard queue gives up ordering and exactly-once processing, which payments still need per customer.
- B: Visibility timeout affects retries, not throughput.
- D: Content-based deduplication changes how duplicates are detected; it does not increase throughput.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/high-throughput-fifo.html

---

### Q20
**Answer:** C

**Why C:** SQS retention can be set from 60 seconds to 14 days (1,209,600 seconds). The default is 4 days.

**Why not the others:**
- A: 4 days is the default, not the maximum.
- B: 7 days is a common Kinesis retention choice, not the SQS maximum.
- D: 365 days is the maximum retention for Kinesis Data Streams.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html

---

### Q21
**Answer:** D

**Why D:** A delay queue keeps every new message invisible to consumers for the configured delivery delay (0 to 15 minutes). Setting it to 300 seconds hides each order for 5 minutes, giving customers time to cancel.

**Why not the others:**
- A: Visibility timeout only starts after a consumer receives a message; new messages would be visible immediately.
- B: The receive wait time (long polling) is capped at 20 seconds and does not hide messages.
- C: A 5-minute retention period would delete orders that are not consumed within 5 minutes, losing them.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-delay-queues.html

---

### Q22
**Answer:** B

**Why B:** The SQS maximum message size is 1 MiB (256 KiB before August 2025); a 20 MB document exceeds either limit. For larger payloads, the SQS Extended Client Library stores the payload in an S3 bucket and puts a pointer in the message, and it retrieves the payload automatically on receive. Little custom code is needed.

**Why not the others:**
- A: Splitting and reassembling messages is complex custom code, and standard queues do not guarantee the parts arrive in order.
- C: FIFO queues have the same 1 MiB limit as standard queues.
- D: SNS also has a 1 MiB maximum (256 KiB by default), and it does not provide queue-style decoupling on its own.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-s3-messages.html

---

### Q23
**Answer:** A

**Why A:** SSE-KMS with a customer managed key lets the company control the key policy, rotation and disabling of the key, and every KMS API call made on its behalf is logged in CloudTrail.

**Why not the others:**
- B: SSE-SQS keys are owned and managed by SQS; the company cannot set a key policy or see key usage in CloudTrail.
- C: Enforcing TLS protects data in transit, not at rest.
- D: A VPC endpoint keeps traffic on the AWS network but does not encrypt stored messages.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html

---

### Q24
**Answer:** C

**Why C:** SQS access policies are resource-based policies. Allowing sqs:SendMessage for the specific role in account B grants cross-account access, and the role's own IAM policy must also allow the action. The producers use temporary role credentials, so no long-term keys are shared.

**Why not the others:**
- A: Sharing long-term access keys across accounts breaks the requirement and is a security anti-pattern.
- B: SQS is a public AWS endpoint; network connectivity is not the problem, permissions are.
- D: SQS has no queue replication feature.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-basic-examples-of-sqs-policies.html

---

### Q25
**Answer:** B

**Why B:** If the visibility timeout is shorter than the time Lambda takes to process a batch (including retries and throttled invocations), the message reappears and is processed again. AWS recommends setting the source queue's visibility timeout to at least six times the function timeout.

**Why not the others:**
- A: Reserved concurrency limits scaling; it does not stop messages becoming visible during processing.
- C: Larger batches take longer to process, making the problem worse.
- D: A DLQ catches repeatedly failing messages; it does not prevent duplicates from successful but slow processing.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html

---

### Q26
**Answer:** D

**Why D:** SNS FIFO topics can deliver only to Amazon SQS queues (FIFO or standard). Subscribing SQS FIFO queues preserves ordering and deduplication end to end.

**Why not the others:**
- A: Lambda cannot subscribe directly to an SNS FIFO topic; it can read from a subscribed SQS FIFO queue instead.
- B: Email is supported only on standard topics.
- C: HTTPS endpoints are supported only on standard topics.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-fifo-topics.html

---

### Q27
**Answer:** C

**Why C:** SNS supports Amazon Data Firehose as a subscription protocol. Firehose buffers, compresses and writes the messages to S3 with no code to run, giving the least operational overhead.

**Why not the others:**
- A: SNS has no S3 subscription protocol.
- B: Possible, but it writes one tiny object per message (no batching or compression) and is custom code to maintain.
- D: Running an EC2 cron job is the highest operational overhead and delays delivery.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-firehose-as-subscriber.html

---

### Q28
**Answer:** A

**Why A:** SNS supports application-to-person messaging: mobile push through platform applications (Apple APNs, Firebase Cloud Messaging and others), SMS and email, all from one topic or by direct publishing to endpoints.

**Why not the others:**
- B: SQS is a queue that applications poll; it cannot deliver to phones.
- C: Amazon MQ is a message broker for applications using open protocols; it does not deliver mobile push or SMS.
- D: Kinesis Data Streams is for streaming data ingestion, not notifications.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-mobile-application-as-subscriber.html

---

### Q29
**Answer:** B

**Why B:** An SNS subscription can have a redrive policy that sends messages to an SQS dead-letter queue when delivery fails after all retries (or for client-side errors). The messages are kept in the queue for inspection and can be republished later.

**Why not the others:**
- A: SNS delivery policies have upper limits on retries and duration; you cannot retry indefinitely.
- C: An email copy is not a reliable way to store and resend messages, and email subscriptions have their own limits.
- D: Long polling is an SQS consumer feature; SNS topics do not have it.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-dead-letter-queues.html

---

### Q30
**Answer:** D

**Why D:** CloudWatch Logs subscription filters can send log events to Amazon Data Firehose, and Firehose has a built-in Splunk destination. The pipeline is fully managed and delivers within the buffering interval, with no code.

**Why not the others:**
- A: Requires writing and running a custom consumer on EC2.
- B: CloudWatch Logs cannot subscribe to SQS directly, and this would need custom code on both ends.
- C: Nightly exports do not meet the "within minutes" requirement.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/create-destination.html

---

### Q31
**Answer:** C

**Why C:** Firehose data transformation invokes a Lambda function on each buffered batch of records. The function can convert CSV to JSON and add fields from a lookup before Firehose delivers to S3. The rest of the pipeline stays fully managed.

**Why not the others:**
- A: A Glue crawler infers schemas for the Data Catalog; it does not transform or enrich records.
- B: Athena CTAS creates new tables after the fact, adding a second copy and a scheduled job; the delivered data would still be CSV.
- D: Dynamic partitioning organizes data into S3 prefixes; it does not convert formats or look up new values.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/data-transformation.html

---

### Q32
**Answer:** B, C

**Why B, C:** Kinesis Data Streams gives real-time delivery (well under a second) to consumers such as Lambda or Managed Service for Apache Flink for fraud scoring. A Firehose stream can use the same Kinesis data stream as its source and deliver everything to S3 for Athena, with no extra code.

**Why not the others:**
- A: Firehose buffers data before delivery and its transformation Lambda is meant for record transformation, not for real-time decisions with sub-second latency.
- D: Nightly copies from a FIFO queue add EC2 management, and SQS FIFO throughput limits may not suit card volumes.
- E: An email subscription does not analyze transactions or store them in S3.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/writing-with-kinesis-streams.html

---

### Q33
**Answer:** A

**Why A:** Kinesis Data Streams retention can be raised from the 24-hour default up to 365 days (long-term retention is charged extra). Consumers can then read from any point in that window.

**Why not the others:**
- B: SQS keeps messages for at most 14 days and deletes them once consumed, so they cannot be replayed.
- C: Firehose buffering is measured in seconds to minutes and Firehose keeps no data for replay.
- D: The default retention is 24 hours; enhanced fan-out adds read throughput, not history.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/kinesis-extended-retention.html

---

### Q34
**Answer:** B

**Why B:** An SQS queue absorbs bursts of writes durably. Workers dequeue and insert at a rate the database can sustain, so no writes are lost, and the company already accepts a short delay. SQS costs little compared with larger database capacity that sits idle outside campaigns.

**Why not the others:**
- A: Read replicas only serve reads; all writes still go to the primary.
- C: ElastiCache offloads reads; a write-through cache still writes to the database at the same rate.
- D: A much larger instance costs more all the time and may still be overwhelmed by a big enough spike.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html

---

### Q35
**Answer:** C

**Why C:** With content-based deduplication, SQS generates the deduplication ID from a SHA-256 hash of the message body. Messages with the same body sent within the 5-minute deduplication interval are accepted but not delivered twice. No format change is needed.

**Why not the others:**
- A: Visibility timeout prevents re-delivery during processing; it does not detect duplicate sends.
- B: A DLQ handles messages that fail processing, not duplicates.
- D: Long polling only changes how consumers wait for messages.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html

---

### Q36
**Answer:** B, E

**Why B, E:** In SQS a consumer explicitly deletes a message after processing it, removing it from the queue. Kinesis Data Streams keeps records for the retention period, so many applications can read the same data independently and replay it.

**Why not the others:**
- A: SNS standard topics do not store messages for later reading. Only FIFO topics offer an optional archive with replay.
- C: Standard queues provide best-effort ordering only; FIFO queues guarantee order.
- D: Provisioned mode requires you to choose and manage the number of shards; on-demand mode removes that work.

**Ref:** https://aws.amazon.com/sqs/faqs/

---

### Q37
**Answer:** C

**Why C:** SQS and SNS are serverless, scale almost without limit, and need no brokers to size, patch or fail over. Because the new services do not depend on a specific protocol, there is no reason to run a broker, and these services give the least overhead and the most scale.

**Why not the others:**
- A: Amazon MQ is managed but runs on broker instances that you must size; it does not scale as far or as automatically as SQS/SNS. It is best for migrating apps that already use broker protocols.
- B: Self-managing RabbitMQ on EC2 is the most operational overhead.
- D: Same broker-instance limits as A, and ActiveMQ adds nothing for a protocol-agnostic design.

**Ref:** https://aws.amazon.com/amazon-mq/faqs/

---

### Q38
**Answer:** D

**Why D:** CloudWatch alarm actions can publish to an SNS topic, and an email subscription on that topic delivers the notification to the team.

**Why not the others:**
- A: SQS stores messages for applications to poll; it does not send email.
- B: Firehose delivers data to storage and analytics destinations, not email inboxes, and is not an alarm action.
- C: Amazon MQ is not a CloudWatch alarm action target and does not send email.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html

---

### Q39
**Answer:** A

**Why A:** The KCL keeps a lease table in Amazon DynamoDB to track which worker owns each shard and the latest checkpoint for each shard. That table is billed as normal DynamoDB usage.

**Why not the others:**
- B: KCL does not store leases or checkpoints in S3.
- C: KCL does not use ElastiCache.
- D: KCL does not use Parameter Store for coordination.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/kcl.html

---

### Q40
**Answer:** B

**Why B:** In provisioned mode, write capacity is 1 MB/s or 1,000 records/s per shard. Doubling the shard count with UpdateShardCount (uniform scaling) before the event doubles write capacity, and the count can be reduced afterwards to save cost.

**Why not the others:**
- A: Enhanced fan-out adds read throughput per consumer; it does nothing for writes.
- C: Retention does not change throughput.
- D: Larger records do not raise the per-shard 1 MB/s write limit.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/kinesis-using-sdk-java-resharding.html

---

### Q41
**Answer:** C

**Why C:** SNS FIFO topics fan out to SQS FIFO queues while preserving order within each message group and deduplicating messages. Each service gets its own FIFO queue, so both receive every event, in order per account, exactly once.

**Why not the others:**
- A: SQS FIFO queues cannot subscribe to SNS standard topics, and standard topics do not preserve order.
- B: Each message in a queue is consumed by only one consumer, so the two services would split the events instead of each getting all of them.
- D: Standard topics give no ordering or deduplication, and Lambda would be invoked for each message without ordering guarantees.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/fifo-example-use-case.html

---

### Q42
**Answer:** A

**Why A:** A queue per tenant gives hard isolation: one tenant's backlog sits in its own queue and cannot delay anyone else's jobs. Each queue has its own CloudWatch metrics, so consumers can be scaled and alarms set per tenant. This has been the standard pattern for strict tenant isolation in SQS for many years and is still correct today.

**Why not the others:**
- B: More consumers drain the shared backlog faster, but other tenants' jobs still wait behind the burst, and there is no per-tenant scaling or monitoring.
- C: One message group ID for all tenants processes messages strictly one at a time in order, which makes the head-of-line delay worse.
- D: SQS fair queues (July 2025) reduce the wait for quieter tenants by prioritizing them, but all tenants still share one queue, one consumer fleet and one backlog metric. They lessen the impact of a burst rather than guarantee isolation, and they offer no per-tenant scaling. Before 2025 the feature did not exist.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html

---

### Q43
**Answer:** A

**Why A:** SNS FIFO topics support in-place message archiving through an archive policy (retention up to 365 days). A subscriber can set a replay policy on its subscription to have archived messages redelivered from a chosen start time.

**Why not the others:**
- B: SNS topics do not keep messages by default; archiving must be enabled and applies only to FIFO topics.
- C: A queue's retention applies to messages it has received. Messages published before the queue subscribed never reached it.
- D: A new Firehose subscription would also only receive messages published after it subscribed.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/fifo-message-archiving-replay.html

---

### Q44
**Answer:** B

**Why B:** Firehose delivers directly to OpenSearch Service, buffering by size or time. A 60-second buffer interval meets the one-minute freshness goal, and there are no servers or code to manage.

**Why not the others:**
- A: Requires building and running a custom consumer on EC2.
- C: Requires custom indexing code and error handling in Lambda, more overhead than a configuration-only Firehose stream.
- D: A nightly batch does not meet the one-minute requirement.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/what-is-this-service.html

---

### Q45
**Answer:** A

**Why A:** Firehose can back up source records to an S3 bucket, either all data or failed data only. Records that fail Lambda transformation are written to an S3 error prefix so they are not lost and can be reprocessed.

**Why not the others:**
- B: Firehose is not a storage service. It only keeps data for a limited time to retry delivery.
- C: Firehose does not support SQS dead-letter queues; S3 backup is its failure-handling mechanism.
- D: Enhanced fan-out is a Kinesis Data Streams consumer feature, not a Firehose feature.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/data-transformation.html

---

### Q46
**Answer:** C

**Why C:** Firehose dynamic partitioning extracts keys from each record (for example with JQ expressions or a Lambda function) and writes records into S3 prefixes based on those keys, such as `customer_id=123/`. Athena can then prune partitions.

**Why not the others:**
- A: Lifecycle rules change storage classes or expire objects; they cannot move objects between prefixes.
- B: A crawler updates the Data Catalog but does not reorganize data that has already been written.
- D: One stream per customer does not scale and adds a lot of management.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/dynamic-partitioning.html

---

### Q47
**Answer:** B

**Why B:** Firehose is serverless and scales automatically with incoming data; there are no shards to choose or manage, and you pay for the data processed.

**Why not the others:**
- A: Firehose does not store data for replay. Up to 365-day retention is a Kinesis Data Streams feature.
- C: Firehose is near real time because it buffers; Kinesis Data Streams has lower latency.
- D: Firehose needs no consumer code; it delivers directly to its destinations. KCL is used with Kinesis Data Streams.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/what-is-this-service.html

---

### Q48
**Answer:** D

**Why D:** Each shard accepts up to 1,000 records per second. KPL aggregation packs many small user records into one Kinesis record, so the record count drops dramatically while the byte rate stays within 1 MB/s. Consumers using the KCL de-aggregate automatically.

**Why not the others:**
- A: Enhanced fan-out affects reads, not the write record limit.
- B: Retention does not change write throughput.
- C: Replacing the stream changes the architecture and removes the real-time consumers; the real problem is inefficient packing.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/kinesis-kpl-concepts.html

---

### Q49
**Answer:** B

**Why B:** An interface VPC endpoint (AWS PrivateLink) for SQS gives the servers private IP access to SQS inside the VPC, so traffic stays on the AWS network with no internet gateway or NAT. An endpoint policy can restrict which queues are reachable.

**Why not the others:**
- A: A NAT gateway sends traffic toward the public SQS endpoint, which the security team does not allow.
- C: Gateway endpoints exist only for Amazon S3 and DynamoDB.
- D: You cannot peer with an AWS service's VPC.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-internetwork-traffic-privacy.html

---

### Q50
**Answer:** C

**Why C:** SQS charges per request. Batch actions send or delete up to 10 messages in one request (subject to the total payload limit), cutting request counts and cost by up to 90%.

**Why not the others:**
- A: FIFO queues cost more per request and have lower throughput; this also changes the queue type.
- B: Retention does not reduce the number of requests.
- D: A delivery delay does not reduce requests.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-batch-api-actions.html

---

### Q51
**Answer:** A

**Why A:** A moderate visibility timeout means a crashed worker's job reappears within minutes. A healthy worker keeps the job hidden by calling ChangeMessageVisibility periodically (a heartbeat) for as long as processing continues, so no other worker picks it up.

**Why not the others:**
- B: A 12-hour timeout avoids duplicates but delays the retry of a crashed job by up to 12 hours.
- C: A 30-second timeout guarantees many jobs will be processed twice; idempotency avoids wrong results but wastes hours of compute.
- D: A maxReceiveCount of 1 would send any job that is retried once to the DLQ instead of retrying it.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html

---

### Q52
**Answer:** B

**Why B:** SQS supports DLQ redrive from the console or API (StartMessageMoveTask). It moves messages from the dead-letter queue back to the source queue (or another queue) with no custom code.

**Why not the others:**
- A: Works but is custom code to write, run and test, which is more effort.
- C: Changing maxReceiveCount affects future failures; it does not move messages already in the DLQ.
- D: Purging deletes the messages, and asking producers to resend may be impossible.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-dead-letter-queue-redrive.html

---

### Q53
**Answer:** A

**Why A:** The dead-letter queue must be the same type as its source queue: a FIFO queue needs a FIFO dead-letter queue (and a standard queue needs a standard one). It must also be in the same account and Region.

**Why not the others:**
- B: An SNS topic cannot be an SQS dead-letter queue.
- C: maxReceiveCount controls when messages move, not which queue types are allowed.
- D: Lambda on-failure destinations apply to asynchronous Lambda invocations and stream sources, not to an SQS queue's redrive policy.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html

---

### Q54
**Answer:** C, D

**Why C, D:** A queue between the tiers decouples them: the web tier enqueues orders durably even when processing is slow or down. The processing tier scales independently on its backlog per instance, so it grows when orders pile up and shrinks when the queue is empty.

**Why not the others:**
- A: Synchronous calls keep the tiers coupled, so orders fail when processing is slow or down.
- B: A single instance is a single point of failure and cannot scale out.
- E: An email subscription is not a way for an application tier to receive and process orders.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-using-sqs-queue.html

---

### Q55
**Answer:** C

**Why C:** SNS filter policies can be applied to the message body by setting the subscription's FilterPolicyScope to MessageBody. SNS then matches properties in the JSON payload, such as `"region": ["EU"]`, with no code.

**Why not the others:**
- A: The publisher cannot change its messages.
- B: A filtering Lambda function works but is custom code to run and pay for.
- D: SQS queues have no filtering; consumers receive every message delivered to the queue.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-message-filtering.html

---

### Q56
**Answer:** D

**Why D:** SNS is a push-based pub/sub service. When a message is published, SNS delivers a copy to every subscription (subject to filter policies).

**Why not the others:**
- A: Subscribers do not poll SNS; polling is the SQS model.
- B: Strict ordering is only available on FIFO topics.
- C: SNS does not keep messages for subscribers to delete; deletion after processing is an SQS concept.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/welcome.html

---

### Q57
**Answer:** D

**Why D:** Amazon MQ for RabbitMQ supports a cluster deployment of three broker nodes spread across three Availability Zones behind one endpoint, so the broker keeps working if an AZ fails. Applications keep using AMQP 0-9-1.

**Why not the others:**
- A: ActiveMQ does not support AMQP 0-9-1 (the RabbitMQ protocol version), so applications would need changes.
- B: A single-instance broker is unavailable when its AZ fails; backups do not provide failover.
- C: SQS uses the AWS API, so the applications would have to be rewritten.

**Ref:** https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/rabbitmq-broker-architecture.html

---

### Q58
**Answer:** D

**Why D:** For Kinesis event sources, Lambda can bisect a failing batch to isolate the bad record, stop retrying after a set number of attempts or record age, and send details of the failed records to an on-failure destination (SQS, SNS, S3 or Kafka). The shard then continues processing.

**Why not the others:**
- A: Longer retention makes the stuck period longer.
- B: Enhanced fan-out improves throughput, but the batch would still fail and block.
- C: More shards do not help; the bad record still blocks its own shard.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/kinesis-on-failure-destination.html

---

### Q59
**Answer:** A

**Why A:** Amazon Managed Service for Apache Flink (formerly Kinesis Data Analytics) runs Apache Flink applications without servers to manage. It supports windowed aggregations on streams and can write results to another Kinesis stream in real time.

**Why not the others:**
- B: Firehose delivers data; it does not compute windowed aggregations or write to another Kinesis data stream.
- C: Spark Streaming on EMR on EC2 works but requires managing clusters, which is more infrastructure.
- D: Athena does not query Kinesis streams directly, and periodic batch queries are not real time.

**Ref:** https://docs.aws.amazon.com/managed-flink/latest/java/what-is.html

---

### Q60
**Answer:** A, E

**Why A, E:** Kinesis Data Streams server-side encryption uses an AWS KMS key to encrypt data at rest. An interface VPC endpoint (PrivateLink) lets producers in private subnets reach the Kinesis API without an internet path.

**Why not the others:**
- B: KPL aggregation improves throughput; it adds neither encryption nor private connectivity.
- C: Gateway endpoints exist only for S3 and DynamoDB.
- D: SSE-S3 is an S3 encryption option; it does not apply to Kinesis streams.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/what-is-sse.html

---

### Q61
**Answer:** B

**Why B:** Standard queues guarantee at-least-once delivery, so a message can occasionally arrive more than once. The recommended pattern is an idempotent consumer: record the message (or business) ID with a conditional write and skip work that has already been done. Throughput is unaffected.

**Why not the others:**
- A: Duplicates in standard queues can come from the at-least-once design itself, not only from timeouts; a 12-hour timeout also delays retries after a crash.
- C: Long polling reduces empty responses; it does not prevent duplicates.
- D: Deleting before processing risks losing the message if the consumer fails partway.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html

---

### Q62
**Answer:** C

**Why C:** SNS supports cross-Region delivery to SQS queues. Subscribe the eu-west-1 queue's ARN to the us-east-1 topic and allow the topic (aws:SourceArn) to send messages in the queue policy. No extra components are needed.

**Why not the others:**
- A: Works but changes the publisher and doubles publishing logic.
- B: A forwarding Lambda function is extra code to run and maintain.
- D: Kinesis Data Streams does not offer built-in cross-Region replication, and it is unrelated to an SNS topic.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-cross-region-delivery.html

---

### Q63
**Answer:** A

**Why A:** With SNS mobile push, you can publish directly to a single platform endpoint (one device token) without a topic. This is the intended way to target one user's device.

**Why not the others:**
- B: A topic per customer means millions of topics to manage and is not needed for one-to-one messages.
- C: Phones do not poll SQS queues for push notifications; this requires custom app logic and credentials on devices.
- D: Filter policies for every subscription add complexity and still send through a shared topic.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-mobile-application-as-subscriber.html

---

### Q64
**Answer:** C

**Why C:** All records with the same partition key go to the same shard, where they are ordered by sequence number. Using the order ID keeps each order's updates in order, and because there are many order IDs, the load is spread across all shards.

**Why not the others:**
- A: A random key spreads load but scatters an order's updates across shards, losing ordering.
- B: A constant key sends everything to one shard, which becomes a hot shard and throttles.
- D: Timestamps spread data unpredictably, and sorting in consumers is complex and unreliable across shards.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/key-concepts.html

---

### Q65
**Answer:** A

**Why A:** When the only goal is delivery to S3, Firehose Direct PUT is the simplest and cheapest path: no stream to pay for, no shards, and built-in batching and compression.

**Why not the others:**
- B: Adds a Kinesis data stream that nobody reads in real time, which costs more for no benefit.
- C: Adds both a stream and custom Lambda code, and writes many small objects.
- D: Adds custom code and many small S3 objects compared with Firehose batching.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/writing-with-sdk.html

---

### Q66
**Answer:** D

**Why D:** The Kinesis Agent is a standalone Java application that monitors files, handles file rotation, checkpoints and retries, and sends new data to Firehose (or Kinesis Data Streams). It is configured, not coded.

**Why not the others:**
- A: An hourly copy is not continuous and bypasses Firehose.
- B: Writing a custom tailing application is code the company wants to avoid.
- C: Run Command is for running administrative commands, not continuous log shipping.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/writing-with-agents.html

---

### Q67
**Answer:** B

**Why B:** For a provisioned Redshift destination, Firehose first writes the data to an S3 bucket you specify and then issues a Redshift COPY command to load it into the cluster.

**Why not the others:**
- A: Redshift Spectrum queries data in S3; Firehose does not load through Spectrum tables.
- C: DMS migrates databases and is not used by Firehose.
- D: Firehose does not schedule Glue jobs to load Redshift.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/create-destination.html

---

### Q68
**Answer:** C

**Why C:** Firehose (formerly Kinesis Data Firehose) can convert incoming JSON records to Parquet or ORC with a schema from the Glue Data Catalog, and it writes objects under date-based prefixes (or custom prefixes with dynamic partitioning). It is serverless and needs only configuration. Columnar, partitioned files reduce the data Athena scans. Firehose can also write Apache Iceberg tables directly since 2024, but Parquet conversion has been available for years and the answer holds either way.

**Why not the others:**
- A: A Glue streaming job can do this, but it means writing and maintaining PySpark code.
- B: Flink on EMR means running a cluster and writing an application.
- D: Per-event Athena INSERT statements are slow, costly, produce many tiny files, and need custom code.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/record-format-conversion.html

---

### Q69
**Answer:** B, D, F

**Why B, D, F:** S3 publishes the object-created event to an SNS topic, which fans it out to one SQS queue per process. Each queue stores messages durably, so a failing process loses nothing and catches up later, and each process scales on its own queue depth.

**Why not the others:**
- A: S3 rejects overlapping notification configurations for the same event type and prefix.
- C: A single synchronous Lambda couples the three processes; one failure or slow step affects the others.
- E: Request-rate scaling of S3 prefixes has nothing to do with event distribution.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html

---

### Q70
**Answer:** D

**Why D:** With short polling (the default), SQS samples only a subset of its servers, so a call can return nothing even when messages exist, especially when the queue has few messages. Long polling queries all servers and waits until a message arrives or the wait time ends.

**Why not the others:**
- A: Visibility timeout affects received messages, not empty responses.
- B: Changing the queue type does not fix short-polling behavior.
- C: Asking for more messages does not change the sampling of short polling.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-short-and-long-polling.html

---

### Q71
**Answer:** D

**Why D:** SQS standard queues support nearly unlimited throughput and cost less per request than FIFO queues. Without ordering requirements and with idempotent consumers, they are the simplest and cheapest fit.

**Why not the others:**
- A: FIFO queues cost more and would need high throughput mode to reach 20,000 messages per second, for an ordering guarantee nobody needs.
- B: A single broker instance would struggle at this rate and is a single point of failure, with more management.
- C: SNS FIFO is a pub/sub topic with ordering, not a queue for asynchronous processing.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html

---

### Q72
**Answer:** A

**Why A:** For steady, predictable throughput, provisioned mode is usually cheaper because you pay per shard-hour for exactly the capacity you need. On-demand mode charges a premium for automatic capacity management, which is most valuable when traffic is unpredictable.

**Why not the others:**
- B: Works, but on-demand pricing generally costs more for constant, well-understood load.
- C: Firehose cannot serve existing real-time consumers that read from a stream.
- D: SQS cannot give multiple consumers the same records or ordering by partition key.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/how-do-i-size-a-stream.html

---

### Q73
**Answer:** D, E

**Why D, E:** Long polling removes most empty ReceiveMessage responses while still returning messages as soon as they arrive. Receiving up to 10 messages per call and deleting them in batches cuts the number of requests further.

**Why not the others:**
- A: Short polling causes more empty responses and more calls.
- B: Retention does not change the number of API calls, and a short retention risks losing messages.
- C: A delivery delay adds latency, which the company wants to avoid.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-short-and-long-polling.html

---

### Q74
**Answer:** B, C

**Why B, C:** When a topic is encrypted, the publishing service needs permission to use the KMS key, so the topic must use a customer managed key whose key policy allows the S3 service principal to call kms:GenerateDataKey* and kms:Decrypt. The topic policy must also allow s3.amazonaws.com to publish, scoped to the bucket with aws:SourceArn (and ideally aws:SourceAccount).

**Why not the others:**
- A: The key policy of an AWS managed key cannot be edited, so S3 cannot be granted access to alias/aws/sns.
- D: AWS services do not use IAM user keys for event notifications; access is granted to service principals.
- E: S3 event delivery is not routed through your VPC, so an interface endpoint does not help.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-key-management.html

---

### Q75
**Answer:** A, C

**Why A, C:** Firehose delivers to Amazon S3, Amazon OpenSearch Service (and OpenSearch Serverless), Amazon Redshift, Apache Iceberg tables, Snowflake, Splunk and other partners, and custom HTTP endpoints.

**Why not the others:**
- B: SQS is not a Firehose destination.
- D: DynamoDB is not a Firehose destination.
- E: EBS volumes attach to EC2 instances and cannot be a Firehose destination.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/create-destination.html

---
