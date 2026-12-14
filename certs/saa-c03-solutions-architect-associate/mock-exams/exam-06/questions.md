# Mock Exam 06: Questions

SAA-C03 · Mock Exam 06 · 65 questions · 130 minutes · pass 720/1000 (≈72%)

Theme: performance tuning, remediation and cost-optimization reviews of existing workloads.
Answers in [answers.md](answers.md).

---

### Q1
**Task:** 1.2 · **Difficulty:** medium

A security review of an existing web application finds a server-side request forgery (SSRF) flaw. The application runs on Amazon EC2 instances in an Auto Scaling group, and the instances still accept Instance Metadata Service Version 1 (IMDSv1) requests. The company wants to stop the instance role credentials from being stolen through the metadata service on the current fleet and on every instance launched later in the account, with the LEAST operational overhead. Which solution meets these requirements?

- A. Set the instance metadata hop limit to 1 on every running instance and keep IMDSv1 enabled for backward compatibility.
- B. Set the metadata option HttpTokens to required in the launch template, start an instance refresh on the Auto Scaling group, and set the account-level instance metadata defaults for the Region to require IMDSv2.
- C. Add an outbound security group rule that denies traffic to 169.254.169.254 on every instance.
- D. Add an AWS WAF rule on the Application Load Balancer that blocks any request containing the string 169.254.169.254.

---

### Q2
**Task:** 3.1 · **Difficulty:** medium

A database runs on an EC2 instance with a 1 TiB General Purpose SSD (gp2) Amazon EBS volume. Amazon CloudWatch shows the volume's BurstBalance metric repeatedly reaching zero during the daily load, after which latency climbs. A performance review states that the volume needs a sustained 12,000 IOPS and 500 MiB/s of throughput. The change must not need downtime. Which solution is MOST cost-effective?

- A. Increase the gp2 volume to 4 TiB so that its baseline performance reaches 12,000 IOPS.
- B. Change the volume to Provisioned IOPS SSD (io2) with 12,000 provisioned IOPS.
- C. Use Elastic Volumes to change the volume to gp3 and provision 12,000 IOPS and 500 MiB/s of throughput.
- D. Attach a second 1 TiB gp2 volume and stripe the two volumes together as RAID 0 inside the operating system.

---

### Q3
**Task:** 4.4 · **Difficulty:** hard

A cost review of a production VPC shows that NAT gateway data processing charges are the largest networking cost. VPC Flow Logs show that instances and Amazon ECS tasks in the private subnets send most of this traffic to Amazon S3 and Amazon DynamoDB in the same Region. The tasks also pull large container images from Amazon ECR many times each hour. Internet access for software updates must remain. Which combination of steps will reduce the networking cost the MOST? (Choose two.)

- A. Create gateway VPC endpoints for Amazon S3 and Amazon DynamoDB and associate them with the private subnet route tables.
- B. Replace the NAT gateway with a NAT instance on a small burstable instance type.
- C. Create interface VPC endpoints for the ECR API and Docker registry (ecr.api and ecr.dkr) in the private subnets.
- D. Remove the NAT gateways from all but one Availability Zone and route every private subnet to that single NAT gateway.
- E. Enable S3 Transfer Acceleration on the buckets that the tasks read and write.

---

### Q4
**Task:** 2.1 · **Difficulty:** medium

An order-processing service polls an Amazon SQS standard queue from a fleet of EC2 workers. Each order takes up to 4 minutes to process. A review of the order table shows that some orders are processed two or three times. The queue uses the default settings. What should a solutions architect change to fix the duplicate processing?

- A. Set the queue's visibility timeout to a value longer than the maximum processing time, such as 6 minutes.
- B. Enable long polling by setting the receive message wait time to 20 seconds.
- C. Increase the message retention period from 4 days to 14 days.
- D. Configure a delivery delay of 4 minutes on the queue.

---

### Q5
**Task:** 1.1 · **Difficulty:** medium

A company has 60 AWS accounts in AWS Organizations. A security review finds that many IAM roles have broad permissions that have not been used for months, and some roles have not been used at all. The security team wants a continuous, organization-wide view of unused roles, unused access keys and unused permissions, and wants help writing narrower policies. The solution must require the LEAST operational overhead. Which solution meets these requirements?

- A. Download the IAM credential report from each account every week and compare last-used dates in a spreadsheet.
- B. Use AWS Trusted Advisor security checks from the management account.
- C. Deploy the AWS Config managed rule iam-policy-no-statements-with-admin-access to every account with a conformance pack.
- D. Create an IAM Access Analyzer unused access analyzer with the organization as the zone of trust, and use Access Analyzer policy generation based on AWS CloudTrail activity to refine the roles.

---

### Q6
**Task:** 3.3 · **Difficulty:** medium

AWS Lambda functions behind Amazon API Gateway write to an Amazon RDS for PostgreSQL DB instance. During marketing campaigns, the functions scale to about 2,000 concurrent executions and the database returns "too many connections" errors. CPU and memory on the DB instance stay below 40%. The team wants to fix the problem with minimal code changes. Which solution meets these requirements?

- A. Change the DB instance to a larger instance class so that max_connections increases.
- B. Create an Amazon RDS Proxy for the DB instance and change the functions to connect to the proxy endpoint.
- C. Set reserved concurrency on the functions to 100.
- D. Create two read replicas and spread all database connections across them.

---

### Q7
**Task:** 4.1 · **Difficulty:** medium

A company keeps 800 TB of objects in S3 Standard for a data lake. A cost review with S3 Storage Lens shows that most objects are larger than 128 KB and that access patterns cannot be predicted: some objects are not touched for months and then are read heavily by a new project. Reads must stay at millisecond latency. The company wants to lower storage cost without retrieval fees and without building access analytics. Which solution meets these requirements?

- A. Create a lifecycle rule that moves objects to S3 Standard-IA 30 days after creation.
- B. Create a lifecycle rule that moves objects to S3 One Zone-IA 30 days after creation.
- C. Move the objects to S3 Intelligent-Tiering by using a lifecycle rule.
- D. Create a lifecycle rule that moves objects to S3 Glacier Flexible Retrieval 90 days after creation.

