# Mock Exam 02: Questions

SAA-C03 · Mock Exam 02 · 65 questions · 130 minutes · pass 720/1000 (≈72%) · answers in [answers.md](answers.md)

---

### Q1
**Task:** 1.2 · **Difficulty:** medium

A payroll company runs application servers on EC2 instances in private subnets across two Availability Zones. The instances must download operating system patches from third-party repositories on the internet. No connection from the internet may be initiated to the instances, and the solution must be managed by AWS and keep working if one Availability Zone fails. The instances use IPv4 only. Which solution meets these requirements?

- A. Assign public IPv4 addresses to the instances and add a route to an internet gateway in the private subnets' route tables.
- B. Deploy NAT gateways in public subnets in each Availability Zone and point each private subnet's default route to the NAT gateway in the same Availability Zone.
- C. Create an egress-only internet gateway and add a default route to it in the private subnets' route tables.
- D. Create a gateway VPC endpoint and add it to the private subnets' route tables.

---

### Q2
**Task:** 3.1 · **Difficulty:** hard

An architecture firm is moving its project file server to AWS. Designers on Windows workstations access project files over SMB, while Linux rendering nodes access the same files over NFS. The firm needs point-in-time snapshots that users can browse, data deduplication and compression to reduce storage cost, and a Multi-AZ deployment. Which storage service meets these requirements?

- A. Amazon EFS with the Standard storage class and automatic backups.
- B. Amazon FSx for Windows File Server with a Multi-AZ deployment.
- C. Amazon FSx for Lustre with a persistent deployment linked to Amazon S3.
- D. Amazon FSx for NetApp ONTAP with a Multi-AZ file system.

---

### Q3
**Task:** 2.1 · **Difficulty:** medium

A podcast hosting platform converts each uploaded episode into several audio formats. Conversion is triggered when a file lands in an S3 bucket and takes 45 to 90 minutes per episode. Uploads are irregular, with some days having none. The platform wants a serverless design that does not pay for idle compute. Which solution meets these requirements?

- A. Use an Amazon EventBridge rule that matches S3 Object Created events and runs an Amazon ECS task on AWS Fargate to convert the episode.
- B. Use an S3 event notification that invokes an AWS Lambda function with 10,240 MB of memory to convert the episode.
- C. Use an S3 event notification that starts an AWS Step Functions Express workflow that converts the episode.
- D. Run an EC2 instance continuously that polls the bucket every minute for new episodes.

---

### Q4
**Task:** 1.1 · **Difficulty:** hard

A platform team wants developers to create their own IAM roles for AWS Lambda functions without waiting for the security team. The security team must make sure that no role a developer creates can have more permissions than a defined set, so developers cannot escalate their own privileges. Which solution meets these requirements?

- A. Allow developers iam:CreateRole and iam:AttachRolePolicy, and review new roles weekly with IAM Access Analyzer.
- B. Attach an SCP to the developers' account that denies iam:CreateRole.
- C. Create a managed policy that acts as a permissions boundary, and allow developers iam:CreateRole and iam:PutRolePermissionsBoundary only when the iam:PermissionsBoundary condition key equals that policy's ARN.
- D. Give developers the IAMFullAccess managed policy and turn on AWS CloudTrail to record every role they create.

---

### Q5
**Task:** 4.2 · **Difficulty:** medium

A food delivery company runs a stateless order API on EC2 instances in an Auto Scaling group. Eight instances run all day, every day. Every evening, demand rises and the group scales to 30 instances for about 4 hours. The application handles the loss of an instance without user impact. Which purchasing strategy is MOST cost-effective?

- A. Buy Reserved Instances for 30 instances so that the evening peak is always covered.
- B. Cover the 8 baseline instances with a Savings Plan, and use an Auto Scaling group mixed instances policy that launches the evening capacity as Spot Instances across several instance types.
- C. Run all 30 instances as Spot Instances with a single instance type.
- D. Run all instances On-Demand and use scheduled scaling for the evening peak.

---

### Q6
**Task:** 2.2 · **Difficulty:** hard

A ride-booking company runs Amazon RDS for MySQL in a Multi-AZ DB instance deployment. During a recent failover, the application was unavailable for almost two minutes. The company wants faster failovers, typically under 35 seconds, and wants to send some read traffic to the standby capacity instead of keeping it idle. Which solution meets these requirements?

- A. Add a cross-Region read replica and promote it during failures.
- B. Scale the DB instance to a larger instance class so that recovery finishes faster.
- C. Create two read replicas in the same Availability Zone as the primary.
- D. Migrate to an RDS Multi-AZ DB cluster deployment with two readable standby instances.

---

### Q7
**Task:** 1.3 · **Difficulty:** medium

A health insurance company stores member claims in an Amazon DynamoDB table. Compliance requires that the company control the encryption key's policy, be able to disable the key immediately if a breach is suspected, and audit every use of the key in AWS CloudTrail. Which solution meets these requirements with the LEAST effort?

- A. Configure the table to use a customer managed AWS KMS key for encryption at rest.
- B. Keep the default encryption with an AWS owned key.
- C. Configure the table to use the AWS managed key aws/dynamodb.
- D. Encrypt each item in the application before writing it, with a key stored in AWS Systems Manager Parameter Store.

---

### Q8
**Task:** 3.4 · **Difficulty:** hard

A bank's on-premises data center connects to a VPC in us-east-1 through AWS Direct Connect with a private virtual interface. On-premises batch servers must upload files to Amazon S3 in us-east-1. Security policy requires that the traffic use private IP addresses only and never go over the internet. Which solution meets these requirements?

