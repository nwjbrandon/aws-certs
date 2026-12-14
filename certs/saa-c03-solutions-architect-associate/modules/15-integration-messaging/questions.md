# Questions: Integration & Messaging: SQS, SNS, Kinesis, Amazon MQ

SAA-C03 · Module 15 · 75 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.1 · **Difficulty:** easy

An online retailer's web tier calls its order-processing service synchronously. During flash sales the order service is overwhelmed and some orders are lost. The company wants the web tier to accept orders even when the order service is busy, and wants the least operational overhead. Which solution meets these requirements?

- A. Send orders to an Amazon Kinesis Data Streams stream in provisioned mode and have the order service read from it.
- B. Send orders to an Amazon SQS standard queue and have the order service poll the queue.
- C. Publish orders to an Amazon SNS topic with an HTTPS subscription that points to the order service.
- D. Place the order service behind an Application Load Balancer and move it to larger EC2 instances.

---

### Q2
**Task:** 2.1 · **Difficulty:** medium

A worker application reads messages from an Amazon SQS queue that uses default settings. Each message takes up to 2 minutes to process. The team sees the same message being processed by two different workers. What should a solutions architect do to stop the duplicate processing?

- A. Increase the queue's visibility timeout to a value longer than the maximum processing time.
- B. Enable long polling by setting the receive message wait time to 20 seconds.
- C. Configure the queue as a delay queue with a 2-minute delivery delay.
- D. Increase the message retention period to 14 days.

---

### Q3
**Task:** 3.2 · **Difficulty:** medium

A fleet of consumers polls an Amazon SQS queue in a tight loop. Traffic is light for most of the day, and the SQS bill is dominated by ReceiveMessage calls that return no messages. Which change will reduce cost with the least effort?

- A. Reduce the number of messages requested in each ReceiveMessage call.
- B. Increase the visibility timeout of the queue.
- C. Set the queue's ReceiveMessageWaitTimeSeconds attribute to 20 seconds.
- D. Configure a delivery delay of 15 minutes on the queue.

---

### Q4
**Task:** 2.1 · **Difficulty:** medium

A bank processes account transactions through a queue. Transactions for the same account must be processed in the order they were sent and must never be applied twice. Transactions for different accounts can be processed in parallel. Peak volume is about 200 messages per second. Which solution meets these requirements?

- A. An Amazon SQS standard queue with deduplication logic in the consumer application.
- B. An Amazon SNS standard topic with an AWS Lambda subscription.
- C. An Amazon Kinesis Data Streams stream that uses a random partition key for each record.
- D. An Amazon SQS FIFO queue that uses the account ID as the message group ID.

---

### Q5
**Task:** 2.1 · **Difficulty:** medium

When an order is placed, three independent services (billing, shipping and analytics) must each receive the order event. Any service can be offline for several hours for maintenance and must not miss events. More services will be added later without changing the order application. Which combination of steps meets these requirements? (Choose two.)

- A. Subscribe each service's HTTPS endpoint directly to the topic.
- B. Have the order application publish each event to an Amazon SNS topic.
- C. Have all three services poll a single shared Amazon SQS queue.
- D. Create an Amazon SQS queue for each service and subscribe each queue to the topic.
- E. Configure an Amazon Data Firehose stream to deliver each event to each service.

---

### Q6
**Task:** 3.2 · **Difficulty:** medium

Workers in an EC2 Auto Scaling group process jobs from an Amazon SQS queue. Each job takes a predictable amount of time, but CPU usage does not rise in line with the queue length, so CPU-based scaling reacts too late. The company wants the queue to drain within an acceptable latency as load changes. Which scaling approach should a solutions architect use?

- A. Target tracking on the group's average CPU utilization at 50%.
- B. Target tracking on a custom metric for the backlog per instance, calculated from ApproximateNumberOfMessagesVisible divided by the number of running instances.
- C. Scheduled scaling actions based on last month's busiest hours.
- D. Target tracking on the Application Load Balancer RequestCountPerTarget metric.

---

### Q7
**Task:** 2.1 · **Difficulty:** easy

A malformed message in an Amazon SQS queue causes the consumer to fail every time it is received. The message keeps returning to the queue and wastes processing capacity. The team wants to set such messages aside for later analysis automatically. What should the team configure?

- A. Increase the message retention period to the maximum.
- B. Set the visibility timeout to 0 seconds.
- C. A dead-letter queue with a redrive policy that sets a maxReceiveCount.
- D. A delivery delay on the queue so the message is retried later.

---

### Q8
**Task:** 3.5 · **Difficulty:** medium

A gaming company collects clickstream events from millions of players. Several applications must read the same events in real time: one detects cheating, one updates leaderboards, and one computes metrics. The company must be able to reprocess the last 7 days of events after a bug fix. Which service meets these requirements?

- A. An Amazon SQS standard queue with a 7-day retention period.
- B. An Amazon SNS topic with an AWS Lambda subscription for each application.
- C. An Amazon Data Firehose stream that delivers to Amazon S3.
- D. An Amazon Kinesis Data Streams stream with a 7-day retention period.

---

### Q9
**Task:** 3.5 · **Difficulty:** easy

A company sends JSON application logs from many servers and wants them stored in Amazon S3 in Apache Parquet format within a few minutes of being generated, for querying with Amazon Athena. The company wants the least operational overhead. Which solution meets these requirements?