---

### Q8
**Task:** 2.2 · **Difficulty:** medium

A web application runs on EC2 instances in an Auto Scaling group behind an Application Load Balancer (ALB). An incident review shows that an application thread pool deadlocked on two instances. The ALB marked the two targets unhealthy, but the Auto Scaling group did not replace them for hours because the EC2 status checks still passed. What should a solutions architect do so that such instances are replaced automatically?

- A. Turn on Elastic Load Balancing health checks for the Auto Scaling group and set a suitable health check grace period.
- B. Create a CloudWatch alarm on CPUUtilization that reboots an instance when CPU drops below 5%.
- C. Increase the ALB health check interval and unhealthy threshold.
- D. Enable detailed monitoring on the instances in the launch template.

---

### Q9
**Task:** 1.3 · **Difficulty:** hard

A review finds that the password for an application database user on an Amazon RDS for MySQL DB instance is stored as a SecureString parameter in AWS Systems Manager Parameter Store and has not changed in 3 years. The application is a third-party product that supports only user name and password authentication. The company must rotate the password every 30 days automatically, without the application failing during a rotation, and with the LEAST operational overhead. Which solution meets these requirements?

- A. Turn on automatic rotation of the AWS KMS key that encrypts the SecureString parameter.
- B. Store the credentials in AWS Secrets Manager, turn on managed rotation every 30 days by using the alternating users strategy, and have the application read the secret at connection time.
- C. Turn on IAM database authentication for the DB instance and give the application an IAM role.
- D. Create an Amazon EventBridge schedule that invokes a custom Lambda function every 30 days to change the password in the database and update the Parameter Store value.

---

### Q10
**Task:** 3.2 · **Difficulty:** hard

A Java application runs on 40 m5.2xlarge instances (8 vCPUs, 32 GiB). After the CloudWatch agent was installed, AWS Compute Optimizer shows that memory use is above 95% and the instances swap during peaks, while CPU use averages 10%. The JVM runs on Arm without changes. The company wants to remove the memory pressure at the lowest cost per instance. Which instance type should a solutions architect choose?

- A. m5.4xlarge (16 vCPUs, 64 GiB)
- B. c7g.4xlarge (16 vCPUs, 32 GiB)
- C. t3.2xlarge (8 vCPUs, 32 GiB)
- D. r7g.2xlarge (8 vCPUs, 64 GiB)

---

### Q11
**Task:** 1.2 · **Difficulty:** hard

A retailer's login API runs behind an Application Load Balancer. Logs show credential-stuffing attacks: a few hundred IP addresses each send thousands of POST requests to /login every few minutes, and the source addresses change daily. Legitimate users send fewer than 20 login requests in 5 minutes. The company wants managed, automatic mitigation at the load balancer with the LEAST operational overhead. Which combination of steps should a solutions architect take? (Choose two.)

- A. Add deny rules for the attacking IP addresses to the network ACL of the ALB subnets each morning.
- B. Associate an AWS WAF web ACL with the ALB that contains a rate-based rule aggregated by source IP, with a scope-down statement that matches the /login path.
- C. Add security group rules that deny the attacking IP addresses.
- D. Turn on Amazon GuardDuty and use its findings to identify the attackers.
- E. Add the AWS WAF Fraud Control account takeover prevention (ATP) managed rule group to the web ACL and configure it for the login endpoint.

---

### Q12
**Task:** 2.1 · **Difficulty:** medium

A photo-sharing application on EC2 accepts image uploads through the web tier, then generates thumbnails in the same synchronous request. During peaks, uploads time out and the web tier must be scaled far beyond what page serving needs. The company wants to decouple the thumbnail work and keep server management to a minimum. Which design meets these requirements?

- A. Have clients upload to Amazon S3 with presigned URLs, send S3 event notifications to an Amazon SQS queue, and process the queue with a Lambda function that creates the thumbnails.
- B. Move the web tier to larger instances and add a target tracking scaling policy on CPU utilization.
- C. Send the image bytes to an Amazon Kinesis data stream and process the stream with EC2 consumers.
- D. Publish each image to an Amazon SNS topic with an HTTP subscription that points to a thumbnail fleet on EC2.

---

### Q13
**Task:** 3.4 · **Difficulty:** hard

A news site serves a dynamic API and static assets through an Amazon CloudFront distribution with a single origin in us-east-1. CloudFront metrics show a cache hit ratio of 38%, and the origin is overloaded during breaking news when requests arrive from many edge locations at once. A review finds that the cache behavior forwards all query strings and all headers, including User-Agent, to the origin and includes them in the cache key. The origin needs only the "lang" query string to vary content, although it logs the User-Agent header. Which combination of steps will MOST improve the cache hit ratio and reduce origin load? (Choose two.)

- A. Lower the default and maximum TTL to 0 seconds so that content is always fresh.
- B. Create a cache policy whose cache key includes only the "lang" query string, and use an origin request policy to forward the User-Agent header to the origin without adding it to the cache key.
- C. Add more EC2 instances to the origin Auto Scaling group.
- D. Enable CloudFront Origin Shield in the Region closest to the origin.
- E. Turn on field-level encryption for the API paths.

---

### Q14
**Task:** 4.2 · **Difficulty:** hard

A company runs a nightly risk-calculation job on 200 On-Demand c5.4xlarge instances for about 6 hours. The job checkpoints its progress to Amazon S3 every 5 minutes and can resume on any instance. The job must finish before markets open, which leaves a 4-hour buffer. A cost review asks for the largest saving. Which solution meets these requirements?

- A. Buy a 3-year Compute Savings Plan that covers the 200 instances.
- B. Buy 200 Standard Reserved Instances for c5.4xlarge in the Region.
- C. Run the job in an Auto Scaling group that uses Spot Instances across several compute-optimized instance types and sizes in multiple Availability Zones, with the price-capacity-optimized allocation strategy.
- D. Move the job to Dedicated Hosts so that the company can control instance placement.

---

### Q15
**Task:** 1.1 · **Difficulty:** hard