- A. Create a gateway VPC endpoint for S3 and have the on-premises servers send traffic to it through the private virtual interface.
- B. Create a public virtual interface on the Direct Connect connection and send traffic to the public S3 endpoints.
- C. Create an interface VPC endpoint for S3 in the VPC and have the on-premises servers use its endpoint-specific DNS names over the private virtual interface.
- D. Use S3 Transfer Acceleration from the on-premises servers.

---

### Q9
**Task:** 2.1 · **Difficulty:** medium

An online auction site wants to add live bidding. Browsers must keep a persistent two-way connection so the server can push new bids to every bidder in an auction within a second. Traffic is very uneven, and the team wants a serverless design with no servers to manage. Which solution meets these requirements?

- A. An Amazon API Gateway REST API that browsers poll every second, backed by AWS Lambda.
- B. An Amazon API Gateway WebSocket API with AWS Lambda integrations, storing connection IDs for each auction in Amazon DynamoDB.
- C. An Application Load Balancer and EC2 instances that hold long-polling HTTP connections.
- D. Amazon SNS mobile push notifications sent to each bidder's browser.

---

### Q10
**Task:** 4.3 · **Difficulty:** medium

A loyalty program uses an Amazon DynamoDB table in on-demand capacity mode. After a year of data, the team sees that traffic is steady and predictable: it follows the same gentle daily curve, between about 3,000 and 4,000 write capacity units' worth of writes per second, and is expected to stay that way for at least another year. Which change reduces cost the MOST?

- A. Keep on-demand capacity mode and add DynamoDB Accelerator (DAX).
- B. Switch to provisioned capacity mode set permanently at 8,000 WCUs to allow for growth.
- C. Change the table class to DynamoDB Standard-Infrequent Access.
- D. Switch to provisioned capacity mode with auto scaling, and buy DynamoDB reserved capacity for the steady baseline.

---

### Q11
**Task:** 1.1 · **Difficulty:** hard

A media company's encoding service publishes job-complete messages to an Amazon SNS topic in account B. An AWS Lambda function in account A must be invoked for each message. Which combination of steps will meet this requirement? (Choose two.)

- A. Add a statement to the Lambda function's resource-based policy that allows the sns.amazonaws.com service principal to call lambda:InvokeFunction, with an aws:SourceArn condition set to the topic ARN.
- B. Create an IAM role in account B that the Lambda function assumes so that it can poll the topic.
- C. Create an IAM user in account A whose access keys are configured in the SNS topic.
- D. Add a statement to the topic's access policy that allows account A to subscribe, and create the Lambda subscription to the topic from account A.
- E. Create a VPC peering connection between the VPCs in account A and account B.

---

### Q12
**Task:** 3.5 · **Difficulty:** medium

A chain of convenience stores wants to stream video from cameras in each store to AWS. The video must be stored durably for 30 days, played back on demand by the security team, and analyzed with Amazon Rekognition Video to detect people in restricted areas. Which service should the stores send the video to?

- A. Amazon Kinesis Data Streams.
- B. Amazon Data Firehose (Kinesis Data Firehose).
- C. Amazon Kinesis Video Streams.
- D. Amazon MSK.

---

### Q13
**Task:** 2.2 · **Difficulty:** hard

A tax preparation company runs a warm standby disaster recovery environment in us-west-2 with two EC2 instances, while production in us-east-1 runs 120 instances. During a DR test, the Auto Scaling group in us-west-2 failed to scale beyond 40 instances with an error about vCPU limits. What should a solutions architect do so that the next failover reaches full capacity?

- A. Use Service Quotas to request increases for the relevant EC2 vCPU quotas in us-west-2 ahead of time, and add a CloudWatch alarm on quota usage.
- B. Change the Auto Scaling group to use larger instance types so that fewer instances are needed.
- C. Request a Service Quotas increase in us-east-1, because quotas are applied globally from the primary Region.
- D. Purchase Reserved Instances in us-west-2 so that capacity quotas do not apply.

---

### Q14
**Task:** 1.2 · **Difficulty:** medium

A charity is launching a donor portal on EC2 instances behind an Application Load Balancer. Donors must be able to sign up with email or a social identity provider, use MFA, and be authenticated before any request reaches the instances. The charity wants to write as little authentication code as possible. Which combination of steps will meet these requirements? (Choose two.)

- A. Create IAM users for donors and require MFA on each user.
- B. Create an Amazon Cognito user pool with social identity providers and MFA enabled.
- C. Create an Amazon Cognito identity pool and have the application exchange tokens for AWS credentials.
- D. Add an Amazon API Gateway Lambda authorizer in front of the ALB.
- E. Configure an authenticate-cognito action on the ALB's HTTPS listener rule before forwarding to the target group.

---

### Q15
**Task:** 4.1 · **Difficulty:** medium

A telecommunications company stores call detail records in Amazon S3. Records are queried often for 30 days. For the rest of the first year, auditors request a few records each quarter and need them within a few hours. After the first year, records are kept for 7 years in total and are almost never read, with a retrieval time of up to 48 hours acceptable. Records must then be deleted. Which S3 Lifecycle configuration is MOST cost-effective?

- A. Transition to S3 Standard-IA after 30 days, transition to S3 Glacier Instant Retrieval after 365 days, and expire after 2,555 days.
- B. Store objects in S3 Intelligent-Tiering from day 0 with no expiration.
- C. Transition to S3 Glacier Flexible Retrieval after 30 days, transition to S3 Glacier Deep Archive after 365 days, and expire after 2,555 days.
- D. Transition to S3 Glacier Deep Archive after 30 days and expire after 2,555 days.

---