- A. Amazon Data Firehose with record format conversion enabled, using an AWS Glue Data Catalog table for the schema.
- B. Amazon Kinesis Data Streams with a Kinesis Client Library application on EC2 that writes Parquet files to S3.
- C. An Amazon SQS queue with an AWS Lambda function that batches messages and writes Parquet files to S3.
- D. Write the logs to S3 as JSON and run a nightly AWS Glue ETL job to convert them to Parquet.

---

### Q10
**Task:** 2.1 · **Difficulty:** easy

A company is migrating an on-premises order system to AWS. The applications exchange messages through Apache ActiveMQ using the JMS API and the OpenWire protocol. The company wants a managed service and does not want to rewrite the messaging code. Which service should a solutions architect recommend?

- A. Amazon SQS FIFO queues.
- B. Amazon SNS FIFO topics.
- C. Amazon MQ.
- D. Amazon Kinesis Data Streams.

---

### Q11
**Task:** 2.1 · **Difficulty:** medium

A company runs an Amazon MQ for ActiveMQ broker as a single-instance deployment. The company needs the broker to stay available if an Availability Zone fails, with automatic failover for clients. What should a solutions architect do?

- A. Take regular EBS snapshots of the broker and restore them in another AZ when needed.
- B. Use an active/standby broker deployment that places brokers in two Availability Zones.
- C. Put two single-instance brokers in different Regions behind a Network Load Balancer.
- D. Place the broker in an EC2 Auto Scaling group that spans two Availability Zones.

---

### Q12
**Task:** 2.1 · **Difficulty:** medium

A developer subscribes three Amazon SQS queues to an Amazon SNS standard topic. The subscriptions are confirmed, but messages published to the topic never appear in the queues. The queues use SSE-SQS encryption. What is the MOST likely cause?

- A. Long polling is not enabled on the queues.
- B. The visibility timeout on the queues is shorter than the SNS delivery time.
- C. The queues' message retention period is set to the minimum.
- D. The queues' access policies do not allow the SNS topic to send messages to them.

---

### Q13
**Task:** 2.1 · **Difficulty:** medium

When a new object is uploaded to the `uploads/` prefix of an Amazon S3 bucket, the same event must be delivered to an image-processing queue and to a separate auditing queue. A developer tried to create two event notifications with the same event type and prefix, but S3 rejected the configuration. Which solution meets the requirement?

- A. Create the two notifications with slightly different suffix filters that both match all objects.
- B. Use S3 Batch Operations to send each new object to both queues.
- C. Send the event notification to an Amazon SNS topic and subscribe both SQS queues to the topic.
- D. Configure an S3 Lifecycle rule that copies each new object to a second bucket with its own event notification.

---

### Q14
**Task:** 2.1 · **Difficulty:** medium

An e-commerce application publishes all order events (placed, cancelled, refunded) to one Amazon SNS topic. The refund service only wants refund events, and the email service only wants cancellation events. The company wants to avoid changing the publisher and minimise wasted processing. Which solution meets these requirements?

- A. Add a filter policy to each subscription that matches the event type message attribute.
- B. Create one topic per event type and change the publisher to choose the topic.
- C. Deliver every message to every subscriber and discard unwanted events in each service's code.
- D. Configure each SQS queue to filter messages by attribute when ReceiveMessage is called.

---

### Q15
**Task:** 3.5 · **Difficulty:** medium

IoT sensors write to an Amazon Kinesis Data Streams stream in provisioned mode with 20 shards. The producer uses the sensor model (one of three values) as the partition key. Producers receive ProvisionedThroughputExceededException errors even though total throughput is well below the stream's capacity. What should a solutions architect do?

- A. Enable enhanced fan-out for the consumers.
- B. Increase the stream's data retention period.
- C. Change the partition key to a high-cardinality value such as the sensor ID.
- D. Replace the stream with an Amazon Data Firehose stream.

---

### Q16
**Task:** 3.5 · **Difficulty:** easy

A startup is launching a mobile app and expects highly unpredictable streaming traffic into Amazon Kinesis Data Streams. The team does not want to plan or manage shard capacity. Which configuration should they choose?

- A. Provisioned mode with a Lambda function that splits shards when CloudWatch alarms fire.
- B. Provisioned mode with scheduled UpdateShardCount calls each hour.
- C. Amazon Data Firehose in place of Kinesis Data Streams.
- D. On-demand capacity mode.

---

### Q17
**Task:** 3.5 · **Difficulty:** easy

What is the write capacity of a single shard in an Amazon Kinesis Data Streams stream in provisioned mode?

- A. 2 MB per second or 2,000 records per second.
- B. 1 MB per second or 1,000 records per second.
- C. 1 MB per second or 5 transactions per second.
- D. 10 MB per second or 10,000 records per second.

---

### Q18
**Task:** 3.5 · **Difficulty:** medium

Five consumer applications read from the same Amazon Kinesis Data Streams stream with the GetRecords API. As more consumers were added, read latency increased and the consumers started to see read throttling. Which change gives each consumer its own read throughput with the lowest latency?

- A. Register the consumers to use enhanced fan-out.
- B. Increase the stream retention period to 7 days.
- C. Add an Amazon Data Firehose stream between the stream and the consumers.
- D. Use more distinct partition keys on the producer side.

