# More Solutions Architecture: Event Patterns, Caching, IP Blocking, HPC

SAA-C03 · Module 27 · facts checked against AWS docs and What's New, December 2026

## Exam relevance

- **Task 2.1 Design scalable and loosely coupled architectures**: SNS/SQS fan-out, Lambda with SQS
  and SNS (retries, DLQs, destinations), S3 event notifications vs EventBridge, EventBridge for API
  call events, API Gateway direct service integrations, scaling consumers on queue backlog.
- **Task 1.2 Design secure workloads and applications**: where to block an IP address (NACL,
  security group, ALB, NLB, WAF, CloudFront), protecting origins behind CloudFront.
- **Task 3.2 Design high-performing and elastic compute solutions**: HPC on AWS: EFA, enhanced
  networking, cluster placement groups, FSx for Lustre, instance store, AWS Batch, ParallelCluster,
  Spot.
- **Task 2.2 Design highly available and/or fault-tolerant architectures**: making a single EC2
  instance highly available (Elastic IP reattachment, ASG of 1 across AZs, EBS snapshots with lifecycle
  hooks).

This module ties earlier services together into patterns. The exam likes "which layer can see the
client IP", "how to send one event to many consumers", and "which HPC building block fixes this
bottleneck".

## Core concepts

### Lambda with SQS and SNS

| Integration | How Lambda is invoked | Retries | Where failures go |
|---|---|---|---|
| **SQS (standard)** | Event source mapping polls, invokes **synchronously** with batches | Message reappears after the visibility timeout | **DLQ on the source queue** (redrive policy, `maxReceiveCount`) |
| **SQS FIFO** | Same, in order per message group | A failing message **blocks its message group** | FIFO DLQ on the source queue |
| **SNS** | Pushes **asynchronously** | Lambda async retries (2 by default) | Lambda **on-failure destination** (includes error details) or function DLQ |

- Partial batch responses (`ReportBatchItemFailures`) let an SQS-triggered function fail only the bad
  messages in a batch.
- SQS keeps messages up to 14 days (default 4). SNS does not store messages for later consumers.

### Fan-out: SNS → multiple SQS queues

- Producer publishes **once** to an SNS topic; each consumer has its own SQS queue subscribed. Fully
  decoupled, no data loss (queues buffer), add consumers without touching the producer.
- The SQS **queue policy** must allow `sqs:SendMessage` from the SNS topic (condition
  `aws:SourceArn`). With SSE-KMS customer managed keys, the key policy must allow SNS too.
- Works cross-Region and cross-account.
- **Message filtering**: a JSON filter policy on each subscription (attributes or body) so queues get
  only relevant messages.
- **Ordering**: SNS FIFO topic → SQS FIFO queues for ordering per message group and deduplication.
- Classic use: S3 can only have one notification per event type and prefix combination, so send the
  event to SNS and fan out.

### S3 event notifications

- Events: `s3:ObjectCreated`, `s3:ObjectRemoved`, `s3:ObjectRestore`, `s3:Replication`, lifecycle,
  tagging and others; prefix and suffix filters (for example `*.jpg`).
- Direct destinations: **SNS standard topic, SQS standard queue, Lambda function**, or **Amazon
  EventBridge**. **SQS FIFO and SNS FIFO are not direct destinations** (use EventBridge).
- Delivery is typically in seconds but can take a minute or more; at-least-once delivery.
- Destination resource policies must allow S3 to publish or invoke.
- **S3 → EventBridge**: turn it on for the bucket and all events go to the default bus. Gives
  advanced JSON filtering (metadata, object size, key patterns), many targets (Step Functions, Kinesis
  Data Streams, Data Firehose, SQS FIFO, …), **archive and replay**, and multiple rules per event.

### EventBridge: intercepting API calls

- With CloudTrail recording management events, EventBridge receives **"AWS API Call via CloudTrail"**
  events. A rule matching `eventSource` and `eventName` (for example DynamoDB `DeleteTable`, or root
  user sign-in through console sign-in events) can notify SNS, invoke Lambda or start remediation.
- **EventBridge Pipes** connect sources (DynamoDB Streams, Kinesis, SQS, …) to targets with optional
  filtering and enrichment, no code.

### API Gateway: AWS service integrations

- REST APIs can call AWS service APIs directly (no Lambda) using an IAM execution role and mapping
  templates: Kinesis Data Streams `PutRecord`, SQS `SendMessage`, DynamoDB, Step Functions, S3.
- Classic pattern: client → API Gateway → Kinesis Data Streams → Amazon Data Firehose (Kinesis Data
  Firehose) → S3 (optionally Athena on top).
