# Mock Exam 01: Answers

SAA-C03 · Mock Exam 01 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** An SQS standard queue absorbs the 50x burst durably, so orders are kept until a worker is free, and the backend pulls work at its own pace. Scaling the Auto Scaling group on backlog per instance (visible messages divided by running instances) adds workers in proportion to the queue. Set the visibility timeout above the 2-minute processing time so in-flight orders are not handed to a second worker.

**Why not the others:**
- A: SNS pushes to subscribers and does not hold messages for slow consumers. When the HTTPS endpoints are overloaded, delivery retries run out and orders can still be lost. CPU is also a poor signal for queue-driven work.
- B: Kinesis ties consumers to shards, so scaling means resharding. Ordering is not needed here, which makes Kinesis more complex than necessary.
- D: Vertical scaling keeps a single point of failure and has a hard ceiling. A load balancer does not buffer requests, so a 50x spike still overwhelms it.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-using-sqs-queue.html

---

### Q2
**Answer:** B

**Why B:** SCPs set the maximum permissions for every principal in member accounts, including the root user, so a deny in an SCP cannot be overridden locally. An aws:PrincipalArn condition exempts the SecOpsAdmin role. Attaching the SCP to the OUs covers current and future accounts.

**Why not the others:**
- A: Permissions boundaries do not apply to the root user, and someone with IAM admin rights can remove them.
- C: An organization trail protects only that trail. It does not stop accounts from leaving the organization or from changing other trails, and log file validation only detects tampering with log files.
- D: AWS Config is detective. It re-enables a trail after the fact, does not cover LeaveOrganization, and leaves a gap in logging.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html

---

### Q3
**Answer:** D

**Why D:** Valkey (and Redis OSS) sorted sets keep members ordered by score. ZADD/ZINCRBY update scores, and ZREVRANGE/ZREVRANK return the top N or a player's rank in microseconds to sub-milliseconds. Because the data can be rebuilt, an in-memory store is acceptable.

**Why not the others:**
- A: A constant GSI partition key funnels millions of writes per minute into a single partition, which throttles, and DynamoDB latency is single-digit milliseconds, not sub-millisecond.
- B: ORDER BY on a constantly changing score column cannot deliver sub-millisecond ranks at this write rate, and replica lag makes the ranks stale.
- C: DAX caches items and query results, but scores change constantly, so cached results go stale or miss. The hot-partition problem in the base design remains.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html

---

### Q4
**Answer:** A

**Why A:** S3 Intelligent-Tiering moves each object between access tiers automatically based on its own access history, with no retrieval fees. Clips that are never viewed drop to the cheaper Infrequent Access and Archive Instant Access tiers, and viral clips move back to Frequent Access, all with millisecond access. That matches "unpredictable" access with no analysis work.

**Why not the others:**
- B: Standard-IA charges per-GB retrieval fees. A clip that goes viral and is fetched thousands of times a day becomes expensive.
- C: Glacier Instant Retrieval has even higher retrieval fees, so it suits data accessed about once a quarter, not data that can become hot.
- D: One Zone-IA stores data in a single AZ, which lowers resilience, and still charges retrieval fees.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering.html

---

### Q5
**Answer:** C

**Why C:** AWS WAF attaches directly to an ALB. The AWS managed SQL database rule group blocks common SQL injection patterns without writing rules, and a rate-based rule blocks any IP that goes over a request threshold, even when the IPs change. Both are managed with little effort.

**Why not the others:**
- A: Shield Advanced targets DDoS, and the SRT helps during DDoS events. WAF is still needed for SQL injection, and Shield Advanced is far more expensive than needed here.
- B: NACLs have a small rule limit and need manual updates for changing IPs. GuardDuty detects threats but does not block HTTP requests or inspect query strings for SQLi.
- D: Network Firewall can inspect traffic, but it is a VPC-level firewall that needs routing changes and custom Suricata rules, which is more work than managed WAF rules.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups.html

---

### Q6
**Answer:** B, E

**Why B, E:** Moving MySQL to RDS Multi-AZ gives a synchronous standby in another AZ with automatic failover, using the same MySQL engine (only the connection string changes). Because sessions are in the database, the web tier is stateless. An AMI in a multi-AZ Auto Scaling group behind an ALB removes the web tier's single point of failure.

**Why not the others:**
- A: Rewriting the app for Lambda is a large code change.
- C: A read replica in the same AZ does not survive an AZ failure, and promoting it is a manual step.
- D: Auto recovery restarts the same instance on new hardware in the same AZ. It is still a single instance and does not cover an AZ outage.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZSingleStandby.html

---

### Q7
**Answer:** D

**Why D:** Amazon Data Firehose is fully managed, scales automatically, and buffers records for seconds to minutes. Record format conversion uses a Glue Data Catalog schema to write Parquet, and custom S3 prefixes (or dynamic partitioning) give date partitions that Athena can prune. There is no infrastructure to run.

**Why not the others:**
- A: EC2 consumers add operational work, and CSV is slower and costlier to query in Athena than Parquet.
- B: One S3 object per event creates billions of tiny JSON files, which hurts Athena performance and cost, and the data is not Parquet.
- C: A daily Glue job does not make data available within minutes.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/record-format-conversion.html

---

### Q8
**Answer:** A

**Why A:** In compliance mode, no user can overwrite or delete a protected object version until its retention date, and that includes the root user. The retention mode cannot be changed and the period cannot be shortened. A default retention of 7 years on the bucket applies to every new object.

**Why not the others:**
- B: In governance mode, users with s3:BypassGovernanceRetention, and the root user, can delete objects or shorten retention.
- C: MFA delete adds a step but does not prevent deletion by the root user, who holds the MFA device and can delete versions.
- D: An administrator or the root user can edit or remove a bucket policy, so it is not immutable.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

---

### Q9
**Answer:** B

