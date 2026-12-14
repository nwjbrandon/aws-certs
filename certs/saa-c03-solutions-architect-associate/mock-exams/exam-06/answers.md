# Mock Exam 06: Answers

SAA-C03 · Mock Exam 06 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** IMDSv2 needs a session token from a PUT request, which most SSRF flaws cannot send, so requiring it (HttpTokens = required) blocks credential theft through simple GET-based SSRF. Changing the launch template and running an instance refresh fixes the current fleet with no manual work on each instance. The account-level instance metadata defaults (set per Region) make IMDSv2 the default for every instance launched later, including those launched outside this group.

**Why not the others:**
- A: A hop limit of 1 mainly stops containers from reaching IMDS. With IMDSv1 still on, an SSRF in the application process on the host can still read the credentials.
- C: Security groups have allow rules only, there is no deny. Traffic to the link-local metadata address is also not filtered by security groups.
- D: String matching in WAF is easy to bypass (encoding, DNS names that resolve to the address, redirects) and does not fix the root cause. It also does not cover new instances.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html

---

### Q2
**Answer:** C

**Why C:** gp3 lets you provision IOPS (up to 80,000) and throughput (up to 2,000 MiB/s) separately from size, so a 1 TiB gp3 volume can get a steady 12,000 IOPS and 500 MiB/s with no burst credits. Elastic Volumes changes the type and performance while the volume stays attached and in use. gp3 also costs about 20% less per GiB than gp2, so it is the cheapest option.

**Why not the others:**
- A: gp2 gives 3 IOPS per GiB, so 4 TiB reaches 12,000 IOPS, but you pay for 3 TiB of storage you do not need. gp3 with extra IOPS is cheaper.
- B: io2 meets the target but costs much more per GiB and per provisioned IOPS than gp3. Its extra durability and sub-millisecond latency are not asked for.
- D: Striping needs OS changes and a data move (downtime), and two 1 TiB gp2 volumes still give only 6,000 baseline IOPS.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html

---

### Q3
**Answer:** A, C

**Why A, C:** Gateway endpoints for S3 and DynamoDB have no hourly or per-GB charge, and traffic through them skips the NAT gateway, which removes the per-GB data processing charge for the largest flows. ECR image layers are downloaded from S3, so the S3 gateway endpoint covers the layers. The ECR API and registry calls still need the ecr.api and ecr.dkr interface endpoints; their per-GB charge is much lower than the NAT gateway processing charge, so heavy image pulls get cheaper. The NAT gateway stays in place for software updates.

**Why not the others:**
- B: A NAT instance avoids the processing fee but adds patching, scaling and a single point of failure, and small burstable instances cannot carry the throughput. The endpoints remove most of the traffic anyway.
- D: Fewer NAT gateways saves a little on hourly charges but adds cross-AZ data transfer charges and removes AZ resilience. The per-GB processing charge stays the same.
- E: Transfer Acceleration speeds up long-distance transfers over the internet and adds a charge. It does nothing for same-Region traffic from a VPC.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html

---

### Q4
**Answer:** A

**Why A:** The default visibility timeout is 30 seconds. When processing takes up to 4 minutes, the message becomes visible again while the first worker is still working on it, and another worker picks it up. A visibility timeout longer than the longest processing time, or a heartbeat with ChangeMessageVisibility, stops this. Consumers should still be idempotent, because standard queues deliver at least once.

**Why not the others:**
- B: Long polling reduces empty receives and cost. It has no effect on a message becoming visible again during processing.
- C: Retention controls how long unprocessed messages are kept. It has nothing to do with duplicates.
- D: A delivery delay only hides a message when it first arrives. After a worker receives it, the visibility timeout is what matters.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html

---

### Q5
**Answer:** D

**Why D:** An IAM Access Analyzer unused access analyzer with the organization as its zone of trust keeps checking all member accounts and reports unused roles, unused access keys and passwords, and unused service and action-level permissions. Access Analyzer policy generation then builds a least-privilege policy from the CloudTrail activity of a role. Both are managed features, so there is nothing to build.

**Why not the others:**
- A: Credential reports cover IAM users only, not roles, and a weekly spreadsheet across 60 accounts is a lot of manual work.
- B: Trusted Advisor has some IAM checks but does not report unused permissions per role across the organization or generate policies.
- C: That Config rule flags policies that grant full admin access. It says nothing about whether permissions are used.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings.html

---

### Q6
**Answer:** B

**Why B:** The DB instance has spare CPU and memory; the limit is the number of connections opened by thousands of short-lived Lambda environments. RDS Proxy pools and reuses connections, so many function instances share a small number of database connections. The only code change is the endpoint (and optionally IAM authentication). The proxy also shortens failover time by keeping client connections open.

**Why not the others:**
- A: A larger instance raises max_connections but costs more for CPU and memory that are not needed, and the next bigger spike hits the limit again.
- C: Reserved concurrency of 100 caps the functions, so campaign traffic gets throttled and customers see errors.
- D: The functions write to the database, and read replicas are read-only. Replicas also add cost and do not pool connections.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html

---

### Q7
**Answer:** C

**Why C:** S3 Intelligent-Tiering watches access per object and moves objects between the Frequent, Infrequent (after 30 days) and Archive Instant Access (after 90 days) tiers automatically. All three tiers have millisecond access and there are no retrieval fees, so unpredictable re-reads cost nothing extra. Objects larger than 128 KB are tiered, so the small monitoring fee is easily covered by the savings at this size.

**Why not the others:**
- A: Standard-IA charges a per-GB retrieval fee. When a new project reads old data heavily, those fees can be larger than the storage savings.
- B: One Zone-IA keeps data in a single Availability Zone, which is risky for a primary data lake, and it also has retrieval fees.
- D: Glacier Flexible Retrieval needs a restore that takes minutes to hours, which breaks the millisecond-read requirement.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-overview.html

---

### Q8
**Answer:** A

**Why A:** By default an Auto Scaling group uses only EC2 status checks, which see the hardware and OS but not the application. When ELB health checks are turned on, the group also treats an instance as unhealthy when the load balancer fails its target health check, and replaces it. The grace period stops new instances from being replaced while they are still starting.

**Why not the others:**
- B: A CPU alarm that reboots instances does not detect a deadlock reliably (CPU could be normal) and a reboot is not a replacement.
- C: A longer interval and higher threshold make the ALB slower to detect failure. The Auto Scaling group still ignores the ALB result.
- D: Detailed monitoring gives 1-minute metrics. It does not change how health is decided.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-health-checks.html

