# Mock Exam 04: Answers

SAA-C03 · Mock Exam 04 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** An SQS queue absorbs the upload spike so nothing is lost. The event source mapping's maximum concurrency setting caps the number of concurrent Lambda invocations from the queue at 50, which matches the API limit. Messages that keep failing go to the dead-letter queue for inspection. It is all managed configuration.

**Why not the others:**
- A: More concurrency sends even more parallel calls to an API that allows only 50, so throttling gets worse.
- C: A self-managed EC2 poller adds servers, scaling and failure handling, which is the most overhead.
- D: Asynchronous retries are limited and do not cap concurrency. Spikes still exceed the API limit, and failed events only land in a destination for manual replay.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-scaling.html

---

### Q2
**Answer:** D

**Why D:** A Cognito identity pool exchanges the user pool token for temporary, scoped AWS credentials through STS. The IAM policy variable ${cognito-identity.amazonaws.com:sub} limits each user to their own prefix. The app talks to S3 directly, with no backend and no long-term keys.

**Why not the others:**
- A: Keys embedded in an app can be extracted. They are long-term credentials and give every user access to every file.
- B: Presigned URLs from a Lambda backend work, but they need the backend service that the requirement rules out, which adds overhead.
- C: A public bucket prefix can be read by anyone who finds or guesses the ID. Obscurity is not authorization.

**Ref:** https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html

---

### Q3
**Answer:** A

**Why A:** Kinesis Data Streams handles high-throughput ingestion with on-demand or provisioned shards. Amazon Managed Service for Apache Flink runs stateful sliding-window analytics with sub-second latency and no servers to manage. A Data Firehose stream can use the data stream as its source and deliver raw events to S3, so two consumers share one ingestion path.

**Why not the others:**
- B: Firehose buffering plus a scheduled Athena query adds minutes of delay, and repeated scans are costly. It is batch, not streaming windows.
- C: SQS has no ordering or windowing semantics. Building sliding windows from Lambda and DynamoDB is complex custom code.
- D: Self-managed Kafka and a long-running EMR cluster need the most infrastructure management.

**Ref:** https://docs.aws.amazon.com/managed-flink/latest/java/what-is.html

---

### Q4
**Answer:** C

**Why C:** For steady, predictable traffic, provisioned capacity costs less per request than on-demand. Auto scaling follows the gradual daily peaks. Reserved capacity (a 1- or 3-year commitment for the Standard table class) gives a further large discount on the always-on baseline.

**Why not the others:**
- A: On-demand suits unknown or spiky traffic. For a steady, high baseline, it costs more than provisioned capacity.
- B: Standard-IA lowers storage cost but raises throughput cost. It helps only when storage is the main cost, which is not the case here.
- D: DAX can offload reads, but the cluster costs money and does nothing for the 8,000 WCU of writes. It is a performance tool, not the main way to cut cost here.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/capacity-mode.html

---

### Q5
**Answer:** A

**Why A:** Origin access control signs CloudFront's requests to the S3 REST endpoint with SigV4. The bucket policy allows only the CloudFront service principal for this distribution (AWS:SourceArn). OAC supports SSE-KMS once the key policy allows the service principal. Block Public Access stops anyone from opening the bucket up again.

**Why not the others:**
- B: The Referer header can be spoofed, and the website endpoint must be public, so direct access is still possible.
- C: OAI is the legacy mechanism and does not support SSE-KMS encrypted objects, so the requests would fail.
- D: CloudFront IP ranges are large, shared by all customers and change over time. Any distribution, including an attacker's, would be allowed.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html

---

### Q6
**Answer:** D

**Why D:** RDS Proxy keeps a pool of database connections and multiplexes thousands of Lambda connections onto it, so the database is not flooded. During failover the proxy holds client connections and redirects to the new primary, which shortens recovery. The Lambda functions only change their endpoint, and can use IAM authentication with credentials in Secrets Manager.

**Why not the others:**
- A: Every connection uses database memory. Raising limits and scaling up costs more and still fails at the next, bigger spike, and failover reconnect storms remain.
- B: Reusing connections is good practice, but 2,000 concurrent environments still open 2,000 connections.
- C: Moving to DynamoDB is a full rewrite, not a small change.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html

---

### Q7
**Answer:** B

**Why B:** Amazon Neptune is a managed graph database built for traversing highly connected data. Multi-hop queries such as friends-of-friends and shared clubs run in milliseconds with Gremlin or openCypher, where relational self-joins slow down with every hop.

**Why not the others:**
- A: More replicas spread the load, but each multi-hop query is still a chain of expensive joins.
- C: An adjacency list in DynamoDB works for one-hop lookups. Three to four hops need many round trips and client-side joins.
- D: OpenSearch is a search and analytics engine. It cannot traverse relationships.

**Ref:** https://docs.aws.amazon.com/neptune/latest/userguide/intro.html

---

### Q8
**Answer:** C

**Why C:** With S3 Bucket Keys, S3 creates a short-lived bucket-level key from the KMS key and uses it to make data keys locally. This cuts KMS requests by up to 99%, which lowers cost and avoids throttling. The objects are still SSE-KMS with the same customer managed key.

**Why not the others:**
- A: SSE-S3 does not use the customer managed key, which breaks the requirement and loses key-level control and auditing.
- B: A higher quota may stop the throttling, but the request costs remain.
- D: Client-side encryption needs code changes in every writer and is no longer SSE-KMS.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html

---

### Q9
**Answer:** A

**Why A:** Fargate runs a container for as long as it needs, with up to 16 vCPUs, and there are no servers. The Step Functions .sync (run a job) integration waits for the ECS task to finish. The workflow then records status in DynamoDB and notifies the user through SNS, with retries and an execution history built in.