---

### Q19
**Task:** 2.1 · **Difficulty:** hard

A payments platform sends all messages to an Amazon SQS FIFO queue with a single message group ID. Throughput is now limited, and the business needs much higher throughput. Ordering is only required for messages that belong to the same customer. Which combination of actions will increase throughput while meeting the ordering requirement? (Choose two.)

- A. Replace the FIFO queue with a standard queue.
- B. Increase the queue's visibility timeout.
- C. Use the customer ID as the message group ID.
- D. Enable content-based deduplication on the queue.
- E. Enable high throughput mode for the FIFO queue.

---

### Q20
**Task:** 2.1 · **Difficulty:** easy

What is the maximum message retention period that can be configured for an Amazon SQS queue?

- A. 4 days.
- B. 7 days.
- C. 14 days.
- D. 365 days.

---

### Q21
**Task:** 2.1 · **Difficulty:** medium

A food delivery company lets customers cancel an order within 5 minutes of placing it. Orders are sent to an Amazon SQS queue, and the kitchen system should not see a new order until the 5 minutes have passed. Which configuration meets this requirement with the least effort?

- A. Set the queue's visibility timeout to 5 minutes.
- B. Set the queue's receive message wait time to 5 minutes.
- C. Set the queue's message retention period to 5 minutes.
- D. Configure the queue as a delay queue with a delivery delay of 300 seconds.

---

### Q22
**Task:** 2.1 · **Difficulty:** medium

An application sends documents through an Amazon SQS queue. Most documents are small, but some are up to 20 MB. The team wants to keep using SQS for decoupling with minimal custom code. What should a solutions architect recommend?

- A. Split each large document into several messages and reassemble them in the consumer.
- B. Use the Amazon SQS Extended Client Library to store large payloads in Amazon S3 and send a reference in the message.
- C. Switch to an SQS FIFO queue, which supports larger message sizes.
- D. Send large documents through an Amazon SNS topic instead.

---

### Q23
**Task:** 2.1 · **Difficulty:** medium

A healthcare company stores messages containing patient data in an Amazon SQS queue. Compliance rules require encryption at rest with a key that the company controls, with its own key policy, and every use of the key must be recorded in AWS CloudTrail. Which solution meets these requirements?

- A. Enable server-side encryption with an AWS KMS customer managed key (SSE-KMS).
- B. Enable server-side encryption with SQS-managed encryption keys (SSE-SQS).
- C. Add a queue policy that denies requests when aws:SecureTransport is false.
- D. Access the queue only through an interface VPC endpoint.

---

### Q24
**Task:** 2.1 · **Difficulty:** medium

Producers running in AWS account B must send messages to an Amazon SQS queue that is owned by AWS account A. The company wants to follow least privilege and avoid long-term credentials. What should a solutions architect do?

- A. Create an IAM user in account A with SQS permissions and give its access keys to the producers.
- B. Create a VPC peering connection between the two accounts' VPCs.
- C. Add a statement to the queue's access policy that allows sqs:SendMessage for the producer role in account B, and grant the same action in that role's IAM policy.
- D. Enable cross-account replication of the queue into account B.

---

### Q25
**Task:** 3.2 · **Difficulty:** medium

An AWS Lambda function processes messages from an Amazon SQS queue through an event source mapping. The function timeout is 60 seconds, and the queue visibility timeout is 30 seconds. Some messages are processed more than once. What is the AWS-recommended fix?

- A. Configure reserved concurrency for the function.
- B. Set the queue's visibility timeout to at least six times the function timeout.
- C. Increase the batch size of the event source mapping.
- D. Configure a dead-letter queue on the source queue.

---

### Q26
**Task:** 2.1 · **Difficulty:** easy

A company creates an Amazon SNS FIFO topic to distribute ordered inventory updates. Which type of endpoint can subscribe to the topic?

- A. An AWS Lambda function.
- B. An email address.
- C. An HTTPS endpoint.
- D. An Amazon SQS FIFO queue.

---

### Q27
**Task:** 3.5 · **Difficulty:** medium

A company publishes business events to an Amazon SNS standard topic. For auditing, every message published to the topic must also be stored in Amazon S3, batched and compressed. The company wants the least operational overhead. Which solution meets these requirements?

- A. Create an SNS subscription that uses the S3 protocol to write each message to the bucket.
- B. Subscribe an AWS Lambda function that writes each message to S3 as a separate object.
- C. Subscribe an Amazon Data Firehose stream to the topic and configure S3 as the destination with compression.
- D. Subscribe an SQS queue and run a cron job on an EC2 instance that writes the messages to S3.

---

### Q28
**Task:** 2.1 · **Difficulty:** easy

A ride-sharing company must send push notifications to its iOS and Android apps and SMS messages to drivers when a ride is booked. The company wants a single managed service with minimal custom code. Which service should it use?

- A. Amazon SNS.
- B. Amazon SQS.
- C. Amazon MQ.
- D. Amazon Kinesis Data Streams.

---

### Q29
**Task:** 2.1 · **Difficulty:** medium

An Amazon SNS topic delivers messages to a partner's HTTPS endpoint. When the partner's endpoint is down for a long time, some messages are discarded after the retries are exhausted. The company needs to keep undelivered messages so they can be inspected and resent later. What should a solutions architect do?

