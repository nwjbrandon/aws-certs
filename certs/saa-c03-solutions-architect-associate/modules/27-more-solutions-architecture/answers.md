# Answers: More Solutions Architecture: Event Patterns, Caching, IP Blocking, HPC

SAA-C03 · Module 27 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** This is the SNS-to-SQS fan-out pattern. The producer publishes once, SNS pushes a copy to every subscribed queue, and each queue keeps messages durably (up to 14 days) until its service processes them. New consumers subscribe without changing the producer.

**Why not the others:**
- A: Consumers of one queue compete for messages. Each order would be processed by only one service.
- C: This works, but the producer must know every consumer and handle partial failures if one send fails. Adding a consumer means changing the producer.
- D: SNS retries HTTPS deliveries for a limited time. A service that is down for hours could miss messages, and nothing buffers them for later processing.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html

---

### Q2
**Answer:** A

**Why A:** The queue policy must grant the SNS service principal permission to send messages, usually restricted to the topic's ARN. Without it, SNS deliveries are denied. If the queue uses a customer managed KMS key, the key policy must also allow SNS.

**Why not the others:**
- B: SNS delivers directly to SQS.
- C: SNS-to-SQS delivery in the same Region (and cross-Region) is supported.
- D: Standard queues are the usual fan-out target. FIFO queues pair with FIFO topics.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/subscribe-sqs-queue-to-sns-topic.html

---

### Q3
**Answer:** C

**Why C:** SNS message filtering evaluates a JSON filter policy against message attributes (or the message body) for each subscription. Only matching messages are delivered to that queue, without any extra code.

**Why not the others:**
- A: Delay queues postpone delivery. They do not filter.
- B: This adds topics and requires publisher changes, which is more effort.
- D: This works but pays for and processes every message.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-message-filtering.html

---

### Q4
**Answer:** A

**Why A:** SNS FIFO topics preserve ordering per message group and deduplicate messages. Fanning out to SQS FIFO queues keeps that ordering for each consumer.

**Why not the others:**
- B: Firehose is a delivery service to storage and analytics destinations, not an ordered per-account processing fan-out.
- C: Standard topics and queues give best-effort ordering and at-least-once delivery, so duplicates and reordering can occur.
- D: SQS FIFO queues can only subscribe to SNS FIFO topics. A standard topic does not guarantee ordering.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-fifo-topics.html

---

### Q5
**Answer:** A

**Why A:** For SQS triggers, retries happen as the message becomes visible again. The source queue's redrive policy moves the message to the DLQ after maxReceiveCount receives.

**Why not the others:**
- B: A longer timeout delays retries but does not stop them or move failed messages aside.
- C: SQS queues cannot push to SNS, and this does not count attempts.
- D: With an SQS event source mapping, Lambda invokes the function synchronously. The function's asynchronous DLQ setting does not apply.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html

---

### Q6
**Answer:** D

**Why D:** In a FIFO queue, a failing message blocks the rest of its message group until it succeeds or is removed. A FIFO DLQ on the source queue moves the bad message aside after the receive limit, so the group can continue in order.

**Why not the others:**
- A: SNS cannot sit between an SQS queue and Lambda in this way, and it does not solve the poison-message problem.
- B: This unblocks processing but loses ordering and exactly-once processing.
- C: Messages in one message group are processed one at a time in order, so more concurrency does not unblock a failing group.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html

---

### Q7
**Answer:** C

**Why C:** For asynchronous invocations, Lambda retries twice by default. An on-failure destination receives an invocation record with the request, the response and error details. A function DLQ would receive only the event, without the error context.

**Why not the others:**
- A: SNS subscription redrive policies capture messages that SNS cannot deliver, not function errors after the invocation was accepted.
- B: Event source mappings make Lambda poll a queue. They do not handle failures of SNS-triggered invocations.
- D: Filtering controls which messages are delivered. It does not handle failures.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html

---

### Q8
**Answer:** B

**Why B:** S3 event notifications can invoke Lambda directly, with prefix and suffix filters. The function runs only when matching objects arrive, with no servers to manage.

**Why not the others:**
- A: Inventory reports are daily or weekly, which is far too slow.
- C: Replication copies objects. It does not process them.
- D: Polling is slower, costs more and needs server management.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html

---

### Q9
**Answer:** A, D

