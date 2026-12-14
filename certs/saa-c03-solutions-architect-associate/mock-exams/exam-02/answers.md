# Mock Exam 02: Answers

SAA-C03 · Mock Exam 02 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** A NAT gateway lets instances in private subnets start outbound IPv4 connections to the internet while blocking connections started from the internet. It is managed by AWS and redundant within its AZ. One per AZ, with each private subnet routing to its own AZ's NAT gateway, keeps egress working if another AZ fails. AWS now also offers a regional NAT gateway that spans AZs automatically, which would meet the same goal.

**Why not the others:**
- A: Public IPs plus an internet gateway route make the instances reachable from the internet (subject to security groups), which breaks the "no inbound" rule and the private subnet design.
- C: An egress-only internet gateway works only for IPv6 traffic. These instances are IPv4-only.
- D: Gateway endpoints exist only for S3 and DynamoDB and cannot reach third-party repositories on the internet.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html

---

### Q2
**Answer:** D

**Why D:** FSx for NetApp ONTAP serves the same volumes over both SMB and NFS (multiprotocol). It provides user-browsable snapshots, deduplication, compression, and compaction to cut storage cost, and offers Multi-AZ file systems.

**Why not the others:**
- A: EFS is NFS-only, so Windows workstations cannot use SMB, and it does not offer deduplication.
- B: FSx for Windows File Server supports SMB (and has deduplication), but Linux nodes cannot mount it over NFS.
- C: FSx for Lustre is an HPC file system for Linux clients with no SMB access and no Multi-AZ deployment.

**Ref:** https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/what-is-fsx-ontap.html

---

### Q3
**Answer:** A

**Why A:** S3 can send events to EventBridge, and an EventBridge rule can run an ECS task on Fargate directly. Fargate has no run-time limit, so a 45- to 90-minute conversion completes, and billing is per task for the seconds it runs. There is no cost when no episodes arrive.

**Why not the others:**
- B: The maximum Lambda timeout (15 minutes, raised to 30 minutes in Nov 2026) is shorter than the 45- to 90-minute conversion, whichever limit applies.
- C: Express workflows run for at most 5 minutes, and the work still has to run on some compute.
- D: An always-on EC2 instance pays for idle time and is not serverless.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.html

---

### Q4
**Answer:** C

**Why C:** A permissions boundary sets the maximum permissions that an identity-based policy can grant to a role. Allowing iam:CreateRole only when iam:PermissionsBoundary equals the approved boundary ARN forces every new role to carry the boundary, so a developer cannot create a role more powerful than the boundary. Developers should also be denied the ability to edit or remove the boundary.

**Why not the others:**
- A: A weekly review is detective. Over-privileged roles could be used before anyone notices.
- B: Denying iam:CreateRole blocks self-service completely, which is the opposite of the goal.
- D: IAMFullAccess lets developers grant themselves any permission. CloudTrail records escalation but does not prevent it.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html

---

### Q5
**Answer:** B

**Why B:** The 8 always-on instances suit a 1- or 3-year Savings Plan discount. The 4-hour evening peak is short, and the stateless app tolerates interruptions, so Spot (up to about 90% off) across several instance types is the cheapest way to add the other 22 instances. A mixed instances policy manages both in one Auto Scaling group.

**Why not the others:**
- A: Reserving 30 instances pays for 22 of them around the clock even though they are needed only about 4 hours a day.
- C: Running everything on Spot puts the baseline at risk of interruption, and a single instance type increases the chance that Spot capacity is unavailable.
- D: On-Demand for everything misses the discounts for the predictable baseline and the flexible peak.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups.html

---

### Q6
**Answer:** D

**Why D:** A Multi-AZ DB cluster deployment has a writer and two readable standby instances in three AZs. Failover is typically under 35 seconds, and the standbys serve read traffic through the reader endpoint, so standby capacity is not idle.

**Why not the others:**
- A: Promoting a cross-Region read replica is manual and slow, and it breaks replication. It is for DR, not fast in-Region failover.
- B: Instance size does not significantly change failover time for a Multi-AZ DB instance, whose standby cannot serve reads.
- C: Read replicas in the same AZ do not survive an AZ failure and need manual promotion.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html

---

### Q7
**Answer:** A