- A. Increase the delivery retry policy so that SNS retries indefinitely.
- B. Attach an Amazon SQS dead-letter queue to the HTTPS subscription with a redrive policy.
- C. Add an email subscription so the operations team receives a copy of each message.
- D. Enable long polling on the SNS topic.

---

### Q30
**Task:** 3.5 · **Difficulty:** medium

A security team wants application logs that are written to Amazon CloudWatch Logs to be delivered to its Splunk deployment within minutes. The company does not want to write or operate any custom code. Which solution meets these requirements?

- A. Stream the logs to Amazon Kinesis Data Streams and write a consumer on EC2 that posts to Splunk.
- B. Send the logs to an Amazon SQS queue and have Splunk poll the queue.
- C. Export the log groups to Amazon S3 every night and have Splunk ingest the files.
- D. Create a CloudWatch Logs subscription filter to an Amazon Data Firehose stream with Splunk as the destination.

---

### Q31
**Task:** 3.5 · **Difficulty:** medium

An Amazon Data Firehose stream delivers CSV records to Amazon S3. The company now needs each record converted to JSON and enriched with a customer segment looked up from a small reference table before it is stored. Which solution meets this requirement with the least operational overhead?

- A. Run an AWS Glue crawler on the S3 bucket every hour.
- B. Run Amazon Athena CREATE TABLE AS SELECT queries on the delivered data.
- C. Enable Firehose data transformation with an AWS Lambda function.
- D. Enable Firehose dynamic partitioning on the customer segment.

---

### Q32
**Task:** 3.5 · **Difficulty:** hard

A payments company needs to analyze card transactions for fraud within one second of each transaction and also keep a copy of all transactions in Amazon S3 for later analysis with Amazon Athena. Which combination of steps meets these requirements with the least operational overhead? (Choose two.)

- A. Ingest the transactions with Amazon Data Firehose only and run fraud detection in the Firehose Lambda transformation.
- B. Ingest the transactions into Amazon Kinesis Data Streams and process them with an AWS Lambda function or Amazon Managed Service for Apache Flink application.
- C. Configure an Amazon Data Firehose stream that reads from the Kinesis data stream and delivers to Amazon S3.
- D. Send the transactions to an Amazon SQS FIFO queue and have EC2 instances copy them to S3 nightly.
- E. Publish the transactions to an Amazon SNS topic with an email subscription for the fraud team.

---

### Q33
**Task:** 3.5 · **Difficulty:** easy

A regulator requires that a trading firm can reprocess any market data event from the past 12 months directly from its streaming pipeline. The firm uses Amazon Kinesis Data Streams. What should a solutions architect configure?

- A. Set the stream's data retention period to 365 days.
- B. Replace the stream with an Amazon SQS queue with maximum retention.
- C. Increase the Amazon Data Firehose buffering interval to the maximum.
- D. Keep the default retention and enable enhanced fan-out.

---

### Q34
**Task:** 2.1 · **Difficulty:** medium

During marketing campaigns, a web application writes so many records to its Amazon RDS for MySQL database that some inserts time out and are lost. Reads are not a problem. The company wants to ensure that no writes are lost, and it can accept that writes become visible a few seconds later. Which solution is the MOST cost-effective?

- A. Add two read replicas to the DB instance.
- B. Send writes to an Amazon SQS queue and have a group of workers insert them into the database at a sustainable rate.
- C. Add an Amazon ElastiCache cluster in front of the database.
- D. Move the database to the largest available instance class.

---

### Q35
**Task:** 2.1 · **Difficulty:** medium

A producer sends messages to an Amazon SQS FIFO queue and retries on network errors, which sometimes creates duplicate messages. The messages do not carry a unique ID, but no two legitimate messages ever have the same body. The company wants duplicates removed without changing the message format. What should a solutions architect do?

- A. Increase the visibility timeout.
- B. Configure a dead-letter queue.
- C. Enable content-based deduplication on the queue.
- D. Enable long polling on the queue.

---

### Q36
**Task:** 2.1 · **Difficulty:** medium

Which statements about Amazon SQS, Amazon SNS and Amazon Kinesis Data Streams are correct? (Choose two.)

- A. SNS stores published messages on standard topics for 14 days so that late subscribers can read them.
- B. A consumer deletes an SQS message after processing it, and the message is then gone from the queue.
- C. SQS standard queues guarantee that messages are delivered in the order they were sent.
- D. Kinesis Data Streams in provisioned mode requires no capacity planning.
- E. Several applications can read the same Kinesis records independently and replay them within the retention period.

---

### Q37
**Task:** 2.1 · **Difficulty:** hard

A company is building a new set of microservices on AWS. The services need point-to-point queues and publish/subscribe topics. They have no dependency on any particular messaging protocol, and traffic is expected to grow to very high and unpredictable volumes. The team has RabbitMQ experience but wants the LEAST operational overhead and the most scalability. Which solution should a solutions architect recommend?

- A. Amazon MQ for RabbitMQ with a cluster deployment.
- B. RabbitMQ on an EC2 Auto Scaling group across three Availability Zones.
- C. Amazon SQS for queues and Amazon SNS for topics.
- D. Amazon MQ for ActiveMQ with an active/standby deployment.

---

### Q38
**Task:** 2.1 · **Difficulty:** easy