An analytics role in a development account must read objects from an S3 bucket in a production account. The bucket uses SSE-KMS with a customer managed key in the production account. The bucket policy already grants the development role s3:GetObject, and the role's IAM policy allows s3:GetObject on the bucket, but every request fails with AccessDenied. Security requires the customer managed key to stay in use. What should a solutions architect do?

- A. Add s3:* for the development account root principal to the bucket policy.
- B. Change the bucket default encryption to SSE-S3 and re-encrypt the objects.
- C. Create a new customer managed key in the development account and grant the role access to it.
- D. Add a statement to the production key policy that allows the development role kms:Decrypt, and add kms:Decrypt on that key's ARN to the role's IAM policy.

---

### Q16
**Task:** 2.2 · **Difficulty:** medium

An order API is built from eight microservices on Amazon ECS and AWS Lambda that call each other over HTTP. Customers report that the 99th percentile latency sometimes jumps from 300 ms to 4 seconds. Each team's CloudWatch dashboard looks normal, and nobody can tell which downstream call is slow. Which solution will identify the slow component with the LEAST effort?

- A. Turn on VPC Flow Logs and query them with Amazon Athena.
- B. Create an AWS CloudTrail trail with data events for the Lambda functions.
- C. Instrument the services with AWS X-Ray, turn on active tracing for the Lambda functions, and use the trace map and trace timelines to find the slow segment.
- D. Turn on ALB access logs and analyze the target processing time with CloudWatch Logs Insights.

---

### Q17
**Task:** 1.2 · **Difficulty:** medium

A review of a three-tier application finds that the security group on an Amazon RDS for MySQL DB instance allows inbound TCP 3306 from 0.0.0.0/0. The DB instance is in a private subnet. The application tier runs in an Auto Scaling group whose instances get new private IP addresses as they scale. The company wants only the application tier to reach the database, with no rule changes when instances scale. What should a solutions architect do?

- A. Replace the rule with an inbound rule for TCP 3306 whose source is the application tier's security group.
- B. Replace the rule with an inbound rule for TCP 3306 from the CIDR block of the whole VPC.
- C. Keep the rule and add a network ACL deny rule for 0.0.0.0/0 on port 3306 in the database subnets.
- D. Use an AWS Lambda function that runs on each scaling event and adds the new instance IP addresses to the security group.

---

### Q18
**Task:** 4.3 · **Difficulty:** hard

A company runs a steady, write-heavy Amazon Aurora PostgreSQL cluster on provisioned instances with the Aurora Standard storage configuration. AWS Cost Explorer shows that I/O charges are 60% of the cluster's monthly cost, and the instance count has not changed in a year. The company wants to cut the cost without changing the application or the database engine. Which solution meets these requirements?

- A. Convert the writer instance to Aurora Serverless v2.
- B. Change the cluster's storage configuration to Aurora I/O-Optimized and evaluate Reserved Instances for the instances.
- C. Add two Aurora Replicas so that the I/O load is spread across more instances.
- D. Migrate the database to Amazon RDS for PostgreSQL on io2 Block Express volumes.

---

### Q19
**Task:** 2.1 · **Difficulty:** medium

A Lambda function consumes messages from an Amazon SQS standard queue. A review of the logs shows that a few malformed messages fail every time. They return to the queue again and again, use thousands of invocations each day, and hide real errors in the logs. The team wants failed messages set aside for inspection and later reprocessing, with the least custom code. What should a solutions architect do?

- A. Increase the queue's message retention period to 14 days.
- B. Lower the visibility timeout to 0 seconds so that failed messages return immediately.
- C. Change the queue to an SQS FIFO queue.
- D. Configure a dead-letter queue with a redrive policy that has a maxReceiveCount of 5, add a CloudWatch alarm on the dead-letter queue depth, and use dead-letter queue redrive after the fix.

---

### Q20
**Task:** 3.5 · **Difficulty:** hard

A telemetry pipeline writes to an Amazon Kinesis Data Streams stream with 10 shards in provisioned mode. Producers receive ProvisionedThroughputExceededException errors, but the stream's total incoming bytes are under 20% of its aggregate capacity. The producers use the device model as the partition key, and there are three device models. Which change will remove the throttling?

- A. Use a high-cardinality partition key, such as the device ID, so that records spread across all shards.
- B. Double the shard count to 20 with UpdateShardCount.
- C. Switch the stream to on-demand capacity mode and keep the current partition key.
- D. Register the consumers for enhanced fan-out.

---

### Q21
**Task:** 1.3 · **Difficulty:** medium

A public website went down for 2 hours when a TLS certificate that the company had bought from a third-party CA and imported into AWS Certificate Manager (ACM) expired on its Application Load Balancer. The domain is hosted in Amazon Route 53. The company wants to stop this from happening again with the LEAST operational overhead. Which solution meets these requirements?

- A. Create an Amazon EventBridge rule for the ACM certificate approaching expiration event that emails the operations team.
- B. Request a new ACM public certificate that uses email validation and attach it to the ALB.
- C. Request a new ACM public certificate that uses DNS validation, create the validation CNAME record in Route 53, and attach the certificate to the ALB.
- D. Import a new third-party certificate with a 3-year validity period.

---

### Q22
**Task:** 2.2 · **Difficulty:** hard

A vendor certifies its application only on Amazon RDS for PostgreSQL. The database runs as a Multi-AZ DB instance deployment. Reviews of past failovers show the application was unavailable for 60-120 seconds each time. Separately, reporting queries need more read capacity, and the company does not want to pay for extra instances that do nothing but wait for a failure. Which solution meets these requirements?

- A. Put Amazon RDS Proxy in front of the existing Multi-AZ DB instance.
- B. Add two read replicas in other Availability Zones and send reporting queries to them.
- C. Migrate the database to an Amazon Aurora PostgreSQL cluster with two Aurora Replicas.
- D. Move to an RDS Multi-AZ DB cluster deployment, and send reporting queries to the reader endpoint of its two readable standby instances.

---

### Q23
**Task:** 1.1 · **Difficulty:** medium

A company's S3 bucket receives files from five partner AWS accounts. An audit finds that the company cannot read many existing objects because the uploading partner accounts own them through object ACLs. The company wants to own and control every object in the bucket, including existing objects, and to stop using ACLs. Which solution meets these requirements with the LEAST effort?