**Why B:** The jobs are interruptible and checkpointed, which makes them a good fit for Spot pricing (up to about 90% off On-Demand). AWS Batch manages the queue, provisioning, and retries. Several instance types with price-capacity-optimized allocation lower the chance of interruption, and Batch scales to zero after the nightly run.

**Why not the others:**
- A: Reserved Instances bill for 24 hours a day, but the fleet runs about 4 hours, so most of the commitment is wasted.
- C: A Savings Plan commits to hourly spend around the clock. It is wasted for a 4-hour nightly job and gives a smaller discount than Spot.
- D: Dedicated Hosts are the most expensive option and are needed only for licensing or compliance, which is not a requirement here.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/compute_environments.html

---

### Q10
**Answer:** D

**Why D:** Step Functions Standard workflows can run for up to one year, have built-in Retry/Catch, show each execution in a visual graph, and integrate with Textract directly through AWS SDK integrations. The .waitForTaskToken pattern pauses the execution until the adjuster's approval calls SendTaskSuccess.

**Why not the others:**
- A: Express workflows run for at most 5 minutes, so they cannot wait up to 5 days.
- B: Chaining Lambda functions through queues needs custom state tracking, retry, and visibility code, which is the opposite of least custom code.
- C: EventBridge chaining gives no central workflow state, visual progress, or built-in wait for human approval.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html

---

### Q11
**Answer:** A, C

**Why A, C:** IAM Identity Center gives workforce SSO across all accounts in the organization from one place, with permission sets that it provisions as roles in each account. AD Connector proxies authentication to the on-premises AD, so staff use their existing credentials and AD groups can be assigned to permission sets. Both console and CLI (short-term credentials) access are supported.

**Why not the others:**
- B: IAM users in 40 accounts create long-term credentials and a lot of administration, and do not reuse AD passwords.
- D: Cognito user pools are for customer-facing applications, not workforce access to the AWS console.
- E: Per-account SAML providers and roles work, but they must be maintained in all 40 accounts, which is more overhead than Identity Center.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-ad.html

---

### Q12
**Answer:** C

**Why C:** FSx for Lustre is a POSIX parallel file system built for HPC, with sub-millisecond latency and aggregate throughput that scales to hundreds of GB/s. A data repository association lazy-loads objects from S3 and exports results back to S3.

**Why not the others:**
- A: EFS is a shared POSIX file system, but its latency and per-client throughput do not reach Lustre levels for tightly coupled HPC, and it has no built-in S3 linking.
- B: Mountpoint for Amazon S3 is not a full POSIX file system. It has no file locking and limited support for modifying existing files, and its latency is object-store latency.
- D: FSx for Windows File Server uses SMB and is meant for Windows workloads, not Linux HPC throughput.

**Ref:** https://docs.aws.amazon.com/fsx/latest/LustreGuide/create-dra-linked-data-repo.html

---

### Q13
**Answer:** B

**Why B:** Aurora global database replicates at the storage layer with typical lag under one second, which gives an RPO of about a second. A secondary Region can be promoted with a managed failover or a manual detach-and-promote, usually in minutes, which meets the 15-minute RTO.

**Why not the others:**
- A: Replicas in the same Region do not protect against a regional outage.
- C: Hourly snapshot copies give an RPO of up to an hour, and restoring a large cluster can exceed 15 minutes.
- D: Binlog-based cross-Region replicas have more lag than storage-level replication, add load to the writer, and Aurora global database is the recommended approach for low-RPO cross-Region DR.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html

---

### Q14
**Answer:** A

**Why A:** Secrets Manager provides managed rotation for RDS credentials on a schedule such as every 30 days. The instance profile role reads the secret at runtime, and an interface VPC endpoint keeps the API calls on the AWS network from private subnets.

**Why not the others:**
- B: Parameter Store SecureString encrypts the value but has no built-in rotation for database credentials, and the scenario has no endpoint for private access.
- C: A custom S3-and-Lambda rotation works, but it is homegrown code that must handle the password change safely, which is more overhead than managed rotation.
- D: User data is readable from the instance metadata, and replacing instances to rotate passwords is fragile and does not rotate the database credential itself.

**Ref:** https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html

---

### Q15
**Answer:** D

**Why D:** A gateway VPC endpoint for S3 has no hourly or per-GB charge. Adding it to the private route tables sends S3 traffic straight to S3 in the same Region instead of through the NAT gateway, which removes the NAT data processing charge for that 50 TB.

**Why not the others:**
- A: An interface endpoint also avoids the NAT gateway, but it has hourly and per-GB processing charges, so it costs more than a free gateway endpoint for in-VPC access.
- B: A NAT instance adds management work and becomes a bottleneck, and it does not remove the need for S3 traffic to leave through it.
- C: Public subnets with public IPs expose the instances to the internet, which breaks the requirement.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html

---

### Q16
**Answer:** C

**Why C:** Lambda allocates CPU in proportion to memory. A CPU-bound function at 512 MB gets a fraction of a vCPU, so raising memory to 2,048 MB gives it more CPU and usually cuts duration roughly in proportion. Total cost often stays about the same because the function runs for less time.

**Why not the others:**
- A: Provisioned concurrency removes cold-start initialization time, not the 9 seconds of compute in each invocation.
- B: Reserved concurrency caps or guarantees concurrency. It does not make one invocation faster.
- D: Batching through SQS adds queue delay and does not speed up the CPU-bound work.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html

---

### Q17
**Answer:** B

**Why B:** Cross-account access to SSE-KMS objects needs permission in both places on both sides. The key policy in account A must allow the external role to use kms:Decrypt, and the bucket policy must allow s3:GetObject. Account B must also delegate those same actions to the role through an IAM policy. Each grant is scoped to the one role, bucket, and key.

**Why not the others:**
- A: S3 asks KMS to decrypt on the caller's behalf, so the caller still needs kms:Decrypt on the key. Without it, the request fails.
- C: You cannot edit the key policy of an AWS managed key, so aws/s3 cannot be shared with another account.
- D: Granting full key access and AdministratorAccess breaks least privilege.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-modifying-external-accounts.html