**Why not the others:**
- B: The maximum Lambda timeout is 15 minutes (raised to 30 minutes in November 2026). A 90-minute timeout is not possible under either limit.
- C: More memory gives more CPU (up to 6 vCPUs at 10,240 MB), but the timeout limit (15 minutes, or 30 minutes since November 2026) still stops jobs of 45-90 minutes.
- D: An always-on EC2 poller is not serverless, costs money while idle and does not scale with demand.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/connect-ecs.html

---

### Q10
**Answer:** B, E

**Why B and E:** Lambda functions on arm64 (Graviton2) cost about 20% less per GB-second, often with better performance. For interpreted languages such as Python and Node.js, switching is usually a configuration change once native dependencies are checked. Compute Optimizer analyzes invocation metrics and recommends memory settings, so the copy-pasted 3,008 MB functions can be cut to what they actually need.

**Why not the others:**
- A: Moving 300 functions to EC2 is a large re-architecture that adds servers to manage. It is not little effort, and idle capacity may cost more.
- C: Provisioned concurrency adds a charge to keep environments warm. It improves latency, not cost.
- D: A longer timeout does not reduce cost, and runaway invocations can cost more.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html

---

### Q11
**Answer:** C

**Why C:** GitHub Actions can request an OIDC token for each workflow run. With an IAM OIDC identity provider, the workflow calls AssumeRoleWithWebIdentity and receives short-lived credentials. Trust policy conditions on the token's aud and sub claims (for example repo:org/repo:ref:refs/heads/main) limit the role to the main branch of that repository.

**Why not the others:**
- A: Rotated keys are still long-lived credentials stored in the CI system.
- B: The workflow would need AWS credentials to read Secrets Manager in the first place, so the problem does not go away.
- D: Identity Center is for human workforce sign-in through a browser. It is not a mechanism for CI systems.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_oidc.html

---

### Q12
**Answer:** C, E

**Why C and E:** DynamoDB global tables replicate a table across Regions with multi-active writes, so each Region's API writes locally. Deploying the same API stack in eu-west-1, and using Route 53 latency-based records with health checks on both Regional custom domains, sends users to the nearest Region and away from an unhealthy one.

**Why not the others:**
- A: DynamoDB has no cross-Region read replica feature. Global tables are the multi-Region mechanism, and a read replica would not accept writes anyway.
- B: An Aurora global database has one writer Region, and moving away from DynamoDB is a rewrite. It does not give writes in both Regions.
- D: CloudFront origin failover is active-passive and applies only to GET, HEAD and OPTIONS requests. It does not route by latency to an active-active backend that accepts writes.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html

---

### Q13
**Answer:** B

**Why B:** S3 Express One Zone is a high-performance storage class in directory buckets in one AZ. It gives consistent single-digit millisecond latency and up to hundreds of thousands of requests per second, and is built for ML training and other request-heavy workloads. The data can be recreated, so single-AZ storage is acceptable, and putting it in the same AZ as the compute minimizes latency.

**Why not the others:**
- A: Transfer Acceleration speeds up long-distance transfers over the internet. It does not lower GET latency from EC2 in the same Region.
- C: Standard-IA has the same latency as Standard and adds retrieval fees for every read, which is the worst choice for repeated epochs.
- D: Each instance needs its own copy, the S3 API is lost, and copying millions of files to every volume adds time and cost.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-high-performance.html

---

### Q14
**Answer:** D

**Why D:** AWS WAF integrates with API Gateway REST API stages. A rate-based rule automatically blocks IP addresses that exceed a request threshold within the evaluation window and unblocks them when traffic drops. The AWS managed SQL database rule group blocks common SQL injection patterns. Both are configuration only.

**Why not the others:**
- A: Stage throttling applies to all clients together, so legitimate users get throttled along with the scrapers, and SQL injection is not stopped.
- B: A custom authorizer that counts requests is code to build, scale and pay for on every request, and it does nothing about SQL injection.
- C: API Gateway public endpoints do not use security groups, and security groups have no deny rules.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-type-rate-based.html

---

### Q15
**Answer:** B

**Why B:** S3 Intelligent-Tiering moves each object between Frequent, Infrequent and Archive Instant Access tiers based on its own access pattern. All three tiers have millisecond access and no retrieval fees, and an object moves back to Frequent when it is used. For unpredictable access to large objects, the small per-object monitoring fee is far less than the savings.

**Why not the others:**
- A: Standard-IA charges per-GB retrieval fees. Datasets that are suddenly queried again would rack up those fees, and nothing moves back automatically.
- C: Glacier Flexible Retrieval needs a restore that takes minutes to hours, which breaks the millisecond access requirement.
- D: One Zone-IA stores data in one AZ, so an AZ loss could destroy the data, and it still has retrieval fees.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-overview.html

---

### Q16
**Answer:** C

**Why C:** EventBridge rules match on any field in the event body, for example numeric ranges or country values, and send matching events to many target types. Producers publish once and never need to know about consumers, so adding a consumer means adding a rule. SaaS partner event sources deliver third-party events onto an event bus, where they are routed the same way.

**Why not the others:**
- A: The producer has to know every consumer and change whenever one is added, which is tight coupling.
- B: Every consumer reads every record and filters in its own code, which wastes compute and repeats logic. There is also no built-in way to receive SaaS events.
- D: Consumers cannot poll an SNS topic, which pushes to subscribers. SNS also has no native SaaS partner event sources, so the payment events would need custom integration.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html

---

### Q17
**Answer:** A

**Why A:** PITR can restore to any second within the retention window, which is up to 35 days. A restore always creates a new table. Restoring to just before the deployment and copying back only the affected items fixes the corruption and keeps the legitimate writes made since then in the production table.