- A. Add a bucket policy that requires the bucket-owner-full-control canned ACL on every PutObject request.
- B. Set S3 Object Ownership on the bucket to bucket owner enforced.
- C. Ask each partner to copy its objects onto themselves with a new ACL.
- D. Turn on S3 Block Public Access for the bucket and the account.

---

### Q24
**Task:** 4.1 · **Difficulty:** medium

An S3 Storage Lens dashboard for a versioned bucket shows that 35% of billed bytes are noncurrent object versions, and another 8% are incomplete multipart uploads that are months old. Compliance needs only the three most recent noncurrent versions of each object for 30 days. Which combination of steps will reduce storage cost with the LEAST operational effort? (Choose two.)

- A. Add a lifecycle rule that aborts incomplete multipart uploads 7 days after they start.
- B. Suspend versioning on the bucket.
- C. Move the bucket to S3 Intelligent-Tiering.
- D. Add a lifecycle rule that expires noncurrent versions 30 days after they become noncurrent and retains three newer noncurrent versions.
- E. Run an S3 Batch Operations job each month that deletes old versions listed in S3 Inventory.

---

### Q25
**Task:** 3.3 · **Difficulty:** hard

During flash sales, an Amazon DynamoDB table that stores a product catalog returns throttling errors for a small set of very popular items, even though the table is in on-demand mode and total consumed capacity is far below account quotas. Reads are eventually consistent and come from an application that uses the AWS SDK. The company wants microsecond read latency for these items with the fewest code changes. Which solution meets these requirements?

- A. Add a global secondary index with the same key schema and spread reads across the table and the index.
- B. Switch the table to provisioned capacity mode with high read capacity units.
- C. Put a DynamoDB Accelerator (DAX) cluster in front of the table and switch the application to the DAX client.
- D. Add an Amazon ElastiCache cluster and rewrite the data access layer to use a lazy-loading pattern.

---

### Q26
**Task:** 1.2 · **Difficulty:** medium

A security review finds that operators reach private EC2 instances through bastion hosts whose security groups allow SSH from 0.0.0.0/0, and that operators share one SSH key. The company wants to remove inbound SSH, stop managing keys, and keep a record of every session. The instances run in private subnets without internet access. Which combination of steps meets these requirements? (Choose two.)

- A. Use EC2 Instance Connect and keep port 22 open from 0.0.0.0/0 on the bastion hosts.
- B. Move the bastion hosts to a private subnet and expose them through a Network Load Balancer.
- C. Attach an instance profile with the AmazonSSMManagedInstanceCore policy and create VPC interface endpoints for Systems Manager (ssm, ssmmessages and ec2messages).
- D. Deploy AWS Client VPN and let operators SSH to the bastion hosts with the shared key.
- E. Use Systems Manager Session Manager for shell access, log sessions to Amazon CloudWatch Logs or Amazon S3, and remove the inbound SSH rules.

---

### Q27
**Task:** 2.1 · **Difficulty:** medium

An order service publishes every order event to an Amazon SNS topic that fans out to five Amazon SQS queues. A review of the consumer code shows that each consumer throws away about 90% of the messages it receives because it needs only certain event types, such as "refund" or "shipment". The event type is sent as a message attribute. How can the company reduce wasted processing with the LEAST change?

- A. Replace the SNS topic with a single SQS queue that all five consumers poll.
- B. Add an SNS subscription filter policy on each subscription that matches only the event types that consumer needs.
- C. Create a separate SNS topic for every event type and change the publisher to choose the topic.
- D. Add a Lambda function between SNS and each queue to drop unwanted messages.

---

### Q28
**Task:** 3.2 · **Difficulty:** medium

A CPU-bound Lambda function that resizes images is configured with 128 MB of memory and takes about 8 seconds per invocation. Tests with different settings show that at 1,024 MB the same work completes in 0.9 seconds. The function does not need more than 100 MB of RAM. What should a solutions architect recommend?

- A. Set the function's memory to 1,024 MB, because Lambda allocates CPU in proportion to memory and the shorter duration offsets the higher per-millisecond price.
- B. Keep 128 MB and configure provisioned concurrency to remove the slow invocations.
- C. Keep 128 MB and increase the function timeout to its maximum.
- D. Keep 128 MB and set reserved concurrency so that more CPU is set aside for the function.

---

### Q29
**Task:** 1.3 · **Difficulty:** medium

A compliance review finds that a production Amazon RDS for MySQL DB instance was created without encryption at rest. The company must encrypt it with a customer managed AWS KMS key, and can accept a short cutover window. Which solution meets these requirements?

- A. Modify the DB instance, select the customer managed key, and apply the change immediately.
- B. Turn on EBS encryption by default in the Region and reboot the DB instance.
- C. Create an encrypted read replica of the DB instance and promote it.
- D. Take a snapshot, copy the snapshot with encryption by using the customer managed key, restore a new DB instance from the encrypted copy, and point the application to it.

---

### Q30
**Task:** 2.2 · **Difficulty:** hard

A VPC has private subnets in three Availability Zones. A review after an Availability Zone impairment found that all private subnets route internet-bound IPv4 traffic through one zonal NAT gateway in the affected zone. The team wants an AWS-managed design in which an impairment in one Availability Zone does not affect internet access from the other zones. Which solution meets these requirements with the LEAST operational overhead?

- A. Add a second zonal NAT gateway in the same Availability Zone and split the private route tables between the two gateways.
- B. Create a zonal NAT gateway in a public subnet in each Availability Zone and a separate private route table per zone that points to the local NAT gateway.
- C. Replace the NAT gateway with NAT instances in an Auto Scaling group that spans three Availability Zones.
- D. Add an egress-only internet gateway and route 0.0.0.0/0 to it.

---

### Q31
**Task:** 4.2 · **Difficulty:** medium

A company spends a steady $40 per hour on compute: EC2 instances that it is moving from x86 to Graviton families over the next year, Amazon ECS tasks on AWS Fargate, and Lambda functions. A cost review recommends a commitment-based discount that will keep applying while the workloads change instance families and move between EC2, Fargate and Lambda. Which purchase meets these requirements?