---

### Q9
**Answer:** B

**Why B:** Secrets Manager has managed rotation for Amazon RDS. The alternating users strategy keeps two database users and switches the secret between them, so the old credentials keep working while the new ones are created and tested. The application never sees an invalid password mid-rotation. Reading the secret at connection time (ideally with caching) picks up the new value without a redeploy.

**Why not the others:**
- A: KMS key rotation changes the key material that encrypts the parameter, not the database password itself.
- C: IAM database authentication removes passwords, but the third-party application supports only user name and password, so it cannot use IAM tokens.
- D: A custom Lambda function would work but has to be written, tested and kept up to date, and a single-user change can break connections during the switch. It is more overhead than managed rotation.

**Ref:** https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html

---

### Q10
**Answer:** D

**Why D:** The workload is memory-bound with idle CPU, so it needs a memory-optimized family. r7g.2xlarge doubles the memory to 64 GiB with the same 8 vCPUs, and Graviton instances have better price performance than comparable x86 instances. It costs much less than doubling the m5 size, and the JVM runs on Arm without changes.

**Why not the others:**
- A: m5.4xlarge also gives 64 GiB, but it doubles the vCPUs that are already 90% idle, so it costs far more than r7g.2xlarge.
- B: c7g.4xlarge is compute optimized with 32 GiB, the same memory as today, so swapping continues.
- C: t3.2xlarge has the same 32 GiB, so it does not fix the memory pressure. Burst credits add risk too.

**Ref:** https://docs.aws.amazon.com/compute-optimizer/latest/ug/view-ec2-recommendations.html

---

### Q11
**Answer:** B, E

**Why B, E:** A WAF rate-based rule counts requests per source IP over a time window and blocks IPs that exceed the limit. With a scope-down statement for /login, it applies only to the login path. It finds new attacking IPs automatically every day. The ATP managed rule group inspects login requests, checks credentials against a stolen-credential database and tracks failed login rates, which targets credential stuffing even from IPs that stay under the rate limit. Both are managed and attach to the ALB.

**Why not the others:**
- A: Network ACLs hold a small number of rules (20 by default) and need daily manual updates for IPs that change. This is the opposite of low overhead.
- C: Security groups support allow rules only, so they cannot deny specific IPs.
- D: GuardDuty finds threats from logs and DNS data, but it does not block requests, and it is not designed to spot application-layer login abuse.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/waf-atp.html

---

### Q12
**Answer:** A

**Why A:** Presigned URLs let clients upload straight to S3, so the web tier no longer carries the image bytes. S3 event notifications put a message on an SQS queue, which buffers peaks and retries failures, and Lambda scales out on the queue to make thumbnails. No servers to manage, and each part scales on its own.

**Why not the others:**
- B: Bigger instances and CPU scaling keep the slow, synchronous design and cost more. Uploads still time out under bursts.
- C: Kinesis records are limited to 1 MiB, so it is not suited to images, and EC2 consumers add servers to manage.
- D: SNS has no durable buffer like a queue. If the HTTP endpoint is busy, delivery retries can run out and messages are lost. EC2 subscribers also add servers.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html

---

### Q13
**Answer:** B, D

**Why B, D:** Every distinct value in the cache key creates a separate cache entry. Forwarding all headers (User-Agent alone has thousands of values) and all query strings breaks the cache into tiny pieces. A cache policy with only "lang" in the key fixes this, and an origin request policy still sends User-Agent to the origin for logging without adding it to the key. Origin Shield adds a central caching layer in front of the origin, so many edge locations asking for the same object at once lead to a single origin request.

**Why not the others:**
- A: A TTL of 0 makes every request go to the origin, so the hit ratio falls even further.
- C: More origin capacity handles the load but does not improve the hit ratio, and it costs more.
- E: Field-level encryption protects sensitive form fields. It has nothing to do with caching.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html

---

### Q14
**Answer:** C

**Why C:** The job is fault tolerant (5-minute checkpoints, resumable) and has a 4-hour buffer, which makes it a good fit for Spot Instances at up to 90% off On-Demand. Using several instance types and sizes across Availability Zones, with the price-capacity-optimized allocation strategy, picks the deepest, cheapest Spot pools and reduces interruptions. It also runs only 6 hours a day, so no 24-hour commitment is wasted.

**Why not the others:**
- A: A Savings Plan is an hourly commitment for every hour of the term. The job runs 6 of 24 hours, so most of the commitment is wasted, and the discount is far smaller than Spot.
- B: Reserved Instances are also billed for every hour of the term, so they have the same waste problem.
- D: Dedicated Hosts cost more than shared tenancy and do not help a batch job with no licensing or compliance need for them.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/allocation-strategies.html

---

### Q15
**Answer:** D

**Why D:** For SSE-KMS objects, S3 calls KMS Decrypt on behalf of the caller, so the caller needs permission on the key as well as on the bucket. For cross-account use, the key policy in the production account must allow the development role, and the role's IAM policy in the development account must also allow kms:Decrypt on the key ARN. Both sides must allow it. The customer managed key stays in use.

**Why not the others:**
- A: The bucket already allows the read. The denial comes from KMS, and s3:* breaks least privilege.
- B: SSE-S3 would work but breaks the requirement to keep the customer managed key, and drops the key-level audit and access control.
- C: The objects are encrypted with the production key. A key in the development account cannot decrypt them.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-modifying-external-accounts.html

---

### Q16
**Answer:** C

**Why C:** AWS X-Ray follows each request across services and records a segment or subsegment for every downstream call. The trace map shows latency and errors per service, and the trace timeline of a slow request shows exactly which call took the time. Lambda needs only active tracing turned on, and the ECS services need the X-Ray SDK or agent.

**Why not the others:**
- A: Flow logs record IP-level traffic metadata (addresses, ports, bytes, accept or reject). They do not show request latency per service.
- B: CloudTrail records API calls to AWS services, such as management events or Lambda Invoke data events. It does not trace the application's HTTP calls between services.
- D: ALB logs show the time for the first hop only. They cannot show which of the eight downstream services was slow.

**Ref:** https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html

---

### Q17
**Answer:** A