### Q16
**Task:** 2.1 · **Difficulty:** medium

A brokerage processes trade instructions for customer accounts. Instructions for the same account must be processed in the order received, and each instruction must be processed exactly once. Instructions for different accounts can be processed in parallel. Throughput is about 300 messages per second. Which solution meets these requirements?

- A. An Amazon SQS standard queue with a visibility timeout longer than the processing time.
- B. An Amazon SNS standard topic with an SQS standard queue subscribed for each consumer.
- C. An Amazon Kinesis Data Streams stream with the account ID as the partition key and at-least-once processing.
- D. An Amazon SQS FIFO queue that uses the account ID as the message group ID and content-based deduplication.

---

### Q17
**Task:** 3.3 · **Difficulty:** medium

A payments company wants to detect fraud rings by finding customers who share devices, addresses, and cards across several hops of relationships. Queries must return in milliseconds while transactions are being authorized. Which database is the BEST fit?

- A. Amazon DynamoDB with global secondary indexes on device ID, address, and card number.
- B. Amazon Neptune.
- C. Amazon Redshift.
- D. Amazon DocumentDB.

---

### Q18
**Task:** 1.3 · **Difficulty:** medium

A credit union must keep monthly backups of its Amazon RDS for PostgreSQL database for 7 years to meet regulations, and the backups must be restorable as a database. Which solution meets these requirements with the LEAST operational overhead?

- A. Create an AWS Backup plan with a monthly rule that retains recovery points for 7 years.
- B. Set the RDS automated backup retention period to 7 years.
- C. Create a read replica and keep it running for 7 years as the backup.
- D. Export a snapshot to Amazon S3 in Apache Parquet format each month and keep the files for 7 years.

---

### Q19
**Task:** 4.4 · **Difficulty:** hard

A retail analytics company has three VPCs in one Region attached to an AWS Transit Gateway. Two of the VPCs, which host a data pipeline and a data warehouse, exchange about 200 TB per month. Transit gateway data processing charges have become a large share of the network bill. Which change reduces cost the MOST while keeping connectivity?

- A. Replace the transit gateway with an AWS Site-to-Site VPN between each pair of VPCs.
- B. Move the data warehouse traffic to an interface VPC endpoint in the pipeline VPC.
- C. Create a VPC peering connection between the two high-traffic VPCs and add more specific routes for each other's CIDR blocks to use it.
- D. Turn on transit gateway equal-cost multi-path routing to spread the traffic.

---

### Q20
**Task:** 2.2 · **Difficulty:** hard

A government agency runs a public web application on EC2 instances in an Auto Scaling group. Administrators sometimes log in to instances to change configuration, which has caused drift between instances and outages. Recently, someone opened SSH to 0.0.0.0/0 on a security group. The agency wants to keep infrastructure consistent and automatically undo that kind of security group change. Which combination of steps will meet these requirements? (Choose two.)

- A. Define the infrastructure in AWS CloudFormation, bake configuration into AMIs, and roll out changes by replacing instances through an Auto Scaling group instance refresh.
- B. Give each administrator an SSH key so that configuration fixes can be applied faster.
- C. Deploy the AWS Config managed rule restricted-ssh with an automatic remediation that runs an AWS Systems Manager Automation runbook to remove the rule.
- D. Review AWS Trusted Advisor security checks once a week.
- E. Enable AWS CloudTrail Insights on the management events trail.

---

### Q21
**Task:** 1.1 · **Difficulty:** medium

An engineer in a member account of an AWS organization has the AdministratorAccess managed policy and no permissions boundary. The engineer can launch EC2 instances in eu-west-1 but receives an explicit deny error when launching instances in eu-west-3. No IAM policy in the account contains a deny statement. What is the MOST likely cause?

- A. The engineer's IAM policy has an implicit deny for eu-west-3.
- B. The EC2 service quota for eu-west-3 is set to zero.
- C. eu-west-3 is an opt-in Region that the engineer has not enabled in the console settings.
- D. An SCP attached to the account or a parent OU denies actions outside approved Regions using the aws:RequestedRegion condition key.

---

### Q22
**Task:** 3.2 · **Difficulty:** hard

A document-scanning service runs workers as an Amazon ECS service on AWS Fargate. Workers pull jobs from an Amazon SQS queue, and each job takes about 20 seconds. The business wants every job to start within 2 minutes of being queued. CPU on the workers is low because they spend most of their time waiting on downstream APIs. Which scaling approach will meet the requirement?

- A. Target tracking on the service's average CPU utilization at 70%.
- B. Target tracking on a custom CloudWatch metric for queue backlog per task, with the target set to the number of jobs a task can complete in 2 minutes.
- C. Scheduled scaling that doubles the task count during business hours.
- D. Run the tasks on Fargate Spot so that more tasks can be started for the same cost.

---

### Q23
**Task:** 2.1 · **Difficulty:** medium

A legal discovery firm needs to run an OCR-and-index process on 5 million scanned documents stored in Amazon S3. Each document is processed by an AWS Lambda function in a few seconds. The firm wants to process the documents with high parallelism, track failures per document, and avoid building custom orchestration. Which solution meets these requirements?

- A. Use a single Lambda function that lists the bucket and processes documents in a loop.
- B. Use an AWS Step Functions Standard workflow with an inline Map state over a list of all 5 million keys.
- C. Use an AWS Step Functions Distributed Map state that reads the S3 inventory and runs child workflow executions in parallel.
- D. Copy the documents to an Amazon EFS file system and process them with a cron job on an EC2 instance.

---

### Q24
**Task:** 1.2 · **Difficulty:** medium