**Why not the others:**
- B: The backup is 20 hours old, so restoring it would lose 20 hours of legitimate writes. Restores also always create a new table.
- C: CloudTrail management events do not record item-level data changes, and reversing changes by hand is not practical.
- D: DynamoDB cannot restore in place. PITR and backup restores always create a new table.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery.html

---

### Q18
**Answer:** D

**Why D:** Lambda allocates CPU in proportion to memory. A CPU-bound function speeds up roughly in line with more memory, so duration drops sharply. Lambda bills GB-seconds, so a shorter run often costs about the same or less. Testing a few settings, for example with the Lambda Power Tuning tool, finds the best point.

**Why not the others:**
- A: Provisioned concurrency removes cold starts but does not make the code run faster, and it adds cost.
- B: Reserved concurrency caps or guarantees the number of parallel executions. It does not speed up each one.
- C: A longer timeout lets the function run longer. It does not make it faster.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html

---

### Q19
**Answer:** B

**Why B:** Reserved concurrency sets aside part of the account's concurrency for one function, so other functions cannot use it. Reserving 300 for checkout guarantees its capacity. A reserved concurrency value on the batch function also caps how far it can scale.

**Why not the others:**
- A: Provisioned concurrency keeps environments warm for the batch function. It does not protect checkout and adds cost.
- C: The timeout has nothing to do with throttling caused by the concurrency limit.
- D: A second Region adds a lot of complexity, and the batch function could still starve checkout in the first Region.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html

---

### Q20
**Answer:** A

**Why A:** AWS Control Tower sets up a well-architected multi-account landing zone. It creates log archive and audit accounts and applies preventive controls (SCPs), detective controls (AWS Config) and proactive controls. Account Factory provisions new accounts with a standard baseline. It is the fastest, lowest-effort route.

**Why not the others:**
- B: Building the same thing by hand with Organizations, SCPs and Config rules works but takes far more effort and upkeep.
- C: Identity Center handles workforce sign-in and permissions. It does not create log or audit accounts or apply guardrails.
- D: One account with many VPCs gives weak isolation and is not a multi-account strategy.

**Ref:** https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html

---

### Q21
**Answer:** C

**Why C:** Data Firehose can convert incoming JSON to Apache Parquet or ORC with a schema from an AWS Glue Data Catalog table, and can write to date-based S3 prefixes. It batches records into larger files, which keeps Athena fast, and it is fully managed with no code.

**Why not the others:**
- A: One Parquet file per event creates millions of tiny files, which hurts Athena performance and costs more. It is also custom code.
- B: Running a long-running EMR cluster for a nightly conversion adds infrastructure and delay when Firehose can convert inline.
- D: KCL applications on EC2 are custom code on servers you manage.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/record-format-conversion.html

---

### Q22
**Answer:** D

**Why D:** API Gateway usage plans set throttling (rate and burst) and quotas (requests per day, week or month) for each API key. Giving each customer an API key tied to their tier's plan enforces both limits before requests reach the backend, which controls cost.

**Why not the others:**
- A: Reserved concurrency limits a function as a whole. It cannot tell customers apart or enforce monthly quotas.
- B: IP addresses do not identify customers reliably, and WAF rate-based rules have no monthly quota.
- C: Caching cuts some backend calls but does not enforce limits, and caching personalized responses for an hour is wrong.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html

---

### Q23
**Answer:** A

**Why A:** Kinesis Data Streams keeps records in order within a shard, and the partition key sends all of one vehicle's records to the same shard. Several consumers read the same stream independently. Enhanced fan-out gives each consumer its own throughput. Retention can be extended (up to 365 days) so that consumers can replay from an earlier point.

**Why not the others:**
- B: SQS deletes a message once it has been processed. It cannot deliver the same message to three applications or replay it after 7 days.
- C: Standard SNS and SQS give no ordering, and consumed messages cannot be replayed.
- D: EventBridge does not guarantee order. Archive replay re-sends events to rules, which does not suit ordered processing for each vehicle.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/key-concepts.html

---

### Q24
**Answer:** B, D

**Why B and D:** Attaching the Lambda function to private subnets gives it ENIs that can reach RDS. A Lambda function in a VPC never gets a public IP, so its internet traffic must go through a NAT gateway. The NAT gateway's Elastic IP address is the single static source IP that the partner allow-lists.

**Why not the others:**
- A: You cannot attach an Elastic IP address to a Lambda function.
- C: Lambda ENIs in public subnets do not get public IP addresses, so the function still cannot reach the internet.
- E: Interface endpoints connect only to AWS services or PrivateLink endpoint services. They do not reach an arbitrary internet API.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc-internet.html

---

### Q25
**Answer:** B

**Why B:** With an RTO and RPO of 24 hours, backup and restore is enough, and it is the cheapest DR strategy. AWS Backup takes daily backups and copies them to the other Region, S3 replication protects the objects, and infrastructure as code rebuilds the stack on demand. Nothing runs in the DR Region until it is needed.

**Why not the others:**
- A: Warm standby keeps resources running all the time, which is far more than a 24-hour RTO needs.
- C: Active-active is the most expensive option.
- D: A running cross-Region read replica and standby instances are pilot light or warm standby. They cost more than the requirements justify.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q26
**Answer:** C

**Why C:** Every write on a big event day uses the same event_date key, so all writes land in one partition. A partition supports about 1,000 WCU of writes. A high-cardinality key, or write sharding with a calculated suffix, spreads writes across many partitions so the table can use its full throughput.

**Why not the others:**
- A: On-demand mode still has per-partition throughput limits, so one hot key is still throttled.
- B: A GSI with the same hot partition key is throttled the same way, and GSI throttling can also throttle writes to the base table.
- D: DAX caches reads. It does not spread or absorb writes.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-sharding.html