**Why A:** A security group rule can use another security group as its source. Any instance with the application tier's security group is allowed, whatever its IP address, so scaling needs no rule changes. Everything else is denied by default.

**Why not the others:**
- B: The VPC CIDR lets every resource in the VPC reach the database, which is broader than the application tier and breaks least privilege.
- C: The security group still allows everyone, and a NACL deny for 0.0.0.0/0 on 3306 would also block the application tier. NACLs work on subnets and CIDRs, not instances.
- D: A custom Lambda function to sync IPs adds code and timing gaps that a security group reference avoids.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html

---

### Q18
**Answer:** B

**Why B:** Aurora I/O-Optimized has no charges for read and write I/O, in exchange for higher instance and storage prices. AWS suggests it when I/O is more than about 25% of the Aurora bill; here it is 60%, so the saving is large. It is a cluster setting, so the application and engine do not change, and Reserved Instances can then cut the steady instance cost further.

**Why not the others:**
- A: Serverless v2 changes how compute is billed. On Aurora Standard the I/O charges still apply, and a steady workload is usually cheaper on provisioned instances.
- C: Replicas add instance cost. Aurora storage is shared, so writes are not spread out, and the I/O charges stay.
- D: Moving to RDS for PostgreSQL is a migration that loses Aurora features, and io2 IOPS cost a lot for a write-heavy workload. The requirement was no engine or application change.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.StorageReliability.html#aurora-storage-type

---

### Q19
**Answer:** D

**Why D:** A redrive policy moves a message to a dead-letter queue after it has been received maxReceiveCount times without being deleted. This stops poison messages from looping and wasting invocations, and the messages are kept for inspection. A CloudWatch alarm on the DLQ depth tells the team, and DLQ redrive sends the messages back to the source queue after the fix. No custom code is needed.

**Why not the others:**
- A: A longer retention keeps the bad messages looping longer and wastes more invocations.
- B: A visibility timeout of 0 makes failed messages come back at once, which increases the waste. Good messages could also be processed twice.
- C: FIFO queues keep order, but a failing message blocks its message group. It does not set failed messages aside unless a DLQ is configured too.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html

---

### Q20
**Answer:** A

**Why A:** Kinesis maps each partition key to a shard with a hash. Each shard takes up to 1 MB/s or 1,000 records per second for writes. With only three key values, at most three shards ever get data, so those shards throttle while the stream as a whole is mostly idle. A high-cardinality key such as the device ID spreads records across all 10 shards.

**Why not the others:**
- B: More shards do not help: the three keys still hash to three shards, so the per-shard limit is hit just the same.
- C: On-demand mode adds shards as traffic grows, but a single partition key still maps to one shard and is limited by the per-shard rate.
- D: Enhanced fan-out gives consumers their own read throughput. The errors are on the write side.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/key-concepts.html

---

### Q21
**Answer:** C

**Why C:** ACM renews the public certificates it issues automatically, but it does not renew imported certificates. With DNS validation, the CNAME record stays in Route 53 and ACM uses it to revalidate and renew with no human action, as long as the certificate is in use. Attaching it to the ALB means renewed certificates are deployed automatically.

**Why not the others:**
- A: An alert helps, but someone still has to buy, import and attach a new certificate. Human error remains.
- B: Email-validated certificates need someone to approve a renewal email. If nobody does, the certificate expires again.
- D: A longer validity period only delays the problem, and public CAs no longer issue certificates valid for 3 years (the maximum has dropped and keeps dropping).

**Ref:** https://docs.aws.amazon.com/acm/latest/userguide/dns-validation.html

---

### Q22
**Answer:** D

**Why D:** An RDS Multi-AZ DB cluster has a writer and two readable standby instances in three Availability Zones. Failover is typically under 35 seconds, much faster than the 60-120 seconds of a Multi-AZ DB instance. The standbys serve reads through the reader endpoint, so reporting gets capacity from instances that also give HA. It stays on RDS for PostgreSQL, which the vendor requires.

**Why not the others:**
- A: RDS Proxy shortens the time clients notice a failover, but it adds no read capacity, and the standby in a Multi-AZ DB instance deployment still cannot serve reads.
- B: Read replicas add read capacity but cost extra on top of the standby that only waits for a failure, and they do not shorten failover.
- C: Aurora fails over fast and has readable replicas, but the vendor certifies only RDS for PostgreSQL.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html

---

### Q23
**Answer:** B

**Why B:** With S3 Object Ownership set to bucket owner enforced, ACLs are turned off and the bucket owner automatically owns and fully controls every object in the bucket, existing objects included. Access is then managed only with policies. It is a single bucket setting.

**Why not the others:**
- A: Requiring the bucket-owner-full-control ACL helps only new uploads, keeps the company relying on ACLs, and does not fix objects already in the bucket.
- C: Asking partners to rewrite their objects is slow, error-prone and depends on other companies, and it still uses ACLs.
- D: Block Public Access stops public access. It does not change object ownership.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html

---

### Q24
**Answer:** A, D

**Why A, D:** Incomplete multipart uploads keep their parts billed until they are aborted. A lifecycle rule with AbortIncompleteMultipartUpload cleans them up. A NoncurrentVersionExpiration action with NewerNoncurrentVersions set to 3 and 30 days removes older versions while keeping exactly what compliance needs. Lifecycle rules run automatically with no code.

**Why not the others:**
- B: Suspending versioning stops new versions from being created but does not remove existing noncurrent versions, and it takes away protection against overwrites.
- C: Intelligent-Tiering can lower the price per GB, but noncurrent versions and upload parts stay and are still billed.
- E: A monthly Batch Operations job would work but adds manual or scripted work and Batch Operations charges. Lifecycle rules do the same thing for free.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-configuration-examples.html

---

### Q25
**Answer:** C

**Why C:** The throttling comes from hot keys: one item lives in one partition, and a partition has a fixed read limit no matter which capacity mode is used. DAX is an in-memory cache that serves repeated eventually consistent reads in microseconds, so the hot items are no longer read from the table. The DAX client is API-compatible with the DynamoDB SDK, so the code changes are small.

**Why not the others:**
- A: A GSI has its own partitions, but the application would have to spread reads by hand, and a hot item is still one item per index partition. It also adds write cost, and GSI reads are only eventually consistent.
- B: Provisioned capacity does not raise the per-partition limit. Hot keys throttle the same way.
- D: ElastiCache works, but rewriting the data access layer is far more code change than the DAX client.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html