**Why A, D:** One notification to SNS fans out to many subscribers, which avoids the overlap restriction. With EventBridge enabled, S3 sends all events to the default event bus, where multiple rules can each match the same events and send them to different targets.

**Why not the others:**
- B: S3 cannot send event notifications to FIFO queues, and SQS does not fan out.
- C: This multiplies storage cost and complexity.
- E: Object Lambda transforms data on GET requests. It does not deliver upload events.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html

---

### Q10
**Answer:** B

**Why B:** EventBridge supports advanced JSON content filters (such as object size and key patterns), many targets including SQS FIFO queues, and archive and replay of events.

**Why not the others:**
- A: S3 event notifications cannot target SQS FIFO queues, and they cannot filter by object size or replay events.
- C: CloudTrail delivers logs to S3 and CloudWatch Logs. It does not send events to queues by itself.
- D: SQS FIFO queues cannot subscribe to SNS standard topics, and this offers no replay.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.html

---

### Q11
**Answer:** D

**Why D:** EventBridge receives "AWS API Call via CloudTrail" events for management API calls. A rule matching eventSource dynamodb.amazonaws.com and eventName DeleteTable can notify the team through SNS in near real time.

**Why not the others:**
- A: A daily comparison does not meet the within-minutes requirement.
- B: Streams capture item-level changes, not table deletions.
- C: Hourly batch queries are slower and require scheduling and maintenance.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event-cloudtrail.html

---

### Q12
**Answer:** D

**Why D:** API Gateway can call AWS service APIs directly by mapping requests to the PutRecord action, with an IAM role for permissions. Firehose then batches records from the stream into S3 files with no code.

**Why not the others:**
- A: SQS does not write messages to S3 by itself.
- B: ALB targets are instances, IPs, containers or Lambda functions. An ALB cannot write to Kinesis.
- C: This requires Lambda code, which the company wants to avoid.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/integrating-api-with-aws-services-kinesis.html

---

### Q13
**Answer:** A

**Why A:** Caching at the edge serves most requests from locations near readers, removing them from the ALB, EC2 and database entirely. A short TTL keeps content reasonably fresh.

**Why not the others:**
- B: Bigger instances add capacity but do not cache or reduce global latency.
- C: Read replicas scale database reads but do not cache whole pages or reduce latency for distant users.
- D: ElastiCache reduces database load, but every request still reaches the Region, so distant readers see no latency gain.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html

---

### Q14
**Answer:** B

**Why B:** API Gateway REST APIs support stage-level caching. Responses are served from the cache for the TTL (default 300 seconds, maximum 3600 seconds), so repeated requests do not invoke Lambda or DynamoDB.

**Why not the others:**
- A: DAX reduces read latency to DynamoDB, but Lambda is still invoked on every request.
- C: More memory makes each invocation faster but does not reduce the number of invocations.
- D: HTTP APIs are cheaper per request but do not support built-in caching.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-caching.html

---

### Q15
**Answer:** B, C

**Why B, C:** Edge caches reduce network hops and origin load, but stale content can persist until the TTL expires or an invalidation is issued. TTL is the main lever between freshness and efficiency.

**Why not the others:**
- A: Application caches still need TTLs or write-through/invalidation logic to stay consistent.
- D: Per-user content generally has low cache value and can leak data between users if cache keys are wrong.
- E: DAX caches DynamoDB only.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/database-caching-strategies-using-redis/caching-patterns.html

---

### Q16
**Answer:** C

**Why C:** NACLs support deny rules and are evaluated in order. A low-numbered deny blocks the attacker before the general allow rules.

**Why not the others:**
- A: WAF cannot be associated with an EC2 instance. It integrates with CloudFront, ALB, API Gateway and some other services.
- B: Shield Standard is automatic, network-layer DDoS protection. It does not block individual IPs on request.
- D: Security groups only support allow rules.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html

---

### Q17
**Answer:** A

**Why A:** Behind an ALB, the instances see the ALB's addresses (the client IP is only in the X-Forwarded-For header). Filtering must happen where the client IP is visible: the ALB subnet NACL, or AWS WAF on the ALB, which can match source IPs and forwarded IP headers.

**Why not the others:**
- B: NACLs support IPv4, and security groups cannot deny.
- C: NACL changes take effect quickly.
- D: The inbound connection never carries the client IP into the private subnets, so neither direction helps there.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/x-forwarded-headers.html

---

### Q18
**Answer:** A