---

### Q18
**Answer:** B, D

**Why B, D:** SNS-to-SQS fan-out sends one copy of each event to every subscribed queue. Each team's queue buffers its own work, so its consumers scale on their own backlog, and a slow or failing consumer affects only its own queue. Failed messages can go to that queue's dead-letter queue.

**Why not the others:**
- A: One Lambda function calling all three in sequence couples them. A failure or timeout in one step affects the others, and they cannot scale independently.
- C: With one shared queue, each message is consumed by only one consumer, so the three processes would not all receive every event.
- E: Replicating objects three times multiplies storage cost and still needs triggers on each bucket. This is not a messaging pattern.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html

---

### Q19
**Answer:** D

**Why D:** Aurora Serverless v2 is MySQL-compatible, so the relational schema stays as it is. Capacity follows the load and drops to the configured minimum when the tool is idle. That minimum was 0.5 ACU (about 1 GiB of memory), which is far cheaper than a db.r6g.xlarge running all day. Since November 2024 the minimum can be 0 ACUs, so the cluster pauses and you pay only for storage. The answer is the same under either rule, and nobody has to manage start/stop schedules.

**Why not the others:**
- A: A Reserved Instance discounts an instance that is idle 97% of the time. You still pay for the full 24 hours.
- B: DynamoDB requires redesigning the relational schema and queries, which the agency wants to avoid.
- C: A read replica adds a second instance and more cost. The problem is idle capacity, not read load.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2-auto-pause.html

---

### Q20
**Answer:** A

**Why A:** A Cognito identity pool exchanges the social provider's token for temporary AWS credentials for an IAM role. The ${cognito-identity.amazonaws.com:sub} policy variable resolves to each user's unique identity ID, so a single policy limits every user to their own prefix. There are no long-term keys in the app.

**Why not the others:**
- B: IAM users do not scale to millions of app users (there is a quota per account), and they hand out long-term keys.
- C: Embedded keys can be extracted from the app, and enforcing prefixes in client code is not a security control.
- D: Access points have a per-account quota and are not designed for one per end user. They would still need a way to get credentials to the app.

**Ref:** https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html

---

### Q21
**Answer:** B

**Why B:** Global Accelerator gives two static anycast IP addresses, brings traffic onto the AWS global network at the nearest edge location, supports UDP and TCP, and health-checks endpoint groups in each Region so that traffic fails over in seconds without DNS caching issues.

**Why not the others:**
- A: CloudFront supports HTTP/HTTPS (and WebSocket), not raw UDP game traffic.
- C: Latency routing is DNS-based. Clients cache DNS answers, there are no static IPs, and traffic crosses the public internet to the Region.
- D: Transit Gateway peering connects VPCs. It does not provide an internet-facing static IP or edge entry for players.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/what-is-global-accelerator.html

---

### Q22
**Answer:** C

**Why C:** Failover routing is active-passive. Route 53 answers with the primary record while its health check is healthy and switches to the secondary (the S3 website endpoint) when the health check fails. Alias records work for both the ALB and the S3 website endpoint.

**Why not the others:**
- A: A 0-weighted record gets traffic only if all non-zero records are unhealthy, and that needs health checks. As written, without health checks, it does not do failover and is an awkward way to get active-passive behavior.
- B: Latency routing without health checks keeps sending users to the closest Region even if it is down.
- D: Geolocation splits traffic by user location. It is not failover, and it would send non-North American users to the maintenance page all the time.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-configuring.html

---

### Q23
**Answer:** A, E

**Why A, E:** A security group rule can reference another security group as its source. Allowing the app port only from the ALB's security group, and port 5432 only from the app tier's security group, follows membership automatically as instances scale, with no IP addresses to maintain. Security groups are stateful, so return traffic is allowed.

**Why not the others:**
- B: 0.0.0.0/0 lets anything that can route to the subnet reach the database, including other workloads in the VPC or peered networks. Subnet placement alone is not least privilege.
- C: NACLs are stateless, need ephemeral port rules, and would need constant custom updates as instances change. That is fragile and high-effort.
- D: A publicly accessible database in front of the internet goes against the isolated tier design.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html

---

### Q24
**Answer:** B

**Why B:** S3 File Gateway presents an SMB share on premises, backed by S3 objects, and caches recently used files locally for fast access. A lifecycle rule moves cold data to S3 Standard-IA, which costs far less than file storage. The firm stops buying on-premises disks.

**Why not the others:**
- A: FSx for Windows Multi-AZ for 300 TB of rarely used archives costs much more than S3, and every access crosses the WAN without a local cache.
- C: Volume Gateway presents iSCSI block volumes, not a file share. The Windows servers would still need to be managed, and the data is not accessible as files in S3.
- D: Tape Gateway is for backup software writing virtual tapes. Lawyers could not browse files through a share.

**Ref:** https://docs.aws.amazon.com/filegateway/latest/files3/what-is-file-s3.html

---

### Q25
**Answer:** A

**Why A:** RDS Proxy keeps a pool of database connections and multiplexes thousands of short-lived Lambda connections onto a few database connections. That removes the connection exhaustion and the churn. The only change is pointing the function at the proxy endpoint.

**Why not the others:**
- B: A bigger instance raises max_connections a little, but costs more and does not fix connection churn from thousands of invocations.
- C: Writes still need the writer, and connection storms would also hit replicas. Replicas do not pool connections.
- D: Caching needs code changes and does not stop each invocation from opening a database connection for writes and cache misses.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html

---

### Q26
**Answer:** D

**Why D:** Fargate runs ECS tasks without servers or cluster capacity to manage and bills per task for vCPU and memory. Each service scales on its own, and an ALB routes to each service's target group with path-based listener rules.