- API Gateway also provides throttling (stage, method, usage plans) and REST API caching (default TTL
  300 s, maximum 3600 s).

### Caching strategies

```
Client → CloudFront (edge) → API Gateway (cache) → App (EC2/Lambda) → ElastiCache / DAX → Database
                         ↘ S3 (static)
```

- The closer to the user, the lower the latency and the less load on everything behind it, but the
  harder freshness and invalidation become.
- Levers: **TTL** (freshness vs hit ratio), cache keys (what makes responses unique), and
  invalidation.
- CloudFront: static assets, and dynamic content with short TTLs; S3 → CloudFront transfer is free.
- API Gateway caching: per stage, per method. HTTP APIs have no built-in cache.
- ElastiCache (Valkey/Redis OSS/Memcached): application-side caching for any data store; you manage
  invalidation (lazy loading, write-through, TTL).
- DAX: microsecond reads for **DynamoDB only**.

### Blocking an IP address

| Architecture | What sees the client IP | Where to block |
|---|---|---|
| EC2 with public IP | NACL, security group, OS firewall | **NACL deny** (SG can only allow) |
| ALB → EC2 | ALB subnet NACL, ALB SG, WAF on ALB. Instances see the ALB's IP (client IP in `X-Forwarded-For`) | **NACL on ALB subnets** or **AWS WAF on the ALB** |
| NLB → EC2 | NLB security group (supported since Aug 2023); with client IP preservation the targets also see the client IP | **NLB security group** (allow list), NACL. **WAF does not attach to NLB** |
| CloudFront → ALB → EC2 | Only CloudFront sees the viewer IP; the ALB sees CloudFront IPs | **AWS WAF on CloudFront** (IP sets, rate-based rules), **CloudFront geo restriction**. NACL at the ALB is **not** helpful |

- Protect an ALB origin so users cannot bypass CloudFront: ALB security group allows only the AWS
  managed prefix list `com.amazonaws.global.cloudfront.origin-facing`, plus a secret custom header
  checked by the ALB listener rule or WAF.
- WAF features: IP sets (up to 10,000 addresses each), **rate-based rules**, AWS Managed Rules (IP
  reputation, SQLi, known bad inputs), geo match. Attaches to CloudFront, ALB, API Gateway REST APIs,
  AppSync, Cognito user pools, App Runner and Verified Access.
- NACLs have small rule quotas (20 per direction by default, 40 max), so they suit a few addresses,
  not thousands.

### High Performance Computing (HPC)

Why cloud: create huge numbers of resources quickly, shorten time to results, pay only for use.
Workloads: genomics, computational chemistry, financial risk modelling, weather prediction, CFD,
ML/DL training, autonomous driving simulation.

**Data management and transfer**
- **AWS Direct Connect**: move GB/s privately and consistently.
- **AWS DataSync**: online, scheduled, verified transfers between on-premises storage (NFS, SMB, HDFS,
  object) and S3, EFS and all FSx file systems.
- **Snow Family**: Snowball Edge is no longer available to new customers (since November 2025) and
  Snowmobile is retired. For offline transfer of very large datasets, AWS now points new customers to
  AWS Data Transfer Terminal or partners; existing customers can still use Snowball Edge.

**Compute and networking**
- Instance families: compute-optimized, GPU, HPC-specific (hpc7a, hpc7g, hpc8a…).
- **Spot Instances / Spot Fleet / Batch with Spot** for loosely coupled, interruptible work (up to
  90% off). Avoid Spot for a single tightly coupled MPI run with a deadline.
- **Cluster placement group**: instances close together in one AZ, low latency, high per-flow bandwidth.
- **Enhanced networking (SR-IOV)**: higher bandwidth, higher packets per second, lower latency.
  - **ENA** on all current-generation instances (bandwidth from tens up to hundreds of Gbps on
    network-optimized types).
  - Intel 82599 VF: legacy, up to 10 Gbps.
- **Elastic Fabric Adapter (EFA)**: ENA plus an OS-bypass device for **tightly coupled HPC and ML**.
  Applications use **MPI or NCCL** through Libfabric, which bypasses the kernel (SRD protocol) for low,
  consistent latency. Linux for HPC (on Windows it acts as plain ENA except for CDI SDK apps). EFA
  traffic cannot cross AZs or VPCs and is not routable. No extra charge. EFA-only interfaces also exist.

**Storage**
- Instance-attached: **EBS** (io2 Block Express up to 256,000 IOPS per volume; gp3 now up to 80,000
  IOPS) and **instance store** (millions of IOPS, very low latency, ephemeral, good for scratch).