- A. A Compute Savings Plan with an hourly commitment below the steady baseline.
- B. An EC2 Instance Savings Plan for the current instance family.
- C. Standard Reserved Instances for the current instance types.
- D. Convertible Reserved Instances for the current instance types.

---

### Q32
**Task:** 1.2 · **Difficulty:** medium

A security review across 30 accounts finds that nobody knows which EC2 instances, container images in Amazon ECR and Lambda functions contain software with known CVEs. The company wants continuous, automatic vulnerability scanning that picks up new resources and newly published CVEs, managed centrally, with the LEAST operational overhead. Which solution meets these requirements?

- A. Turn on Amazon GuardDuty in all accounts with a delegated administrator.
- B. Run AWS Systems Manager Patch Manager baselines every night on all instances.
- C. Turn on Amazon Inspector through a delegated administrator account, auto-enable it for member accounts, and activate EC2, ECR and Lambda scanning.
- D. Deploy AWS Config managed rules that check for approved AMIs.

---

### Q33
**Task:** 2.1 · **Difficulty:** hard

A data-validation workflow is built with AWS Step Functions Standard Workflows. It runs about 40 million times a day. Each run has six states, finishes in under 2 seconds and is idempotent. A cost review shows that state-transition charges dominate the bill. Which change will reduce cost the MOST while keeping the workflow orchestration and error handling?

- A. Replace the state machine with Lambda functions that call each other directly.
- B. Combine the six states into one Task state that calls a single large Lambda function.
- C. Put an SQS queue in front of the Standard Workflow to smooth the request rate.
- D. Re-create the state machine as an Express Workflow.

---

### Q34
**Task:** 3.1 · **Difficulty:** hard

A review of an analytics application on EC2 finds two performance problems with Amazon S3 in the same Region. First, the application downloads 5 GB objects with one GET request each and achieves only about 90 MB/s per object. Second, an ingestion job writes millions of small objects under a single key prefix and receives HTTP 503 Slow Down responses at about 4,000 PUT requests per second. Which combination of changes will resolve these problems? (Choose two.)

- A. Turn on S3 Transfer Acceleration on the bucket.
- B. Download the large objects with parallel byte-range GET requests.
- C. Move the objects to S3 Intelligent-Tiering.
- D. Spread the ingestion writes across multiple key prefixes.
- E. Move the objects to S3 One Zone-IA.

---

### Q35
**Task:** 1.1 · **Difficulty:** hard

A review finds that 200 on-premises Linux servers call AWS APIs with long-term IAM user access keys stored in configuration files. The company already runs an enterprise public key infrastructure (PKI) that issues an X.509 certificate to every server. The company wants the servers to use short-term credentials without storing AWS secrets on disk, with the LEAST operational overhead. Which solution meets these requirements?

- A. Configure IAM Roles Anywhere with a trust anchor for the enterprise CA, create a profile that maps to an IAM role, and use the credential helper on the servers.
- B. Store the access keys in AWS Secrets Manager and rotate them every 30 days.
- C. Create an Amazon Cognito identity pool and have each server sign in as an unauthenticated identity.
- D. Create a Systems Manager hybrid activation and have the applications use the credentials of the Systems Manager service role.

---

### Q36
**Task:** 4.4 · **Difficulty:** medium

A software vendor serves product downloads and static assets directly from EC2 instances behind an Application Load Balancer in one Region. Customers are global. A cost review shows that data transfer out to the internet is the largest line item, and that most bytes are for the same 300 files. Which solution will reduce the cost the MOST?

- A. Put AWS Global Accelerator in front of the ALB.
- B. Turn on S3 Transfer Acceleration for the files.
- C. Put an Amazon CloudFront distribution in front of the origin and cache the files at edge locations.
- D. Move the instances to a larger instance type with higher network bandwidth.

---

### Q37
**Task:** 2.2 · **Difficulty:** hard

A company uses a pilot light DR strategy in us-west-2 for a workload that normally runs 300 vCPUs of On-Demand instances in us-east-1. During a DR test, the Auto Scaling group in us-west-2 could not launch most instances and reported VcpuLimitExceeded. The production account has never run large workloads in us-west-2. What should a solutions architect do to prevent this in a real failover?

- A. Purchase regional Reserved Instances in us-west-2 for the full fleet.
- B. Increase the maximum capacity of the Auto Scaling group in us-west-2.
- C. Change the DR launch template to use Spot Instances.
- D. Use Service Quotas to request an increase of the Running On-Demand Standard instances vCPU quota in us-west-2 ahead of time, and add a check of DR quotas to the DR runbook.

---

### Q38
**Task:** 1.2 · **Difficulty:** medium

A code review finds that Lambda functions store a database password as a plaintext environment variable, and that anyone with lambda:GetFunctionConfiguration can see it. The password must be rotated, and the functions must not call the secrets service on every invocation. Which solution meets these requirements?

- A. Encrypt the environment variable with a customer managed KMS key by using the console encryption helpers.
- B. Store the password in AWS Secrets Manager with rotation, grant the function role access to the secret, and read it through the AWS Parameters and Secrets Lambda Extension, which caches it.
- C. Store the password in a private S3 object and read it at every invocation.
- D. Package the password in a file in the deployment package.

---

### Q39
**Task:** 3.3 · **Difficulty:** medium

An Amazon Aurora MySQL cluster has one writer and no replicas. During business hours, reporting queries push writer CPU above 90%, which slows transactions. Reporting load varies a lot from day to day. Which solution meets these requirements in the MOST performance-efficient way?

- A. Add Aurora Replicas, send reporting queries to the cluster reader endpoint, and configure Aurora Auto Scaling for replicas based on average replica CPU.
- B. Scale the writer to the largest instance class.
- C. Create a cross-Region read replica and send reporting queries to it.
- D. Put Amazon RDS Proxy in front of the writer and keep a single instance.

---

### Q40
**Task:** 4.3 · **Difficulty:** medium