An operations team wants to receive an email when an Amazon CloudWatch alarm on a production database enters the ALARM state. Which service should the alarm action target?

- A. An Amazon SQS queue.
- B. An Amazon Data Firehose stream.
- C. An Amazon MQ topic.
- D. An Amazon SNS topic with an email subscription.

---

### Q39
**Task:** 3.5 · **Difficulty:** medium

A consumer application built with the Kinesis Client Library (KCL) reads from an Amazon Kinesis data stream. The team notices extra charges from another AWS service that the KCL uses to coordinate workers and record checkpoints. Which service is it?

- A. Amazon DynamoDB.
- B. Amazon S3.
- C. Amazon ElastiCache.
- D. AWS Systems Manager Parameter Store.

---

### Q40
**Task:** 3.5 · **Difficulty:** hard

A Kinesis data stream in provisioned mode has 10 shards and runs near its write limit. Marketing has announced a one-day event that will double the incoming traffic. Which action should a solutions architect take before the event to avoid write throttling?

- A. Register the consumers for enhanced fan-out.
- B. Use the UpdateShardCount API to increase the stream to 20 shards, and reduce it after the event.
- C. Increase the data retention period to 7 days.
- D. Increase the stream's maximum record size to 10 MiB.

---

### Q41
**Task:** 2.1 · **Difficulty:** hard

A stock trading platform publishes trade events that must be delivered to both a settlement service and a reporting service. Each service must receive every event exactly once, in the order the events were published for each account. Which design meets these requirements?

- A. An Amazon SNS standard topic with an Amazon SQS FIFO queue subscribed for each service.
- B. A single Amazon SQS FIFO queue that both services poll.
- C. An Amazon SNS FIFO topic with an Amazon SQS FIFO queue subscribed for each service, using the account ID as the message group ID.
- D. An Amazon SNS standard topic with an AWS Lambda function subscribed for each service.

---

### Q42
**Task:** 2.1 · **Difficulty:** medium

A SaaS provider uses one Amazon SQS standard queue for background jobs from all of its tenants. Occasionally a single tenant submits a huge burst of jobs, and jobs from other tenants wait a long time behind them. A new contract requires that a burst from one tenant must never delay another tenant's jobs, and that each tenant's backlog can be scaled and monitored on its own. Which solution meets these requirements?

- A. Create a separate SQS queue for each tenant, with consumers for each queue that scale on that queue's ApproximateNumberOfMessagesVisible metric.
- B. Add more consumers so the shared queue drains faster.
- C. Convert the queue to a FIFO queue that uses one message group ID for all tenants.
- D. Keep the shared queue and set the tenant ID as the message group ID so that SQS fair queues prioritize quieter tenants.

---

### Q43
**Task:** 2.1 · **Difficulty:** medium

A company distributes events through an Amazon SNS FIFO topic. A new analytics service subscribes an SQS FIFO queue to the topic and needs to receive the messages that were published during the previous 30 days. What should the company do?

- A. Configure an archive policy on the FIFO topic to retain messages, and set a replay policy on the new subscription.
- B. Read the old messages from the topic, which keeps all messages for 14 days by default.
- C. Increase the retention period of the new SQS FIFO queue to 30 days.
- D. Subscribe an Amazon Data Firehose stream to the FIFO topic and read the past messages from it.

---

### Q44
**Task:** 3.5 · **Difficulty:** medium

A company wants to send web server access logs to Amazon OpenSearch Service so that dashboards reflect activity within about a minute. The company does not want to build or manage ingestion servers or code. Which solution meets these requirements?

- A. Write the logs to Amazon Kinesis Data Streams and run a custom consumer on EC2 that indexes them in OpenSearch.
- B. Send the logs to an Amazon Data Firehose stream with OpenSearch Service as the destination and a 60-second buffer interval.
- C. Send the logs to an Amazon SQS queue and use an AWS Lambda function to index them in OpenSearch.
- D. Store the logs in Amazon S3 and load them into OpenSearch with a nightly batch job.

---

### Q45
**Task:** 3.5 · **Difficulty:** medium

An Amazon Data Firehose stream uses a Lambda function to transform records before delivery to Amazon Redshift. Some records fail transformation, and the company must not lose any of them. What should a solutions architect configure?

- A. Firehose's S3 backup so that failed records are written to an S3 bucket.
- B. A longer data retention period on the Firehose stream.
- C. An Amazon SQS dead-letter queue attached to the Firehose stream.
- D. Enhanced fan-out on the Firehose stream.

---

### Q46
**Task:** 3.5 · **Difficulty:** medium

A company delivers events to Amazon S3 with Amazon Data Firehose. Analysts query the data with Amazon Athena by customer ID and want each customer's data under its own S3 prefix to reduce the amount of data scanned. The company wants a managed solution. What should a solutions architect do?

- A. Add S3 Lifecycle rules that move objects into per-customer prefixes.
- B. Run an AWS Glue crawler on the bucket every hour.
- C. Enable dynamic partitioning on the Firehose stream using the customer ID from each record.
- D. Create one Firehose stream for each customer.

---

### Q47
**Task:** 3.5 · **Difficulty:** easy

Which statement correctly describes Amazon Data Firehose when compared with Amazon Kinesis Data Streams?