---

### Q27
**Answer:** D

**Why D:** AWS KMS automatic rotation for customer managed keys has a configurable period from 90 to 2,560 days, so it can be set to 180 days. KMS keeps all earlier key material under the same key ID and uses it to decrypt older data, so nothing has to be re-encrypted and nothing changes in S3 or DynamoDB.

**Why not the others:**
- A: AWS managed keys rotate every year on a schedule that you cannot change, so the 180-day rule cannot be met.
- B: Creating new keys by hand and updating resources is error-prone operational work, and the old keys must be kept anyway.
- C: Keys with imported material do not support automatic rotation. When the material expires, the key becomes unusable and the data cannot be decrypted until the material is imported again.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html

---

### Q28
**Answer:** A

**Why A:** Fargate Spot runs tasks on spare capacity at a large discount (up to about 70%) and gives a 2-minute warning before an interruption. These jobs save checkpoints and can restart, so interruptions are acceptable, and there are still no EC2 instances to manage.

**Why not the others:**
- B: ECS on EC2 means managing instances, and Reserved Instances for jobs that run 2 hours a night sit idle most of the day.
- C: A 2-hour job is longer than the Lambda maximum timeout under both the old limit (15 minutes) and the new one (30 minutes since November 2026).
- D: A Savings Plan sized to peak usage of a short nightly job wastes most of the commitment, and its discount is smaller than Fargate Spot's.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-capacity-providers.html

---

### Q29
**Answer:** B