**Why not the others:**
- A: Managed node groups are still EC2 instances whose capacity you plan and pay for, and an NLB cannot route by path.
- B: Elastic Beanstalk on EC2 still runs instances that you pay for whether busy or not, with an environment per service.
- C: A long-running Java web application is a poor fit for Lambda (cold starts, and a maximum timeout of 15 minutes, raised to 30 minutes in Nov 2026), and function URLs have no path-based routing between services.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html

---

### Q27
**Answer:** C

**Why C:** Automatic rotation on a customer managed key creates new key material on a schedule (yearly by default, configurable from 90 to 2,560 days) and keeps the old material, so existing volumes decrypt with no re-encryption. Every use of the key is logged in CloudTrail.

**Why not the others:**
- A: Creating new keys and re-encrypting snapshots each year is heavy manual work and changes volumes, which the rule says to avoid.
- B: AWS managed keys rotate automatically every year, but you cannot control or manage them, and you do not request rotation through Support. A customer managed key gives the bank control and a clear audit trail.
- D: Keys in a CloudHSM custom key store do not support automatic rotation.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html

---

### Q28
**Answer:** A

**Why A:** Lake Formation centralizes data lake permissions on Glue Data Catalog tables. Data filters give column-level, row-level, and cell-level security, and Athena enforces Lake Formation permissions at query time. Permissions are granted in one place instead of in many bucket policies.

**Why not the others:**
- B: Bucket policies work at the object or prefix level. They cannot hide a column or filter rows inside a file.
- C: Copying 2 PB into a provisioned Redshift cluster is expensive and duplicates the data, and per-team views must be managed separately from the data lake.
- D: Macie finds sensitive data. It does not enforce query-time access control or masking in Athena.

**Ref:** https://docs.aws.amazon.com/lake-formation/latest/dg/data-filtering.html

---

### Q29
**Answer:** C, D

**Why C, D:** By default, an Auto Scaling group uses only EC2 status checks. Turning on ELB health checks makes the group replace instances that fail the target group's HTTP health check. X-Ray traces each request across downstream calls and shows which service adds latency.

**Why not the others:**
- A: A longer grace period delays health checks, so unhealthy instances stay in service even longer.
- B: CloudTrail records API calls to AWS, not HTTP requests through an ALB. ALB access logs record requests but do not trigger replacement.
- E: TCP health checks only test that a port is open, so a hung process that still accepts connections would pass.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-health-checks.html

---

### Q30
**Answer:** B

**Why B:** Cross-account role switching gives temporary STS credentials with no long-term credentials in production. The trust policy names the development account as principal and can require aws:MultiFactorAuthPresent, and the role's permissions policy grants only the ECS actions needed.

**Why not the others:**
- A: Access keys are long-term credentials, which the policy forbids, and rotating them does not change that.
- C: Sharing root credentials breaks every best practice and grants unlimited access.
- D: AWS RAM shares specific resource types such as subnets and Transit Gateways. It does not grant permission to manage ECS services.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.html

---

### Q31
**Answer:** D

**Why D:** Compute Savings Plans apply automatically to EC2 usage in any instance family, size, OS, or Region, and also to Fargate and Lambda. A 3-year plan gives a large discount (up to about 66%) and keeps working if the company moves to Fargate or Graviton.

**Why not the others:**
- A: Standard RIs are locked to an instance family and attributes and do not apply to Fargate.
- B: EC2 Instance Savings Plans are locked to one instance family in one Region, so a move to Graviton (m7g) or Fargate would not be covered.
- C: Spot capacity can be interrupted, which does not suit a steady 24/7 production web tier.

**Ref:** https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html

---

### Q32
**Answer:** C

**Why C:** A Transit Gateway is a regional hub with transitive routing between all attached VPCs. A transit VIF to a Direct Connect gateway connects the data center to the hub once. New VPCs need only one attachment and a route table association.

**Why not the others:**
- A: Full-mesh peering for 25 VPCs means 300 peering connections, and peering is not transitive. Private VIFs per VPC also add up quickly.
- B: One VPN per VPC plus peering is hard to manage and still has no transitive routing.
- D: PrivateLink exposes individual services, not full network connectivity, and does not connect the data center to every VPC.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-transit-gateways.html

---

### Q33
**Answer:** A

**Why A:** AWS Client VPN is a managed, scalable OpenVPN-based remote access service. Users connect from any location to a Client VPN endpoint associated with the VPC, authenticating through SAML 2.0 federation with the existing IdP. Authorization rules limit them to the application's subnets, and the internal ALB stays private.

**Why not the others:**
- B: Site-to-Site VPN connects networks to a virtual private gateway or transit gateway. It is not meant for individual laptops that move between locations.
- C: An internet-facing ALB exposes the app, and home IP addresses change, so the allow list breaks.
- D: Direct Connect is a dedicated circuit to a location and is not practical for home offices or travelling staff.

**Ref:** https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/what-is.html

---

### Q34
**Answer:** B

**Why B:** Transfer Family runs a fully managed, highly available SFTP endpoint that writes directly to S3. Partners keep their SFTP clients, the brokerage points its existing host name at the server endpoint (a custom host name can be set), and S3 event notifications (or Transfer Family managed workflows) start processing on arrival.

**Why not the others:**
- A: A self-managed SFTP fleet still needs patching and scaling, and running an SFTP server on a Mountpoint-backed directory has file-semantics limits.
- C: Presigned URLs would require partners to change from SFTP to HTTPS uploads.
- D: DataSync agents would have to be installed at 300 partner sites, and it is a scheduled transfer service, not an SFTP endpoint.

**Ref:** https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html

---

### Q35
**Answer:** A

**Why A:** Data transfer out over Direct Connect is billed at a lower per-GB rate than data transfer out to the internet, and a dedicated private connection gives consistent bandwidth and latency. At 20 TB a month, the saving pays for the port hours.