- A. Firehose stores data for up to 365 days so that consumers can replay it.
- B. Firehose scales automatically and does not require shard management.
- C. Firehose delivers records to consumers with lower latency than Kinesis Data Streams.
- D. Firehose requires you to write consumer applications with the Kinesis Client Library.

---

### Q48
**Task:** 3.5 · **Difficulty:** medium

A producer writes many very small records (about 100 bytes each) to a provisioned Kinesis data stream. The stream is throttled at 1,000 records per second per shard, although the data volume per shard is far below 1 MB per second. The company wants to avoid paying for more shards. What should a solutions architect recommend?

- A. Register the consumers for enhanced fan-out.
- B. Increase the stream's retention period.
- C. Replace the stream with an Amazon Data Firehose stream.
- D. Use the Kinesis Producer Library (KPL) with record aggregation to pack many small records into each Kinesis record.

---

### Q49
**Task:** 2.1 · **Difficulty:** medium

Application servers in private subnets have no route to the internet. They must send and receive messages from Amazon SQS, and the security team does not allow any traffic to leave the AWS network or pass through a NAT device. What should a solutions architect do?

- A. Add a NAT gateway in a public subnet and route SQS traffic through it.
- B. Create an interface VPC endpoint for Amazon SQS and use it from the servers.
- C. Create a gateway VPC endpoint for Amazon SQS and add it to the route tables.
- D. Create a VPC peering connection to the SQS service VPC.

---

### Q50
**Task:** 3.2 · **Difficulty:** medium

A producer sends millions of small messages per day to an Amazon SQS queue with one SendMessage call per message. Consumers delete each message individually. The company wants to cut SQS request costs without changing the queue type. What should the developers do?

- A. Convert the queue to a FIFO queue.
- B. Increase the queue's message retention period.
- C. Use SendMessageBatch and DeleteMessageBatch to handle up to 10 messages per request.
- D. Configure a delivery delay on the queue.

---

### Q51
**Task:** 2.1 · **Difficulty:** hard

Workers process video jobs from an Amazon SQS queue. A job can take anywhere from 1 minute to 2 hours. If a worker crashes, the job must be retried quickly, and jobs must not be processed twice while a healthy worker is still working on them. Which approach meets these requirements?

- A. Use a short visibility timeout, such as 5 minutes, and have each worker call ChangeMessageVisibility periodically to extend it while the job is still running.
- B. Set the visibility timeout to 12 hours so that no job ever becomes visible during processing.
- C. Keep the default 30-second visibility timeout and make the workers idempotent.
- D. Configure a dead-letter queue with a maxReceiveCount of 1.

---

### Q52
**Task:** 2.1 · **Difficulty:** medium

A bug caused thousands of messages to move from an Amazon SQS queue into its dead-letter queue. The bug has been fixed, and the messages must now be processed by the normal consumers. Which solution requires the LEAST effort?

- A. Write a script that receives each message from the DLQ and sends it to the source queue.
- B. Start a dead-letter queue redrive to move the messages back to the source queue.
- C. Increase the maxReceiveCount on the source queue's redrive policy.
- D. Purge the dead-letter queue and ask the producers to resend the messages.

---

### Q53
**Task:** 2.1 · **Difficulty:** medium

A developer tries to configure an existing Amazon SQS standard queue as the dead-letter queue for a FIFO queue, and the configuration fails. What should the developer do?

- A. Create a new FIFO queue and use it as the dead-letter queue.
- B. Use an Amazon SNS topic as the dead-letter queue.
- C. Increase the maxReceiveCount on the FIFO queue.
- D. Configure an AWS Lambda on-failure destination on the FIFO queue.

---

### Q54
**Task:** 2.1 · **Difficulty:** hard

A company is redesigning a two-tier order application. The web tier and the processing tier must scale independently, and orders must not be lost if the processing tier is slow or temporarily unavailable. Which combination of steps should a solutions architect take? (Choose two.)

- A. Have the web tier call the processing tier synchronously through an internal Application Load Balancer.
- B. Run the processing tier on a single large EC2 instance with a larger EBS volume.
- C. Place an Amazon SQS queue between the web tier and the processing tier.
- D. Run the processing tier in an Auto Scaling group that scales on the number of messages waiting per instance.
- E. Create an Amazon SNS topic with an email subscription for the processing tier.

---

### Q55
**Task:** 2.1 · **Difficulty:** medium

A third-party publisher sends JSON messages to a company's Amazon SNS topic. The publisher cannot add message attributes. A subscriber should only receive messages whose payload contains `"region": "EU"`. Which solution meets this requirement with the least operational overhead?

- A. Ask the publisher to add a message attribute for the region.
- B. Subscribe an AWS Lambda function that forwards only EU messages to the subscriber.
- C. Apply a subscription filter policy with the filter policy scope set to MessageBody.
- D. Configure the subscriber's SQS queue to drop non-EU messages.

---

### Q56
**Task:** 2.1 · **Difficulty:** easy

Which statement describes how Amazon SNS standard topics deliver messages?

- A. Subscribers poll the topic to retrieve messages.
- B. Messages are delivered in strict order to each subscriber.
- C. Messages are stored in the topic until each subscriber deletes them.
- D. SNS pushes a copy of each message to every subscription.

---

### Q57
**Task:** 2.1 · **Difficulty:** medium