A defense contractor's EC2 instances in private subnets reach Amazon S3 through a gateway VPC endpoint. The security team is worried that a compromised instance could copy data to an S3 bucket owned by another AWS account. Which solution prevents this with the LEAST effort?

- A. Attach a VPC endpoint policy to the gateway endpoint that allows S3 actions only on the company's own buckets.
- B. Add network ACL rules that block S3 public IP ranges for other accounts' buckets.
- C. Enable Amazon GuardDuty S3 Protection to alert on uploads to unknown buckets.
- D. Replace the gateway endpoint with a NAT gateway and inspect traffic with security groups.

---

### Q25
**Task:** 4.1 · **Difficulty:** medium

An HR software company runs 200 EBS General Purpose SSD (gp2) volumes of 1 TiB each. Every volume needs at most 3,000 IOPS and 125 MiB/s. The company wants to reduce storage cost without downtime. Which solution meets these requirements?

- A. Change the volumes to Cold HDD (sc1) volumes.
- B. Take snapshots of the volumes, delete them, and restore them as Provisioned IOPS SSD (io2) volumes.
- C. Reduce each gp2 volume to 500 GiB in place.
- D. Modify the volumes to General Purpose SSD (gp3) with Elastic Volumes while they stay attached.

---

### Q26
**Task:** 3.4 · **Difficulty:** medium

A travel company runs separate microservices for flights, hotels, and cars on EC2 instances. Each service must be reached at its own subdomain (flights.example.com, hotels.example.com, cars.example.com) through one public entry point, and the company wants to keep the number of load balancers to a minimum. Which solution meets these requirements?

- A. One Network Load Balancer with a TCP listener for each service on a different port.
- B. One Application Load Balancer with host-based routing rules that forward each subdomain to its own target group.
- C. A Gateway Load Balancer that forwards traffic to each service's instances.
- D. Three Application Load Balancers with Route 53 weighted records.

---

### Q27
**Task:** 2.2 · **Difficulty:** medium

A media archive company must keep a copy of every new object from its primary S3 bucket in a second Region. A contract requires that 99.99% of new objects be replicated within 15 minutes, and the company wants metrics and alerts when replication falls behind. Which solution meets these requirements?

- A. Enable S3 Cross-Region Replication without any additional features.
- B. Run an S3 Batch Operations copy job every 15 minutes.
- C. Enable S3 Cross-Region Replication with S3 Replication Time Control.
- D. Use AWS DataSync to copy the bucket to the second Region every hour.

---

### Q28
**Task:** 1.3 · **Difficulty:** medium

An auditor finds that some clients of a lending platform connect to its S3 buckets and its Amazon RDS for PostgreSQL database without TLS. The platform must reject any unencrypted connection to both services. Which combination of steps will meet these requirements? (Choose two.)

- A. Enable default encryption with SSE-KMS on the S3 buckets.
- B. Add a bucket policy statement that denies all S3 actions when aws:SecureTransport is false.
- C. Enable Amazon Macie on the buckets.
- D. Set the rds.force_ssl parameter to 1 in the DB parameter group.
- E. Enable S3 Object Lock in governance mode.

---

### Q29
**Task:** 4.2 · **Difficulty:** medium

A gaming company has 50 AWS accounts with hundreds of EC2 instances, Auto Scaling groups, EBS volumes, and Lambda functions. Finance believes many of these resources are over-provisioned and wants data-driven recommendations for instance types, EBS volume settings, and Lambda memory sizes across all accounts. Which solution meets these requirements with the LEAST effort?

- A. Opt in to AWS Compute Optimizer for the organization from the management account or a delegated administrator.
- B. Review the Reserved Instance recommendations in AWS Cost Explorer.
- C. Create AWS Budgets with alerts for each account.
- D. Enable detailed monitoring on every instance and build CloudWatch dashboards to review usage.

---

### Q30
**Task:** 2.1 · **Difficulty:** medium

A telecom operator already runs dozens of microservices on self-managed Kubernetes clusters in its own data centers. It wants a managed Kubernetes control plane on AWS for new workloads, but some services must stay on premises because of data residency rules. The operator wants the same Kubernetes tooling and a consistent operating model in both places. Which solution meets these requirements?

- A. Amazon ECS on AWS Fargate in AWS, and Amazon ECS Anywhere on premises.
- B. AWS Elastic Beanstalk with Docker in AWS, and the existing clusters on premises.
- C. AWS Lambda for new services, and the existing clusters on premises.
- D. Amazon EKS in AWS, and Amazon EKS Anywhere on premises.

---

### Q31
**Task:** 1.1 · **Difficulty:** medium

A marketing agency uses a third-party SAML 2.0 identity provider for all staff and has 15 AWS accounts in AWS Organizations. When people join or leave, their AWS access must be granted or removed automatically from the identity provider, with no manual steps in AWS. Which solution meets these requirements?

- A. Create IAM users in each account with a script that runs nightly against the identity provider's user list.
- B. Configure the identity provider as the external identity source for AWS IAM Identity Center, enable automatic provisioning with SCIM, and assign permission sets to groups.
- C. Create an IAM SAML identity provider in each account and map identity provider groups to IAM roles.
- D. Use AWS Directory Service Simple AD and synchronize it with the identity provider.

---

### Q32
**Task:** 3.5 · **Difficulty:** medium

A public health agency receives daily CSV files of lab results in Amazon S3. The column layout sometimes changes. Analysts query the data with Amazon Athena, and queries are slow and expensive because they scan full CSV files. The agency wants a serverless way to keep the catalog current and convert the data to a columnar format. Which solution meets these requirements?