**Why B:** One CloudFront distribution can have several origins and route by path pattern. The default behavior serves cached static assets from S3 through OAC, and /api/* goes to API Gateway with a caching-disabled policy. Everything is on one domain, so browsers make no CORS preflight requests, and users connect to the nearest edge location.

**Why not the others:**
- A: Weighted DNS sends whole requests to one destination at random. It cannot split traffic by path, and it does not cache.
- C: Global Accelerator does not cache content, does not route by path, and cannot use an S3 bucket as an endpoint.
- D: An ALB cannot forward to an S3 bucket or an API Gateway endpoint as targets, and it does not cache at the edge.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#DownloadDistValuesPathPattern

---

### Q30
**Answer:** C

**Why C:** A cross-account role gives the vendor temporary credentials through STS, with no long-term keys. The vendor uses one AWS account for many customers. Requiring a unique external ID stops another of the vendor's customers from tricking the vendor into using the startup's role ARN, which is the confused deputy problem.

**Why not the others:**
- A: Access keys are long-term credentials held by a third party, and you must rotate and protect them.
- B: Without an external ID, anyone who can make the vendor's account assume a role with your ARN could reach your data.
- D: AWS RAM does not share CloudWatch metrics. Cross-account access for a third party uses IAM roles.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html

---

### Q31
**Answer:** A

**Why A:** CloudFront Functions run lightweight JavaScript at every edge location on viewer request and viewer response events. They start in under a millisecond and handle millions of requests per second. They are built for URL rewrites, redirects and header changes, and cost much less than Lambda@Edge.

**Why not the others:**
- B: Lambda@Edge supports heavier logic but costs more and adds latency. Origin-facing events also run only on cache misses, so they cannot redirect every viewer request.
- C: Sending every request to a Regional Lambda function through API Gateway removes edge caching and adds a lot of latency and cost.
- D: DNS geolocation chooses an endpoint, but it cannot rewrite URLs or add response headers.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-choosing.html

---

### Q32
**Answer:** B, D

**Why B and D:** Amazon Rekognition content moderation (DetectModerationLabels) finds explicit, violent or otherwise inappropriate content in images and video. Amazon Comprehend toxicity detection scores text for categories such as hate speech, insults and harassment. Both are pre-trained, managed APIs that need no ML expertise.

**Why not the others:**
- A: Textract extracts text and form data from documents. It does not judge whether content is inappropriate.
- C: Polly turns text into speech.
- E: Translate translates text between languages and does not detect toxicity.

**Ref:** https://docs.aws.amazon.com/rekognition/latest/dg/moderation.html

---

### Q33
**Answer:** D

**Why D:** With Requester Pays, the requester's AWS account pays the request and data transfer charges, and the bucket owner pays only for storage. Requests must be authenticated and include the requester-pays header, so the bucket policy still decides which accounts can access the data.

**Why not the others:**
- A: A public bucket gives up access control, and the startup still pays for CloudFront data transfer.
- B: Deep Archive cuts storage cost but adds restore delays and retrieval fees, and the startup still pays for downloads.
- C: With presigned URLs, the bucket owner's credentials sign the request, so the bucket owner pays for the transfer.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html

---

### Q34
**Answer:** C

**Why C:** GuardDuty uses threat intelligence on VPC Flow Logs, DNS logs and other sources to produce findings such as CryptoCurrency:EC2/BitcoinTool and Backdoor command-and-control activity, with no agents or IP lists to maintain. GuardDuty findings go to EventBridge, so a rule can start a Lambda function (or a Systems Manager Automation runbook) that moves the instance into a quarantine security group within minutes.

**Why not the others:**
- A: You would maintain your own threat-intelligence IP list and parsing logic, which is custom infrastructure that quickly goes out of date.
- B: Inspector finds software vulnerabilities. It does not detect live communication with mining pools or C2 servers.
- D: Macie classifies sensitive data in S3 and does not monitor EC2 network behavior.

**Ref:** https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings_cloudwatch.html

---

### Q35
**Answer:** A, E

**Why A and E:** AWS Lake Formation centralizes data lake permissions on top of the Glue Data Catalog. Once the S3 locations are registered and Lake Formation permissions are in use, you can grant column-level access (excluding PII columns) and row-level data filters (country = X). Athena enforces these grants for each principal from one copy of the data.

**Why not the others:**
- B: A copy per audience multiplies storage and pipelines, and the copies drift out of sync.
- C: S3 IAM conditions work on objects and prefixes. They cannot hide columns or rows inside a file.
- D: Workgroups separate query settings and costs and encrypt results. They do not control which columns or rows a user sees.

**Ref:** https://docs.aws.amazon.com/lake-formation/latest/dg/data-filtering.html

---

### Q36
**Answer:** B

**Why B:** SNS subscription filter policies match on message attributes or the message body. SNS delivers to a subscriber only the messages that match its policy, so the Lambda functions stop being invoked for events they would discard. The producer does not change.

**Why not the others:**
- A: Splitting into topics means changing the producer and still does not express rules such as amount > 500.
- C: With a single queue, each message goes to only one consumer, so the services would take each other's events.
- D: SNS invokes Lambda once for each message, and there is no batch size setting on an SNS trigger.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-message-filtering.html

---

### Q37
**Answer:** D

**Why D:** Aurora Serverless v2 scales capacity up and down with load, so idle clusters drop to the configured minimum. That minimum was 0.5 ACU, a small fraction of a db.r6g.large (16 GiB, roughly 8 ACUs). Since November 2024 the minimum can be 0 ACUs: the cluster pauses after an idle period, you pay only for storage, and the first connection resumes it in a few seconds, which developers accept. Either way it is the same Aurora PostgreSQL engine, so the applications do not change.

**Why not the others:**
- A: Reserved Instances lower the hourly rate but still bill all 24 hours for clusters that are idle most of the day.
- B: DynamoDB is a different data model and needs application changes.
- C: Usage is unpredictable, so a fixed schedule would stop clusters while developers need them. Stopped clusters also restart automatically after 7 days.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2-auto-pause.html

---

### Q38
**Answer:** A

**Why A:** A bucket policy Deny with the condition "Bool": {"aws:SecureTransport": "false"} rejects any request made over HTTP. An explicit deny overrides any allow, whatever IAM permissions the caller has.

**Why not the others:**
- B: Default encryption protects data at rest. It does not affect whether requests use TLS.
- C: Object Lock makes objects immutable. It has nothing to do with transport security.
- D: Block Public Access stops public grants. Authenticated principals can still use HTTP.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html

---

### Q39
**Answer:** C

**Why C:** Lambda SnapStart takes a snapshot of the initialized execution environment when you publish a version and restores new environments from it. This cuts Java cold starts from seconds to usually under a second. For Java managed runtimes, SnapStart has no extra charge, so it is the lowest-cost fix for unpredictable traffic.

**Why not the others:**
- A: Provisioned concurrency removes cold starts, but you pay to keep peak capacity warm all the time, which is costly for unpredictable traffic.
- B: More memory speeds up initialization somewhat but does not remove the multi-second framework startup, and it raises cost.
- D: A rewrite is a large engineering effort that is not needed when SnapStart solves the problem.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html

---

### Q40
**Answer:** C, D

**Why C and D:** If the visibility timeout is shorter than the processing time, a message becomes visible again while a worker is still processing it, so another worker picks it up and processes it twice. A timeout longer than the maximum processing time prevents that. A dead-letter queue with maxReceiveCount moves poison messages aside after a few failed attempts, so they no longer use up workers.

**Why not the others:**
- A: Long polling cuts empty receives and cost. It does not stop duplicates or poison messages.
- B: A 1-minute retention period would delete messages before they are processed, which loses orders.
- E: A delivery delay only postpones the first delivery. Redelivery and poison messages continue.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html

---

### Q41
**Answer:** A, C, E

**Why A, C and E:** Cross-account access needs both sides to allow it. Account A must allow the account B role in the bucket policy and in the KMS key policy, because SSE-KMS objects cannot be decrypted without kms:Decrypt on the key. Account B must also give its role an identity policy that allows the S3 actions and kms:Decrypt on the key in account A.

**Why not the others:**
- B: The role's trust policy controls who can assume the role. The Glue job already assumes it in account B, so trusting account A adds nothing.
- D: AWS RAM does not share KMS keys. Cross-account use of a key is granted in the key policy or with grants.
- F: AWS managed keys cannot be used across accounts, because you cannot edit their key policy. This would make access impossible.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access-example2.html

---

### Q42
**Answer:** B

**Why B:** Data transfer from S3 to CloudFront is free. CloudFront's data transfer out rates are lower than S3's direct internet rates and get cheaper with volume, and popular files are served from edge caches, which also cuts requests to S3. Users download from nearby edge locations, so downloads are faster.

**Why not the others:**
- A: Transfer Acceleration adds a per-GB charge on top of data transfer out. It is meant for long-distance uploads, and nothing is cached.
- C: Five copies multiply storage and replication costs, and each Region still charges full S3 data transfer out.
- D: Global Accelerator cannot use S3 buckets as endpoints, does not cache and adds its own transfer premium.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html

---

### Q43
**Answer:** D

**Why D:** Lambda functions can mount Amazon EFS through an access point. Thousands of concurrent invocations can share the same large files with no size limit tied to the deployment package. The training pipeline updates the files in place, and the functions see new versions without being redeployed.

**Why not the others:**
- A: Container images are limited to 10 GB, and the model would have to be repackaged every week.
- B: /tmp ephemeral storage is limited to 10 GB, and downloading 20 GB on each invocation would be very slow and expensive.
- C: Layers count toward the 250 MB unzipped deployment package limit.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html

---

### Q44
**Answer:** A

**Why A:** This is the asynchronous request-reply pattern. API Gateway writes straight to SQS and returns at once with a job ID. Lambda processes the queue with automatic retries, stores progress and results in DynamoDB and S3, and clients check a status endpoint. No connection is held open, and every component is serverless.

**Why not the others:**
- B: Long-held HTTP connections are fragile, and API Gateway has its own integration timeout (29 seconds by default). A synchronous design for multi-minute work is still unreliable.
- C: Each report is generated per request, so caching does not help, and the request still times out.
- D: More memory may shorten some reports, but there is no guarantee that 10-minute jobs fit in a few seconds.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started-aws-proxy.html

---

### Q45
**Answer:** C

**Why C:** Private REST APIs are reachable only through interface VPC endpoints for execute-api. A resource policy that allows only the specific endpoint (aws:SourceVpce) blocks every other path. Office users on the VPN reach the endpoint through the VPC, and there is no internet-facing endpoint at all.

**Why not the others:**
- A: A Regional API is still public. WAF filtering reduces exposure, but the endpoint can still be reached from the internet.
- B: Edge-optimized APIs are public through CloudFront, and allowing an IP range does not make the API private.
- D: A JWT authorizer controls who is authenticated. The endpoint is still public on the internet.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-private-apis.html

---

### Q46
**Answer:** B

**Why B:** A NAT gateway is redundant within its own AZ but depends on that AZ. With one NAT gateway in each AZ, and each private subnet routed to the gateway in its own AZ, losing one AZ affects only the tasks in that AZ. It also avoids cross-AZ data transfer charges for NAT traffic.

**Why not the others:**
- A: A NAT instance in AZ-a is still a single point of failure, and you must manage it yourself.
- C: A route table cannot have two routes for the same destination. Private tasks without public IPs cannot use an internet gateway anyway.
- D: Public IPs on tasks put them on the internet, which weakens security.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html

---

### Q47
**Answer:** D

**Why D:** DAX is an in-memory, write-through cache built for DynamoDB. It gives microsecond read latency for eventually consistent reads and absorbs hot-item reads that would otherwise be throttled. The DAX client is API-compatible with the DynamoDB client, so the code barely changes.

**Why not the others:**
- A: ElastiCache works but needs custom cache-aside and invalidation logic, which is more code.
- B: On-demand mode removes table-level capacity planning, but a single hot item is still limited by its partition's throughput, and latency stays in milliseconds.
- C: A GSI copies data under a different key. It does not cache hot items or lower latency.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html

---

### Q48
**Answer:** C, E

**Why C and E:** An organization trail logs every account, including new ones. Member accounts cannot change or delete it. Delivering to a bucket in a separate log archive account keeps the logs away from member administrators. Log file integrity validation uses signed digest files to prove that logs were not changed, and Object Lock in compliance mode makes the objects undeletable for 7 years.

**Why not the others:**
- A: Administrators in each account could stop the trail or delete their own logs.
- B: Insights detects unusual API activity. It does not retain or protect logs.
- D: Member administrators can delete or change log groups and retention in their own accounts, and the logs are not tamper-evident.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html

---

### Q49
**Answer:** A

**Why A:** Athena charges by the amount of data scanned. Parquet is columnar, so queries read only the columns they need, and it compresses well. Date partitions let Athena skip every file outside the queried range. Together these often cut the data scanned, and the bill, by 90% or more.

**Why not the others:**
- B: The storage class does not change how much data Athena scans, and Standard-IA adds retrieval fees for every query.
- C: A scan limit cancels large queries rather than making them cheaper, so the dashboards break.
- D: A 24/7 Redshift cluster adds a large fixed cost and a load process. It is not the simplest way to lower scan cost.

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/performance-tuning.html

---

### Q50
**Answer:** C

**Why C:** EMR Serverless runs open-source Spark and Hive jobs with your own configuration settings and no cluster to provision. It scales workers for each job and bills only for the resources used while jobs run, so the startup stops paying for 22 idle hours.

**Why not the others:**
- A: Redshift Serverless is a SQL data warehouse. It cannot run Spark or Hive jobs unchanged.
- B: A persistent cluster still has to be managed and is paid for while idle, even with Reserved Instances.
- D: Lambda's memory and timeout limits do not suit 2-hour distributed Spark or Hive jobs, and they would need rewriting.

**Ref:** https://docs.aws.amazon.com/emr/latest/EMR-Serverless-UserGuide/emr-serverless.html

---

### Q51
**Answer:** D

**Why D:** IAM Identity Center can use Okta as an external IdP over SAML 2.0 for single sign-on. SCIM automatically creates, updates and removes users and groups in Identity Center when they change in Okta. Permission sets assigned to groups become roles in each account, and there are no IAM users.

**Why not the others:**
- A: Per-account SAML providers and roles need setup in all 20 accounts and do not provision users and groups automatically.
- B: Cognito user pools handle customer identities for applications, not workforce access to AWS accounts.
- C: A Managed Microsoft AD is an extra directory to run and sync. It is not needed when Identity Center connects to Okta directly.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html

---

### Q52
**Answer:** B

**Why B:** Each phase gets the cheapest class that meets its access need. Standard covers the busy first 30 days. Glacier Instant Retrieval gives millisecond access at a low storage price for data that is rarely read. Deep Archive is the cheapest storage, with retrieval within 12-48 hours. Expiring after 7 years deletes the data as policy requires. The 50 MB objects avoid small-object overhead, and each class's minimum storage duration is met.

**Why not the others:**
- A: Intelligent-Tiering never deletes data without a lifecycle rule, and its instant tiers cost more than Deep Archive for 6 years of archive.
- C: One Zone-IA risks losing logs if an AZ fails, and Flexible Retrieval costs more than Deep Archive when 48-hour retrieval is acceptable.
- D: Deep Archive after 30 days breaks the millisecond retrieval requirement for the rest of the first year.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html

---

### Q53
**Answer:** A

**Why A:** You can raise Kinesis Data Streams retention from the default 24 hours up to 365 days. With 7 days of retention, a fixed consumer can start an AT_TIMESTAMP shard iterator at the time the bug began and reprocess from there, with no extra storage pipeline.

**Why not the others:**
- B: Enhanced fan-out gives each consumer dedicated read throughput. It does not change how long data is kept.
- C: More shards add throughput, not retention.
- D: SQS deletes messages once they have been processed, so there is nothing to replay, and several consumers cannot read the same message.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/kinesis-extended-retention.html

---

### Q54
**Answer:** C

**Why C:** Task nodes run compute only and hold no HDFS data, so losing a Spot task node just slows the job. The primary and core nodes (which hold HDFS) stay On-Demand, so the cluster and its intermediate data survive. Instance fleets with several instance types improve the chance of getting Spot capacity.

**Why not the others:**
- A: If the Spot primary node is reclaimed, the whole cluster ends. Losing Spot core nodes loses HDFS data and fails the job.
- B: Savings Plans give smaller discounts than Spot, and a commitment suits a 3-hour daily cluster poorly.
- D: Changing instance sizes does not change the pricing model and does not meaningfully lower cost.

**Ref:** https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-instances-guidelines.html

---

### Q55
**Answer:** B

**Why B:** CloudFront signed cookies grant access to many files, for example a whole path pattern, with one signature. After a subscriber signs in, the app sets the cookies, and every segment request is authorized without changing segment URLs. The signatures are verified against a trusted key group.

**Why not the others:**
- A: Signed URLs must be generated for each file, so the HLS playlists would have to be rewritten with thousands of signed URLs.
- C: S3 presigned URLs skip CloudFront caching and also need a unique URL for every file.
- D: Geographic restriction allows or blocks whole countries. It cannot tell paying users apart.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-choosing-signed-urls-cookies.html

---

### Q56
**Answer:** D

**Why D:** You can add secondary IPv4 CIDR blocks to an existing VPC without downtime. New subnets from the added range give the ECS tasks room to grow, and existing resources stay where they are.

**Why not the others:**
- A: You cannot change a VPC's primary CIDR block after you create it.
- B: Migrating to a new VPC works but means downtime risk and a lot of effort, which the requirements rule out.
- C: ENI trunking raises how many task ENIs an EC2 container instance can hold. It does not add IP addresses to the VPC, and it does not apply to Fargate.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cidr-blocks.html

---

### Q57
**Answer:** A

**Why A:** DynamoDB Streams records item changes in order for each item, outside the write path, so writes do not slow down. With NEW_AND_OLD_IMAGES, a Lambda event filter can match only trial-to-paid changes, so the function runs only when needed.

**Why not the others:**
- B: Synchronous calls add latency to every write and fail the request if the email service or CRM is down.
- C: Scanning the table every 5 minutes uses a lot of read capacity, adds delay and can miss changes between scans.
- D: CloudTrail data events record API calls, not item images, so you cannot see the status change reliably.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Lambda.html

---

### Q58
**Answer:** A, D

**Why A and D:** The Standard-IA table class costs about 60% less per GB stored, with higher per-request prices. It is meant for tables where storage is most of the cost. TTL deletes expired items in the background at no cost and uses no write capacity, so messages older than a year disappear automatically.

**Why not the others:**
- B: The capacity mode changes throughput pricing. Storage is the main cost here, and it stays the same.
- C: Scan-and-delete jobs use read and write capacity and are custom code, when TTL is free.
- E: DAX speeds up reads and adds cluster cost. It does nothing for storage.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html

---

### Q59
**Answer:** C

**Why C:** S3 invokes Lambda through the function's resource-based policy. Allowing the s3.amazonaws.com service principal, limited by aws:SourceArn (the bucket) and aws:SourceAccount (account A), lets only that bucket invoke the function cross-account. This is least privilege and protects against the confused deputy problem.

**Why not the others:**
- A: S3 event notifications do not assume IAM roles to invoke Lambda. Permission comes from the function's resource policy.
- B: A bucket policy controls access to the bucket, not to the function, so it is the wrong direction.
- D: A public function URL with no auth can be called by anyone on the internet, and S3 notifications do not target function URLs.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html

---

### Q60
**Answer:** D

**Why D:** CloudWatch Synthetics canaries are scripted tests that run a real user journey on a schedule, whether or not there is real traffic. The SuccessPercent metric reflects the business outcome, a completed checkout, and an alarm on it detects failures within minutes, including at night.

**Why not the others:**
- A: CPU does not show whether customers can check out. The last outage proved that.
- B: CloudTrail records AWS API calls, not the success of the application's checkout flow.
- C: With almost no traffic at night, 5xx metrics have little or no data, and failures at the payment provider may not show up as 5xx errors.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html

---

### Q61
**Answer:** A

**Why A:** ALBRequestCountPerTarget measures load per task directly. Target tracking at about 200 requests per target adds and removes tasks to keep each one in its comfortable range, which keeps latency steady even though CPU does not reflect the load.

**Why not the others:**
- B: CPU does not track load for this I/O-bound workload, so the service would scale too late or too early.
- C: Scheduled scaling cannot react to unexpected traffic changes.
- D: Memory is not tied to request load in this scenario, and step scaling is less precise than target tracking.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-autoscaling-targettracking.html

---

### Q62
**Answer:** C

**Why C:** KMS multi-Region keys are related keys in different Regions that share key ID and key material. S3 Cross-Region Replication can re-encrypt replicas with the replica key in eu-central-1. If us-east-1 fails, applications there decrypt with the local key and never call us-east-1.

**Why not the others:**
- A: Each Region has its own aws/s3 key with different key material. You also cannot manage its key policy or share it across accounts if that is needed later.
- B: Calling KMS in us-east-1 fails during the very outage the DR design is meant to survive.
- D: KMS never lets you export key material. Only imported material that you already hold can be imported elsewhere.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html

---

### Q63
**Answer:** B

**Why B:** Data transfer within a Region from S3 to EMR or Redshift is free, while every GB copied between Regions is charged. With no residency constraints, running processing in the Region where the data lands removes 30 TB a month of inter-Region transfer.

**Why not the others:**
- A: Transfer Acceleration adds a per-GB charge and does not remove inter-Region transfer cost.
- C: Traffic over inter-Region VPC peering is still charged as inter-Region data transfer.
- D: DataSync adds its own per-GB fee on top of the inter-Region transfer charge.

**Ref:** https://docs.aws.amazon.com/cur/latest/userguide/cur-data-transfers-charges.html

---

### Q64
**Answer:** D

**Why D:** API Gateway WebSocket APIs keep long-lived connections, so the server can push messages. Lambda handles the connect, disconnect and message routes, DynamoDB stores connection IDs, and the @connections management API sends messages to specific clients. Everything is serverless and scales to large numbers of connections.

**Why not the others:**
- A: Polling every second adds latency, wastes requests and costs a lot at 100,000 clients.
- B: A queue per user does not scale, and polling SQS from mobile devices is neither real-time nor secure.
- C: Self-managed WebSocket servers on EC2 work but are not serverless.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api.html

---

### Q65
**Answer:** B

**Why B:** Cognito user pools act as an OAuth 2.0 authorization server. A resource server defines custom scopes, and each partner gets an app client that uses the client credentials grant for machine-to-machine access. A Cognito authorizer on API Gateway validates the access token and checks the scopes required by each method, with no custom code.

**Why not the others:**
- A: IAM users give partners long-term AWS credentials, and SigV4 signing is not OAuth 2.0 with scopes.
- C: A static shared secret in a custom authorizer is custom code, cannot express scopes and is weaker security.
- D: API keys identify clients for usage plans. AWS states they are not meant for authorization.

**Ref:** https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html

---

## Domain and task map

| Q | Domain | Task |
|---|--------|------|
| 1 | D2 Resilient | 2.1 |
| 2 | D1 Secure | 1.1 |
| 3 | D3 High-Performing | 3.5 |
| 4 | D4 Cost-Optimized | 4.3 |
| 5 | D1 Secure | 1.2 |
| 6 | D2 Resilient | 2.2 |
| 7 | D3 High-Performing | 3.3 |
| 8 | D1 Secure | 1.3 |
| 9 | D2 Resilient | 2.1 |
| 10 | D4 Cost-Optimized | 4.2 |
| 11 | D1 Secure | 1.1 |
| 12 | D2 Resilient | 2.2 |
| 13 | D3 High-Performing | 3.1 |
| 14 | D1 Secure | 1.2 |
| 15 | D4 Cost-Optimized | 4.1 |
| 16 | D2 Resilient | 2.1 |
| 17 | D1 Secure | 1.3 |
| 18 | D3 High-Performing | 3.2 |
| 19 | D2 Resilient | 2.2 |
| 20 | D1 Secure | 1.1 |
| 21 | D3 High-Performing | 3.5 |
| 22 | D4 Cost-Optimized | 4.4 |
| 23 | D2 Resilient | 2.1 |
| 24 | D1 Secure | 1.2 |
| 25 | D2 Resilient | 2.2 |
| 26 | D3 High-Performing | 3.3 |
| 27 | D1 Secure | 1.3 |
| 28 | D4 Cost-Optimized | 4.2 |
| 29 | D3 High-Performing | 3.4 |
| 30 | D1 Secure | 1.1 |
| 31 | D3 High-Performing | 3.4 |
| 32 | D2 Resilient | 2.2 |
| 33 | D4 Cost-Optimized | 4.1 |
| 34 | D1 Secure | 1.2 |
| 35 | D3 High-Performing | 3.5 |
| 36 | D2 Resilient | 2.1 |
| 37 | D4 Cost-Optimized | 4.3 |
| 38 | D1 Secure | 1.3 |
| 39 | D3 High-Performing | 3.2 |
| 40 | D2 Resilient | 2.2 |
| 41 | D1 Secure | 1.1 |
| 42 | D4 Cost-Optimized | 4.4 |
| 43 | D3 High-Performing | 3.1 |
| 44 | D2 Resilient | 2.1 |
| 45 | D1 Secure | 1.2 |
| 46 | D2 Resilient | 2.2 |
| 47 | D3 High-Performing | 3.3 |
| 48 | D1 Secure | 1.3 |
| 49 | D4 Cost-Optimized | 4.1 |
| 50 | D3 High-Performing | 3.5 |
| 51 | D1 Secure | 1.1 |
| 52 | D4 Cost-Optimized | 4.1 |
| 53 | D2 Resilient | 2.2 |
| 54 | D4 Cost-Optimized | 4.2 |
| 55 | D1 Secure | 1.2 |
| 56 | D3 High-Performing | 3.4 |
| 57 | D2 Resilient | 2.1 |
| 58 | D4 Cost-Optimized | 4.3 |
| 59 | D1 Secure | 1.1 |
| 60 | D2 Resilient | 2.2 |
| 61 | D3 High-Performing | 3.2 |
| 62 | D1 Secure | 1.3 |
| 63 | D4 Cost-Optimized | 4.4 |
| 64 | D2 Resilient | 2.1 |
| 65 | D1 Secure | 1.2 |