**Why A:** Since August 2023, NLBs support security groups. A security group on the NLB filters clients before they reach the targets, and the targets can trust only the NLB's security group.

**Why not the others:**
- B: NACLs can do this but need deny rules for everyone else or carefully ordered allows, plus ephemeral port rules, so the security group approach is simpler. NACLs also have small rule limits.
- C: AWS WAF does not integrate with Network Load Balancers.
- D: CloudFront does not front arbitrary TCP traffic through an NLB, and geo restriction filters countries, not partner IP ranges.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-security-groups.html

---

### Q19
**Answer:** C, D

**Why C, D:** With CloudFront in front, the ALB only sees CloudFront edge IP addresses, so NACLs at the ALB cannot filter end users. WAF on CloudFront inspects the real client IP. CloudFront geo restriction blocks requests by viewer country at the edge. A WAF geo match statement is an alternative.

**Why not the others:**
- A: Shield Advanced protects resources like CloudFront and ALB from DDoS but does not provide targeted IP or country blocking by itself.
- B: That blocks all legitimate CloudFront traffic.
- E: Security groups cannot deny, and the ALB sees CloudFront IPs anyway.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/georestrictions.html

---

### Q20
**Answer:** A, D

**Why A, D:** The managed prefix list com.amazonaws.global.cloudfront.origin-facing contains the IP ranges CloudFront uses to reach origins. Referencing it in the ALB security group blocks direct internet access. A custom header known only to CloudFront ensures that requests came through your distribution, not another CloudFront distribution.

**Why not the others:**
- B: Signed URLs restrict viewer access to content and are not used for origin protection.
- C: Cross-zone load balancing distributes traffic across AZs. It does not restrict sources.
- E: ALBs run in Regions, not edge locations.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/restrict-access-to-load-balancer.html

---

### Q21
**Answer:** C, D

**Why C, D:** A cluster placement group packs instances close together on a low-latency, high-bandwidth network segment. EFA traffic also cannot cross AZs, so the cluster must be in one AZ anyway. EFA provides OS-bypass networking with low, consistent latency for MPI and NCCL workloads, which is critical for tightly coupled HPC.

**Why not the others:**
- A: Cross-AZ placement adds latency, and EFA traffic does not cross AZs.
- B: Spread groups put instances on distinct hardware for resilience, increasing distance rather than reducing latency.
- E: The Intel 82599 Virtual Function interface is legacy enhanced networking with up to 10 Gbps, slower than ENA or EFA.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/efa.html

---

### Q22
**Answer:** A

**Why A:** EFA provides OS-bypass with the Scalable Reliable Datagram protocol. On Windows, an EFA interface works only as an ENA except for AWS CDI SDK applications, so for HPC it is a Linux feature.

**Why not the others:**
- B: EFA is an optional networking feature at no additional cost on supported instance types.
- C: EFA OS-bypass traffic is not routable and cannot cross AZs or VPCs. The ENA part of an EFA interface carries normal IP traffic.
- D: A standard EFA interface includes an ENA device for regular IP networking, and instances still live in a VPC.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/efa.html

---

### Q23
**Answer:** B

**Why B:** FSx for Lustre is a high-performance parallel file system for HPC with very high throughput and IOPS. A data repository association lazily loads objects from S3 and can export results back.

**Why not the others:**
- A: Mountpoint gives high-throughput access to S3 for read-heavy workloads, but it is not a full POSIX file system with low-latency shared writes.
- C: EFS is a scalable NFS file system, but it is not designed for the extreme parallel throughput and low latency of large HPC jobs.
- D: EBS volumes are block storage attached to one instance (or a few with Multi-Attach in one AZ), not a shared file system for thousands of cores.

**Ref:** https://docs.aws.amazon.com/fsx/latest/LustreGuide/what-is.html

---

### Q24
**Answer:** B

**Why B:** ParallelCluster is an open-source cluster management tool that creates the VPC resources, head node, auto-scaling compute fleets (Slurm or AWS Batch), shared storage such as FSx for Lustre, and EFA networking from a YAML configuration file.

**Why not the others:**
- A: AWS Batch is a managed batch scheduler, but it does not build a Slurm cluster from a configuration file.
- C: Elastic Beanstalk deploys web applications, not HPC clusters.
- D: EMR runs big data frameworks such as Spark and Hadoop, not MPI HPC clusters with Slurm.