- A. Run an AWS Glue crawler to update the Data Catalog, and an AWS Glue ETL job that converts the CSV files to partitioned Apache Parquet.
- B. Use Amazon EMR on EC2 with a long-running cluster to convert the files to Parquet.
- C. Load the CSV files into Amazon RDS for PostgreSQL and point Athena at the database.
- D. Compress the CSV files with gzip using an S3 Lifecycle rule.

---

### Q33
**Task:** 1.2 · **Difficulty:** medium

A cryptocurrency exchange has 80 AWS accounts in AWS Organizations. The security team wants continuous threat detection that would flag EC2 instances communicating with known cryptocurrency mining pools, unusual API calls from stolen credentials, and suspicious access to S3 data, across all current and future accounts, with findings in one place. Which solution meets these requirements with the LEAST operational overhead?

- A. Deploy a host-based intrusion detection agent on every EC2 instance and send its logs to a central Amazon S3 bucket.
- B. Enable AWS Config in all accounts with conformance packs for security best practices.
- C. Enable Amazon GuardDuty with a delegated administrator account for the organization and turn on automatic enablement for new member accounts.
- D. Enable Amazon Inspector in every account and review its findings weekly.

---

### Q34
**Task:** 4.3 · **Difficulty:** medium

An agricultural cooperative stores 20 TB of harvest and sales history in Amazon RDS for PostgreSQL. Analysts run complex aggregation queries for dashboards, which are slow on the row-based database. Analysts use the system only for a few hours each week, at irregular times. The cooperative wants faster analytics at the lowest cost without managing clusters. Which solution meets these requirements?

- A. Scale the RDS instance to a larger memory-optimized class.
- B. Create an Amazon Redshift provisioned cluster with RA3 nodes that runs continuously.
- C. Add three RDS read replicas and spread the dashboard queries across them.
- D. Load the data into Amazon Redshift Serverless and point the dashboards at it.

---

### Q35
**Task:** 2.2 · **Difficulty:** hard

An airline's check-in application runs on EC2 instances behind an Application Load Balancer in three Availability Zones, with an Amazon RDS for MySQL database. Leadership requires that the loss of any one Availability Zone causes no drop in serving capacity and no manual database action. Which combination of steps will meet these requirements? (Choose two.)

- A. Run the Auto Scaling group in one Availability Zone with larger instances.
- B. Rely on the Auto Scaling group to launch replacement instances in the remaining Availability Zones after a failure.
- C. Run the Auto Scaling group across three Availability Zones with enough capacity that any two Availability Zones can handle peak load.
- D. Launch the instances in a cluster placement group.
- E. Configure the RDS database as a Multi-AZ deployment.

---

### Q36
**Task:** 3.1 · **Difficulty:** medium

A smart home company uploads device diagnostic files to Amazon S3, about 10,000 PUT requests per second, all under the same prefix (uploads/). Clients often receive HTTP 503 Slow Down errors. The data must remain stored across multiple Availability Zones. Which change will fix the errors?

- A. Enable S3 Transfer Acceleration on the bucket.
- B. Distribute objects across multiple prefixes, for example by adding a hash or device-based prefix to each key.
- C. Use multipart upload for every file.
- D. Move the bucket to the S3 Express One Zone storage class.

---

### Q37
**Task:** 1.3 · **Difficulty:** medium

A stock exchange must prove to regulators that its AWS CloudTrail logs have not been modified or deleted after delivery, even by administrators of the accounts being logged. Which combination of steps will meet these requirements? (Choose two.)

- A. Enable CloudTrail log file integrity validation on the organization trail.
- B. Send CloudTrail events to Amazon CloudWatch Logs and create a dashboard.
- C. Enable Amazon GuardDuty in all accounts.
- D. Deliver the logs to an S3 bucket in a dedicated log archive account with S3 Object Lock and a bucket policy that allows only CloudTrail to write.
- E. Deploy an AWS Config conformance pack for CloudTrail best practices.

---

### Q38
**Task:** 2.1 · **Difficulty:** medium

A pharmaceutical distributor runs its order database on Amazon RDS for PostgreSQL in us-east-1. A new analytics team in Frankfurt runs read-only queries against it and complains about latency. The queries must not affect the primary database, and the data can be a few seconds behind. Which solution meets these requirements?

- A. Enable Multi-AZ on the primary and send the analytics team's queries to the standby.
- B. Use Amazon ElastiCache in us-east-1 to cache the analytics queries.
- C. Create a cross-Region read replica in eu-central-1 and point the analytics team at it.
- D. Take a daily snapshot, copy it to eu-central-1, and restore it for the analytics team.

---

### Q39
**Task:** 4.4 · **Difficulty:** medium

A software vendor serves large installer downloads (2 GB each) from EC2 instances behind an Application Load Balancer in us-east-1. Customers worldwide download about 500 TB per month, and data transfer out from EC2 is the largest item on the bill. Which solution reduces cost the MOST?

- A. Put an Amazon CloudFront distribution in front of the ALB and cache the installer files at edge locations.
- B. Put an AWS Global Accelerator accelerator in front of the ALB.
- C. Move the files to an S3 bucket with S3 Transfer Acceleration enabled.
- D. Add more EC2 instances in other Regions and use Route 53 latency routing.

---

### Q40
**Task:** 1.1 · **Difficulty:** hard

A financial company wants a data perimeter. IAM principals in any member account must never be able to read from or write to Amazon S3 buckets, or use AWS KMS keys, that belong to accounts outside the company's AWS organization. This must hold even for developers who have administrator permissions in their accounts, and it must apply automatically to new accounts. Which solution meets these requirements?