- Network storage: **S3** (objects, not a file system), **EFS** (NFS; elastic or provisioned
  throughput), **FSx for Lustre** (HPC parallel file system, hundreds of GB/s, millions of IOPS,
  linked to S3 through data repository associations; scratch for short jobs, persistent for longer).

**Automation and orchestration**
- **AWS Batch**: managed job scheduling on EC2/Spot/Fargate; **multi-node parallel jobs** span
  multiple EC2 instances for one job (MPI); array jobs for many independent tasks.
- **AWS ParallelCluster**: open-source tool that builds HPC clusters from a YAML config: VPC/subnet
  settings, head node, Slurm (or AWS Batch) scheduler, auto-scaling compute queues, FSx for Lustre,
  **EFA enablement**.

### Making a single EC2 instance highly available

1. **Standby + Elastic IP move**: CloudWatch alarm (status check or metric) → EventBridge/SNS →
   Lambda starts the standby instance and reassociates the Elastic IP. An EIP is attached to one
   instance at a time and can be remapped within seconds.
2. **ASG of one across AZs**: min = max = desired = 1 over ≥ 2 AZs. User data attaches the Elastic IP
   (found by tag) at boot; the instance role allows `ec2:AssociateAddress`. Survives instance and AZ
   failure.
3. **ASG + EBS data**: EBS volumes are AZ-bound. Termination lifecycle hook → snapshot (tagged);
   launch lifecycle hook → create volume from the latest snapshot in the new AZ and attach.
- EC2 auto recovery (CloudWatch alarm or default simplified recovery) recovers onto new hardware in
  the **same AZ** only.

## Decision tables

| Scenario says | Pick |
|---|---|
| One event, many independent consumers, no loss | SNS topic → SQS queue per consumer |
| Consumer only needs some messages | SNS subscription filter policy |
| Ordered fan-out, no duplicates | SNS FIFO → SQS FIFO |
| Poison message from SQS-triggered Lambda | DLQ (redrive policy) on the **source queue** |
| Failed async invocation with error details | Lambda on-failure destination |
| Thumbnail on upload | S3 event notification → Lambda (suffix filter) |
| Same S3 event to several targets | S3 → SNS fan-out, or S3 → EventBridge rules |
| S3 events to SQS FIFO, filter by size, replay | S3 → EventBridge (archive/replay) |
| Alert on a specific API call | CloudTrail + EventBridge rule → SNS |
| HTTP ingest to a stream without code | API Gateway service integration → Kinesis Data Streams → Firehose → S3 |
| Reduce repeated identical API reads | API Gateway caching (TTL ≤ 1 h) or CloudFront |
| Global users, same pages | CloudFront with a suitable TTL |
| Microsecond DynamoDB reads | DAX |
| Block an IP, EC2 with public IP | NACL deny rule |
| Block an IP behind ALB | NACL of ALB subnets or WAF on ALB |
| Allow-list IPs behind NLB | NLB security group |
| Block IPs/countries behind CloudFront | WAF on CloudFront, geo restriction |
| Thousands of IPs, rate limiting, SQLi | AWS WAF (IP sets, rate-based, managed rules) |
| Tightly coupled MPI, low latency | EFA + cluster placement group (one AZ) |
| Better general network performance | Enhanced networking (ENA) |
| HPC shared parallel file system with S3 data | FSx for Lustre |
| Fast ephemeral scratch | Instance store |
| Managed HPC cluster with Slurm from config | AWS ParallelCluster |
| One batch job across many instances | AWS Batch multi-node parallel |
| Many independent restartable tasks, cheapest | Spot (Batch, capacity-optimized) |
| Single-instance app, fixed IP, survive AZ loss | ASG 1/1/1 across AZs + EIP attach in user data |

## Architecture patterns

```mermaid
flowchart LR
  P[Producer] --> T[SNS topic]
  T -->|filter: billing| Q1[SQS billing] --> L1[Billing workers]
  T -->|filter: shipping| Q2[SQS shipping] --> L2[Shipping Lambda]
  T --> Q3[SQS analytics] --> L3[Analytics]
  Q2 -. redrive .-> DLQ[DLQ]
```

```
Viewer --(WAF: IP set, rate-based, geo)--> CloudFront --(prefix list + secret header)--> ALB --> EC2 (private)
```

```
Head node (ParallelCluster, Slurm) ── compute queue: hpc instances + EFA, cluster placement group (1 AZ)
                                    └─ FSx for Lustre (scratch) ⇄ S3 data repository association
```

## Recent changes

- **NLB security groups** (Aug 2023): the slide's NLB IP-blocking design now includes an NLB security
  group; WAF still does not attach to NLBs.