**Why A:** With a customer managed key, the company owns the key policy, can disable or schedule deletion of the key at any time (which makes the table's data inaccessible), and every use of the key is logged in CloudTrail. It is a table setting with no code changes.

**Why not the others:**
- B: AWS owned keys are not visible in the account. Their use is not logged in your CloudTrail, and you cannot control or disable them.
- C: You cannot edit the key policy of an AWS managed key or disable it.
- D: Client-side encryption adds code and key handling, and Parameter Store is not a key management service. It is the most effort, not the least.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/EncryptionAtRest.html

---

### Q8
**Answer:** C

**Why C:** Interface endpoints for S3 (PrivateLink) have private IP addresses in the VPC, which on-premises hosts can reach over the Direct Connect private VIF. The servers use the endpoint-specific DNS names (or a Route 53 Resolver inbound endpoint), so S3 traffic stays on private addresses.

**Why not the others:**
- A: Gateway endpoints are route table targets inside the VPC and cannot be reached from on premises over DX or VPN.
- B: A public VIF reaches S3 over Direct Connect, not the internet, but it uses public IP addresses, which breaks the policy.
- D: Transfer Acceleration uses public edge endpoints over the internet.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/privatelink-interface-endpoints.html

---

### Q9
**Answer:** B

**Why B:** API Gateway WebSocket APIs keep persistent two-way connections and can push messages to clients through the @connections callback API. Lambda handles the connect, disconnect, and bid routes, and DynamoDB stores which connection IDs belong to each auction. Everything scales automatically with no servers.

**Why not the others:**
- A: Polling every second from every browser multiplies requests and cost and is not true server push.
- C: EC2 instances holding long-polling connections are servers to manage and scale.
- D: SNS mobile push targets mobile platforms such as APNs and FCM. It does not provide a browser channel for live bidding.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api.html

---

### Q10
**Answer:** D

**Why D:** For steady, predictable traffic, provisioned capacity costs less per request than on-demand. Auto scaling follows the gentle daily curve, and reserved capacity (a 1- or 3-year commitment) discounts the steady baseline further.

**Why not the others:**
- A: DAX caches reads, but this workload's cost is writes, and DAX adds node cost.
- B: Provisioning 8,000 WCUs all the time pays for about twice the capacity used.
- C: Standard-IA lowers storage cost but raises read and write request cost, so it suits tables where storage dominates, not throughput-heavy tables.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/capacity-mode.html

---

### Q11
**Answer:** A, D

**Why A, D:** Cross-account SNS-to-Lambda needs both sides. The function's resource-based policy must let SNS invoke it, scoped to the topic ARN. The topic's access policy must allow account A to subscribe, and account A then creates the Lambda subscription.

**Why not the others:**
- B: SNS pushes to subscribers. Lambda does not poll SNS topics, so no role is needed for that.
- C: SNS does not use IAM user access keys to invoke subscribers, and long-term keys break best practice.
- E: SNS-to-Lambda invocation does not use VPC networking, so peering is irrelevant.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/with-sns.html

---

### Q12
**Answer:** C

**Why C:** Kinesis Video Streams ingests video from many devices, stores it durably with configurable retention, supports on-demand playback (HLS/DASH), and integrates with Rekognition Video for analysis.

**Why not the others:**
- A: Kinesis Data Streams carries discrete data records, not media streams, and has no video playback or Rekognition Video integration.
- B: Firehose delivers records to destinations in batches. It does not handle video streams or playback.
- D: MSK is a managed Kafka service for event streams and would need custom video handling and playback.

**Ref:** https://docs.aws.amazon.com/kinesisvideostreams/latest/dg/what-is-kinesis-video.html

---

### Q13
**Answer:** A

**Why A:** Service quotas are set per account and per Region. The DR Region must have quotas raised to production scale in advance (for example, the On-Demand Standard instances vCPU quota), and CloudWatch alarms on quota usage warn before limits are hit. This is a known warm standby failure mode.

**Why not the others:**
- B: Larger instances use the same vCPU quota. A vCPU limit caps total vCPUs, not instance count.
- C: Quotas are not inherited from another Region. Raising us-east-1 does nothing for us-west-2.
- D: Reserved Instances give a billing discount (and capacity only when zonal). They do not lift the vCPU quota.

**Ref:** https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html

---

### Q14
**Answer:** B, E

**Why B, E:** A Cognito user pool handles sign-up and sign-in with email or federated social providers and supports MFA. An ALB listener rule with an authenticate-cognito action makes the load balancer authenticate users before forwarding, so unauthenticated requests never reach the instances and the app needs little auth code.

**Why not the others:**
- A: IAM users are for AWS access by your workforce, not for thousands of public donors.
- C: Identity pools exchange tokens for AWS credentials. They do not put a login step in front of an ALB.
- D: Lambda authorizers belong to API Gateway and cannot sit in front of an ALB.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/listener-authenticate-users.html

---

### Q15
**Answer:** C

**Why C:** Glacier Flexible Retrieval is much cheaper than IA classes and supports expedited (minutes) and standard (3-5 hours) retrievals for the few quarterly audit requests. After a year, Deep Archive is the cheapest class, and its standard (within 12 hours) or bulk (within 48 hours) retrieval meets the 48-hour need. Expiring at 2,555 days (7 years) deletes records on time.

**Why not the others:**
- A: Standard-IA and Glacier Instant Retrieval give millisecond access that is not needed, at higher storage cost.
- B: Intelligent-Tiering never deletes objects (no expiration) and, without opt-in archive tiers, costs more than Glacier classes for known-cold data.
- D: Deep Archive at 30 days cannot meet "within a few hours" in the first year, because its fastest retrieval takes up to 12 hours.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html

---

### Q16
**Answer:** D

**Why D:** SQS FIFO queues keep strict order within a message group and give exactly-once processing within the deduplication window. Using the account ID as the group ID orders each account's instructions while different accounts run in parallel. 300 messages per second is well within FIFO throughput.

**Why not the others:**
- A: Standard queues give best-effort ordering and at-least-once delivery, so duplicates and reordering can occur.
- B: SNS standard topics do not guarantee order or deduplication.
- C: Kinesis keeps order per shard, but at-least-once processing means duplicates after retries, so it is not exactly-once.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fifo-queues.html

---

### Q17
**Answer:** B

**Why B:** Neptune is a managed graph database. Multi-hop relationship traversal (customer to device to customer to card) is what graph queries in Gremlin, openCypher, or SPARQL do in milliseconds, which makes it a natural fit for fraud-ring detection.

**Why not the others:**
- A: DynamoDB can look up one key at a time, but multi-hop traversals need many round trips and application-side joins.
- C: Redshift is for analytical scans, not low-latency traversals during authorization.
- D: DocumentDB stores JSON documents. Relationship traversal across hops is inefficient.

**Ref:** https://docs.aws.amazon.com/neptune/latest/userguide/intro.html

---

### Q18
**Answer:** A

**Why A:** An AWS Backup plan with a monthly rule and a 7-year retention keeps RDS snapshots that restore as a database, with no scripts. AWS Backup also adds central monitoring and optional Vault Lock for compliance.

**Why not the others:**
- B: RDS automated backup retention is capped at 35 days.
- C: A read replica copies current data, including deletions and corruption. It is not a point-in-time backup, and running it for 7 years is costly.
- D: Snapshot export to S3 in Parquet is for analytics. It cannot be restored as an RDS database.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/creating-a-backup-plan.html

---

### Q19
**Answer:** C

**Why C:** VPC peering has no per-GB data processing charge; only standard data transfer applies (free within the same AZ, normal inter-AZ rates otherwise). Transit Gateway charges per GB processed. Routes for the peer's exact CIDR are more specific than the transit gateway route, so the heavy flow uses peering while everything else stays on the transit gateway.

**Why not the others:**
- A: VPN connections between VPCs add hourly and data transfer charges, limit bandwidth per tunnel, and are harder to run.
- B: Interface endpoints charge per GB processed and expose specific services, not general VPC-to-VPC traffic.
- D: ECMP spreads VPN traffic across tunnels. It does not change transit gateway processing charges.

**Ref:** https://docs.aws.amazon.com/vpc/latest/peering/what-is-vpc-peering.html

---

### Q20
**Answer:** A, C

**Why A, C:** Immutable infrastructure stops drift: configuration lives in CloudFormation templates and AMIs, and changes are rolled out by replacing instances, not by editing them by hand. The AWS Config rule restricted-ssh flags security groups that allow 0.0.0.0/0 on port 22, and automatic remediation with a Systems Manager Automation runbook removes the rule without anyone acting.

**Why not the others:**
- B: More SSH access encourages the manual changes that cause drift.
- D: A weekly review is slow and manual and does not undo anything.
- E: CloudTrail Insights detects unusual API call volumes. It does not remediate security group changes.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/remediation.html

---

### Q21
**Answer:** D

**Why D:** An explicit deny with no deny in any IAM policy and no boundary points to an organization-level policy. A common SCP denies all actions outside approved Regions using aws:RequestedRegion. SCPs limit even administrators in member accounts.

**Why not the others:**
- A: AdministratorAccess allows all actions in all Regions, and an implicit deny is reported differently from an explicit deny.
- B: Exceeding a service quota produces a limit error, not an explicit authorization deny.
- C: eu-west-3 (Paris) is enabled by default, not opt-in. A disabled Region also gives a different error from an explicit deny.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples_general.html

---

### Q22
**Answer:** B

**Why B:** Backlog per task (visible messages divided by running tasks) measures how far behind the workers are. Each task completes about 6 jobs in 2 minutes (120 s / 20 s), so a target of about 6 keeps the wait under 2 minutes. Target tracking adds tasks when the backlog grows, whatever the CPU.

**Why not the others:**
- A: CPU stays low because the workers wait on APIs, so a CPU target never triggers scale-out.
- C: A schedule cannot react to bursts outside expected hours or to quiet periods.
- D: Fargate Spot lowers cost per task but does not decide how many tasks to run.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-using-sqs-queue.html

---

### Q23
**Answer:** C

**Why C:** Distributed Map reads items straight from S3 (an object listing, an inventory manifest, or a file) and runs up to 10,000 parallel child workflow executions. It tracks success and failure per item, sets tolerated failure thresholds, and writes results to S3. It is built for millions of objects.

**Why not the others:**
- A: A single Lambda loop runs into the function's timeout and processes items one after another.
- B: An inline Map state supports far lower concurrency (up to 40), and a Standard workflow's execution history and payload limits cannot hold 5 million items.
- D: A cron job on one instance adds copying cost, has no parallelism, and does no per-item tracking.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/state-map-distributed.html

---

### Q24
**Answer:** A

**Why A:** A gateway endpoint policy controls which S3 resources can be reached through the endpoint. Allowing only the company's bucket ARNs (or using aws:ResourceAccount or aws:ResourceOrgID) blocks copies to other accounts' buckets from these private subnets. It is a single policy change.

**Why not the others:**
- B: S3 shares IP ranges across all customers, so IP rules cannot tell your buckets from other accounts' buckets, and NACLs have rule limits.
- C: GuardDuty may detect suspicious activity after it happens, but it does not prevent the copy.
- D: A NAT gateway removes the control point, and security groups cannot filter by bucket.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html

---

### Q25
**Answer:** D

**Why D:** gp3 costs about 20% less per GiB than gp2 and includes 3,000 IOPS and 125 MiB/s at any size, which meets the need. Elastic Volumes changes the volume type in place while it stays attached and in use.

**Why not the others:**
- A: sc1 is cold HDD storage with very low IOPS, which is not suitable for a 3,000 IOPS workload. Its minimum size is also 125 GiB.
- B: io2 costs more per GiB and charges for provisioned IOPS, and recreating volumes needs downtime.
- C: EBS volumes cannot be made smaller in place, and a smaller gp2 volume would also get lower baseline IOPS.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html

---

### Q26
**Answer:** B

**Why B:** An ALB evaluates layer 7 listener rules, including host-header conditions, so one load balancer can send flights, hotels, and cars subdomains to separate target groups. A single certificate (wildcard or SAN) or multiple certificates via SNI covers all subdomains.

**Why not the others:**
- A: An NLB works at layer 4 and cannot read host headers. Separate ports would change the public URLs.
- C: A Gateway Load Balancer is for inline security appliances, not for routing application requests.
- D: Three ALBs multiply cost, and weighted records split traffic by percentage, not by subdomain.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/rule-condition-types.html

---

### Q27
**Answer:** C

**Why C:** S3 Replication Time Control is backed by an SLA to replicate 99.99% of new objects within 15 minutes, and it turns on replication metrics and event notifications for objects that are late or miss the threshold.

**Why not the others:**
- A: CRR without RTC replicates most objects within minutes, but there is no SLA and no replication-time metrics by default.
- B: Batch Operations jobs are for one-off or backfill copies. Running one every 15 minutes is complex and has no SLA.
- D: An hourly DataSync schedule cannot meet 15 minutes.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html

---

### Q28
**Answer:** B, D

**Why B, D:** A bucket policy that denies requests where aws:SecureTransport is false rejects every HTTP (non-TLS) request to S3. For RDS for PostgreSQL, setting rds.force_ssl to 1 makes the database refuse non-SSL connections.

**Why not the others:**
- A: SSE-KMS encrypts data at rest, not in transit.
- C: Macie finds sensitive data. It does not enforce TLS.
- E: Object Lock prevents deletes and overwrites and has nothing to do with transport encryption.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/PostgreSQL.Concepts.General.SSL.html

---

### Q29
**Answer:** A

**Why A:** Compute Optimizer analyzes CloudWatch metrics with machine learning and recommends right-sizing for EC2 instances, Auto Scaling groups, EBS volumes, Lambda memory, and more. Opting in at the organization level covers all member accounts from one place.

**Why not the others:**
- B: RI recommendations tell you what to buy based on current usage, not whether resources are oversized, and do not cover EBS or Lambda memory.
- C: Budgets alert on spend thresholds but give no right-sizing advice.
- D: Building dashboards and analyzing them by hand across 50 accounts is a lot of work.

**Ref:** https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html

---

### Q30
**Answer:** D

**Why D:** EKS runs upstream-conformant Kubernetes with a managed control plane on AWS. EKS Anywhere runs the same EKS distribution on the operator's own hardware, so kubectl, Helm, and manifests work the same in both places, and data-resident services stay on premises.

**Why not the others:**
- A: ECS and ECS Anywhere use the ECS orchestrator, not Kubernetes, so the existing tooling would have to be replaced.
- B: Elastic Beanstalk is not Kubernetes and gives no consistent model with the on-premises clusters.
- C: Re-architecting dozens of microservices into Lambda is a large change and breaks the shared tooling.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/what-is-eks.html

---

### Q31
**Answer:** B

**Why B:** IAM Identity Center can use an external SAML 2.0 IdP as its identity source. SCIM automatic provisioning syncs users and groups, including removals, from the IdP. Permission sets assigned to groups give access across all 15 accounts with nothing to change in AWS when people join or leave.

**Why not the others:**
- A: Nightly scripts creating IAM users mean long-term credentials, delays, and custom code.
- C: Per-account SAML providers work for federation, but they must be maintained in 15 accounts, and group-to-role mapping is managed separately in each.
- D: Simple AD is a standalone Samba-based directory and does not sync with a SAML IdP.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html

---

### Q32
**Answer:** A

**Why A:** A Glue crawler detects schema changes and updates the Data Catalog. A serverless Glue ETL (Spark) job converts the CSV files to partitioned, compressed Parquet, so Athena reads only the columns and partitions it needs, which cuts scan cost and time.

**Why not the others:**
- B: A long-running EMR cluster is not serverless and costs money while idle.
- C: Athena queries data in S3 through the catalog. It does not run queries against RDS without federated connectors, and RDS adds a database to manage.
- D: Gzip reduces bytes scanned, but files stay row-based. Athena still reads every column, and the catalog is not updated.

**Ref:** https://docs.aws.amazon.com/glue/latest/dg/add-crawler.html

---

### Q33
**Answer:** C

**Why C:** GuardDuty analyzes CloudTrail, VPC Flow Logs, DNS logs, and S3 data events without agents. Its finding types include cryptocurrency mining (for example, CryptoCurrency:EC2/BitcoinTool), credential exfiltration and anomalous API behavior, and S3 protection. A delegated administrator with auto-enable covers every current and new account and collects findings centrally.

**Why not the others:**
- A: Host agents add deployment and maintenance work on every instance, and they miss API-level and S3 threats.
- B: AWS Config checks resource configuration compliance. It does not detect active threats.
- D: Inspector finds software vulnerabilities and network exposure, not malicious activity in progress.

**Ref:** https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_organizations.html

---

### Q34
**Answer:** D

**Why D:** Redshift is a columnar, massively parallel warehouse built for complex aggregations. Redshift Serverless scales capacity automatically and bills only for compute while queries run (RPU-hours) plus storage, which fits a few irregular hours a week with no clusters to manage.

**Why not the others:**
- A: A bigger row-store instance helps a little, but it runs and costs money all day and is not built for analytics.
- B: A provisioned cluster running all the time charges for idle hours and needs cluster management.
- C: Three read replicas triple the instance cost and still run analytical queries on a row store.

**Ref:** https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-serverless.html

---

### Q35
**Answer:** C, E

**Why C, E:** Static stability means having enough capacity before a failure. With 50% extra capacity spread over three AZs, the remaining two AZs can carry peak load at once, with no wait for scale-out. RDS Multi-AZ fails over to the synchronous standby automatically, with no manual database action.

**Why not the others:**
- A: A single AZ is itself a single point of failure.
- B: Replacement instances take minutes to launch and warm up, so capacity drops during that time, and in a large AZ event launches can be constrained.
- D: A cluster placement group packs instances into one AZ, which makes AZ failure worse.

**Ref:** https://aws.amazon.com/builders-library/static-stability-using-availability-zones/

---

### Q36
**Answer:** B

**Why B:** S3 supports at least 3,500 PUT/COPY/POST/DELETE requests per second per partitioned prefix. Spreading keys over more prefixes lets S3 scale request capacity in parallel, so 10,000 PUTs per second no longer throttle one prefix.

**Why not the others:**
- A: Transfer Acceleration speeds up long-distance transfers. It does not raise per-prefix request rates.
- C: Multipart upload helps large objects but increases the number of requests.
- D: S3 Express One Zone supports very high request rates, but it stores data in a single AZ, which breaks the multi-AZ requirement.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance.html

---

### Q37
**Answer:** A, D

**Why A, D:** Log file integrity validation creates signed, hash-chained digest files, so the exchange can prove whether any log file was changed or deleted after delivery. Storing logs in a separate log archive account, with a bucket policy that only allows CloudTrail to write and Object Lock retention, keeps administrators of the logged accounts away from the files.

**Why not the others:**
- B: CloudWatch Logs dashboards help analysis but prove nothing about tampering.
- C: GuardDuty detects threats such as disabling logging, but it does not prove log integrity.
- E: A conformance pack checks that CloudTrail is configured well. It does not protect or validate the log files.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html

---

### Q38
**Answer:** C

**Why C:** A cross-Region read replica in eu-central-1 serves read-only queries close to the Frankfurt team, with asynchronous replication lag of seconds. Queries on the replica do not load the primary.

**Why not the others:**
- A: The standby in a Multi-AZ DB instance deployment cannot serve reads, and it is in the same Region anyway.
- B: A cache in us-east-1 does not fix cross-Atlantic latency, and ad hoc analytics queries do not cache well.
- D: A daily restored snapshot is up to 24 hours old, not a few seconds.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.XRgn.html

---

### Q39
**Answer:** A

**Why A:** Data transfer from AWS origins (EC2, ALB, S3) to CloudFront is free, and CloudFront's data transfer out rates to the internet are lower than EC2's, with further volume discounts. Cached installers are served from the edge, so the origin serves each file only once per edge cache. Downloads also get faster.

**Why not the others:**
- B: Global Accelerator charges a data transfer premium on top of standard data transfer out and does not cache.
- C: Transfer Acceleration adds a per-GB charge and is designed mainly for uploads to S3.
- D: More Regions add instances and still pay EC2 data transfer out rates.

**Ref:** https://aws.amazon.com/cloudfront/pricing/

---

### Q40
**Answer:** B

**Why B:** This is the identity side of a data perimeter: it limits which resources your own principals can reach. An SCP applies to every IAM principal in member accounts, administrators included, and an SCP at the root covers new accounts automatically. Denying S3 and KMS actions unless aws:ResourceOrgID matches stops principals from using buckets or keys owned outside the organization. SCPs and aws:ResourceOrgID have both been available since before 2024.

**Why not the others:**
- A: An RCP (November 2024) is the resource side of the perimeter. It limits who can access your organization's resources, not which external resources your principals can reach. It would not stop a developer writing to a bucket in another company's account.
- C: Access Analyzer reports external sharing of your own resources after the fact. It does not prevent your principals from using external resources.
- D: Block Public Access stops public access to your buckets. It does not stop your principals from writing to buckets in other accounts.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-resourceorgid

---

### Q41
**Answer:** D

**Why D:** DAX is an in-memory cache built for DynamoDB that gives microsecond read latency for eventually consistent reads. It is API-compatible, so the app only swaps in the DAX client. Hot items are served from cache, which also prevents hot-partition throttling.

**Why not the others:**
- A: More capacity and strongly consistent reads still give millisecond latency, and strongly consistent reads cost twice as much.
- B: GSIs add new query patterns. They do not speed up reads of the same items.
- C: Global tables add Regions for locality and resilience, not microsecond latency.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html

---

### Q42
**Answer:** A

**Why A:** Location-level resilience requires connections at more than one Direct Connect location. A second 10 Gbps dedicated connection at a different location, on a separate customer router, keeps the full 10 Gbps of dedicated bandwidth when one location fails. This is the AWS "high resiliency" model, and "maximum resiliency" adds separate devices at each location.

**Why not the others:**
- B: A LAG at the same location adds bandwidth and protects against a single link failure, but a location outage still takes down both links.
- C: A VPN over the internet is a valid low-cost backup, but it does not provide 10 Gbps of dedicated bandwidth.
- D: Another VIF on the same physical connection shares its single points of failure.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/resiliency_toolkit.html

---

### Q43
**Answer:** B

**Why B:** Session Manager opens shell sessions through the SSM Agent's outbound connection, so no inbound ports, bastion, or SSH keys are needed. Access is controlled with IAM, VPC interface endpoints let private instances reach Systems Manager without internet access, and session activity can be logged to S3 or CloudWatch Logs.

**Why not the others:**
- A: Public subnets and open SSH increase exposure and keep SSH keys.
- C: EC2 Instance Connect still uses SSH on port 22, and public IPs break the private design (the Instance Connect Endpoint feature exists, but it does not provide this kind of session logging).
- D: Client VPN replaces the bastion, but SSH keys and the open port 22 stay, and there is no built-in command logging.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html

---

### Q44
**Answer:** C

**Why C:** EFS lifecycle management moves files that have not been accessed to the cheaper Infrequent Access and Archive storage classes automatically, and they stay in the same file system namespace, so any file can still be opened (with slightly higher latency and per-GB access charges). It is a policy setting with no scripts.

**Why not the others:**
- A: Deep Archive is cheapest, but files are no longer in the file system, retrieval takes hours, and the scripts need maintenance.
- B: Provisioned throughput changes performance billing, not storage cost.
- D: Self-managed EBS file servers add work, sc1 is single-AZ block storage, and the file system would have to be rebuilt.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/lifecycle-management-efs.html

---

### Q45
**Answer:** D

**Why D:** SnapStart snapshots the initialized execution environment when a version is published and resumes new environments from that snapshot. This cuts Java cold starts from seconds to sub-second with no code rewrite and no extra SnapStart charge for Java.

**Why not the others:**
- A: Provisioned concurrency removes cold starts but bills for pre-initialized environments all the time, which costs more for infrequent traffic.
- B: The timeout limits how long an invocation may run (up to 15 minutes, or 30 minutes since Nov 2026). It has nothing to do with cold-start latency.
- C: A rewrite is what the bank wants to avoid.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html

---

### Q46
**Answer:** A

**Why A:** Kinesis Data Streams orders records per partition key within a shard, so per-vehicle order is preserved. Several applications can read the same stream independently, and enhanced fan-out gives each one dedicated throughput. Retention can be extended up to 365 days, so 7 days of replay is supported.

**Why not the others:**
- B: SQS FIFO messages are deleted when consumed, so three applications cannot each read every message, and there is no 7-day replay.
- C: SNS-to-SQS fan-out gives each application a copy, but standard topics do not guarantee order, and SQS has no replay after deletion.
- D: Firehose delivers batches to storage. It is not a stream that several applications consume in real time.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/enhanced-consumers.html

---

### Q47
**Answer:** B, C

**Why B, C:** Versioning keeps prior versions when objects are overwritten or deleted (a delete adds a delete marker), so any version can be restored. A lifecycle rule that expires noncurrent versions 90 days after they become noncurrent keeps the recovery window and caps the cost of old versions. Legitimate deletions still work.

**Why not the others:**
- A: Compliance-mode Object Lock blocks legitimate deletion of protected versions for 90 days, even by the agency.
- D: SSE-KMS encrypts data at rest. It does not help recover deleted files.
- E: Replicating to an unversioned bucket replicates overwrites, does not replicate deletes by default, doubles storage cost, and does not keep prior versions.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html

---

### Q48
**Answer:** C

**Why C:** The script runs 5 minutes an hour, which fits within Lambda's maximum timeout (15 minutes, or 30 minutes since Nov 2026). EventBridge Scheduler invokes the function hourly, and Lambda bills only for about 2 hours of execution a day, which is almost certainly within or near the free tier. Nothing sits idle.

**Why not the others:**
- A: A t3.nano is cheaper but still billed for all 24 hours, and it may not have enough memory.
- B: A Reserved Instance discounts an instance that is idle 92% of the time.
- D: Spot is cheaper per hour but still billed for idle hours, and an interruption could skip runs.

**Ref:** https://docs.aws.amazon.com/scheduler/latest/UserGuide/what-is-scheduler.html

---

### Q49
**Answer:** D

**Why D:** A VPC can have secondary IPv4 CIDR blocks added without disruption. The 100.64.0.0/10 shared address space avoids clashing with the 10.0.0.0/8 networks it is connected to, and the VPC CNI custom networking feature assigns pod IPs from the new subnets while the nodes keep their existing addresses.

**Why not the others:**
- A: A new VPC and a cluster migration are very disruptive, and a /16 inside 10.0.0.0/8 may overlap the connected networks.
- B: Host networking for all pods causes port conflicts and weakens isolation. It is not a general fix.
- C: Larger nodes host more pods, but every pod still needs a VPC IP address, so the address shortage remains.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/cni-custom-network.html

---

### Q50
**Answer:** A

**Why A:** SCPs apply to the root user of member accounts (not the management account). One SCP at the organization root blocks root user actions in all current and future member accounts, with nothing to configure per account. This has been the standard control for years. Since November 2024, centralized root access management can also remove member root credentials altogether. It complements the SCP, and the SCP answer remains valid.

**Why not the others:**
- B: Storing and rotating 300 root passwords is heavy work, and it does not stop the root user from acting once someone signs in.
- C: Alerts detect root use after it happens. They do not prevent it.
- D: MFA makes sign-in harder, but managing 300 hardware tokens is a lot of work, and it does not block a root user who has signed in.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html

---

### Q51
**Answer:** B

**Why B:** A CloudFront origin group has a primary and a secondary origin. When the primary returns configured error codes (such as 5xx or 403/404) or times out, CloudFront retries the request against the secondary right away, with no DNS change. Cross-Region Replication keeps the second bucket current.

**Why not the others:**
- A: Long TTLs help only for content already cached at an edge. Cache misses still fail, and versioning does not add availability.
- C: CloudFront is a global service, not a regional one, and a DNS failover between distributions depends on DNS changes, which the museum wants to avoid.
- D: Moving to EC2 adds servers, and a single-Region deployment still depends on that Region.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/high_availability_origin_failover.html

---

### Q52
**Answer:** D

**Why D:** Firehose scales automatically to thousands of events per second and delivers to OpenSearch Service with buffering of seconds to minutes. OpenSearch provides full-text keyword search and interactive dashboards on near-real-time data. Both are managed services.

**Why not the others:**
- A: Hourly Athena queries are too slow for a one-minute freshness target and are not interactive keyword search.
- B: RDS full-text indexing at thousands of inserts per second is costly to scale and not built for log search.
- C: DynamoDB scans for keywords read the whole table, which is slow and expensive.

**Ref:** https://docs.aws.amazon.com/opensearch-service/latest/developerguide/integrations-fh.html

---

### Q53
**Answer:** A, E

**Why A, E:** Direct Connect traffic is private but not encrypted by default. MACsec gives layer-2, line-rate encryption on supported dedicated connections (10 Gbps and higher) at supported locations. Running Site-to-Site VPN (IPsec) over DX, for example a private IP VPN over a transit VIF, gives layer-3 encryption.

**Why not the others:**
- B: A LAG adds bandwidth and redundancy, not encryption.
- C: BGP MD5 authenticates the BGP session. It does not encrypt the data.
- D: A Direct Connect gateway handles routing to VPCs in many Regions. It does not encrypt traffic.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html

---

### Q54
**Answer:** C

**Why C:** API Gateway usage plans tie API keys to throttling (a steady-state rate and a burst) and to quotas per day, week, or month. Each partner gets their contracted limit, and over-limit requests are rejected with HTTP 429 before Lambda runs, so they create no backend cost.

**Why not the others:**
- A: Reserved concurrency throttles everyone together and cannot enforce per-partner contracts or monthly counts.
- B: A single rate-based WAF rule applies per IP or aggregation key, not per contract. It has no monthly quota and treats all partners the same.
- D: Caching may reduce some backend calls, but it does not limit partners.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html

---

### Q55
**Answer:** B

**Why B:** Amazon AppFlow is a managed, no-code integration service with a native Salesforce connector. Flows can run on a schedule, filter and map fields, and write to S3 in formats such as Parquet for Athena.

**Why not the others:**
- A: A custom Lambda integration is code the team has no developers to build or maintain.
- C: DataSync copies data between storage systems such as NFS, SMB, HDFS, and object stores. It has no Salesforce source.
- D: Transfer Family receives files over SFTP/FTPS/FTP/AS2, and Salesforce does not push hourly SFTP exports without extra tooling.

**Ref:** https://docs.aws.amazon.com/appflow/latest/userguide/what-is-appflow.html

---

### Q56
**Answer:** A

**Why A:** Amazon Keyspaces is a serverless, Apache Cassandra-compatible database. Existing CQL code and Cassandra drivers keep working, capacity scales automatically (on-demand or provisioned with auto scaling), and there are no nodes to patch or replace.

**Why not the others:**
- B: DynamoDB would mean rewriting every query with a different API.
- C: DocumentDB is MongoDB-compatible, not CQL-compatible.
- D: Aurora is relational (MySQL/PostgreSQL), which means a full data model and code rewrite.

**Ref:** https://docs.aws.amazon.com/keyspaces/latest/devguide/what-is-keyspaces.html

---

### Q57
**Answer:** D

**Why D:** CloudHSM provides dedicated, single-tenant FIPS-validated HSMs in your VPC. The customer creates and manages the HSM users and keys, AWS cannot access the key material, and applications use standard APIs (PKCS#11, JCE, OpenSSL). HSMs in two AZs give high availability.

**Why not the others:**
- A: KMS HSMs are FIPS 140-3 validated, but they are multi-tenant and managed by AWS, and KMS does not offer PKCS#11 user management on the HSM.
- B: Imported key material gives control over where the key was generated, but the key still lives in multi-tenant KMS HSMs.
- C: Secrets Manager stores secrets. It is not an HSM for signing keys.

**Ref:** https://docs.aws.amazon.com/cloudhsm/latest/userguide/introduction.html

---

### Q58
**Answer:** B

**Why B:** The load is repeated reads of slowly changing data, which suits caching. Lazy loading fills the cache on misses, and a TTL bounds staleness. A small ElastiCache cluster takes most reads off RDS for far less than a database instance four times larger.

**Why not the others:**
- A: A four-times-larger instance roughly quadruples database cost and still runs every repeated query.
- C: Multi-AZ adds a standby for availability, roughly doubles cost, and the standby does not serve reads.
- D: Aurora at the same size may perform somewhat better, but it does not remove the repeated query load, so it is not the most cost-effective fix.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html

---

### Q59
**Answer:** C

**Why C:** Attribute-based access control (ABAC) uses tags on principals and resources. One policy that allows actions when aws:ResourceTag/project equals aws:PrincipalTag/project works for every current and future project. New projects only need tags, not new policies.

**Why not the others:**
- A: A group and policy for each project means editing policies every week as projects start.
- B: Listing resource ARNs per researcher needs constant policy changes and runs into policy size limits.
- D: VPCs and security groups control network traffic. They do not control S3 object access or EC2 API permissions.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_attribute-based-access-control.html

---

### Q60
**Answer:** B, D

**Why B, D:** Amazon Transcribe converts speech in call recordings to text, and its Call Analytics feature is built for contact centers. Amazon Comprehend runs natural language processing on the transcript and returns positive, negative, neutral, or mixed sentiment. Neither requires ML expertise.

**Why not the others:**
- A: Polly converts text to speech, which is the opposite direction.
- C: Translate translates text between languages and does not score sentiment.
- E: Textract extracts text from documents and images, not audio.

**Ref:** https://docs.aws.amazon.com/comprehend/latest/dg/how-sentiment.html

---

### Q61
**Answer:** A

**Why A:** Tightly coupled MPI jobs need the lowest latency and highest bandwidth between nodes. A cluster placement group puts instances close together on the network in one AZ, and EFA gives OS-bypass, low-latency networking that MPI libraries use. HPC-optimized instance families are designed for this.

**Why not the others:**
- B: A spread placement group places instances on distinct hardware and, here, across AZs, which increases latency between nodes.
- C: Partition placement groups isolate failure domains for HDFS or Cassandra-style workloads. They do not minimize latency, and memory is not the bottleneck.
- D: Spreading across AZs adds latency, and an NLB is irrelevant to MPI traffic between nodes.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/efa.html

---

### Q62
**Answer:** A, C, E

**Why A, C, E:** S3 and CloudFront serve the static front end with no servers and pay-per-use pricing. API Gateway and Lambda scale from zero to peak automatically and bill per request. DynamoDB on-demand bills per request with no idle capacity. Together they cost almost nothing at night.

**Why not the others:**
- B: EC2 Auto Scaling groups are servers to manage, with a minimum capacity that bills around the clock.
- D: A provisioned Multi-AZ RDS deployment runs two instances all the time, so the bill is never near zero.
- F: An ALB has an hourly charge and needs targets behind it. It adds nothing over API Gateway here.

**Ref:** https://docs.aws.amazon.com/wellarchitected/latest/serverless-applications-lens/welcome.html

---

### Q63
**Answer:** D

**Why D:** Amazon Inspector automatically and continuously scans EC2 instances, ECR container images, and Lambda functions for software vulnerabilities (CVEs) and unintended network reachability, and ranks findings with a contextual risk score.

**Why not the others:**
- A: Macie discovers sensitive data in S3.
- B: GuardDuty detects threats and malicious activity, not unpatched software vulnerabilities.
- C: Trusted Advisor gives best-practice checks at the account level, not continuous vulnerability scanning of software packages.

**Ref:** https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html

---

### Q64
**Answer:** A

**Why A:** 60 TB over about 0.7 Gbps of free bandwidth takes roughly 8 days, well within three weeks. DataSync automates NFS-to-S3 transfer with in-transit encryption, integrity checks, scheduling, and bandwidth throttling, and you pay only a per-GB fee.

**Why not the others:**
- B: Snowball Edge would also work for an offline transfer, but it costs more and adds shipping time when the network can do the job. It has also been closed to new customers since November 2025.
- C: A new 10 Gbps Direct Connect link takes weeks to provision and costs far more for a one-time 60 TB move.
- D: CLI copies with Transfer Acceleration have no built-in verification or incremental scheduling, and acceleration adds a per-GB charge with little benefit near the Region.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html

---

### Q65
**Answer:** C

**Why C:** NVMe instance store on storage-optimized instances is physically attached to the host and gives the highest random IOPS and lowest latency, at no extra cost beyond the instance. The scratch data can be regenerated, so its ephemeral nature is acceptable.

**Why not the others:**
- A: io2 is durable network-attached storage with a higher per-GB and per-IOPS cost. Its durability is wasted on scratch data, and its latency is higher than local NVMe.
- B: EFS is network file storage with higher latency, meant for shared access, not the fastest local scratch.
- D: S3 Express One Zone offers low-latency object storage, but it is not a local block device and cannot match local NVMe for random I/O scratch.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html

---

## Domain and task map

| Q | Domain | Task |
|---|--------|------|
| 1 | D1 Secure | 1.2 |
| 2 | D3 High-Performing | 3.1 |
| 3 | D2 Resilient | 2.1 |
| 4 | D1 Secure | 1.1 |
| 5 | D4 Cost-Optimized | 4.2 |
| 6 | D2 Resilient | 2.2 |
| 7 | D1 Secure | 1.3 |
| 8 | D3 High-Performing | 3.4 |
| 9 | D2 Resilient | 2.1 |
| 10 | D4 Cost-Optimized | 4.3 |
| 11 | D1 Secure | 1.1 |
| 12 | D3 High-Performing | 3.5 |
| 13 | D2 Resilient | 2.2 |
| 14 | D1 Secure | 1.2 |
| 15 | D4 Cost-Optimized | 4.1 |
| 16 | D2 Resilient | 2.1 |
| 17 | D3 High-Performing | 3.3 |
| 18 | D1 Secure | 1.3 |
| 19 | D4 Cost-Optimized | 4.4 |
| 20 | D2 Resilient | 2.2 |
| 21 | D1 Secure | 1.1 |
| 22 | D3 High-Performing | 3.2 |
| 23 | D2 Resilient | 2.1 |
| 24 | D1 Secure | 1.2 |
| 25 | D4 Cost-Optimized | 4.1 |
| 26 | D3 High-Performing | 3.4 |
| 27 | D2 Resilient | 2.2 |
| 28 | D1 Secure | 1.3 |
| 29 | D4 Cost-Optimized | 4.2 |
| 30 | D2 Resilient | 2.1 |
| 31 | D1 Secure | 1.1 |
| 32 | D3 High-Performing | 3.5 |
| 33 | D1 Secure | 1.2 |
| 34 | D4 Cost-Optimized | 4.3 |
| 35 | D2 Resilient | 2.2 |
| 36 | D3 High-Performing | 3.1 |
| 37 | D1 Secure | 1.3 |
| 38 | D2 Resilient | 2.1 |
| 39 | D4 Cost-Optimized | 4.4 |
| 40 | D1 Secure | 1.1 |
| 41 | D3 High-Performing | 3.3 |
| 42 | D2 Resilient | 2.2 |
| 43 | D1 Secure | 1.2 |
| 44 | D4 Cost-Optimized | 4.1 |
| 45 | D3 High-Performing | 3.2 |
| 46 | D2 Resilient | 2.1 |
| 47 | D1 Secure | 1.3 |
| 48 | D4 Cost-Optimized | 4.2 |
| 49 | D3 High-Performing | 3.4 |
| 50 | D1 Secure | 1.1 |
| 51 | D2 Resilient | 2.2 |
| 52 | D3 High-Performing | 3.5 |
| 53 | D1 Secure | 1.2 |
| 54 | D4 Cost-Optimized | 4.4 |
| 55 | D2 Resilient | 2.1 |
| 56 | D3 High-Performing | 3.3 |
| 57 | D1 Secure | 1.3 |
| 58 | D4 Cost-Optimized | 4.3 |
| 59 | D1 Secure | 1.1 |
| 60 | D2 Resilient | 2.2 |
| 61 | D3 High-Performing | 3.2 |
| 62 | D2 Resilient | 2.1 |
| 63 | D1 Secure | 1.2 |
| 64 | D4 Cost-Optimized | 4.1 |
| 65 | D3 High-Performing | 3.1 |

Totals: D1 Secure 20 · D2 Resilient 17 · D3 High-Performing 15 · D4 Cost-Optimized 13.