**Why not the others:**
- B: More VPN tunnels add bandwidth, but the traffic still crosses the internet at internet data transfer out rates with variable performance.
- C: Global Accelerator speeds up traffic to applications and adds its own premium charge. It does not lower data transfer out costs, and it does not front S3 buckets.
- D: CloudFront is for delivering content to many viewers. For one bulk destination, it does not give the consistent dedicated path that the scenario wants.

**Ref:** https://aws.amazon.com/directconnect/pricing/

---

### Q36
**Answer:** D

**Why D:** io2 Block Express volumes support up to 256,000 IOPS per volume with sub-millisecond latency and 99.999% durability, which is the highest durability among EBS volume types. EBS data persists independently of the instance.

**Why not the others:**
- A: gp3 tops out well below 200,000 IOPS per volume and is designed for 99.8%-99.9% durability.
- B: Instance store is fast but ephemeral. The data is lost when the instance stops or fails.
- C: st1 is a throughput-oriented HDD for large sequential I/O with very low IOPS.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/provisioned-iops.html

---

### Q37
**Answer:** B, E

**Why B, E:** Macie uses managed data identifiers and machine learning to find sensitive data such as PII and health information in S3. Its delegated administrator can cover the whole organization, and automated sensitive data discovery samples buckets continuously. Account-level S3 Block Public Access overrides any bucket policy or ACL that would make data public, and an SCP that denies s3:PutAccountPublicAccessBlock stops anyone from turning it off.

**Why not the others:**
- A: GuardDuty S3 Protection detects suspicious access patterns. It does not classify object contents.
- C: Amazon Inspector scans EC2, ECR images, and Lambda for vulnerabilities, not S3 data.
- D: A weekly manual Trusted Advisor review is detective, slow, and does not prevent public buckets.

**Ref:** https://docs.aws.amazon.com/macie/latest/user/discovery-asdd.html

---

### Q38
**Answer:** C

**Why C:** Amazon MQ runs Apache ActiveMQ with its standard protocols (JMS over OpenWire, AMQP, STOMP, MQTT), so the application connects with no code changes. An active/standby deployment places brokers in two AZs with shared storage and fails over automatically.

**Why not the others:**
- A: SQS uses its own API, so moving to it means code changes.
- B: A one-instance Auto Scaling group replaces a failed broker, but recovery is slow, broker data on the instance can be lost, and the company has to run ActiveMQ itself.
- D: SNS is pub/sub with a proprietary API and is not a JMS broker.

**Ref:** https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/amazon-mq-broker-architecture.html

---

### Q39
**Answer:** A

**Why A:** The measured limit is requests per instance, not CPU. Target tracking on ALBRequestCountPerTarget keeps each target near 1,000 requests per minute by adding or removing instances as traffic changes.

**Why not the others:**
- B: CPU never reaches 50% at the saturation point, so this policy would not scale out before latency degrades.
- C: Scheduled scaling cannot react to traffic that differs from the schedule.
- D: NetworkIn is not tied to the bottleneck, and step scaling needs manual tuning of thresholds.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-target-tracking.html

---

### Q40
**Answer:** D

**Why D:** The aws:PrincipalOrgID condition key compares the caller's organization ID with the value in the policy. Any principal in any current or future member account matches, and principals outside the organization do not, so the policy never needs editing when accounts change.

**Why not the others:**
- A: aws:SourceVpce restricts by network path. It needs every endpoint listed and blocks access that does not come through an endpoint.
- B: Listing account IDs must be updated every month, which is what the company wants to avoid.
- C: Source IP addresses are unreliable and do not prove organization membership. Traffic through VPC endpoints also does not carry public source IPs.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html

---

### Q41
**Answer:** B

**Why B:** The access pattern (by meter ID and time range) maps directly onto a partition key plus sort key query. On-demand mode handles uneven, bursty writes without capacity planning, and TTL deletes expired items at no extra write cost. A key-value store suits roughly 72 million small writes a day better than a relational database.

**Why not the others:**
- A: A provisioned Aurora cluster must be sized for the bursts and runs all the time, and partition management is custom work.
- C: Redshift is built for analytical scans. A provisioned cluster plus COPY and DELETE jobs costs more and does not serve per-meter lookups well.
- D: ElastiCache keeps everything in memory, which is expensive for 90 days of readings, and is not meant as the durable store.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html

---

### Q42
**Answer:** A, D

**Why A, D:** An API Gateway service integration with SQS stores each request durably and returns an acknowledgment right away, so spikes are absorbed. The SQS event source mapping's maximum concurrency setting caps how many concurrent Lambda invocations read from the queue, which limits the rate to the core system. The backlog drains after the spike.

**Why not the others:**
- B: More Lambda concurrency sends even more simultaneous calls to the core system, which is exactly what must be avoided.
- C: Caching does not apply to payment POST requests, which are unique and must each be processed.
- E: Provisioned concurrency pre-warms instances to handle the spike faster, which overloads the backend faster and adds cost.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-scaling.html

---

### Q43
**Answer:** C

**Why C:** Interface VPC endpoints (AWS PrivateLink) put ENIs for KMS and Secrets Manager in the VPC. With private DNS enabled, the default SDK endpoint names resolve to those private IP addresses, so no code changes are needed and traffic stays on the AWS network.

**Why not the others:**
- A: Gateway endpoints exist only for Amazon S3 and DynamoDB.
- B: An internet gateway sends traffic to public endpoints over the internet path and needs public IPs or a NAT gateway, which the requirements rule out.
- D: There is no AWS-managed VPC to peer with for service endpoints. PrivateLink is the mechanism.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html

---

### Q44
**Answer:** B

**Why B:** EMR runs the existing Spark and Hive jobs with custom JARs and Spark configuration unchanged. A transient cluster that terminates after the steps removes daytime idle cost, and Spot task nodes cut compute cost further without risking HDFS data on core nodes.