- **Snow Family** (Nov 2025): Snowball Edge closed to new customers; Snowmobile retired. The slide's
  "Snowball & Snowmobile to move PB" is outdated for new designs; use DataSync/Direct Connect, AWS Data
  Transfer Terminal or partners.
- **ENA bandwidth**: the slide's "ENA up to 100 Gbps" is outdated; current network-optimized and
  accelerated instances go far higher (hundreds of Gbps, and multi-Tbps with EFA on the largest GPU
  instances).
- **Cluster placement group**: the slide's "10 Gbps network" refers to the per-flow limit; aggregate
  bandwidth depends on the instance type.
- **EBS gp3** (Sep 2025): up to 64 TiB, 80,000 IOPS, 2,000 MiB/s. io2 Block Express remains up to
  256,000 IOPS.
- **Amazon Data Firehose** (renamed from Kinesis Data Firehose, 2024).
- **AWS Parallel Computing Service** (Aug 2024): fully managed Slurm clusters; an alternative to
  self-managed ParallelCluster (not required for the exam).
- **Lambda maximum timeout** raised from 15 to 30 minutes (Nov 2026). Exam items may still say 15
  minutes; no question in this module depends on the value.
- **EFA-only network interfaces** (2024) and RDMA support on newer Nitro generations.

## Exam traps

- S3 → **SQS FIFO is not supported** directly; use EventBridge.
- Two S3 notifications with the **same event type and overlapping prefix** are rejected; fan out
  through SNS or use EventBridge.
- For SQS-triggered Lambda, the DLQ goes on the **queue**, not the function.
- A failing message in a **FIFO** queue blocks its whole message group.
- SNS → SQS fails silently without the **queue access policy**.
- Security groups **cannot deny**; NACLs can, but have small rule limits.
- Behind an ALB, instance-level controls never see the client IP. Behind CloudFront, the ALB's NACL
  never sees it either.
- **WAF does not attach to NLB or EC2**.
- **EFA traffic cannot cross AZs**; HPC clusters go in one AZ in a cluster placement group.
- Spot is right for loosely coupled jobs, risky for a single tightly coupled job with a deadline.
- EC2 auto recovery stays in the **same AZ**.
- DAX caches DynamoDB only; API Gateway caching is a REST API feature.

## Key takeaways

- SNS + SQS fan-out = publish once, durable per-consumer copies; add filter policies to cut noise.
- SNS FIFO → SQS FIFO for ordered, deduplicated fan-out.
- SQS → Lambda: synchronous polling; DLQ on the source queue. SNS → Lambda: async; use destinations.
- S3 events → SNS, SQS standard, Lambda, or EventBridge (advanced filters, many targets, replay).
- CloudTrail + EventBridge = near-real-time reaction to any API call.
- API Gateway can write straight to Kinesis, SQS, DynamoDB and more without Lambda.
- Cache as close to the user as freshness allows; TTL is the main trade-off.
- Block IPs where the client IP is visible: NACL (EC2/ALB subnets), NLB SG, WAF (ALB/CloudFront/API GW).
- CloudFront geo restriction for countries; WAF rate-based rules for floods.
- HPC: EFA + cluster placement group + FSx for Lustre + ParallelCluster/Batch; Spot for loosely coupled.
- Instance store for scratch IOPS; io2 Block Express or gp3 for persistent block.
- Single-instance HA: ASG of 1 across AZs + EIP reattachment; EBS via snapshots and lifecycle hooks.

## Further reading

- SNS fan-out to SQS: https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html
- SNS message filtering: https://docs.aws.amazon.com/sns/latest/dg/sns-message-filtering.html
- Lambda with SQS: https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html
- Lambda async invocation destinations: https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html
- S3 event notification destinations: https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html
- S3 and EventBridge: https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.html
- EventBridge CloudTrail events: https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event-cloudtrail.html
- API Gateway Kinesis proxy: https://docs.aws.amazon.com/apigateway/latest/developerguide/integrating-api-with-aws-services-kinesis.html
- Restrict access to ALB from CloudFront: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/restrict-access-to-load-balancer.html
- NLB security groups: https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-security-groups.html
- Elastic Fabric Adapter: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/efa.html
- FSx for Lustre: https://docs.aws.amazon.com/fsx/latest/LustreGuide/what-is.html
- AWS ParallelCluster: https://docs.aws.amazon.com/parallelcluster/latest/ug/what-is-aws-parallelcluster.html
- AWS Batch multi-node parallel jobs: https://docs.aws.amazon.com/batch/latest/userguide/multi-node-parallel-jobs.html