---

### Q26
**Answer:** C, E

**Why C, E:** Session Manager gives shell access through the SSM Agent over outbound HTTPS, so no inbound ports, bastion hosts or SSH keys are needed. IAM controls who can start sessions, and sessions can be logged to CloudWatch Logs or S3. Because the instances have no internet access, they need the instance profile with AmazonSSMManagedInstanceCore and VPC interface endpoints for ssm, ssmmessages and ec2messages to reach Systems Manager.

**Why not the others:**
- A: EC2 Instance Connect removes long-lived keys but still needs inbound SSH, and leaving port 22 open to the world fails the requirement.
- B: Putting the bastions behind an NLB still exposes SSH and still uses the shared key.
- D: Client VPN limits who can reach the network but keeps bastions and the shared SSH key, and does not log the session itself.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html

---

### Q27
**Answer:** B

**Why B:** An SNS subscription filter policy makes SNS deliver to a subscription only the messages whose attributes (or payload) match. Each queue then gets only the event types it needs. It is a setting on each subscription, with no change to the publisher or consumers, and it also reduces SQS request costs.

**Why not the others:**
- A: A single shared queue means each message goes to one consumer only, which breaks the fan-out that each service relies on.
- C: A topic per event type works but needs publisher code changes and more topics and subscriptions to manage.
- D: Lambda filters add code, cost and latency to do what filter policies do for free.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-message-filtering.html

---

### Q28
**Answer:** A

**Why A:** Lambda gives CPU in proportion to the memory setting (a full vCPU at about 1,769 MB). Lambda charges by GB-seconds: 0.125 GB x 8 s = 1 GB-s, and 1 GB x 0.9 s = 0.9 GB-s, so the faster setting is almost 9 times quicker and a little cheaper. Memory is the only lever for Lambda CPU.

**Why not the others:**
- B: Provisioned concurrency removes cold starts. It does not add CPU, so each invocation still takes 8 seconds, and it adds cost.
- C: A longer timeout only lets slow invocations run longer. It does not make them faster.
- D: Reserved concurrency sets aside and caps concurrent executions. It does not give a function more CPU.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html

---

### Q29
**Answer:** D

**Why D:** You cannot turn on encryption for an existing unencrypted RDS DB instance. The supported way is to snapshot it, copy the snapshot with encryption using the KMS key, and restore a new encrypted instance. The application then switches to the new endpoint during the cutover window. To shorten the window, writes made during the restore can be caught up with replication (for example AWS DMS).

**Why not the others:**
- A: Encryption is chosen at creation. You cannot modify an existing instance to turn it on.
- B: EBS encryption by default affects new EBS volumes in the account. It does not change RDS storage.
- C: RDS does not support creating an encrypted read replica of an unencrypted DB instance.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html

---

### Q30
**Answer:** B

**Why B:** A zonal NAT gateway is redundant only within its own Availability Zone. One per zone, with each zone's private route table pointing to its local gateway, means an impairment in one zone affects only that zone. NAT gateways are managed by AWS, and this layout also avoids inter-AZ data transfer charges. It is the long-standing documented design. Since November 2025, a NAT gateway in regional availability mode can give the same resilience with a single gateway ID, but that option is not offered here, and the per-zone design is still valid.

**Why not the others:**
- A: Both gateways would be in the zone that failed, so the other zones would still lose internet access.
- C: NAT instances must be patched, sized and failed over by the team. That is the most overhead.
- D: An egress-only internet gateway works only for IPv6 traffic. It does not translate IPv4 addresses.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-basics.html

---

### Q31
**Answer:** A

**Why A:** Compute Savings Plans apply automatically to EC2 usage of any family, size, OS, tenancy or Region, and also to Fargate and Lambda. The discount keeps applying when workloads move from x86 to Graviton or from EC2 to containers or functions. Committing below the steady baseline keeps the plan fully used.

**Why not the others:**
- B: An EC2 Instance Savings Plan is tied to one instance family in one Region. Moving to Graviton families would leave it unused, and it does not cover Fargate or Lambda.
- C: Standard RIs are tied to instance attributes and cover only EC2.
- D: Convertible RIs can be exchanged, but only for other EC2 RIs. They never cover Fargate or Lambda, and exchanges are manual.

**Ref:** https://docs.aws.amazon.com/savingsplans/latest/userguide/plan-types.html

---

### Q32
**Answer:** C

**Why C:** Amazon Inspector scans EC2 instances, ECR container images and Lambda functions for software vulnerabilities and network exposure all the time. It rescans when new CVEs are published and finds new resources automatically. A delegated administrator can turn it on for every member account and see all findings in one place.

**Why not the others:**
- A: GuardDuty finds threats such as compromised credentials and malicious traffic. It does not list software CVEs.
- B: Patch Manager installs patches on instances, but it does not scan container images or Lambda functions, and it does not report CVE exposure.
- D: Config rules for approved AMIs check where an instance came from, not whether its software has vulnerabilities.

**Ref:** https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html

---

### Q33
**Answer:** D

**Why D:** Express Workflows are made for high-volume, short (up to 5 minutes) workflows. They are billed by number of requests and duration, not per state transition, so 40 million 2-second runs cost much less. They use at-least-once execution, which is fine because the workflow is idempotent. The same states, retries and Catch handling stay in place.

**Why not the others:**
- A: Lambda functions calling each other lose the managed retries, error handling and visibility, and they pay for idle wait time while one function waits for another.
- B: One large function cuts transitions but throws away the orchestration and per-step error handling that must be kept.
- C: A queue in front changes when runs start, not how they are billed. The cost per run stays the same.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html

---

### Q34
**Answer:** B, D

**Why B, D:** A single GET stream is limited by one connection. Parallel byte-range GETs fetch several parts of an object at once and combine them, which multiplies throughput. S3 supports at least 3,500 PUT/COPY/POST/DELETE and 5,500 GET/HEAD requests per second per prefix, so 4,000 PUTs per second to one prefix gets 503 Slow Down. Spreading writes across several prefixes raises the total request rate.

**Why not the others:**
- A: Transfer Acceleration speeds up long-distance internet transfers through edge locations. The EC2 instances are in the same Region, so it adds cost and does nothing.
- C: Intelligent-Tiering changes storage cost, not request rate or per-connection throughput.
- E: One Zone-IA lowers storage price and durability. It does not raise performance, and it adds retrieval fees.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance-guidelines.html