- A. Attach a resource control policy (RCP) to the organization root that denies S3 and KMS access unless aws:PrincipalOrgID matches the organization ID.
- B. Attach an SCP to the organization root that denies S3 and KMS actions unless aws:ResourceOrgID matches the organization ID, with exceptions for required AWS-owned resources.
- C. Use IAM Access Analyzer to find buckets and keys that are shared externally and review them monthly.
- D. Enable S3 Block Public Access in every account.

---

### Q41
**Task:** 3.3 · **Difficulty:** medium

A sports betting app stores live odds in an Amazon DynamoDB table. During major games, millions of users read the same few thousand items repeatedly, and the app needs read latency in microseconds. Writes are moderate, and the team wants minimal application changes. Which solution meets these requirements?

- A. Increase the table's read capacity and switch to strongly consistent reads.
- B. Add global secondary indexes for the most popular items.
- C. Enable DynamoDB global tables in two Regions.
- D. Add a DynamoDB Accelerator (DAX) cluster and point the DynamoDB client at the DAX endpoint.

---

### Q42
**Task:** 2.2 · **Difficulty:** medium

A payment processor connects its data center to AWS with a single 10 Gbps AWS Direct Connect connection. A recent fiber cut at the Direct Connect location caused a full outage. The processor needs its private connectivity to survive the failure of an entire Direct Connect location while still delivering 10 Gbps of dedicated bandwidth. Which solution meets these requirements?

- A. Add a second 10 Gbps dedicated connection at a different Direct Connect location, terminating on a separate router in the data center.
- B. Add a second 10 Gbps connection at the same Direct Connect location in a link aggregation group (LAG).
- C. Add an AWS Site-to-Site VPN connection over the internet as the only backup path.
- D. Add a second private virtual interface on the existing connection.

---

### Q43
**Task:** 1.2 · **Difficulty:** medium

A biotech company's administrators connect to Linux EC2 instances in private subnets through a bastion host with SSH keys. The security team wants to remove the bastion, close all inbound ports, stop managing SSH keys, and log every session command to Amazon S3. Which solution meets these requirements?

- A. Move the instances to public subnets and allow SSH only from the corporate IP range.
- B. Use AWS Systems Manager Session Manager with the SSM Agent and an instance profile, with VPC endpoints for Systems Manager, and enable session logging to S3.
- C. Use EC2 Instance Connect with public IP addresses on each instance.
- D. Replace the bastion host with an AWS Client VPN endpoint and keep using SSH keys.

---

### Q44
**Task:** 4.1 · **Difficulty:** medium

An engineering firm stores 80 TB of CAD files on Amazon EFS. Files are used heavily while a project is active, and are rarely opened once the project ends, usually about 2 months after creation. Any file must still be openable when needed, with occasional slower access acceptable. Which solution reduces storage cost the MOST with the LEAST effort?

- A. Copy completed projects to Amazon S3 Glacier Deep Archive with a script and delete them from EFS.
- B. Switch the file system to Provisioned throughput mode.
- C. Configure EFS lifecycle management to move files to EFS Infrequent Access after 30 days without access and to EFS Archive after 90 days without access.
- D. Move the files to Amazon EBS Cold HDD (sc1) volumes attached to a file server instance.

---

### Q45
**Task:** 3.2 · **Difficulty:** medium

A bank's customer API uses AWS Lambda functions written in Java. Infrequent invocations suffer cold starts of several seconds while the framework initializes, which breaks the API's latency target. The bank wants to cut cold-start latency at the lowest cost without rewriting the functions. Which solution meets these requirements?

- A. Configure provisioned concurrency equal to the peak concurrency on every function.
- B. Increase the function timeout to the maximum allowed value.
- C. Rewrite the functions in Python.
- D. Enable Lambda SnapStart on published versions of the functions.

---

### Q46
**Task:** 2.1 · **Difficulty:** medium

A ride-hailing company receives GPS updates from 200,000 vehicles every few seconds. Updates for each vehicle must be processed in order. Three separate applications (pricing, dispatch, and analytics) must each read the full stream independently, and the analytics team must be able to reprocess the last 7 days of data after a bug fix. Which solution meets these requirements?

- A. Amazon Kinesis Data Streams with the vehicle ID as the partition key, a 7-day retention period, and enhanced fan-out consumers for each application.
- B. An Amazon SQS FIFO queue with the vehicle ID as the message group ID.
- C. An Amazon SNS standard topic with an SQS queue for each application.
- D. Amazon Data Firehose (Kinesis Data Firehose) delivering to Amazon S3 for each application.

---

### Q47
**Task:** 1.3 · **Difficulty:** medium

A design agency stores client assets in an S3 bucket. Staff sometimes delete or overwrite files by mistake, and the agency must be able to recover any previous version for 90 days. Legitimate deletions must still be possible, and storage cost for old versions must be controlled. Which combination of steps will meet these requirements? (Choose two.)

- A. Enable S3 Object Lock in compliance mode with a 90-day retention period.
- B. Enable S3 Versioning on the bucket.
- C. Add an S3 Lifecycle rule that permanently deletes noncurrent object versions 90 days after they become noncurrent.
- D. Enable default encryption with SSE-KMS.
- E. Enable S3 Cross-Region Replication to a second bucket without versioning.

---

### Q48
**Task:** 4.2 · **Difficulty:** easy

A property management company runs a t3.large EC2 instance 24 hours a day only to execute a Python script once an hour. The script runs for about 5 minutes, calls two APIs, and writes results to Amazon DynamoDB. Which solution is MOST cost-effective?