A development team uses an Aurora PostgreSQL cluster with one db.r6g.large instance that runs 24 hours a day. CloudWatch shows that the database is used for about 3 hours a day at random times. Developers can wait several seconds for the first connection after an idle period. The team wants to keep Aurora PostgreSQL and lower the cost with no manual steps. Which solution meets these requirements?

- A. Buy a 1-year Reserved Instance for the db.r6g.large instance.
- B. Stop the cluster every evening by using a script.
- C. Change the instance to db.t4g.medium.
- D. Change the instance to Aurora Serverless v2 with a low minimum capacity so that capacity scales down automatically when the database is idle.

---

### Q41
**Task:** 2.1 · **Difficulty:** medium

A web application keeps user sessions in the memory of each EC2 instance and uses ALB sticky sessions. A review shows uneven load across instances, and users are logged out whenever the Auto Scaling group scales in. The company wants the web tier to be stateless with low-latency session reads. Which solution meets these requirements?

- A. Increase the sticky session duration to 7 days.
- B. Store sessions on an EBS volume that has Multi-Attach turned on and is attached to all instances.
- C. Store sessions in an Amazon ElastiCache (Valkey or Redis OSS) cluster and turn off sticky sessions.
- D. Store sessions in a table in the application's Amazon RDS database.

---

### Q42
**Task:** 1.3 · **Difficulty:** hard

Analytics jobs read and write millions of SSE-KMS encrypted objects each hour in one bucket. A review finds frequent KMS ThrottlingException errors and a large AWS KMS request charge. Security requires that the objects stay encrypted with the existing customer managed key. Which solution meets these requirements?

- A. Turn on S3 Bucket Keys for the bucket, and use S3 Batch Operations to copy existing objects so that they also use the bucket key.
- B. Request a higher KMS request quota and keep the current configuration.
- C. Change the bucket default encryption to SSE-S3.
- D. Change the bucket default encryption to dual-layer server-side encryption with KMS (DSSE-KMS).

---

### Q43
**Task:** 3.2 · **Difficulty:** hard

EC2 workers in an Auto Scaling group process jobs from an Amazon SQS queue. Each job spends most of its time waiting on a third-party API, so CPU stays low even when the queue backs up. The business requires every job to start within 10 minutes of being queued. Each job takes about 1 minute. Which scaling configuration meets this requirement?

- A. A target tracking policy on average CPU utilization at 70%.
- B. A target tracking policy on a custom metric of queue backlog per instance (ApproximateNumberOfMessagesVisible divided by the number of InService instances) with a target of about 10.
- C. A scheduled action that doubles capacity every weekday at 09:00.
- D. A simple scaling policy that adds one instance when ApproximateNumberOfMessagesVisible is above 1,000.

---

### Q44
**Task:** 1.2 · **Difficulty:** hard

A data team's EC2 instances run in private subnets with no NAT gateway and reach Amazon S3 through a gateway VPC endpoint. A review finds that a user with valid credentials could copy data from these instances to any S3 bucket, including buckets in personal accounts. The company wants the instances to reach only the company's three data buckets. Which solution meets this requirement?

- A. Add an outbound security group rule that allows HTTPS only to the S3 managed prefix list.
- B. Add network ACL rules that allow traffic only to the S3 IP ranges.
- C. Add a bucket policy on the three data buckets that allows access only through the VPC endpoint.
- D. Attach a VPC endpoint policy to the gateway endpoint that allows S3 actions only on the three data buckets and their objects.

---

### Q45
**Task:** 2.2 · **Difficulty:** medium

A company runs its website behind an ALB in us-east-1. It wants visitors to see a static maintenance site hosted in an S3 bucket in us-west-2 automatically if the primary site becomes unhealthy. DNS is in Amazon Route 53. Which configuration meets this requirement?

- A. Create failover alias records: a primary record that points to the ALB with Evaluate Target Health turned on, and a secondary record that points to the S3 website endpoint.
- B. Create weighted records that send 50% of traffic to the ALB and 50% to the S3 website.
- C. Create latency-based records for the ALB and the S3 website.
- D. Create a multivalue answer record that returns both endpoints.

---

### Q46
**Task:** 4.1 · **Difficulty:** medium

A cost review of an AWS account finds 120 unattached gp2 volumes left behind by terminated instances, and 2 years of daily EBS snapshots. Compliance requires that the snapshots be kept for 2 years, but they are restored at most once a year, and a 3-day restore time is acceptable. The volume data is not needed, but the team wants one final copy of each volume. Which combination of steps reduces cost the MOST? (Choose two.)

- A. Change the unattached volumes to Cold HDD (sc1).
- B. Take a final snapshot of each unattached volume, then delete the volumes.
- C. Move snapshots older than 90 days to the EBS Snapshots Archive tier.
- D. Use Amazon Data Lifecycle Manager to delete all snapshots older than 7 days.
- E. Copy all snapshots to a second Region.

---

### Q47
**Task:** 1.1 · **Difficulty:** hard

A review of a mobile app finds that it uploads user photos to Amazon S3 with an IAM user access key built into the app. The company wants each signed-in user to upload and read only objects under a prefix with that user's own identifier, directly from the app to Amazon S3, without sending files through the backend and without building a token service. Which solution meets these requirements?

- A. Have the backend generate a presigned URL for every upload and download.
- B. Create one IAM user per app user and distribute access keys at sign-up.
- C. Use an Amazon Cognito user pool for sign-in and an identity pool that gives authenticated users an IAM role whose policy limits S3 access to a prefix that uses the ${cognito-identity.amazonaws.com:sub} policy variable.
- D. Keep the shared access key and add a bucket policy that denies requests from outside the app's IP range.

---

### Q48
**Task:** 3.4 · **Difficulty:** hard

An Application Load Balancer sends traffic to 20 identical, healthy targets with the default routing algorithm. Request processing time varies from 5 ms to 8 seconds depending on the report requested. Metrics show that some targets have dozens of requests waiting while others sit idle, and p99 latency is high. Which change will balance the load MOST effectively?

- A. Turn on sticky sessions with application-based cookies.
- B. Turn on slow start mode for the target group.
- C. Turn off cross-zone load balancing for the target group.
- D. Change the target group's load balancing algorithm to least outstanding requests.