**Ref:** https://docs.aws.amazon.com/parallelcluster/latest/ug/what-is-aws-parallelcluster.html

---

### Q25
**Answer:** D

**Why D:** AWS Batch multi-node parallel jobs run a single job across multiple EC2 instances (with a main node and child nodes) and support tightly coupled workloads, including EFA on supported instances.

**Why not the others:**
- A: ECS services keep tasks running for long-lived applications. They do not schedule batch MPI jobs.
- B: Lambda invocations are capped at a maximum timeout (15 minutes, raised to 30 minutes in November 2026) and have no MPI networking between invocations, so they cannot run a tightly coupled multi-node job.
- C: Array jobs run many independent copies of a job. They are for loosely coupled work, not a single MPI run.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/multi-node-parallel-jobs.html

---

### Q26
**Answer:** A

**Why A:** Loosely coupled, interruptible work is a good fit for Spot, which can save up to 90% compared with On-Demand. Diversifying instance types and using capacity-optimized allocation reduces interruptions.

**Why not the others:**
- B: Cluster placement groups help tightly coupled jobs, not independent ones, and On-Demand costs more.
- C: Dedicated Hosts are for licensing and compliance and are much more expensive.
- D: Reserving for peak capacity wastes money when demand is bursty.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/allocation-strategies.html

---

### Q27
**Answer:** D

**Why D:** Instance store volumes are physically attached to the host and can deliver millions of IOPS with very low latency. Data is lost when the instance stops or terminates, which is acceptable for scratch data.

**Why not the others:**
- A: S3 is object storage with higher latency, not a local scratch disk.
- B: EFS is network storage with higher latency than local disks.
- C: gp3 performs well (up to 80,000 IOPS per volume since 2025) but is network-attached and below the local NVMe performance of instance store.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html

---

### Q28
**Answer:** C

**Why C:** ENA provides SR-IOV-based enhanced networking with higher bandwidth, higher PPS and lower latency for normal TCP/IP traffic. It is supported on current-generation instances, with bandwidth up to hundreds of Gbps on the largest network-optimized types.

**Why not the others:**
- A: Spread placement improves fault isolation, not network performance.
- B: EFA's OS-bypass benefits require applications to use Libfabric-based libraries such as MPI or NCCL.
- D: Public addressing does not improve network performance.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/enhanced-networking-ena.html

---

### Q29
**Answer:** B

**Why B:** DataSync automates and accelerates transfers between on-premises storage and S3, EFS or FSx, with scheduling, encryption and integrity checks. At 10 Gbps, 300 TB moves in roughly three to four days at full utilization, well within a month.

**Why not the others:**
- A: Snowmobile has been retired.
- C: Snowball Edge is no longer available to new customers (since November 2025). AWS directs new customers to DataSync, Data Transfer Terminal or partner options.
- D: This works but lacks scheduling, verification and managed retries, and it does not use the dedicated link as efficiently.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html

---

### Q30
**Answer:** D

**Why D:** The ASG replaces a failed instance in a healthy AZ. The new instance reattaches the same Elastic IP (found by tag) on start, so clients keep the fixed IP without manual action.

**Why not the others:**
- A: Auto recovery restarts the instance on new hardware in the same AZ, so it does not survive an AZ failure.
- B: The application must run as a single instance, and an ALB does not provide a fixed IP address.
- C: This adds a second Region and a running standby. It is more overhead than needed, and it uses DNS, not a fixed IP.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/auto-scaling-benefits.html

---

### Q31
**Answer:** C

**Why C:** Snapshots are stored regionally in S3 and can be restored in any AZ. Lifecycle hooks pause the instance during termination and launch so that automation (for example, Lambda triggered by EventBridge) can snapshot, restore and attach the volume.

**Why not the others:**
- A: Multi-Attach only works for io1/io2 volumes within one AZ.
- B: EBS has no continuous cross-AZ replication feature. Snapshots are the mechanism for moving data between AZs.
- D: Instance store data is lost when the instance terminates.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/lifecycle-hooks.html

---

### Q32
**Answer:** C

**Why C:** CloudWatch alarms detect the failure, and a small Lambda function calls StartInstances and AssociateAddress. An Elastic IP can be remapped to another instance in the Region within seconds.