- A. Change the instance to a t3.nano that runs 24 hours a day.
- B. Purchase a 3-year Reserved Instance for the t3.large instance.
- C. Run the script as an AWS Lambda function invoked every hour by Amazon EventBridge Scheduler.
- D. Run the script on a Spot Instance that runs 24 hours a day.

---

### Q49
**Task:** 3.4 · **Difficulty:** hard

A logistics company runs Amazon EKS in a VPC with a 10.20.0.0/22 CIDR block. Because the Amazon VPC CNI plugin gives each pod an IP address from the VPC, the subnets are running out of addresses and new pods fail to start. The VPC is connected to other networks that already use most of the 10.0.0.0/8 range. Which solution lets the cluster keep growing with the LEAST disruption?

- A. Replace the VPC with a new VPC that has a /16 CIDR block and migrate the cluster to it.
- B. Switch all pods to host networking so that they share the node's IP address.
- C. Use larger EC2 instance types for the nodes so that each node hosts more pods.
- D. Add a secondary CIDR block from the 100.64.0.0/10 range to the VPC, create new subnets from it, and configure the pods to use those subnets.

---

### Q50
**Task:** 1.1 · **Difficulty:** hard

A large retailer has 300 member accounts in AWS Organizations. An audit found that some member accounts' root users were used for routine work. The security team wants a central, preventive control that blocks the root user in every member account from performing actions, including in accounts created later, without having to touch each account. Which solution meets these requirements with the LEAST operational overhead?

- A. Attach an SCP to the organization root that denies all actions when the calling principal is a member account's root user (aws:PrincipalArn like arn:aws:iam::*:root).
- B. Store each member account's root password in AWS Secrets Manager and rotate it every 30 days.
- C. Use AWS CloudTrail and an Amazon EventBridge rule to send an alert whenever a root user signs in.
- D. Enable MFA on every member account's root user with a hardware token stored in a central office.

---

### Q51
**Task:** 2.2 · **Difficulty:** medium

A museum serves a static virtual-tour website from an S3 bucket in eu-west-1 through Amazon CloudFront. The museum wants the website to keep working if Amazon S3 in eu-west-1 becomes unavailable, without waiting for DNS changes. Which solution meets these requirements?

- A. Enable S3 Versioning on the bucket and increase the CloudFront cache TTL to one year.
- B. Replicate the bucket to a second Region with S3 Cross-Region Replication, and configure a CloudFront origin group with the primary bucket and the replica bucket so that CloudFront fails over on errors.
- C. Create a Route 53 failover record that points to a second CloudFront distribution in another Region.
- D. Move the website to EC2 instances behind an Application Load Balancer in two Availability Zones.

---

### Q52
**Task:** 3.5 · **Difficulty:** medium

An online travel agency wants operations engineers to search application logs by keyword and see interactive dashboards within about a minute of each log event being written. Logs arrive at several thousand events per second, and the team wants managed services only. Which solution meets these requirements?

- A. Deliver logs to Amazon S3 and query them with Amazon Athena once an hour.
- B. Store logs in Amazon RDS for PostgreSQL with full-text indexes and build dashboards in Amazon Quick (QuickSight).
- C. Write logs to Amazon DynamoDB and scan the table for keywords.
- D. Stream logs through Amazon Data Firehose (Kinesis Data Firehose) to Amazon OpenSearch Service and use OpenSearch Dashboards.

---

### Q53
**Task:** 1.2 · **Difficulty:** hard

A hospital network connects its data center to AWS through a 10 Gbps dedicated AWS Direct Connect connection. A new rule requires that all traffic between the data center and its VPCs be encrypted in transit. Which options can provide that encryption? (Choose two.)

- A. Enable MACsec on the dedicated Direct Connect connection, using routers and a Direct Connect location that support it.
- B. Bundle the connection with a second connection in a link aggregation group (LAG).
- C. Use a private virtual interface with BGP MD5 authentication.
- D. Route the traffic through a Direct Connect gateway.
- E. Run an AWS Site-to-Site VPN connection over the Direct Connect connection, such as a private IP VPN on a transit virtual interface.

---

### Q54
**Task:** 4.4 · **Difficulty:** medium

A shipping data provider sells access to a public REST API built on Amazon API Gateway and AWS Lambda. A few partners send far more requests than their contracts allow, which drives up Lambda and backend costs. The provider wants to limit each partner to an agreed request rate and monthly request count. Which solution meets these requirements?

- A. Set reserved concurrency on the Lambda function to a low value.
- B. Associate an AWS WAF web ACL with a single rate-based rule for all partners.
- C. Issue an API key to each partner and associate the keys with API Gateway usage plans that set throttling limits and quotas.
- D. Enable API Gateway caching on all methods.

---

### Q55
**Task:** 2.1 · **Difficulty:** medium

A sales operations team wants account and opportunity data from Salesforce copied to Amazon S3 every hour so that it can be joined with order data in Amazon Athena. The team has no developers and wants a managed service with no custom code. Which solution meets these requirements?

- A. Write an AWS Lambda function that calls the Salesforce API every hour and writes the results to S3.
- B. Create an Amazon AppFlow flow from Salesforce to Amazon S3 on an hourly schedule.
- C. Use AWS DataSync to copy data from Salesforce to Amazon S3.
- D. Use AWS Transfer Family to receive SFTP exports from Salesforce.

---

### Q56
**Task:** 3.3 · **Difficulty:** medium

A messaging app runs a self-managed Apache Cassandra cluster on EC2 instances. Upgrades and node replacements take a lot of the team's time. The team wants to keep its Cassandra Query Language (CQL) application code and drivers and move to a serverless database that scales automatically. Which solution meets these requirements?