---

### Q49
**Task:** 2.1 · **Difficulty:** medium

A company has containerized a legacy Java web application that holds long-lived WebSocket connections and runs continuously. It now runs on self-managed Docker hosts that the team must patch. The team wants to stop managing servers, run the containers behind a load balancer, and scale them with demand. Which solution meets these requirements?

- A. Run the containers on an Amazon EKS cluster with self-managed EC2 node groups.
- B. Run the containers as an Amazon ECS service on AWS Fargate behind an Application Load Balancer with ECS Service Auto Scaling.
- C. Package the application as a Lambda container image behind API Gateway.
- D. Deploy the containers with AWS Elastic Beanstalk on EC2 instances that the team patches.

---

### Q50
**Task:** 1.3 · **Difficulty:** hard

An audit finds that backups of a regulated workload's EBS volumes, RDS databases and DynamoDB tables are made by three different scripts with different retention. The new policy requires daily backups kept for 35 days, monthly backups kept for 1 year, a copy of every backup in a second Region, and automatic coverage of any new resource that carries the tag backup=regulated. Which combination of steps meets these requirements with the LEAST operational overhead? (Choose three.)

- A. Create an AWS Backup plan with a daily rule that keeps recovery points for 35 days and a monthly rule that keeps them for 1 year.
- B. Use Amazon Data Lifecycle Manager for EBS and RDS automated backups for the databases.
- C. Assign resources to the backup plan by using the backup=regulated tag.
- D. Turn on S3 Cross-Region Replication for the backup data.
- E. Add a copy action to each backup rule that copies recovery points to a backup vault in the second Region.
- F. Set the RDS automated backup retention period to 365 days.

---

### Q51
**Task:** 4.2 · **Difficulty:** medium

A company runs 80 development and test EC2 instances 24 hours a day. CloudTrail and CloudWatch show that developers use them about 50 hours a week during business hours. Several instances keep large in-memory caches that take 20 minutes to warm up. The company wants to cut the cost of these instances. Which solution meets these requirements?

- A. Buy a 3-year Compute Savings Plan that covers all 80 instances.
- B. Move the instances to a larger instance family so that caches warm faster.
- C. Convert the instances to Spot Instances that run 24 hours a day.
- D. Stop the instances outside business hours on a schedule, and turn on hibernation for the instances with large in-memory caches.

---

### Q52
**Task:** 3.5 · **Difficulty:** medium

A company stores 40 TB of clickstream data as uncompressed .csv files in Amazon S3 and queries it with Amazon Athena. Most queries read 5 of 80 columns for a single day. A review shows that queries are slow and that every query scans terabytes. Which solution will improve query performance and reduce cost the MOST?

- A. Compress the .csv files with gzip and keep the current layout.
- B. Create an Athena workgroup with a per-query data scan limit.
- C. Use an AWS Glue ETL job to convert the data to Apache Parquet partitioned by date, and update the AWS Glue Data Catalog table.
- D. Load the data into an Amazon RDS for PostgreSQL database and query it there.

---

### Q53
**Task:** 2.2 · **Difficulty:** medium

A support team runs a self-built sentiment-analysis model on a single EC2 instance to tag incoming support tickets as positive, negative or neutral. A reliability review finds that the instance has crashed several times, stopping ticket routing for hours. The team has no machine learning staff and wants a highly available solution with the LEAST operational overhead. Which solution meets these requirements?

- A. Put the instance in an Auto Scaling group with a minimum and maximum of one instance.
- B. Replace the model with calls to the Amazon Comprehend sentiment detection API.
- C. Retrain the model in Amazon SageMaker AI and host it on a real-time endpoint with two instances.
- D. Replace the model with Amazon Rekognition.

---

### Q54
**Task:** 2.2 · **Difficulty:** hard

A company patches its EC2 web fleet in place every month by running scripts over SSH. A review after an outage finds configuration drift between instances, and a failed patch that left half the fleet broken with no quick way back. The company wants consistent servers and automatic rollback if a release fails health checks. Which solution meets these requirements?

- A. Use Systems Manager Run Command with rate controls to patch the instances in place.
- B. Use AWS Config remediation actions to put drifted settings back to the desired state.
- C. Build a new AMI for each release with EC2 Image Builder, create a new launch template version, and use an Auto Scaling group instance refresh with a minimum healthy percentage and automatic rollback on a CloudWatch alarm.
- D. Use AWS Elastic Beanstalk with the all-at-once deployment policy.

---

### Q55
**Task:** 4.3 · **Difficulty:** hard

A DynamoDB table uses on-demand capacity mode. A cost review shows that traffic has been steady for a year, 24 hours a day, with predictable daily swings of about 20% around the average, and the company expects this to continue for at least 3 years. Storage is a small part of the table's cost. Which combination of steps will lower the table's cost the MOST? (Choose two.)

- A. Switch the table to provisioned capacity mode with auto scaling for reads and writes.
- B. Add a DynamoDB Accelerator (DAX) cluster in front of the table.
- C. Change the table class to DynamoDB Standard-Infrequent Access.
- D. Purchase DynamoDB reserved capacity for the steady baseline of provisioned capacity.
- E. Buy a 3-year Database Savings Plan and keep the table in on-demand mode.

---

### Q56
**Task:** 3.1 · **Difficulty:** medium

A machine learning team reads training data from a 200 GiB Amazon EFS file system that uses Bursting throughput mode. During training runs, the BurstCreditBalance metric drops to zero and throughput falls to the baseline, which slows training. Throughput needs are spiky and hard to predict, and the file system is idle most of the day. Which change will resolve the problem MOST cost-effectively?

- A. Switch the file system to Elastic throughput mode.
- B. Switch the file system to Provisioned throughput mode at the peak rate.
- C. Create a new file system in Max I/O performance mode and copy the data.
- D. Write 2 TiB of dummy files to the file system to raise the baseline throughput.

---

### Q57
**Task:** 1.1 · **Difficulty:** medium