---

### Q35
**Answer:** A

**Why A:** IAM Roles Anywhere lets workloads outside AWS get temporary credentials for an IAM role by authenticating with X.509 certificates. A trust anchor points to the company's existing CA, and a profile names the roles that can be assumed. The credential helper signs requests with the server's private key, so no long-term AWS secrets sit on disk.

**Why not the others:**
- B: Rotated access keys are still long-term IAM user credentials stored by each server, so the risk stays.
- C: Cognito identity pools are for app users. Using unauthenticated identities for servers would give credentials to anyone, which is insecure.
- D: Hybrid activations register servers with Systems Manager so that the SSM Agent can be managed. That service role is for Systems Manager and is not meant to give application credentials.

**Ref:** https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.html

---

### Q36
**Answer:** C

**Why C:** Data transfer from AWS origins such as ALB and EC2 to CloudFront has no charge, and CloudFront's internet data transfer rates are lower than EC2's, with further volume discounts. Because most bytes are for the same 300 files, a high cache hit ratio also reduces origin load and instance cost.

**Why not the others:**
- A: Global Accelerator speeds up routing over the AWS network but does not cache, and it adds a premium per GB plus a fixed hourly fee.
- B: Transfer Acceleration applies to S3 buckets and speeds up uploads and downloads for a fee. The files are on EC2, and it does not cache.
- D: Bigger instances raise compute cost. Every byte is still billed as EC2 data transfer out.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html

---

### Q37
**Answer:** D

**Why D:** Service quotas are per account and per Region. A pilot light Region that normally runs little compute often has default vCPU quotas that are too low for a full failover. Requesting the On-Demand vCPU quota increase in us-west-2 in advance, and checking it as part of DR readiness, removes the problem. Quota increases cost nothing.

**Why not the others:**
- A: Regional RIs give a billing discount but do not raise quotas or reserve capacity. Paying for a full fleet in a pilot light Region also defeats the purpose.
- B: The group's maximum capacity was not the limit. Launches failed on the account's vCPU quota.
- C: Spot has its own quotas and can be interrupted or unavailable, which is too risky for the production fleet during a disaster.

**Ref:** https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html

---

### Q38
**Answer:** B

**Why B:** Secrets Manager stores the password encrypted, rotates it, and controls access with IAM so only the function role can read it. The AWS Parameters and Secrets Lambda Extension caches the secret inside the execution environment and refreshes it on a TTL, so the function does not call Secrets Manager on every invocation. That lowers latency and cost.

**Why not the others:**
- A: Encryption helpers hide the value at rest, but the secret is still a static environment variable with no rotation.
- C: An S3 object has no rotation, and reading it on every invocation adds latency and request cost, which the requirement rules out.
- D: A password in the deployment package is visible to anyone who can download the code and cannot be rotated without a redeploy.

**Ref:** https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieving-secrets_lambda.html

---

### Q39
**Answer:** A

**Why A:** Aurora Replicas share the cluster storage and can serve reads with little lag. The reader endpoint balances connections across replicas, so reporting moves off the writer. Aurora Auto Scaling adds or removes replicas based on a metric such as average replica CPU, which fits reporting load that varies from day to day.

**Why not the others:**
- B: A bigger writer costs more all the time and keeps reporting and transactions competing for the same instance.
- C: A cross-Region replica adds replication lag and cross-Region data transfer cost. It is for DR or global reads, not local reporting.
- D: RDS Proxy pools connections but does not reduce query load. With only a writer, reports still run on it.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Integrating.AutoScaling.html

---

### Q40
**Answer:** D

**Why D:** Aurora Serverless v2 follows the load and drops to its minimum capacity for the 21 idle hours a day. That minimum was 0.5 ACU, well below a db.r6g.large running 24 hours. Since November 2024 it can be 0 ACUs: the database pauses after a set idle time, you pay only for storage, and the first connection resumes it within seconds, which developers can accept. Under either rule it stays Aurora PostgreSQL, with no scripts to run.

**Why not the others:**
- A: A Reserved Instance lowers the hourly rate but still pays for 24 hours a day when only 3 are used.
- B: A script is a manual-style step the team wants to avoid. Usage is at random times, so a fixed evening stop may not fit, and stopped clusters start again on their own after 7 days.
- C: A smaller burstable instance costs less but still runs 24 hours a day, and may be too slow when it is used.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2-auto-pause.html

---

### Q41
**Answer:** C

**Why C:** Storing sessions in ElastiCache (Valkey or Redis OSS) moves state out of the web tier. Any instance can serve any request, the load balancer can spread traffic evenly without stickiness, and scale-in no longer logs users out. In-memory reads take under a millisecond.

**Why not the others:**
- A: Longer stickiness makes the uneven load worse, and sessions are still lost when an instance is terminated.
- B: EBS Multi-Attach works only for io1/io2 volumes in one Availability Zone and needs a cluster-aware file system. It does not suit a multi-AZ web tier.
- D: A database table works, but it adds load and latency to the transactional database for very frequent session reads.

**Ref:** https://aws.amazon.com/caching/session-management/

---

### Q42
**Answer:** A

**Why A:** An S3 Bucket Key is a bucket-level key that S3 creates from the KMS key and uses to make data keys for objects, so S3 calls KMS far less often (up to 99% fewer requests). This removes the throttling and most of the KMS request charge while objects stay protected by the same customer managed key. Bucket Keys apply to new writes, so a Batch Operations copy updates existing objects.

**Why not the others:**
- B: A higher quota may stop the throttling but keeps or increases the KMS request charge.
- C: SSE-S3 removes KMS calls, but security requires the customer managed key.
- D: DSSE-KMS adds a second layer of encryption and makes more KMS calls, which worsens both problems.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html

---

### Q43
**Answer:** B

**Why B:** Backlog per instance shows how far behind the workers are, whatever the CPU. Each job takes about 1 minute and must start within 10 minutes, so one instance can hold about 10 queued jobs (10 minutes / 1 minute per job). Target tracking on this custom metric adds and removes capacity to keep it near 10.

**Why not the others:**
- A: The workers wait on an API, so CPU stays low while the queue grows. CPU-based scaling does not scale out.
- C: A schedule does not follow the real queue depth, so it overprovisions or misses peaks.
- D: Adding one instance at a fixed threshold reacts slowly and is not proportional to the backlog, so the 10-minute target can be missed.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-using-sqs-queue.html