**Why not the others:**
- A: Rewriting Spark and Hive jobs with custom JARs as Athena SQL is a large effort, and not all logic can be expressed in SQL.
- C: Lambda's maximum timeout (15 minutes, or 30 minutes since Nov 2026) and its lack of distributed shuffle make it unsuitable for 50 TB of Spark-style processing.
- D: A provisioned Redshift cluster runs all day and requires rewriting the jobs.

**Ref:** https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-longrunning-transient.html

---

### Q45
**Answer:** D

**Why D:** An AWS Backup plan can hold several rules with their own schedules and retention. Lifecycle settings move recovery points to cold storage (for EBS, the EBS snapshot archive tier) after a set number of days, which costs much less for rarely restored monthly backups (they must stay in cold storage for at least 90 days). It is fully managed with no scripts.

**Why not the others:**
- A: Custom Lambda scripting is operational overhead that the company wants to avoid.
- B: EBS snapshots cannot be exported to S3 Glacier Deep Archive with lifecycle rules. Snapshots are managed by EBS, not stored as objects in your bucket.
- C: Keeping monthly snapshots in the standard tier costs more, and manual deletion is error-prone.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/creating-a-backup-plan.html

---

### Q46
**Answer:** A

**Why A:** DynamoDB global tables are fully managed, multi-Region, multi-active tables. Each replica accepts local reads and writes with single-digit millisecond latency, changes replicate asynchronously (usually within a second), and each Region keeps working if the other fails.

**Why not the others:**
- B: A homegrown Streams and Lambda pipeline must handle conflicts, retries, and two-way replication, which is high overhead.
- C: Hourly restores produce a stale copy that cannot take writes in sync with the source.
- D: DAX is an in-Region read cache for a table in the same Region. It does not serve writes or replicate across Regions.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html

---

### Q47
**Answer:** C, E

**Why C, E:** CloudFront only uses ACM certificates requested or imported in us-east-1, and redirecting HTTP to HTTPS encrypts viewer traffic. For the CloudFront-to-origin leg, an ACM certificate in the ALB's Region on an HTTPS listener plus an HTTPS-only origin protocol policy encrypts that hop. ACM renews both public certificates automatically.

**Why not the others:**
- A: A certificate in eu-central-1 cannot be associated with a CloudFront distribution.
- B: Certificates uploaded to IAM do not renew automatically.
- D: HTTP-only origin traffic is not encrypted, and CloudFront rejects self-signed origin certificates when it uses HTTPS.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cnames-and-https-requirements.html

---

### Q48
**Answer:** C

**Why C:** Aurora Replicas share the cluster storage volume and take read traffic off the writer. Aurora Auto Scaling adds and removes replicas based on load, the reader endpoint balances catalog reads, and a custom endpoint keeps heavy reports on dedicated replicas so they do not affect customer reads.

**Why not the others:**
- A: Scaling up the writer is manual, costly, has a ceiling, and still runs reports on the writer.
- B: Migrating to DynamoDB is a large redesign, and reporting queries do not fit a key-value model.
- D: Backtrack rewinds the cluster to an earlier time for recovery. It does not create read capacity.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Integrating.AutoScaling.html

---

### Q49
**Answer:** D

**Why D:** With RDS, AWS manages the infrastructure, host OS, and engine patching mechanics. The customer is still responsible for security in the cloud: database users and privileges, network access through security groups, choosing encryption at rest and in transit, and data classification.

**Why not the others:**
- A: AWS patches the underlying host operating system for RDS (the customer chooses maintenance windows).
- B: Physical data center security is always AWS's responsibility.
- C: Replacing failed hardware under a managed service is AWS's responsibility.

**Ref:** https://aws.amazon.com/compliance/shared-responsibility-model/

---

### Q50
**Answer:** B

**Why B:** CloudFront caches static assets and even briefly caches dynamic pages at edge locations near readers. That cuts latency and offloads the origin during traffic spikes. Cache behaviors route static paths to S3 and everything else to the ALB, and origin access control lets only CloudFront read the private bucket.

**Why not the others:**
- A: Transfer Acceleration speeds up uploads to and downloads from S3 over long distances, but it does not cache, does not help the ALB-generated pages, and does not reduce origin load.
- C: Global Accelerator improves the network path but does not cache. Making the bucket public breaks the requirement.
- D: Several replicated buckets and geolocation routing add cost and complexity, do not help the dynamic pages, and leave buckets exposed.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html

---

### Q51
**Answer:** C

**Why C:** Hibernation saves RAM contents to the encrypted EBS root volume and stops the instance. While it is hibernated, you pay only for EBS storage, not instance hours. On resume, memory, caches, and processes are restored, so developers skip the 20-minute warm-up. A scheduler (for example, EventBridge Scheduler) handles evenings and weekends, which is about 70% of the week.

**Why not the others:**
- A: Spot can be interrupted at any time, losing in-memory state. Spot instances also bill all day unless stopped.
- B: Reserved Instances bill around the clock, which is the wrong fit for instances needed about 50 hours a week.
- D: Running 24/7 on a smaller type still pays for idle hours, and a burstable type may not have enough memory for the indexes.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html

---

### Q52
**Answer:** A

**Why A:** A Network Load Balancer works at layer 4, handles millions of requests per second with ultra-low latency, supports one Elastic IP address per enabled AZ, and preserves the client source IP for instance targets.

**Why not the others:**
- B: An ALB is layer 7 (HTTP/HTTPS), does not give static IP addresses, and hides the client IP behind X-Forwarded-For.
- C: A Gateway Load Balancer is for inline third-party appliances, not for serving client TCP connections.
- D: CloudFront and an ALB do not give static IPs per AZ and are not meant for arbitrary long-lived TCP protocols.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/network/introduction.html

---

### Q53
**Answer:** B, C

**Why B, C:** A Gateway Load Balancer spreads traffic across a scalable, health-checked fleet of third-party appliances and is transparent to the workloads. With the inspection VPC attached to the transit gateway and route tables steering traffic through it, all east-west and egress flows are inspected. Appliance mode keeps both directions of a flow on the same appliance (symmetric routing).