A company is moving a self-managed RabbitMQ cluster that applications use over AMQP 0-9-1 to a managed service. The broker must keep working if one Availability Zone fails. Which solution meets these requirements?

- A. Amazon MQ for ActiveMQ with an active/standby deployment.
- B. Amazon MQ for RabbitMQ with a single-instance broker and daily backups.
- C. Amazon SQS FIFO queues.
- D. Amazon MQ for RabbitMQ with a cluster deployment across three Availability Zones.

---

### Q58
**Task:** 3.2 · **Difficulty:** hard

An AWS Lambda function consumes records from a Kinesis data stream. When the function hits a malformed record, it fails and Lambda retries the same batch repeatedly, so processing of that shard stops until the record expires. Which solution keeps the shard moving while saving the bad record for investigation?

- A. Increase the stream's retention period.
- B. Register the function as an enhanced fan-out consumer.
- C. Increase the number of shards in the stream.
- D. Configure the event source mapping to split the batch on error, limit retry attempts, and send failed record details to an on-failure destination such as an SQS queue.

---

### Q59
**Task:** 3.5 · **Difficulty:** medium

A logistics company wants to compute rolling 5-minute averages of vehicle telemetry arriving in an Amazon Kinesis data stream and write the results to another stream in real time. The company wants a managed service with minimal infrastructure to manage. Which service should it use?

- A. Amazon Managed Service for Apache Flink.
- B. Amazon Data Firehose.
- C. A self-managed Apache Spark Streaming cluster on Amazon EMR on EC2.
- D. Amazon Athena queries that run every 5 minutes against the stream.

---

### Q60
**Task:** 3.5 · **Difficulty:** medium

A company is building a Kinesis Data Streams pipeline for sensitive data. The data must be encrypted at rest, and producers in private subnets must reach the stream without going through the internet. Which combination of steps meets these requirements? (Choose two.)

- A. Enable server-side encryption on the stream with an AWS KMS key.
- B. Use the KPL with record aggregation.
- C. Create a gateway VPC endpoint for Kinesis Data Streams.
- D. Enable SSE-S3 on the stream.
- E. Create an interface VPC endpoint for Kinesis Data Streams.

---

### Q61
**Task:** 2.1 · **Difficulty:** medium

An application must keep using an Amazon SQS standard queue because it needs very high throughput and does not need ordering. Rarely, the same payment-notification message is processed twice, which sends a duplicate email to a customer. What is the BEST way to handle this?

- A. Set the visibility timeout to 12 hours.
- B. Make the consumer idempotent, for example by recording each processed message ID in Amazon DynamoDB with a conditional write and skipping IDs that already exist.
- C. Enable long polling on the queue.
- D. Delete each message immediately after receiving it and before processing it.

---

### Q62
**Task:** 2.1 · **Difficulty:** medium

A company publishes events to an Amazon SNS topic in us-east-1. A team in eu-west-1 needs the same events in an Amazon SQS queue in eu-west-1. The company wants the simplest solution. What should a solutions architect do?

- A. Create a copy of the topic in eu-west-1 and have the publisher send every event to both topics.
- B. Subscribe an AWS Lambda function that forwards each event to the queue in eu-west-1.
- C. Subscribe the eu-west-1 queue directly to the us-east-1 topic and allow the topic in the queue's access policy.
- D. Replicate the events with Amazon Kinesis Data Streams cross-Region replication.

---

### Q63
**Task:** 2.1 · **Difficulty:** medium

A mobile banking app registers each customer's device with Amazon SNS as a platform endpoint. The bank needs to send a fraud alert to a single customer's phone. Which approach has the least overhead?

- A. Publish the alert directly to that customer's platform endpoint ARN.
- B. Create a separate SNS topic for each customer and publish to it.
- C. Create an SQS queue for each device and have the app poll it.
- D. Publish to a shared topic and add a filter policy for every customer subscription.

---

### Q64
**Task:** 3.5 · **Difficulty:** medium

An order-tracking system writes status updates to a Kinesis data stream. Updates for the same order must be processed in the order they were written, and the load must be spread across all shards. Which partition key should the producer use?

- A. A random UUID generated for each record.
- B. The same constant value for every record.
- C. The order ID.
- D. The current timestamp, with consumers sorting records afterwards.

---

### Q65
**Task:** 3.5 · **Difficulty:** medium

An application writes clickstream records that only need to be stored in Amazon S3 for later batch analysis. No application needs to read them in real time. Which ingestion design is the MOST cost-effective and simplest?

- A. Write the records directly to an Amazon Data Firehose stream (Direct PUT) that delivers to S3.
- B. Write the records to Amazon Kinesis Data Streams and attach an Amazon Data Firehose stream that delivers to S3.
- C. Write the records to Amazon Kinesis Data Streams and use an AWS Lambda function to write each record to S3.
- D. Send the records to an Amazon SQS queue and use an AWS Lambda function to write them to S3.

---

### Q66
**Task:** 3.5 · **Difficulty:** medium

Application servers on Amazon EC2 write log files to local disk. The company wants new log lines to be sent continuously to an Amazon Data Firehose stream, with retries and file rotation handled automatically, without writing code. What should a solutions architect do?

- A. Run an hourly cron job that copies the log files to Amazon S3.
- B. Write a custom application with the AWS SDK that tails the files and calls PutRecordBatch.
- C. Use AWS Systems Manager Run Command to upload the files every minute.
- D. Install and configure the Kinesis Agent on the instances to send the log files to the Firehose stream.