---

### Q44
**Answer:** D

**Why D:** A gateway endpoint policy is checked for every request through the endpoint. A policy that allows S3 actions only on the three data buckets and their objects blocks writes to any other bucket, including personal ones, from these private instances. With no NAT gateway, the endpoint is the only path to S3.

**Why not the others:**
- A: The managed prefix list contains all S3 IP ranges in the Region, so it cannot tell company buckets from others.
- B: NACLs filter IP ranges too, and S3 buckets share the same addresses. NACLs cannot filter by bucket.
- C: A bucket policy on the company buckets controls who can reach those buckets. It cannot stop the instances from writing to buckets the company does not own.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html

---

### Q45
**Answer:** A

**Why A:** Failover routing returns the primary record while it is healthy and the secondary record when it is not. For an alias record pointing to an ALB, Evaluate Target Health makes Route 53 use the health of the load balancer's targets, so no separate health check is needed. The secondary alias points to the S3 static website endpoint.

**Why not the others:**
- B: A 50/50 weighted split sends half of the visitors to the maintenance site even when the main site is healthy.
- C: Latency routing picks the Region with the lowest latency for each user, so some users would get the maintenance site all the time.
- D: Multivalue answer returns both endpoints at random, so users would get the maintenance page during normal operation.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-configuring.html

---

### Q46
**Answer:** B, C

**Why B, C:** Unattached volumes are billed for their full provisioned size. A snapshot stores only the used blocks at a lower price, so a final snapshot keeps a copy and deleting the volumes removes the waste. EBS Snapshots Archive costs up to 75% less than the standard snapshot tier. Archived snapshots have a 90-day minimum and take 24-72 hours to restore, which fits snapshots kept for compliance and restored once a year.

**Why not the others:**
- A: sc1 is cheaper per GB than gp2, but the volumes are still billed for their full size (and sc1 has a 125 GiB minimum) to store data nobody needs. A snapshot is cheaper.
- D: Deleting snapshots after 7 days breaks the 2-year compliance retention.
- E: Copying to another Region doubles snapshot storage and adds data transfer charges.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-archive.html

---

### Q47
**Answer:** C

**Why C:** A Cognito user pool signs users in, and an identity pool exchanges the token for temporary AWS credentials for an IAM role. The ${cognito-identity.amazonaws.com:sub} policy variable resolves to each user's unique identity ID, so one role policy limits every user to their own prefix. The app uploads directly to S3, and Cognito replaces any custom token service. The built-in access key can then be removed.

**Why not the others:**
- A: Presigned URLs work, but the backend has to authenticate users and sign every request. That is the token service the company wants to avoid building.
- B: IAM users per app user do not scale (there is a quota per account) and put long-term keys on devices.
- D: A shared key can be pulled out of the app, gives every user the same access, and IP limits do not work for mobile clients.

**Ref:** https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html

---

### Q48
**Answer:** D

**Why D:** Round robin sends the same number of requests to each target whatever their cost, so slow 8-second reports pile up on some targets. The least outstanding requests algorithm sends each new request to the target with the fewest requests in progress, which fits workloads where request times vary a lot. Busy targets get fewer new requests and p99 latency drops.

**Why not the others:**
- A: Sticky sessions pin clients to targets, which makes uneven load worse.
- B: Slow start ramps up traffic to newly added targets. All targets are already in service, so it does not help.
- C: Turning off cross-zone load balancing confines traffic to targets in the same zone, which can make balancing worse. It does not address request cost.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html#modify-routing-algorithm

---

### Q49
**Answer:** B

**Why B:** ECS on Fargate runs containers with no servers to patch. An ALB supports WebSocket connections, and ECS Service Auto Scaling changes the task count with demand. The existing container images move over with almost no changes.

**Why not the others:**
- A: Self-managed node groups leave the team patching and scaling EC2 nodes, which is the work it wants to stop.
- C: Lambda invocations have a maximum duration (15 minutes, raised to 30 minutes in Nov 2026) and are request-based, so it does not fit a continuously running app with long-lived WebSocket connections. API Gateway WebSocket APIs would need a redesign.
- D: Elastic Beanstalk on EC2 still has instances that the team patches in this design.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html

---

### Q50
**Answer:** A, C, E

**Why A, C, E:** One AWS Backup plan replaces the three scripts. Two rules give the daily 35-day and monthly 1-year retention. Assigning resources by tag adds any new resource tagged backup=regulated automatically. A copy action in each rule sends every recovery point to a vault in the second Region, with its own retention. EBS, RDS and DynamoDB are all supported.

**Why not the others:**
- B: Separate tools per service keep the split setup that the audit flagged, and they do not give one place for retention and cross-Region copies.
- D: S3 Cross-Region Replication copies S3 objects. Backup recovery points in AWS Backup vaults are copied with copy actions, not CRR.
- F: RDS automated backups can be kept for at most 35 days, so 365 days is not possible. They also do not cover EBS or DynamoDB.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/cross-region-backup.html

---

### Q51
**Answer:** D

**Why D:** About 50 of 168 hours used means the instances sit idle about 70% of the time. Stopping them on a schedule (for example with Amazon EventBridge Scheduler or the Instance Scheduler on AWS solution) removes instance charges while stopped; only EBS storage is billed. Hibernation saves RAM to the encrypted root EBS volume, so cache-heavy instances come back warm. Hibernation must be turned on when an instance is launched, so those instances are relaunched with it enabled.

**Why not the others:**
- A: A Savings Plan commits to spend every hour for 3 years, so it pays for 118 idle hours a week. Stopping saves more.
- B: Larger instances cost more and still run 24 hours a day.
- C: Spot lowers the hourly rate but still runs the instances all the time, and interruptions would lose the warm caches.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html

---

### Q52
**Answer:** C

**Why C:** Athena charges per TB scanned. Parquet is a columnar format, so a query that needs 5 of 80 columns reads only those columns, and it is compressed. Partitioning by date lets Athena skip every day except the one queried. Together they cut the data scanned by orders of magnitude, which makes queries faster and cheaper. A Glue ETL job does the conversion and updates the Data Catalog.

**Why not the others:**
- A: gzip makes files smaller, but Athena still has to read every column and every day. Gzip files also cannot be split, which limits parallel reads.
- B: A scan limit cancels expensive queries but does not make them faster or cheaper to run.
- D: Moving 40 TB of clickstream data into RDS is costly and a row-based OLTP database is a poor fit for this analytics workload.

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/columnar-storage.html