**Why not the others:**
- A: NACLs are simple stateless allow/deny lists. They cannot run a next-generation firewall's inspection.
- D: AWS WAF attaches to CloudFront, ALB, API Gateway, and similar services. It does not attach to VPCs or inspect east-west traffic.
- E: Shield Advanced is DDoS protection. It does not inspect traffic between VPCs.

**Ref:** https://docs.aws.amazon.com/vpc/latest/tgw/transit-gateway-appliance-scenario.html

---

### Q54
**Answer:** D

**Why D:** Pilot light keeps the data layer replicating continuously, so a cross-Region read replica (seconds of lag) meets the 5-minute RPO. The rest of the stack is launched from infrastructure as code and copied AMIs only during a disaster, which fits in a 2-hour RTO at much lower cost than running servers all the time.

**Why not the others:**
- A: Multi-site active/active meets the targets but is the most expensive option, far beyond what 5 minutes RPO and 2 hours RTO require.
- B: Daily backups mean up to 24 hours of data loss, which misses the 5-minute RPO.
- C: Warm standby meets the targets but keeps a running application tier, so it costs more than pilot light for a 2-hour RTO.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q55
**Answer:** B

**Why B:** Data transfer between instances in the same AZ over private IP addresses is free, while cross-AZ traffic is billed in each direction. The batch job can be rerun if an AZ fails, so it does not need multi-AZ resilience, and placing it in one AZ removes the inter-AZ charges.

**Why not the others:**
- A: VPC peering connects different VPCs. Subnets in one VPC already route to each other, and cross-AZ charges still apply.
- C: Transit Gateway adds its own per-GB processing charge on top of cross-AZ transfer.
- D: Interface endpoints expose services through PrivateLink. They are not for instance-to-instance traffic and add per-GB charges.

**Ref:** https://aws.amazon.com/ec2/pricing/on-demand/

---

### Q56
**Answer:** A

**Why A:** EFS is a regional, multi-AZ NFS file system that many Linux instances can mount at once. It grows and shrinks automatically, and Elastic throughput scales up and down with the workload without provisioning, which suits viral spikes.

**Why not the others:**
- B: EBS Multi-Attach works only in one AZ, requires a cluster-aware file system, and cannot span three AZs.
- C: FSx for Windows File Server is SMB-focused, needs storage capacity provisioned, and is meant for Windows workloads.
- D: Instance store is ephemeral, and rsync between nodes is fragile, inconsistent, and loses data on termination.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/performance.html

---

### Q57
**Answer:** C

**Why C:** AWS Backup centrally backs up RDS and DynamoDB. Copying recovery points to a vault in a separate account isolates them from a compromised production account. Vault Lock in compliance mode makes the vault's retention settings immutable once the grace period ends: nobody, including root and AWS, can delete recovery points early or shorten retention.

**Why not the others:**
- A: An attacker with administrator access can remove an IAM deny policy.
- B: Automated backups and PITR live in the same account and are deleted if the DB instance or table is deleted by an attacker. They also do not prevent changes to retention.
- D: S3 Versioning does not stop an administrator from deleting versions, and the bucket is in the same compromised account.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html

---

### Q58
**Answer:** A

**Why A:** An EventBridge event bus covers every requirement natively. Rules with content-based event patterns (including numeric matching on order value) route events to each team. API destinations call the partner's HTTPS API with managed API key authentication. The schema registry discovers event schemas, and archives with replay resend past events.

**Why not the others:**
- B: SNS filter policies can match attributes and SNS can deliver to HTTPS, but a standard topic has no schema registry or archive and replay, and SNS cannot attach an API key header for the partner.
- C: A shared queue gives each message to only one consumer, and filtering in client code is wasteful.
- D: Kinesis needs custom consumers, filtering code, and partner integration, and it keeps data only for its retention period.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-archive.html

---

### Q59
**Answer:** B

**Why B:** Moving to Aurora PostgreSQL removes Oracle licensing entirely. DMS Schema Conversion converts the schema and most PL/SQL to PL/pgSQL and flags what needs manual work, and AWS DMS moves the 5 TB with ongoing replication to keep the cutover window short. That gives the lowest long-term cost.

**Why not the others:**
- A: BYOL still requires paying for Oracle licenses and support.
- C: License Included builds the Oracle license into the hourly price, which keeps licensing cost.
- D: Oracle on EC2 Dedicated Hosts keeps the licenses and adds the work of managing the database yourself.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/CHAP_SchemaConversion.html

---

### Q60
**Answer:** C

**Why C:** AWS Control Tower builds a landing zone on AWS Organizations with log archive and audit accounts, preventive controls (implemented as SCPs), detective controls (AWS Config rules), and IAM Identity Center. Account Factory provisions new accounts that follow the baseline automatically. This is the least effort for a well-governed multi-account setup.

**Why not the others:**
- A: Building it by hand works, but it is exactly the undifferentiated effort that Control Tower removes.
- B: One shared account with IAM users breaks account isolation and has no guardrails.
- D: Identity Center handles workforce access only. It does not provide guardrails, logging accounts, or account vending.

**Ref:** https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html

---

### Q61
**Answer:** D

**Why D:** AWS Batch provides managed job queues and scheduling, and provisions EC2 GPU instances in a managed compute environment based on each job's GPU requirement. It suits thousands of independent containerized jobs that run for hours.

**Why not the others:**
- A: Lambda has no GPUs, and its maximum run time (15 minutes, or 30 minutes since Nov 2026) is far shorter than a 1- to 3-hour simulation.
- B: Fargate does not provide GPUs.
- C: EMR is for big-data frameworks such as Spark and Hadoop, not containerized GPU simulations, and a long-running cluster wastes money between runs.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/gpu-jobs.html

---

### Q62
**Answer:** A, C, F