---

### Q67
**Task:** 3.5 · **Difficulty:** medium

A company is configuring an Amazon Data Firehose stream with a provisioned Amazon Redshift cluster as the destination. What does Firehose use to load the data into Redshift?

- A. A Redshift Spectrum external table that points at the stream.
- B. An intermediate Amazon S3 bucket, followed by a Redshift COPY command that Firehose issues.
- C. An AWS Database Migration Service task that Firehose creates.
- D. An AWS Glue ETL job that Firehose schedules.

---

### Q68
**Task:** 3.5 · **Difficulty:** hard

A data platform team wants streaming JSON events to land in Amazon S3 as Apache Parquet files, partitioned by date, so that Amazon Athena queries scan less data. The team wants a fully managed, no-code ingestion path. Which solution meets these requirements?

- A. An AWS Glue streaming ETL job written in PySpark.
- B. An Apache Flink application on an Amazon EMR cluster.
- C. An Amazon Data Firehose stream to Amazon S3 with record format conversion to Apache Parquet, using a schema from the AWS Glue Data Catalog, and a date-based S3 prefix.
- D. An AWS Lambda function that runs Amazon Athena INSERT statements for each event.

---

### Q69
**Task:** 2.1 · **Difficulty:** hard

Users upload images to an Amazon S3 bucket. For every new image, three independent processes must run: thumbnail creation, metadata extraction and malware scanning. Each process must scale independently, and no upload may be missed if one process is temporarily failing. Which combination of steps meets these requirements? (Choose three.)

- A. Configure three S3 event notifications for the same event type and prefix, one per process.
- B. Configure an S3 event notification for object creation that publishes to an Amazon SNS topic.
- C. Configure one AWS Lambda function that calls the three processes synchronously in sequence.
- D. Create an Amazon SQS queue for each process and subscribe each queue to the topic.
- E. Increase the S3 bucket's request rate by adding more prefixes.
- F. Have each process consume from its own queue and scale on that queue's depth.

---

### Q70
**Task:** 3.2 · **Difficulty:** medium

A consumer uses ReceiveMessage with default settings on an Amazon SQS queue that holds only a few messages. Some calls return no messages even though messages are available, and the consumer loops many times before it gets them. What should the developer do?

- A. Increase the queue's visibility timeout.
- B. Convert the queue to a FIFO queue.
- C. Increase MaxNumberOfMessages to 10 and keep short polling.
- D. Use long polling by setting WaitTimeSeconds on the ReceiveMessage call.

---

### Q71
**Task:** 2.1 · **Difficulty:** easy

An ad-tech company needs to ingest about 20,000 independent bid events per second into a queue for asynchronous processing. Ordering does not matter, and the consumers are idempotent. Which option is the MOST cost-effective and simplest?

- A. An Amazon SQS FIFO queue with batching.
- B. An Amazon MQ single-instance broker.
- C. An Amazon SNS FIFO topic.
- D. An Amazon SQS standard queue.

---

### Q72
**Task:** 3.5 · **Difficulty:** hard

A company ingests a steady, predictable 50 MB per second into Amazon Kinesis Data Streams around the clock. Traffic has varied by less than 10% for a year. The company wants to minimize cost. Which capacity configuration should a solutions architect choose?

- A. Provisioned mode with enough shards for the steady load plus some headroom.
- B. On-demand mode so that capacity is always managed automatically.
- C. Amazon Data Firehose in place of the stream for the existing real-time consumers.
- D. An Amazon SQS standard queue in place of the stream.

---

### Q73
**Task:** 3.2 · **Difficulty:** medium

A company wants to reduce both the cost and the number of API calls made by consumers of an Amazon SQS queue, without adding delay to message processing. Which actions should the developers take? (Choose two.)

- A. Use short polling with a wait time of 0 seconds.
- B. Reduce the message retention period to 1 hour.
- C. Configure a 15-minute delivery delay on the queue.
- D. Enable long polling with a wait time of up to 20 seconds.
- E. Receive up to 10 messages per ReceiveMessage call and delete them with DeleteMessageBatch.

---

### Q74
**Task:** 2.1 · **Difficulty:** hard

A company wants Amazon S3 event notifications from a bucket to publish to an Amazon SNS topic. The topic must be encrypted at rest. After encryption is enabled, S3 can no longer publish to the topic. Which combination of steps will fix the problem? (Choose two.)

- A. Keep the AWS managed key (alias/aws/sns) and add S3 to its key policy.
- B. Use a customer managed KMS key for the topic, with a key policy that allows the S3 service principal to use kms:GenerateDataKey* and kms:Decrypt.
- C. Make sure the topic's access policy allows the s3.amazonaws.com service principal to publish, restricted with aws:SourceArn for the bucket.
- D. Create an IAM user for S3 and store its keys in the bucket's notification configuration.
- E. Create an interface VPC endpoint for SNS in the bucket's VPC.

---

### Q75
**Task:** 3.5 · **Difficulty:** easy

Which of the following are supported destinations for Amazon Data Firehose? (Choose two.)

- A. Amazon S3.
- B. Amazon SQS.
- C. Amazon OpenSearch Service.
- D. Amazon DynamoDB.
- E. Amazon EBS.

---