---

### Q53
**Answer:** B

**Why B:** Amazon Comprehend is a managed natural language processing service with a ready-made sentiment detection API (positive, negative, neutral, mixed). AWS runs it as a highly available Regional service, so there is no instance or model to manage, which suits a team with no machine learning staff.

**Why not the others:**
- A: An Auto Scaling group of one replaces a failed instance, but there is still downtime during each replacement, and the team still runs and patches the custom model.
- C: A SageMaker AI endpoint with two instances is highly available, but the team would still train, host and look after a model, which is more overhead and needs ML skills.
- D: Rekognition analyzes images and video, not text.

**Ref:** https://docs.aws.amazon.com/comprehend/latest/dg/how-sentiment.html

---

### Q54
**Answer:** C

**Why C:** Immutable infrastructure replaces servers instead of changing them. Each release is a new AMI built from the same recipe in EC2 Image Builder, so all instances are identical and drift cannot build up. An instance refresh replaces instances in batches while keeping a minimum healthy percentage. With automatic rollback and a CloudWatch alarm, a failed release goes back to the previous launch template version.

**Why not the others:**
- A: Run Command with rate controls limits how much breaks at once, but still patches in place, so drift and broken instances remain.
- B: Config remediation corrects a few drifted settings after the fact. It does not give identical servers or roll back a failed release.
- D: All-at-once deployment updates every instance at the same time, so a bad release breaks the whole fleet.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/instance-refresh-rollback.html

---

### Q55
**Answer:** A, D

**Why A, D:** For steady, predictable traffic, provisioned capacity with auto scaling costs much less than on-demand, and auto scaling follows the 20% daily swing. Reserved capacity gives a further large discount on the steady baseline of provisioned capacity for a 1- or 3-year term, which fits the 3-year outlook.

**Why not the others:**
- B: DAX adds node costs and helps read latency. Nothing here points to a read-heavy hot spot.
- C: Standard-IA lowers storage prices but raises read and write prices. It suits tables where storage is the main cost, which is not the case here.
- E: Database Savings Plans have a 1-year term only, so a 3-year plan does not exist. On-demand with a plan discount would also still cost more than discounted provisioned capacity for steady traffic.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/capacity-mode.html

---

### Q56
**Answer:** A

**Why A:** Elastic throughput scales up and down with the workload and is billed by the data actually read and written. A small file system with spiky, hard-to-predict needs and long idle times is the use case it was made for, and it does not depend on burst credits.

**Why not the others:**
- B: Provisioned throughput at the peak rate charges for peak throughput every hour, even while the file system is idle most of the day.
- C: Max I/O is a performance mode for very high levels of parallel access. It does not raise throughput limits and has higher latency, so it does not fix the credit problem.
- D: Padding the file system raises the baseline, but you pay to store 2 TiB of useless data. It is a workaround, not the cheapest option.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/performance.html#throughput-modes

---

### Q57
**Answer:** D

**Why D:** SNS delivers to SQS as the sns.amazonaws.com service principal, so the queue's resource policy must allow sqs:SendMessage from that principal. An aws:SourceArn condition limits it to the payments topic, so no other topic can send. This is the least-privilege fix on the queue side.

**Why not the others:**
- A: SNS does not assume a role in the subscriber's account to deliver to SQS. Access is through the queue policy.
- B: sns:Publish lets account B send messages to the topic. It does not let the topic deliver to the queue.
- C: SNS delivers messages as a service, not as the analytics team's IAM users, so user permissions in account A do not matter.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-send-message-to-sqs-cross-account.html

---

### Q58
**Answer:** B, D

**Why B, D:** Usage plans with API keys give each client its own rate, burst and quota limits, so the partner's bursts are throttled with 429 responses before they reach Lambda and the database. Stage caching serves repeated GET responses from the API Gateway cache for the TTL, which removes about 70% of the database reads. Both are configuration changes.

**Why not the others:**
- A: More reserved concurrency lets more functions hit the database at once, which makes the overload worse.
- C: A geographic match rule blocks traffic by country. It does not limit one partner's bursts.
- E: An edge-optimized endpoint routes requests through CloudFront edge locations but does not cache API responses, so the backend load stays the same.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html

---

### Q59
**Answer:** C

**Why C:** A cluster placement group packs instances close together in one Availability Zone, for the lowest latency and highest throughput between nodes. Elastic Fabric Adapter adds OS-bypass networking that MPI applications use, which lowers latency further for tightly coupled HPC jobs.

**Why not the others:**
- A: Spread placement groups put each instance on separate hardware (and here across zones), which increases latency. They also allow only 7 running instances per zone in each group.
- B: Partition placement groups separate groups of instances to limit correlated failure, for systems like HDFS or Cassandra. They do not give the lowest latency.
- D: An NLB balances client traffic. It does not affect node-to-node MPI traffic.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-strategies.html

---

### Q60
**Answer:** B

**Why B:** The aws:SecureTransport condition key is false for plain HTTP requests, so a Deny on it blocks unencrypted access. The s3:TlsVersion condition key holds the TLS version of the request, so a Deny when it is less than 1.2 blocks old TLS. Together they enforce TLS 1.2 or later for every principal.

**Why not the others:**
- A: Default encryption protects data at rest. It does nothing for data in transit.
- C: Block Public Access stops public access. It does not control the protocol that allowed clients use.
- D: The x-amz-server-side-encryption header asks for encryption at rest. It does not force HTTPS or a TLS version.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html

---

### Q61
**Answer:** A

**Why A:** Traffic from AZ-b and AZ-c to the NAT gateway in AZ-a is charged as cross-AZ data transfer in each direction, on top of NAT processing. A NAT gateway in each zone, with each private subnet routed to its own zone's gateway, keeps traffic inside the zone. With 40 TB a month, the saved cross-AZ charges are far larger than the extra hourly NAT gateway fees, and AZ resilience improves too.

**Why not the others:**
- B: Moving the gateway only changes which zones pay the cross-AZ charge. Two zones still cross.
- C: A NAT instance in AZ-a still receives cross-AZ traffic and adds operational work and a single point of failure.
- D: Gateway endpoints exist only for Amazon S3 and DynamoDB. They cannot reach a third-party internet API.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-pricing.html