**Why A, C, F:** To survive the loss of an instance or AZ, state must leave the instances. ElastiCache holds sessions so any instance can serve a user (a small session-handler change). EFS mounted at the existing upload path keeps documents durable and shared across AZs with no code change. An Auto Scaling group across two or more AZs replaces failed instances and keeps capacity in a healthy AZ.

**Why not the others:**
- B: Sticky sessions alone still lose a user's session when their instance fails.
- D: A cluster placement group puts instances close together in one AZ, which increases the blast radius of an AZ failure.
- E: EBS Multi-Attach is limited to one AZ and needs a cluster-aware file system, so it does not survive an AZ failure.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html

---

### Q63
**Answer:** B

**Why B:** Shield Advanced adds enhanced detection and mitigation for CloudFront and ALB, 24/7 access to the Shield Response Team (with an eligible AWS Support plan), and cost protection that credits scaling charges caused by DDoS attacks. It also includes AWS WAF at no extra charge for protected resources.

**Why not the others:**
- A: Shield Standard protects against common network and transport layer attacks but includes no response team or cost protection.
- C: WAF rate-based rules help mitigate layer 7 floods but provide neither the response team nor cost protection.
- D: GuardDuty detects threats in accounts and workloads. It does not mitigate DDoS attacks.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/shield-chapter.html

---

### Q64
**Answer:** D

**Why D:** With Requester Pays, the requester's AWS account pays for requests and data transfer, and the bucket owner pays only for storage. Partners already have AWS accounts and just add the x-amz-request-payer header (or the CLI flag) to authenticated requests.

**Why not the others:**
- A: CloudFront can lower per-GB cost, but the institute still pays, and signed URLs add management work.
- B: Presigned URLs bill the bucket owner for the transfer.
- C: Transfer Acceleration adds a charge to the bucket owner on top of data transfer.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html

---

### Q65
**Answer:** A

**Why A:** API Gateway stage caching stores responses for a configurable TTL (up to 3,600 seconds). With a 60-second TTL, repeated requests for the same player records are served from the cache without invoking Lambda or querying RDS. It is a configuration change with no code changes.

**Why not the others:**
- B: DAX works only with DynamoDB, not RDS.
- C: A read replica adds capacity but needs code changes to split reads, and every request still invokes Lambda and runs a query.
- D: More concurrency increases database load instead of reducing it.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-caching.html

---

## Domain and task map

| Q | Domain | Task |
|---|--------|------|
| 1 | D2 Resilient | 2.1 |
| 2 | D1 Secure | 1.1 |
| 3 | D3 High-Performing | 3.3 |
| 4 | D4 Cost-Optimized | 4.1 |
| 5 | D1 Secure | 1.2 |
| 6 | D2 Resilient | 2.2 |
| 7 | D3 High-Performing | 3.5 |
| 8 | D1 Secure | 1.3 |
| 9 | D4 Cost-Optimized | 4.2 |
| 10 | D2 Resilient | 2.1 |
| 11 | D1 Secure | 1.1 |
| 12 | D3 High-Performing | 3.1 |
| 13 | D2 Resilient | 2.2 |
| 14 | D1 Secure | 1.2 |
| 15 | D4 Cost-Optimized | 4.4 |
| 16 | D3 High-Performing | 3.2 |
| 17 | D1 Secure | 1.3 |
| 18 | D2 Resilient | 2.1 |
| 19 | D4 Cost-Optimized | 4.3 |
| 20 | D1 Secure | 1.1 |
| 21 | D3 High-Performing | 3.4 |
| 22 | D2 Resilient | 2.2 |
| 23 | D1 Secure | 1.2 |
| 24 | D4 Cost-Optimized | 4.1 |
| 25 | D3 High-Performing | 3.3 |
| 26 | D2 Resilient | 2.1 |
| 27 | D1 Secure | 1.3 |
| 28 | D3 High-Performing | 3.5 |
| 29 | D2 Resilient | 2.2 |
| 30 | D1 Secure | 1.1 |
| 31 | D4 Cost-Optimized | 4.2 |
| 32 | D3 High-Performing | 3.4 |
| 33 | D1 Secure | 1.2 |
| 34 | D2 Resilient | 2.1 |
| 35 | D4 Cost-Optimized | 4.4 |
| 36 | D3 High-Performing | 3.1 |
| 37 | D1 Secure | 1.3 |
| 38 | D2 Resilient | 2.2 |
| 39 | D3 High-Performing | 3.2 |
| 40 | D1 Secure | 1.1 |
| 41 | D4 Cost-Optimized | 4.3 |
| 42 | D2 Resilient | 2.1 |
| 43 | D1 Secure | 1.2 |
| 44 | D3 High-Performing | 3.5 |
| 45 | D4 Cost-Optimized | 4.1 |
| 46 | D2 Resilient | 2.2 |
| 47 | D1 Secure | 1.3 |
| 48 | D3 High-Performing | 3.3 |
| 49 | D1 Secure | 1.1 |
| 50 | D2 Resilient | 2.1 |
| 51 | D4 Cost-Optimized | 4.2 |
| 52 | D3 High-Performing | 3.4 |
| 53 | D1 Secure | 1.2 |
| 54 | D2 Resilient | 2.2 |
| 55 | D4 Cost-Optimized | 4.4 |
| 56 | D3 High-Performing | 3.1 |
| 57 | D1 Secure | 1.3 |
| 58 | D2 Resilient | 2.1 |
| 59 | D4 Cost-Optimized | 4.3 |
| 60 | D1 Secure | 1.1 |
| 61 | D3 High-Performing | 3.2 |
| 62 | D2 Resilient | 2.2 |
| 63 | D1 Secure | 1.2 |
| 64 | D4 Cost-Optimized | 4.1 |
| 65 | D2 Resilient | 2.1 |

Totals: D1 Secure 20 · D2 Resilient 17 · D3 High-Performing 15 · D4 Cost-Optimized 13.