- A. Migrate to Amazon Keyspaces (for Apache Cassandra).
- B. Migrate to Amazon DynamoDB and rewrite the queries with the DynamoDB API.
- C. Migrate to Amazon DocumentDB.
- D. Migrate to Amazon Aurora Serverless v2.

---

### Q57
**Task:** 1.3 · **Difficulty:** hard

A central bank's payment system must keep its signing keys in a single-tenant hardware security module under the bank's exclusive control. AWS must have no access to the key material, and the bank must manage users and keys on the HSM itself through industry-standard APIs such as PKCS#11. Which solution meets these requirements?

- A. AWS KMS customer managed keys with automatic rotation.
- B. AWS KMS keys with imported key material.
- C. AWS Secrets Manager with a customer managed KMS key.
- D. An AWS CloudHSM cluster with HSMs in two Availability Zones.

---

### Q58
**Task:** 4.3 · **Difficulty:** medium

An online bookstore's Amazon RDS for MySQL database runs at 85% CPU because the same catalog and review queries run thousands of times a minute. The data changes a few times an hour. The DBA proposes moving to an instance class four times larger. Which solution is MOST cost-effective?

- A. Move to the larger instance class as proposed.
- B. Add an Amazon ElastiCache cluster and use a lazy-loading cache with a TTL for the repeated queries.
- C. Convert the database to a Multi-AZ deployment.
- D. Migrate the database to Amazon Aurora MySQL with the same instance size.

---

### Q59
**Task:** 1.1 · **Difficulty:** hard

A research consortium hosts hundreds of projects in one AWS account. New projects start every week. Researchers must access only the EC2 instances and S3 objects that belong to their own project. The security team does not want to write or update a new IAM policy for each project. Which solution meets these requirements?

- A. Create a separate IAM group and policy for each project when it starts.
- B. Create one IAM role per researcher with a policy that lists the ARNs of that researcher's resources.
- C. Tag resources and principals with a project tag, and use one policy whose conditions require aws:ResourceTag/project to match aws:PrincipalTag/project.
- D. Move each project to its own VPC and use security groups to separate them.

---

### Q60
**Task:** 2.2 · **Difficulty:** medium

An insurance call center stores call recordings in Amazon S3. Managers want a text transcript of each call and a positive, negative, or neutral sentiment score for each one, using managed AI services with no machine learning expertise. Which combination of services will meet these requirements? (Choose two.)

- A. Amazon Polly.
- B. Amazon Transcribe.
- C. Amazon Translate.
- D. Amazon Comprehend.
- E. Amazon Textract.

---

### Q61
**Task:** 3.2 · **Difficulty:** hard

An energy company runs tightly coupled computational fluid dynamics simulations that use MPI across 64 EC2 instances. The simulations are limited by communication latency between nodes. Which configuration gives the BEST performance?

- A. HPC-optimized instances with Elastic Fabric Adapter (EFA) in a cluster placement group.
- B. General purpose instances in a spread placement group across three Availability Zones.
- C. Memory-optimized instances in a partition placement group.
- D. Compute-optimized instances in an Auto Scaling group across multiple Availability Zones behind a Network Load Balancer.

---

### Q62
**Task:** 2.1 · **Difficulty:** medium

A startup is building a recipe-planning web app. Traffic is unpredictable and is close to zero at night. The founders want no servers to manage, automatic scaling, and a near-zero bill when nobody is using the app. Which combination of services will meet these requirements? (Choose three.)

- A. Host the single-page front end in Amazon S3 and serve it through Amazon CloudFront.
- B. Run the API on EC2 instances in an Auto Scaling group.
- C. Implement the API with Amazon API Gateway and AWS Lambda.
- D. Store data in Amazon RDS for PostgreSQL in a Multi-AZ deployment.
- E. Store data in Amazon DynamoDB with on-demand capacity mode.
- F. Use an Application Load Balancer as the entry point for the API.

---

### Q63
**Task:** 1.2 · **Difficulty:** medium

A ticketing platform runs workloads on EC2 instances, container images in Amazon ECR, and AWS Lambda functions. The security team needs continuous, automated scanning for software vulnerabilities and unintended network exposure, with findings prioritized by risk. Which service meets these requirements?

- A. Amazon Macie.
- B. Amazon GuardDuty.
- C. AWS Trusted Advisor.
- D. Amazon Inspector.

---

### Q64
**Task:** 4.1 · **Difficulty:** medium

A film studio must move 60 TB of project files from an on-premises NFS server to Amazon S3 within three weeks. The studio has a 1 Gbps internet connection that is about 70% idle, and it wants the transfer to be automated, encrypted, and verified for integrity. Which solution is MOST cost-effective?

- A. Install an AWS DataSync agent on premises and run a DataSync task from the NFS share to the S3 bucket.
- B. Order AWS Snowball Edge devices and ship the data to AWS.
- C. Set up a 10 Gbps AWS Direct Connect dedicated connection for the migration.
- D. Copy the files with the AWS CLI to an S3 bucket with S3 Transfer Acceleration enabled.

---

### Q65
**Task:** 3.1 · **Difficulty:** medium

An animation studio renders frames on EC2 instances. Each render job needs several terabytes of scratch space with the highest possible random I/O performance and the lowest latency. The scratch data can be regenerated if lost, and finished frames are written to Amazon S3. Which storage option is MOST appropriate?

- A. Amazon EBS Provisioned IOPS SSD (io2) volumes.
- B. Amazon EFS with Elastic throughput.
- C. NVMe instance store volumes on storage-optimized instances.
- D. Amazon S3 Express One Zone directory buckets mounted as a file system.