---

### Q62
**Answer:** D

**Why D:** Amazon EFS is a shared, POSIX-compliant NFS file system that many instances in several Availability Zones can mount at once. Every instance sees the same files, files can be appended to and changed, and data is stored across zones. Mounting it at the existing path needs no code changes.

**Why not the others:**
- A: EBS Multi-Attach works only with io1/io2 volumes in a single Availability Zone, and it needs a cluster-aware file system to avoid corruption.
- B: Instance store is local to one instance and is lost when the instance stops or is replaced, which makes the problem worse.
- C: Mountpoint for Amazon S3 does not support changing or appending to existing files, which the application needs.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html

---

### Q63
**Answer:** B

**Why B:** A single VPN tunnel has a bandwidth limit. A transit gateway supports ECMP across VPN tunnels and connections, so the aggregate bandwidth grows with the number of active tunnels. With standard tunnels (about 1.25 Gbps each) that means two or more VPN connections with both tunnels active. Since November 2025, Large Bandwidth Tunnels (up to 5 Gbps each, transit gateway or Cloud WAN only) can reach 4 Gbps with a single connection. Either way, terminating on a transit gateway is what makes it possible.

**Why not the others:**
- A: Accelerated VPN is available only for VPN connections on a transit gateway, and it improves path quality, not the per-tunnel limit.
- C: Large Bandwidth Tunnels are not supported on virtual private gateway attachments (and did not exist before November 2025).
- D: A virtual private gateway does not support ECMP across VPN connections, so more connections do not add bandwidth.

**Ref:** https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNTunnels.html

---

### Q64
**Answer:** C

**Why C:** Network ACLs are stateless, so return traffic must be allowed explicitly. Responses from the web servers go back to the client's ephemeral port (1024-65535), not 443. The NACL allows outbound only to port 443, so responses are dropped. An outbound rule for TCP 1024-65535 fixes it.

**Why not the others:**
- A: Security groups are stateful and already allow the return traffic. The NACL is what blocks it.
- B: Network ACLs cannot be made stateful.
- D: Port 80 does not match the clients' ephemeral ports, so HTTPS responses are still dropped.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/nacl-rules.html

---

### Q65
**Answer:** A

**Why A:** EFS lifecycle management moves files that have not been accessed to Infrequent Access, and then to Archive, which has the lowest storage price (Archive is supported on file systems with Elastic throughput). Files keep the same path, and a policy that moves files back to Standard on first access gives fast reads again when a file becomes active. That fits rarely read but unpredictable data.

**Why not the others:**
- B: Deep Archive is the cheapest storage, but restores take hours and engineers would lose the file path. That breaks the direct-access requirement.
- C: One Zone lowers cost but keeps all data in one zone. Without lifecycle tiering it still stores 85% of the data at a higher price than IA or Archive.
- D: The file system already uses Elastic throughput, and throughput settings do not change storage cost.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/lifecycle-management-efs.html

---

## Domain and task map

| Question | Domain | Task |
|---|---|---|
| 1 | D1 Secure | 1.2 |
| 2 | D3 High-Performing | 3.1 |
| 3 | D4 Cost-Optimized | 4.4 |
| 4 | D2 Resilient | 2.1 |
| 5 | D1 Secure | 1.1 |
| 6 | D3 High-Performing | 3.3 |
| 7 | D4 Cost-Optimized | 4.1 |
| 8 | D2 Resilient | 2.2 |
| 9 | D1 Secure | 1.3 |
| 10 | D3 High-Performing | 3.2 |
| 11 | D1 Secure | 1.2 |
| 12 | D2 Resilient | 2.1 |
| 13 | D3 High-Performing | 3.4 |
| 14 | D4 Cost-Optimized | 4.2 |
| 15 | D1 Secure | 1.1 |
| 16 | D2 Resilient | 2.2 |
| 17 | D1 Secure | 1.2 |
| 18 | D4 Cost-Optimized | 4.3 |
| 19 | D2 Resilient | 2.1 |
| 20 | D3 High-Performing | 3.5 |
| 21 | D1 Secure | 1.3 |
| 22 | D2 Resilient | 2.2 |
| 23 | D1 Secure | 1.1 |
| 24 | D4 Cost-Optimized | 4.1 |
| 25 | D3 High-Performing | 3.3 |
| 26 | D1 Secure | 1.2 |
| 27 | D2 Resilient | 2.1 |
| 28 | D3 High-Performing | 3.2 |
| 29 | D1 Secure | 1.3 |
| 30 | D2 Resilient | 2.2 |
| 31 | D4 Cost-Optimized | 4.2 |
| 32 | D1 Secure | 1.2 |
| 33 | D2 Resilient | 2.1 |
| 34 | D3 High-Performing | 3.1 |
| 35 | D1 Secure | 1.1 |
| 36 | D4 Cost-Optimized | 4.4 |
| 37 | D2 Resilient | 2.2 |
| 38 | D1 Secure | 1.2 |
| 39 | D3 High-Performing | 3.3 |
| 40 | D4 Cost-Optimized | 4.3 |
| 41 | D2 Resilient | 2.1 |
| 42 | D1 Secure | 1.3 |
| 43 | D3 High-Performing | 3.2 |
| 44 | D1 Secure | 1.2 |
| 45 | D2 Resilient | 2.2 |
| 46 | D4 Cost-Optimized | 4.1 |
| 47 | D1 Secure | 1.1 |
| 48 | D3 High-Performing | 3.4 |
| 49 | D2 Resilient | 2.1 |
| 50 | D1 Secure | 1.3 |
| 51 | D4 Cost-Optimized | 4.2 |
| 52 | D3 High-Performing | 3.5 |
| 53 | D2 Resilient | 2.2 |
| 54 | D2 Resilient | 2.2 |
| 55 | D4 Cost-Optimized | 4.3 |
| 56 | D3 High-Performing | 3.1 |
| 57 | D1 Secure | 1.1 |
| 58 | D2 Resilient | 2.1 |
| 59 | D3 High-Performing | 3.2 |
| 60 | D1 Secure | 1.3 |
| 61 | D4 Cost-Optimized | 4.4 |
| 62 | D2 Resilient | 2.2 |
| 63 | D3 High-Performing | 3.4 |
| 64 | D1 Secure | 1.2 |
| 65 | D4 Cost-Optimized | 4.1 |