**Why not the others:**
- A: An Elastic IP can only be associated with one instance or network interface at a time.
- B: An NLB does provide static IPs per AZ, but it is designed to send traffic to multiple healthy targets, and the standby is stopped. It does not move the existing Elastic IP.
- D: Placement groups control physical placement. They do not share IPs.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html

---

### Q33
**Answer:** A, C

**Why A, C:** Event source mappings poll SQS and invoke the function synchronously. Retries come from SQS visibility, and the source queue's DLQ handles poison messages. SNS pushes to Lambda asynchronously. Lambda queues the event and retries on errors, then sends failures to a configured destination or DLQ.

**Why not the others:**
- B: SNS does not keep messages for 14 days. That is SQS's maximum retention.
- D: Lambda supports SQS FIFO queues as event sources.
- E: Messages in one message group are processed in order, one batch at a time.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html

---

### Q34
**Answer:** A, B, E

**Why A, B, E:** S3 can publish directly to SNS standard topics, SQS standard queues, Lambda functions and Amazon EventBridge. S3 can publish directly to SNS standard topics, SQS standard queues, Lambda functions and Amazon EventBridge. S3 can publish directly to SNS standard topics, SQS standard queues, Lambda functions and Amazon EventBridge.

**Why not the others:**
- C: FIFO queues are not supported as direct S3 notification destinations. Use EventBridge instead.
- D: Kinesis is reachable through EventBridge rules, not as a direct S3 notification destination.
- F: Step Functions is reachable through EventBridge rules, not directly.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html

---

### Q35
**Answer:** B, C

**Why B, C:** WAF integrates with API Gateway REST APIs. IP set rules block known bad addresses, and rate-based rules block IPs that exceed a request threshold. API Gateway throttling limits steady-state rate and burst per stage, method or API key, returning 429 errors when exceeded.

**Why not the others:**
- A: Caching reduces backend load but does not block abusive clients.
- D: Security groups cannot deny, and they do not sit in front of API Gateway.
- E: A regional REST API endpoint is not inside your VPC subnets, so NACLs do not apply.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-control-access-aws-waf.html

---

### Q36
**Answer:** B

**Why B:** AWS recommends scaling SQS consumers on backlog per instance against an acceptable target. This scales the workers with the work actually waiting.

**Why not the others:**
- A: The web tier's CPU does not reflect the work waiting for the workers.
- C: Sales spikes may not follow a fixed schedule.
- D: A longer visibility timeout changes retry timing but does not add processing capacity.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-using-sqs-queue.html

---

### Q37
**Answer:** C

**Why C:** EventBridge Pipes connect DynamoDB Streams to an event bus without code. Each team adds rules with content-based filtering and its own targets, and the archive lets events be replayed later. The order service does not change.

**Why not the others:**
- A: SNS fan-out with filtering decouples consumers, but SNS has no built-in archive and replay of past events.
- B: Polling a table is inefficient, couples teams to the schema and does not support replay.
- D: This tightly couples the producer to every consumer.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-archive.html

---

### Q38
**Answer:** A, B, E

**Why A, B, E:** Automating cluster creation and scale-down means the firm pays for the 200 nodes only during the nightly window. Tightly coupled MPI jobs need EFA and close placement. Spot interruptions would kill the whole MPI run, so reliable capacity is worth paying for within the deadline. Scratch FSx for Lustre gives high parallel throughput at low cost for short-lived jobs, and its S3 data repository link handles loading and exporting.

**Why not the others:**
- C: For a single tightly coupled MPI job with a deadline, the interruption of any Spot node can fail the whole run.
- D: Cross-AZ placement increases latency, and EFA traffic cannot cross AZs.
- F: EFS is cheaper for general file sharing, but it cannot match Lustre's parallel throughput for 50 TB within the window.

**Ref:** https://docs.aws.amazon.com/parallelcluster/latest/ug/what-is-aws-parallelcluster.html

---

### Q39
**Answer:** D

**Why D:** Rate-based rules automatically block IPs that exceed the threshold over the evaluation window. AWS Managed Rules provide an IP reputation list and SQL injection protection. Applying them on CloudFront blocks traffic at the edge with the real client IP.

**Why not the others:**
- A: This is custom code, slow to react and limited by NACL rule quotas.
- B: Shield Advanced adds DDoS protection and response support, but SQL injection and IP reputation blocking are WAF features.
- C: GuardDuty detects threats but does not block traffic by itself. It would need custom automation.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-type-rate-based.html

---