A payments team in account A owns an Amazon SNS topic. An analytics team in account B wants to subscribe its own Amazon SQS queue to the topic. A review of the current setup shows that the subscription is confirmed, but no messages arrive in the queue. Which change will allow delivery while following least privilege?

- A. Create an IAM role in account B that SNS can assume to send messages to the queue.
- B. Add a policy to the SNS topic that allows account B to call sns:Publish.
- C. Add the analytics team's IAM users to a group in account A that can call sqs:SendMessage.
- D. Add a statement to the SQS queue policy that allows the sns.amazonaws.com service principal to call sqs:SendMessage with an aws:SourceArn condition that matches the topic ARN.

---

### Q58
**Task:** 2.1 · **Difficulty:** medium

A REST API in Amazon API Gateway fronts Lambda functions that query a database. A review shows that one partner sends sudden bursts that overload the database and slow every other client, and that 70% of GET requests ask for the same product data, which changes every 10 minutes. Which combination of steps will protect the backend with the least code change? (Choose two.)

- A. Increase the reserved concurrency of the Lambda functions.
- B. Create a usage plan with API keys and set throttling and quota limits for the partner.
- C. Add an AWS WAF geographic match rule to the API stage.
- D. Turn on API Gateway caching for the stage with a TTL of up to 10 minutes for the product GET methods.
- E. Change the API endpoint type from regional to edge-optimized.

---

### Q59
**Task:** 3.2 · **Difficulty:** medium

A tightly coupled computational fluid dynamics job uses MPI across 64 instances. A performance review shows that the instances are spread across three Availability Zones and that inter-node latency dominates run time. Which change will reduce the inter-node latency the MOST?

- A. Launch the instances in a spread placement group across three Availability Zones.
- B. Launch the instances in a partition placement group with seven partitions.
- C. Launch EFA-capable instances in a cluster placement group in a single Availability Zone, with Elastic Fabric Adapter enabled.
- D. Put the instances behind a Network Load Balancer.

---

### Q60
**Task:** 1.3 · **Difficulty:** medium

A compliance scan finds that some clients reach a bucket that holds customer records over plain HTTP, and others use TLS 1.0. The company must require encryption in transit with TLS 1.2 or later for every request to the bucket. What should a solutions architect do?

- A. Turn on default encryption with SSE-KMS for the bucket.
- B. Add bucket policy statements that deny all S3 actions when aws:SecureTransport is false and when s3:TlsVersion is less than 1.2.
- C. Turn on S3 Block Public Access for the bucket.
- D. Require clients to send the x-amz-server-side-encryption header.

---

### Q61
**Task:** 4.4 · **Difficulty:** hard

A VPC has application instances in three Availability Zones that send about 40 TB each month to a third-party SaaS API on the internet. The SaaS provider does not offer AWS PrivateLink. A cost review finds one NAT gateway in AZ-a, and large cross-AZ data transfer charges from instances in AZ-b and AZ-c. Which change will reduce these charges?

- A. Create a NAT gateway in each Availability Zone and route each private subnet to the NAT gateway in its own Availability Zone.
- B. Move the single NAT gateway to the Availability Zone that sends the most traffic.
- C. Replace the NAT gateway with a NAT instance in AZ-a.
- D. Create a gateway VPC endpoint for the SaaS API.

---

### Q62
**Task:** 2.2 · **Difficulty:** medium

A content management application runs on EC2 instances in an Auto Scaling group across two Availability Zones. A review after user complaints finds that uploaded files are saved to the local EBS volume of whichever instance handled the upload, so files go missing when other instances serve requests or instances are replaced. The application must keep using a POSIX file system path, append to and modify existing files, and need no code changes. Which solution meets these requirements?

- A. Use an io2 volume with EBS Multi-Attach attached to every instance in both Availability Zones.
- B. Store the uploads on instance store volumes.
- C. Mount an S3 bucket on each instance with Mountpoint for Amazon S3.
- D. Store the uploads on an Amazon EFS file system with mount targets in both Availability Zones, mounted on every instance.

---

### Q63
**Task:** 3.4 · **Difficulty:** hard

A company connects its data center to a VPC with an AWS Site-to-Site VPN connection attached to a virtual private gateway. Monitoring shows that nightly replication is capped at about 1.25 Gbps. The company needs about 4 Gbps of encrypted bandwidth over the internet while a Direct Connect link is being ordered. Which solution meets these requirements?

- A. Turn on acceleration for the existing VPN connection on the virtual private gateway.
- B. Attach the VPC to a transit gateway, create Site-to-Site VPN connections on the transit gateway, and use BGP with equal-cost multi-path (ECMP) routing to spread traffic across the tunnels.
- C. Change the existing VPN connection on the virtual private gateway to use Large Bandwidth Tunnels.
- D. Add three more VPN connections to the virtual private gateway and use ECMP across all tunnels.

---

### Q64
**Task:** 1.2 · **Difficulty:** medium

A team hardened the network ACL of a public subnet that hosts web servers. The NACL now allows inbound TCP 443 from 0.0.0.0/0 and outbound TCP 443 to 0.0.0.0/0, and denies everything else. The security group allows inbound 443. After the change, browsers time out when they connect to the site. What should a solutions architect do?

- A. Add an inbound security group rule that allows TCP 1024-65535.
- B. Change the network ACL to stateful mode.
- C. Add an outbound network ACL rule that allows TCP 1024-65535 to 0.0.0.0/0.
- D. Add an outbound network ACL rule that allows TCP 80 to 0.0.0.0/0.

---

### Q65
**Task:** 4.1 · **Difficulty:** medium

A company stores 40 TB of engineering documents on an Amazon EFS file system that uses Elastic throughput. EFS metrics show that about 85% of the files are not read for months after their first 30 days, but any file can be opened again without warning, and engineers must open it directly through the same file path. Which solution reduces storage cost the MOST?

- A. Configure EFS lifecycle management to move files to EFS Infrequent Access after 30 days and to EFS Archive after 90 days, and to move files back to EFS Standard on first access.
- B. Use AWS DataSync to move files older than 30 days to S3 Glacier Deep Archive.
- C. Create a new EFS One Zone file system and copy the data into it.
- D. Switch the file system to Provisioned throughput at a lower rate.

---
