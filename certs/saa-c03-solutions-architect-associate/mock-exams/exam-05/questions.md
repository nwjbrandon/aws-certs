# Mock Exam 05: Questions

SAA-C03 · Mock Exam 05 · 65 questions · 130 minutes · pass 720/1000 (≈72%)

Theme: regulated industries, multi-account governance and global multi-Region systems. This is the hardest mock exam in the set. Answers in [answers.md](answers.md).

---

### Q1
**Task:** 1.1 · **Difficulty:** hard

A bank runs 400 AWS accounts in AWS Organizations. To prevent data exfiltration, IAM principals in every member account must be able to use Amazon S3 buckets and AWS KMS keys only if those resources belong to the bank's organization. Copying data to a personal or third-party bucket must fail wherever the request is made from, including the console and the internet. Which solution meets these requirements with the LEAST operational overhead?

- A. Attach a resource control policy (RCP) to the root that denies s3:* and kms:* when aws:PrincipalOrgID is not the organization ID.
- B. Attach a service control policy (SCP) to the root that denies s3:* and kms:* when aws:ResourceOrgID is not the organization ID, with exceptions for required AWS-owned resources.
- C. Enable S3 Block Public Access at the organization level and use an AWS Config rule to flag buckets that are shared externally.
- D. Add VPC endpoint policies to the S3 gateway endpoints in every VPC that allow access only to the organization's buckets.

---

### Q2
**Task:** 2.2 · **Difficulty:** hard

A payments company is building a ledger service on Amazon DynamoDB for users in two AWS Regions. Application instances in each Region must write locally with single-digit millisecond latency. The ledger uses DynamoDB transactions (TransactWriteItems) to update two items together. If a Region fails, the business accepts losing up to a few seconds of the most recent writes. Which solution meets these requirements?

- A. Create a DynamoDB global table in the two Regions using the default multi-Region eventual consistency mode.
- B. Use a single-Region DynamoDB table with point-in-time recovery and AWS Backup cross-Region copies every hour.
- C. Create a DynamoDB global table configured for multi-Region strong consistency in three Regions, or in two Regions plus a witness Region.
- D. Migrate the ledger to an Amazon Aurora global database and run reads in the secondary Region.

---

### Q3
**Task:** 3.4 · **Difficulty:** medium

A brokerage distributes a real-time market data feed to clients worldwide over a custom UDP protocol. The service runs behind Network Load Balancers in three AWS Regions. Clients' firewalls only allow a short, fixed list of destination IP addresses, and the company wants traffic to enter the AWS network as close to each client as possible and to fail over between Regions in seconds. Which solution meets these requirements?

- A. Create an AWS Global Accelerator standard accelerator with a UDP listener and an endpoint group in each Region that points to the Network Load Balancer.
- B. Create an Amazon CloudFront distribution with the three Network Load Balancers in an origin group.
- C. Create Amazon Route 53 latency-based records that point to the three Network Load Balancers and publish their IP addresses to clients.
- D. Replace the Network Load Balancers with Application Load Balancers and publish the Elastic IP addresses of the load balancers to clients.

---

### Q4
**Task:** 1.3 · **Difficulty:** hard

A broker-dealer must store trade confirmations in Amazon S3 in write-once-read-many (WORM) form for 7 years. No user, including the account root user, may delete or overwrite a confirmation during the retention period. Separately, the legal team must be able to preserve specific objects indefinitely when litigation starts, and release them when it ends. Which combination of actions meets these requirements? (Choose two.)

- A. Enable S3 Object Lock in governance mode with a default retention period of 7 years.
- B. Enable S3 Object Lock in compliance mode with a default retention period of 7 years on a versioned bucket.
- C. Create an S3 Lifecycle rule that expires current versions after 7 years and denies DeleteObject in the bucket policy.
- D. Place an Object Lock legal hold on the affected object versions when litigation starts, and remove it when litigation ends.
- E. Enable MFA delete on the bucket and keep the root user's MFA device in a safe.

---

### Q5
**Task:** 4.4 · **Difficulty:** medium

A company connects 30 VPCs in one Region through an AWS Transit Gateway. A cost review shows that two of the VPCs, an analytics VPC and a data VPC, exchange about 200 TB each month through the transit gateway. Most of their instances run in the same Availability Zones. All other traffic patterns are small. What should a solutions architect do to reduce cost the MOST without disrupting the other VPCs?

- A. Move the analytics and data VPCs to a separate transit gateway with its own route table.
- B. Route the traffic between the two VPCs through a NAT gateway in each VPC instead of the transit gateway.
- C. Expose the data service through AWS PrivateLink and create an interface endpoint in the analytics VPC.
- D. Create a VPC peering connection between the two VPCs, add more-specific routes for each other's CIDR, and keep the transit gateway for everything else.

---

### Q6
**Task:** 1.1 · **Difficulty:** medium

An administrator in a member account of AWS Organizations applied an S3 bucket policy that denies all actions to all principals. Administrators who use the OrganizationAccountAccessRole from the management account can no longer read, change or delete the bucket policy. Which approach restores access to the bucket?

- A. Use the OrganizationAccountAccessRole with an added s3:DeleteBucketPolicy permission.
- B. Use the member account's root user to delete the bucket policy, either by signing in as root or, if centralized root access management is enabled, through a privileged root session from the management account.
- C. Attach an SCP to the member account that allows s3:DeleteBucketPolicy.
- D. Delete the bucket from the management account's S3 console.

---

### Q7
**Task:** 2.1 · **Difficulty:** medium

A lender automates loan applications. After automated credit checks, a compliance officer must review each application in an internal web tool. The review can take up to 5 days. When the officer approves or rejects the application, the process must continue from where it stopped. The company wants a managed, auditable solution with the least custom code. Which solution meets these requirements?

- A. Use an AWS Step Functions Express workflow that waits for the officer's decision.
- B. Use an AWS Lambda function that polls a DynamoDB table for the decision every minute until it is recorded.
- C. Use an AWS Step Functions Standard workflow with a task that uses the .waitForTaskToken pattern, and have the web tool call SendTaskSuccess or SendTaskFailure with the token.
- D. Put each application in an Amazon SQS queue with a delivery delay that covers the review period.

---

### Q8
**Task:** 3.5 · **Difficulty:** hard

A healthcare company keeps a data lake in Amazon S3 in a central governance account, catalogued in the AWS Glue Data Catalog. Analysts in 12 consumer accounts query the data with Amazon Athena. Columns that contain patient identifiers must be hidden from most consumer accounts, and the governance team wants to grant access by classification rather than table by table. Data must not be copied. Which solution meets these requirements?

- A. Register the S3 locations with AWS Lake Formation, assign LF-Tags to databases, tables and columns, and grant tag-based permissions to the consumer accounts, which query through resource links in their own catalogs.
- B. Add a bucket policy that grants the consumer accounts s3:GetObject, and add a Glue Data Catalog resource policy that grants glue:GetTable to them.
- C. Use S3 Cross-Region Replication to copy a de-identified version of the data to a bucket in each consumer account.
- D. Load the data into an Amazon Redshift cluster in the governance account and create a separate view for each consumer account.

---

### Q9
**Task:** 1.2 · **Difficulty:** hard

A company routes all traffic between spoke VPCs through a central inspection VPC by using AWS Transit Gateway. The inspection VPC has AWS Network Firewall endpoints in two Availability Zones. Stateful rules are randomly dropping TCP sessions between spokes whose workloads run in different Availability Zones. Sessions within one Availability Zone work. What should a solutions architect do to fix the problem?

- A. Add security group rules in the spoke VPCs that allow return traffic from the firewall endpoints.
- B. Remove one firewall endpoint so that all traffic goes through a single Availability Zone.
- C. Enable route propagation from the inspection VPC attachment to all transit gateway route tables.
- D. Enable appliance mode on the transit gateway attachment for the inspection VPC.

---

### Q10
**Task:** 4.1 · **Difficulty:** medium

A pension fund must keep scanned member documents for 10 years after an account closes. After 90 days, the documents are almost never read. Auditors occasionally ask for a document and accept delivery within 72 hours. The data must survive the loss of an Availability Zone. Which storage approach is MOST cost-effective?

- A. Keep the documents in S3 Standard-Infrequent Access for the full period.
- B. Use an S3 Lifecycle rule to transition the documents to S3 One Zone-Infrequent Access after 90 days.
- C. Use an S3 Lifecycle rule to transition the documents to S3 Glacier Instant Retrieval after 90 days.
- D. Use an S3 Lifecycle rule to transition the documents to S3 Glacier Deep Archive after 90 days.

---

### Q11
**Task:** 2.2 · **Difficulty:** medium

A trading platform uses an Amazon Aurora MySQL global database with the primary cluster in eu-west-1 and a secondary cluster in eu-central-1. Regulators require a quarterly drill in which the primary role moves to eu-central-1 for a week and then returns, with no data loss and with replication kept intact. Which approach meets these requirements with the LEAST effort?

- A. Use the Aurora global database switchover operation to make eu-central-1 the primary, and switch back the same way after the drill.
- B. Detach the eu-central-1 cluster from the global database, promote it to a standalone cluster, and re-add eu-west-1 as a secondary after the drill.
- C. Take a snapshot of the primary cluster, copy it to eu-central-1, and restore it as the new primary.
- D. Create a cross-Region read replica in eu-central-1 and promote it at the start of the drill.

---

### Q12
**Task:** 1.1 · **Difficulty:** hard

A pharmaceutical company has 60 AWS accounts in AWS Organizations and uses Microsoft Entra ID for its 8,000 employees. It wants employees to sign in once with their corporate identity, receive access to accounts according to their Entra ID group, and lose access automatically when they leave. Which combination of steps meets these requirements with the LEAST operational overhead? (Choose two.)

- A. Create an IAM SAML identity provider and federated IAM roles in each of the 60 accounts.
- B. Deploy AWS Managed Microsoft AD and create a forest trust with the on-premises Active Directory.
- C. Configure Entra ID as the external identity provider for IAM Identity Center, and enable SCIM automatic provisioning of users and groups.
- D. Create an Amazon Cognito identity pool that trusts Entra ID and issues credentials for each account.
- E. Create permission sets in IAM Identity Center and assign them to the synchronized groups for the required accounts.

---

### Q13
**Task:** 3.3 · **Difficulty:** medium

A global e-commerce company runs an Amazon Aurora PostgreSQL global database with the primary in us-east-1 and secondaries in eu-west-1 and ap-southeast-2. Application servers in the secondary Regions read locally, but they also make occasional writes, such as updating a user's preferences. The company does not want to change the application to send those writes to us-east-1. Which solution meets these requirements?

- A. Create cross-Region read replicas in the two Regions and route writes to the replicas.
- B. Enable write forwarding on the secondary clusters of the Aurora global database.
- C. Migrate user preferences to an Amazon ElastiCache global datastore.
- D. Replace the Aurora global database with Amazon DynamoDB global tables.

---

### Q14
**Task:** 4.2 · **Difficulty:** medium

A media group has 25 accounts under one AWS Organizations management account. Its steady compute usage is about $40 per hour, but workloads move often between Amazon EC2 instance families, between Regions, and from EC2 to AWS Fargate and AWS Lambda. Which purchase gives the largest savings that still apply after these moves?

- A. EC2 Instance Savings Plans purchased in each member account.
- B. Standard Reserved Instances for the current instance types, purchased in the management account.
- C. Convertible Reserved Instances in each Region, exchanged whenever the instance family changes.
- D. A Compute Savings Plan purchased in the management account, with discount sharing turned on across the organization.

---

### Q15
**Task:** 1.3 · **Difficulty:** hard

A fintech encrypts sensitive fields on the client side in us-east-1 before it stores records in DynamoDB global tables. The same records must be decrypted by the application in eu-west-1 if us-east-1 is unavailable, without any cross-Region call to AWS KMS. Which solution meets these requirements with the LEAST operational overhead?

- A. Create an AWS KMS multi-Region primary key in us-east-1 and a replica key in eu-west-1, and decrypt with the local key in each Region.
- B. Create a single-Region KMS key in each Region with the same alias, and use the alias in the application.
- C. Import the same key material into a single-Region KMS key in each Region.
- D. Create an AWS CloudHSM cluster in each Region and synchronize the keys between the clusters.

---

### Q16
**Task:** 2.1 · **Difficulty:** hard

A clearing house receives settlement files from 200 partner banks over SFTP. Partners authenticate with SSH keys and allow outbound connections only to a fixed set of IP addresses. Each file must land in an encrypted Amazon S3 bucket and start a multi-step validation workflow automatically. The company wants to avoid managing servers. Which combination of steps meets these requirements? (Choose two.)

- A. Create an AWS Transfer Family SFTP server with a VPC-hosted, internet-facing endpoint that uses Elastic IP addresses, with S3 as the storage backend.
- B. Run an SFTP server on Amazon EC2 instances in an Auto Scaling group behind a Network Load Balancer with Elastic IP addresses.
- C. Create an AWS Transfer Family SFTP server with a public endpoint and give partners the endpoint's current IP addresses.
- D. Configure AWS DataSync agents at each partner bank to copy files to the S3 bucket every hour.
- E. Turn on Amazon EventBridge notifications for the bucket and create a rule that starts an AWS Step Functions state machine for each new object.

---

### Q17
**Task:** 3.1 · **Difficulty:** medium

An aerospace manufacturer stores controlled engineering data on file shares that both Windows workstations (SMB) and Linux compute clusters (NFS) must access at the same time. The company is moving the shares to AWS and needs a replicated copy in a second Region with an RPO of minutes for disaster recovery. Which solution meets these requirements?

- A. Amazon FSx for Windows File Server with a Multi-AZ deployment and AWS Backup copies to the second Region.
- B. Amazon EFS with EFS replication to the second Region.
- C. Amazon FSx for NetApp ONTAP with SnapMirror replication to a second FSx for ONTAP file system in the other Region.
- D. Amazon FSx for Lustre linked to an S3 bucket that uses Cross-Region Replication.

---

### Q18
**Task:** 1.2 · **Difficulty:** hard

Workloads in a private subnet of a regulated VPC read and write an S3 bucket that holds customer records. The workloads must reach Amazon S3 without traversing the internet, the bucket must reject requests that do not come through the VPC, and the workloads must not be able to copy data to buckets outside the company's AWS organization. Which combination of steps meets these requirements? (Choose two.)

- A. Add a NAT gateway to the VPC and restrict the bucket policy with the NAT gateway's Elastic IP address.
- B. Create an S3 gateway endpoint with an endpoint policy that allows S3 actions only on resources where aws:ResourceOrgID equals the company's organization ID.
- C. Add outbound security group rules that allow only the S3 prefix list.
- D. Add a bucket policy statement that denies all S3 actions unless aws:SourceVpce equals the ID of the VPC endpoint.
- E. Create an interface endpoint for AWS KMS with private DNS so that S3 encryption requests stay in the VPC.

---

### Q19
**Task:** 2.2 · **Difficulty:** hard

A claims-processing application in us-east-1 reads and writes documents in an S3 bucket. For disaster recovery, a second bucket in us-west-2 receives replicas. The company needs to shift all S3 reads and writes to us-west-2 within minutes during a Regional event, without changing or redeploying the application's S3 endpoint configuration. Which solution meets these requirements?

- A. Create a Route 53 failover CNAME record that points to the bucket endpoints and change the application to use the record.
- B. Create an S3 Multi-Region Access Point over both buckets with two-way replication, configure it as active-passive, and use its failover controls during an event.
- C. Put both buckets behind an Amazon CloudFront origin group and use the distribution for reads and writes.
- D. Store the bucket name in AWS Systems Manager Parameter Store and update the parameter during an event.

---

### Q20
**Task:** 4.3 · **Difficulty:** medium

A retailer spends about $25 per hour on Amazon Aurora MySQL in one Region, on a fixed set of db.r6g instances. The workload is steady, and the retailer has no plans to change the engine, instance family or Region for at least the next 3 years. It wants the largest discount on this spend. Which option meets these requirements?

- A. Purchase a 1-year Database Savings Plan for the steady hourly database spend.
- B. Purchase DynamoDB reserved capacity for the expected workload.
- C. Purchase 3-year Aurora Reserved Instances for the current instance family in that Region.
- D. Purchase a Compute Savings Plan, which covers managed database instances.

---

### Q21
**Task:** 1.1 · **Difficulty:** hard

Developers in a sandbox account must be able to create IAM roles for their AWS Lambda functions without waiting for the security team. The security team must make sure that no role the developers create can ever have more permissions than a defined set of services, and that developers cannot remove this limit. Which solution meets these requirements?

- A. Attach an SCP to the sandbox account that denies iam:CreateRole.
- B. Use IAM Access Analyzer to review new roles weekly and delete roles with excess permissions.
- C. Give developers the AWS managed IAMFullAccess policy and turn on AWS CloudTrail alerts for role creation.
- D. Create a permissions boundary policy, and allow developers iam:CreateRole and iam:PutRolePermissionsBoundary only with a condition that requires that boundary, while denying changes to the boundary policy itself.

---

### Q22
**Task:** 3.2 · **Difficulty:** medium

A national bank must keep customer data inside its home country, where there is no AWS Region or Local Zone. It wants to run its new core banking microservices on the same AWS APIs, tools and Amazon EC2 instance types that it uses in its AWS Region, and the services need single-digit millisecond latency to an on-premises mainframe in its data center. Which solution meets these requirements?

- A. Deploy the services to the nearest AWS Region and connect with AWS Direct Connect.
- B. Deploy the services to AWS Wavelength Zones of a local telecommunications carrier.
- C. Install an AWS Outposts rack in the bank's data center and run the services on it.
- D. Run the services on AWS Snowball Edge devices in the data center.

---

### Q23
**Task:** 2.1 · **Difficulty:** medium

A securities firm has 40 producer accounts that publish business events such as TradeSettled. An audit account must receive every such event in near real time and route it to several consumers. New producer accounts are added each month through AWS Organizations. Which solution meets these requirements with the LEAST operational overhead?

- A. Create an Amazon SNS topic in each producer account and subscribe the audit account's SQS queues to all of them.
- B. Create a custom Amazon EventBridge event bus in the audit account with a resource policy that allows events:PutEvents from aws:PrincipalOrgID, and add rules in the producer accounts that target that bus.
- C. Write the events to Amazon CloudWatch Logs in each account and create subscription filters to the audit account.
- D. Have the audit account poll an Amazon SQS queue in each producer account.

---

### Q24
**Task:** 1.2 · **Difficulty:** hard

An online bank serves customers through Amazon CloudFront in front of Application Load Balancers. After a large application-layer DDoS attack, it wants AWS experts available during attacks, protection against scaling charges caused by attacks, and automatic creation of mitigation rules for HTTP floods. Which solution meets these requirements?

- A. Subscribe to AWS Shield Advanced, protect the CloudFront distribution, associate an AWS WAF web ACL, and enable automatic application layer DDoS mitigation.
- B. Rely on AWS Shield Standard and add an AWS WAF rate-based rule to the web ACL.
- C. Enable Amazon GuardDuty in all accounts and send findings to the security team.
- D. Deploy AWS Network Firewall in front of the Application Load Balancers with stateful rules that block the attack sources.

---

### Q25
**Task:** 2.2 · **Difficulty:** medium

A company runs a pilot light disaster recovery environment in us-west-2 for a production workload in us-east-1. During a DR drill, the Auto Scaling group in us-west-2 failed to launch most of its 200 instances, with errors that the vCPU limit was exceeded. Production in us-east-1 runs the same number of instances without errors. What should a solutions architect do?

- A. Purchase Reserved Instances in us-west-2 for the full fleet.
- B. Change the Auto Scaling group to use Spot Instances in us-west-2.
- C. Request an increase of the EC2 On-Demand vCPU quota in us-west-2 through Service Quotas before the next drill, because quotas apply per Region.
- D. Create a placement group in us-west-2 so that EC2 can reserve capacity for the instances.

---

### Q26
**Task:** 3.3 · **Difficulty:** medium

A card issuer wants to detect fraud rings in real time by following relationships between cardholders, devices, merchants and IP addresses, several hops deep, within milliseconds per transaction. Which database is the BEST fit?

- A. Amazon Redshift with a star schema.
- B. Amazon DynamoDB with adjacency lists.
- C. Amazon RDS for PostgreSQL with recursive SQL queries.
- D. Amazon Neptune.

---

### Q27
**Task:** 1.3 · **Difficulty:** medium

A health insurer with 200 accounts must find and report every S3 bucket that contains personal health information or national ID numbers, and must keep this view current as new buckets and objects appear, without scanning every object every day. Which solution meets these requirements?

- A. Enable Amazon GuardDuty S3 Protection in all accounts.
- B. Enable Amazon Macie for the organization with a delegated administrator account, and turn on automated sensitive data discovery.
- C. Enable Amazon Inspector in all accounts and scan the S3 buckets.
- D. Create an AWS Config rule that checks that each bucket has default encryption.

---

### Q28
**Task:** 4.1 · **Difficulty:** hard

A bank stores 900 TB in an S3 bucket in eu-west-1. Only objects under the prefix regulated/ (about 60 TB) need a disaster recovery copy in eu-central-1, where they will almost never be read. Which solution meets this requirement MOST cost-effectively?

- A. Replicate the whole bucket with Cross-Region Replication, and add a lifecycle rule in the destination that deletes objects outside regulated/.
- B. Run an S3 Batch Operations copy job every night for the regulated/ prefix.
- C. Create a Cross-Region Replication rule that filters on the regulated/ prefix and sets the replica storage class to S3 Glacier Instant Retrieval.
- D. Create an S3 Multi-Region Access Point over two buckets so that requests go to the nearer bucket.

---

### Q29
**Task:** 2.2 · **Difficulty:** hard

A stock exchange runs an active-passive application in two Regions. Regulators require that operators decide when to fail over, and the failover mechanism must work even when control plane APIs in the primary Region, or the Route 53 control plane, are impaired. Which solution meets these requirements?

- A. Create a Lambda function that updates Route 53 record values to the standby Region when operators run it.
- B. Use Route 53 failover routing with health checks against the primary endpoint.
- C. Change the weights of Route 53 weighted records in the console during an event.
- D. Use Amazon Application Recovery Controller (ARC) routing controls attached to Route 53 health checks, and change routing control states through the highly available cluster endpoints.

---

### Q30
**Task:** 1.1 · **Difficulty:** medium

A hospital wants a third-party compliance SaaS vendor to scan its AWS account configuration with read-only access. The vendor serves many customers from its own AWS account and gives each customer a unique identifier. The hospital wants to avoid long-term credentials and to prevent the confused deputy problem. Which solution meets these requirements?

- A. Create an IAM role that trusts the vendor's AWS account, requires the hospital's unique identifier in an sts:ExternalId condition, and has a read-only policy.
- B. Create an IAM user with the ReadOnlyAccess policy and give its access keys to the vendor.
- C. Create an IAM role that trusts the vendor's AWS account with no conditions and has a read-only policy.
- D. Create a user for the vendor in IAM Identity Center with a read-only permission set and share the password.

---

### Q31
**Task:** 3.5 · **Difficulty:** medium

A trading firm streams order events through Amazon Kinesis Data Streams. Five consumer applications (risk, surveillance, audit and two analytics jobs) read the same stream. Since the fifth consumer was added, all consumers show rising latency and ReadProvisionedThroughputExceeded errors, although the producers are well below the write limits. Which change fixes the problem with the least effect on the producers?

- A. Replace the stream with an Amazon Data Firehose stream.
- B. Register the consumers as enhanced fan-out consumers so that each gets its own read throughput per shard.
- C. Increase the stream's data retention period to 7 days.
- D. Replace the stream with an Amazon SQS standard queue.

---

### Q32
**Task:** 2.1 · **Difficulty:** medium

A government agency exposes an internal REST API through Amazon API Gateway. The API must not be reachable from the internet. Only applications in three VPCs, which belong to two other AWS accounts, may call it. Which solution meets these requirements?

- A. Create an edge-optimized API and use an AWS WAF IP set that allows the VPCs' NAT gateway addresses.
- B. Create a Regional API and use a Lambda authorizer that checks the caller's source IP.
- C. Create a private API, create execute-api interface VPC endpoints in the three VPCs, and add a resource policy that allows only those endpoint IDs.
- D. Create a Regional API and connect the VPCs to the API's account with VPC peering.

---

### Q33
**Task:** 4.4 · **Difficulty:** hard

A company has one 10 Gbps AWS Direct Connect connection. It needs private connectivity from its data center to 45 VPCs in many accounts across three Regions, and expects to add more VPCs. It wants to keep the number of virtual interfaces and connections to a minimum and avoid buying more circuits. Which combination of steps meets these requirements? (Choose two.)

- A. Create a private virtual interface on the connection for each VPC.
- B. Order a Direct Connect connection in each of the three Regions.
- C. Create a transit virtual interface on the existing connection to a Direct Connect gateway.
- D. Associate the Direct Connect gateway with a transit gateway in each Region, and share each transit gateway with the VPC owners' accounts through AWS RAM.
- E. Create an AWS Site-to-Site VPN connection from the data center to each VPC.

---

### Q34
**Task:** 1.2 · **Difficulty:** medium

An application in us-east-1 reads its database credentials from AWS Secrets Manager. Secrets Manager rotates them every 30 days. The disaster recovery copy of the application in us-west-2 must be able to read the current credentials even if us-east-1 is unavailable. Which solution meets these requirements with the LEAST operational overhead?

- A. Create a SecureString parameter in Parameter Store in us-west-2 and update it with a Lambda function after each rotation.
- B. Replicate the secret to us-west-2 with Secrets Manager multi-Region secret replication.
- C. Create a separate secret in us-west-2 with its own rotation schedule.
- D. Store the credentials in the application's container image in both Regions.

---

### Q35
**Task:** 2.2 · **Difficulty:** medium

A credit union runs 40 legacy Windows and Linux servers on premises that cannot be re-architected. It needs disaster recovery on AWS with an RPO of seconds and an RTO of minutes, and it wants to avoid paying for full-size servers on AWS until a failover happens. Which solution meets these requirements?

- A. Use AWS Elastic Disaster Recovery to replicate the servers continuously to a low-cost staging area and launch recovery instances during a failover.
- B. Use AWS Application Migration Service and leave the servers in test mode.
- C. Use AWS Backup for the on-premises servers with a daily backup plan.
- D. Use AWS Storage Gateway Volume Gateway in cached mode and take EBS snapshots every hour.

---

### Q36
**Task:** 3.4 · **Difficulty:** medium

A health app runs identical stacks behind Application Load Balancers in eu-central-1 and us-east-1. Under EU data protection rules, requests from users in Europe must always be served by eu-central-1. All other users should be served by us-east-1. Which Amazon Route 53 configuration meets these requirements?

- A. Latency-based records for both Regions.
- B. Geoproximity records with a positive bias for eu-central-1.
- C. Geolocation records: a Europe continent record that points to eu-central-1, and a default record that points to us-east-1.
- D. Weighted records with 50% to each Region and an Amazon CloudFront geo restriction.

---

### Q37
**Task:** 1.3 · **Difficulty:** hard

After a ransomware incident at a peer company, a bank wants its AWS Backup recovery points to be immutable. They must remain recoverable even if the production account is fully compromised, and they must be restorable from an account that production administrators cannot access. Which solution meets these requirements?

- A. Apply AWS Backup Vault Lock in governance mode to the vault in the production account.
- B. Copy EBS snapshots to a second Region in the production account and enable Recycle Bin.
- C. Enable S3 Versioning on a bucket in the production account and export backups to it.
- D. Use AWS Backup cross-account copy to send recovery points to a vault in a dedicated backup account, and lock that vault with AWS Backup Vault Lock in compliance mode.

---

### Q38
**Task:** 4.2 · **Difficulty:** hard

A software company's organization has production accounts that run steady 24/7 EC2 workloads, and development accounts whose EC2 instances also run 24/7 but are used only about 50 hours a week. Development workloads can be stopped at night. Which combination of actions reduces compute cost the MOST without affecting production availability? (Choose two.)

- A. Buy a Compute Savings Plan sized to the steady production baseline.
- B. Buy 3-year Reserved Instances for all development instances.
- C. Stop development instances outside working hours with the AWS Systems Manager Quick Setup Resource Scheduler.
- D. Move production instances to Dedicated Hosts.
- E. Run the production fleet on Spot Instances with a capacity-optimized allocation strategy.

---

### Q39
**Task:** 2.1 · **Difficulty:** hard

A payment processor receives about 8,000 payment instructions per second. Instructions for the same customer account must be processed strictly in order and exactly once. Instructions for different accounts should be processed in parallel by a fleet of workers. Which solution meets these requirements?

- A. An Amazon SQS standard queue, with a sequence number in each message that workers check.
- B. An Amazon SQS FIFO queue in which every message uses the same message group ID.
- C. An Amazon SQS FIFO queue with high throughput mode enabled, the customer account ID as the message group ID, and a deduplication ID per instruction.
- D. An Amazon Kinesis data stream with one shard, read by one consumer.

---

### Q40
**Task:** 1.1 · **Difficulty:** hard

A company uses AWS Control Tower. Its teams deploy with AWS CloudFormation. The security team wants to stop noncompliant resources, such as S3 buckets without versioning or RDS instances without encryption, from being created at all, instead of finding them after deployment. Which solution meets this requirement with the LEAST custom development?

- A. Enable Control Tower detective controls and remediate findings with AWS Systems Manager Automation.
- B. Enable Control Tower proactive controls, which run as CloudFormation hooks and fail noncompliant resources before they are provisioned.
- C. Write SCPs that deny s3:CreateBucket unless versioning is enabled in the request.
- D. Use AWS Config conformance packs with automatic remediation in each account.

---

### Q41
**Task:** 3.1 · **Difficulty:** hard

A genomics laboratory's instruments write output files to an SMB share in the lab. The files must end up as objects in Amazon S3 for analysis, and the instruments need low-latency local access to files written in the last few days. The laboratory is a new AWS customer. Which solution meets these requirements?

- A. Deploy Amazon S3 File Gateway in the lab and point the instruments at its SMB share.
- B. Deploy Amazon FSx File Gateway in the lab in front of an FSx for Windows File Server file system.
- C. Deploy Storage Gateway Volume Gateway in stored mode and share the volume over SMB.
- D. Run an AWS DataSync task every night to copy the local share to Amazon S3.

---

### Q42
**Task:** 2.2 · **Difficulty:** hard

An insurer needs disaster recovery in a second Region for a web application backed by Amazon Aurora MySQL. The business requires an RPO of 1 minute and an RTO of 15 minutes, and wants to keep the standby cost well below that of production. Which combination meets these requirements? (Choose two.)

- A. Run full-scale production capacity in both Regions with Route 53 latency routing.
- B. Add the second Region as a secondary cluster of an Aurora global database.
- C. Take Aurora snapshots every 12 hours and copy them to the second Region.
- D. Keep only AMIs and an AWS CloudFormation template in the second Region, and create the stack during a disaster.
- E. Run a scaled-down copy of the application tier in the second Region behind a load balancer and scale it out during failover.

---

### Q43
**Task:** 4.3 · **Difficulty:** medium

A regulated lender must keep a monthly backup of its Amazon RDS for PostgreSQL database for 7 years, and must be able to restore any of them as a working database within a few hours. Daily backups are needed only for 30 days. Which solution meets these requirements with the LEAST operational overhead?

- A. Set the RDS automated backup retention period to 7 years.
- B. Create an AWS Backup plan with a daily rule that keeps backups for 30 days and a monthly rule that keeps backups for 7 years.
- C. Write a Lambda function that creates a manual snapshot each month and deletes snapshots older than 7 years.
- D. Export a monthly snapshot to Amazon S3 in Parquet format and transition it to S3 Glacier Deep Archive.

---

### Q44
**Task:** 1.2 · **Difficulty:** medium

A clearing bank has a 100 Gbps dedicated AWS Direct Connect connection. A new regulation requires that all traffic over the link be encrypted in transit at close to the full line rate, without adding encryption appliances in AWS. Which solution meets these requirements?

- A. Create AWS Site-to-Site VPN tunnels over a public virtual interface.
- B. Require TLS in every application that uses the connection.
- C. Enable MAC Security (MACsec) on the dedicated connection with a supported router on premises.
- D. Order a hosted connection from a Direct Connect partner and enable AWS KMS encryption on the virtual interface.

---

### Q45
**Task:** 3.2 · **Difficulty:** medium

A bank runs a nightly risk calculation that consists of about 10,000 containerized jobs. Each job runs for 30 minutes to 2 hours, some jobs depend on others, and regulatory jobs must run before exploratory jobs. The bank wants to use Spot capacity where possible and On-Demand capacity when needed, without managing a scheduler. Which solution meets these requirements?

- A. Run each job as an AWS Lambda function started by Amazon EventBridge.
- B. Run the jobs as Spark steps on a long-running Amazon EMR cluster.
- C. Run the jobs as Amazon ECS services with a desired count of 1.
- D. Use AWS Batch with job queues of different priorities, Spot and On-Demand compute environments, and job dependencies.

---

### Q46
**Task:** 2.1 · **Difficulty:** medium

An insurance platform ingests events through a custom Amazon EventBridge event bus in us-east-1. Producers must keep sending events to the same endpoint if us-east-1 has a problem, with events routed to a bus in us-west-2 automatically, and the company wants the events replicated to the secondary Region during normal operation. Which solution meets these requirements with the LEAST custom code?

- A. Publish every event to an Amazon SNS topic with subscriptions in both Regions.
- B. Create an EventBridge global endpoint with a Route 53 health check and event replication enabled, and have producers send to the endpoint.
- C. Change the producers to send each event to both event buses.
- D. Create an Amazon SQS queue in each Region and use a Lambda function to copy events between them.

---

### Q47
**Task:** 1.3 · **Difficulty:** medium

A company runs microservices in 30 accounts that authenticate each other with mutual TLS using private certificates for internal domain names. The security team wants one controlled certificate authority, and wants certificates to renew automatically before they expire. Which solution meets these requirements with the LEAST operational overhead?

- A. Create an AWS Private CA in a central security account, share it with the other accounts through AWS RAM, and request private certificates from it with AWS Certificate Manager (ACM) in each account.
- B. Generate self-signed certificates and store them in AWS Secrets Manager with a rotation function.
- C. Request ACM public certificates for the internal domain names with DNS validation.
- D. Create a certificate authority on an AWS CloudHSM cluster and issue certificates with a custom script.

---

### Q48
**Task:** 4.1 · **Difficulty:** medium

A holding company with 80 accounts must charge storage and compute costs back to cost centers. Cost reports show many resources tagged with misspelled or missing cost-center values, such as Finance, finance and FIN. Which solution meets the chargeback requirement with the LEAST operational overhead?

- A. Create a separate AWS account for every cost center and move resources between accounts.
- B. Use AWS Cost Explorer filtered by service and allocate the costs by hand each month.
- C. Use an AWS Organizations tag policy that defines the allowed cost-center values and enforces them, and activate the cost-center tag as a cost allocation tag in the management account.
- D. Create an AWS Budgets budget for each cost center.

---

### Q49
**Task:** 3.3 · **Difficulty:** hard

A fintech is building a globally available account service on a PostgreSQL-compatible relational database. The schema relies on foreign key constraints and the PostGIS extension. Applications in a second Region must be able to submit writes through their local database endpoint, and reads there may lag by about a second. If the primary Region fails, the company needs a managed cross-Region failover with an RPO of about 1 second and an RTO of minutes. Which solution meets these requirements?

- A. Amazon Aurora DSQL with a multi-Region cluster.
- B. Amazon DynamoDB global tables with multi-Region strong consistency.
- C. Amazon RDS for PostgreSQL with a cross-Region read replica.
- D. An Amazon Aurora PostgreSQL global database with write forwarding enabled in the secondary Region.

---

### Q50
**Task:** 1.1 · **Difficulty:** hard

A European bank must restrict all member accounts to eu-west-1 and eu-central-1. Global services such as IAM, Amazon CloudFront, Amazon Route 53 and AWS Support must keep working, and a single break-glass role named OrgSecurityBreakGlass must be able to act in any Region. Which combination of policy elements meets these requirements? (Choose two.)

- A. An SCP Deny statement that uses NotAction to exempt the global services and applies when aws:RequestedRegion is not eu-west-1 or eu-central-1.
- B. Attaching the SCP to the management account so that it also covers the organization's administrators.
- C. A permissions boundary on every IAM role in each member account that allows only the two Regions.
- D. A condition in the same SCP statement that excludes principals whose aws:PrincipalARN matches the OrgSecurityBreakGlass role.
- E. An AWS Config rule that reports resources created outside the two Regions.

---

### Q51
**Task:** 2.2 · **Difficulty:** medium

A company uses Route 53 failover routing between two Regions. The primary Region's health depends on an internal service in private subnets that Route 53 health checkers cannot reach. The internal service already publishes a custom Amazon CloudWatch metric for successful requests. How should the company make failover depend on that service's health?

- A. Open the internal service's security group to the Route 53 health checker IP ranges and assign public IP addresses.
- B. Create a calculated health check with no child health checks.
- C. Create a CloudWatch alarm on the custom metric, and create a Route 53 health check that monitors the state of the alarm.
- D. Create a Lambda function that pings the service and deletes the primary record when it fails.

---

### Q52
**Task:** 3.5 · **Difficulty:** hard

A financial group keeps its curated data in an Amazon Redshift RA3 cluster in a central data account. Business units in other accounts, one of them in another Region, need live, read-only access to selected schemas for their own Redshift Serverless workgroups, with no copies of the data to keep in sync. Which solution meets these requirements?

- A. Unload the schemas to Amazon S3 every hour and query them with Redshift Spectrum.
- B. Share automated snapshots with the business unit accounts and restore them every day.
- C. Replicate the tables with AWS DMS to a Redshift cluster in each business unit account.
- D. Use Amazon Redshift data sharing to create datashares for the schemas and authorize the consumer accounts.

---

### Q53
**Task:** 4.4 · **Difficulty:** medium

A risk-modelling application in us-east-1 reads the same 50 TB of reference data from an S3 bucket in eu-west-1 several times a month. The data changes very little. The bill shows large inter-Region data transfer charges. Which change reduces the cost the MOST?

- A. Create an S3 gateway endpoint in the us-east-1 VPC for the eu-west-1 bucket.
- B. Replicate the bucket to us-east-1 with S3 Cross-Region Replication and read the local copy.
- C. Enable S3 Transfer Acceleration on the eu-west-1 bucket.
- D. Route the requests through a NAT gateway in us-east-1.

---

### Q54
**Task:** 1.2 · **Difficulty:** hard

A company with 150 accounts in AWS Organizations must make sure that every Application Load Balancer and CloudFront distribution, including those in accounts created in the future, has a common set of AWS WAF managed rules, managed from one place. Which combination of prerequisites must be in place to do this with AWS Firewall Manager? (Choose two.)

- A. An AWS Shield Advanced subscription in every account.
- B. A Firewall Manager administrator account designated for the organization.
- C. AWS Config enabled in each member account and Region that Firewall Manager must protect.
- D. A web ACL created by hand in each member account.
- E. AWS Security Hub enabled with a delegated administrator.

---

### Q55
**Task:** 2.1 · **Difficulty:** medium

A document-processing service runs as Amazon ECS tasks on AWS Fargate in three Availability Zones. All tasks must read and write the same set of files through a POSIX file system, and the files must persist when tasks are replaced. Which storage meets these requirements?

- A. An Amazon EFS file system mounted in the task definitions.
- B. An Amazon EBS volume attached to each task through the ECS task definition.
- C. Fargate ephemeral storage increased to 200 GiB.
- D. An Amazon S3 bucket mounted by each task as a block device.

---

### Q56
**Task:** 3.4 · **Difficulty:** medium

A regulatory reporting SaaS provider must offer its API privately to about 500 customer VPCs in different AWS accounts. Many customers use overlapping CIDR ranges, including 10.0.0.0/16. Traffic must not traverse the internet. Which solution meets these requirements?

- A. Create a VPC peering connection with each customer VPC.
- B. Put the API behind a Network Load Balancer, create a VPC endpoint service (AWS PrivateLink), and let customers create interface endpoints.
- C. Attach all customer VPCs to a shared AWS Transit Gateway.
- D. Put the API behind an internet-facing Application Load Balancer with an AWS WAF IP allow list.

---

### Q57
**Task:** 4.2 · **Difficulty:** medium

The central cloud team of a company with 200 accounts wants one view of over-provisioned and under-provisioned EC2 instances, Auto Scaling groups, EBS volumes and Lambda functions across all accounts, with right-sizing recommendations based on utilization. Which solution meets these requirements with the LEAST effort?

- A. Build a CloudWatch cross-account dashboard of CPU utilization for every instance.
- B. Use the Reserved Instance recommendations in AWS Cost Explorer.
- C. Opt in to AWS Compute Optimizer for the whole organization and view the recommendations from the management account or a delegated administrator account.
- D. Enable AWS Trusted Advisor with the Basic Support plan in each account.

---

### Q58
**Task:** 1.3 · **Difficulty:** hard

A central bank's policy says that encryption keys for its S3 and EBS data must be generated and stored in single-tenant hardware security modules validated at FIPS 140 Level 3, under the bank's exclusive control. The bank still wants S3 and EBS to encrypt data transparently through their normal AWS KMS integration. Which solution meets these requirements?

- A. Use AWS KMS customer managed keys with automatic rotation.
- B. Use AWS KMS keys with imported key material.
- C. Use AWS managed keys for Amazon S3 and Amazon EBS.
- D. Use an AWS KMS custom key store backed by an AWS CloudHSM cluster that the bank controls.

---

### Q59
**Task:** 2.2 · **Difficulty:** medium

A bank's support team stores millions of customer chat transcripts in Amazon S3. Before the transcripts are shared with an analytics vendor, names, account numbers and other personal data must be found and redacted. The bank has no machine learning expertise. Which solution meets these requirements with the LEAST operational overhead?

- A. Use Amazon Comprehend PII detection to find and redact personal data in the transcripts.
- B. Train a custom entity recognition model in Amazon SageMaker AI.
- C. Use Amazon Textract to extract the personal data.
- D. Use Amazon Macie to delete the objects that contain personal data.

---

### Q60
**Task:** 3.1 · **Difficulty:** medium

A trading firm runs a self-managed Oracle database on Amazon EC2. Benchmarks show that it needs about 200,000 IOPS with sub-millisecond latency on a single volume, and the volume must be highly durable. Which storage meets these requirements?

- A. A General Purpose SSD (gp3) volume with the maximum provisioned IOPS.
- B. A Provisioned IOPS SSD (io2) Block Express volume.
- C. A Throughput Optimized HDD (st1) volume.
- D. An instance store NVMe volume on a storage optimized instance.

---

### Q61
**Task:** 1.1 · **Difficulty:** hard

A research organization uses IAM Identity Center with an external identity provider. Hundreds of project teams work across shared accounts, and new projects start every week. Each user must be able to manage only resources tagged with the same project value as the user's project attribute in the identity provider. The security team does not want to create or edit policies for each new project. Which solution meets these requirements?

- A. Create a permission set for each project and assign it to that project's group.
- B. Create IAM groups for each project in every account.
- C. Enable attributes for access control in IAM Identity Center to pass the project attribute as a session tag, and use one permission set whose policy compares aws:PrincipalTag/project with aws:ResourceTag/project.
- D. Attach an SCP for each project to the shared accounts.

---

### Q62
**Task:** 4.3 · **Difficulty:** hard

An insurer wants to cut licensing costs by moving a 6 TB on-premises Oracle database to Amazon Aurora PostgreSQL. The schema includes stored procedures, and the cutover window is 30 minutes. Which approach meets these requirements?

- A. Use Oracle Data Pump to move the database to Amazon RDS for Oracle, then upgrade it to Aurora PostgreSQL.
- B. Ship the data with AWS Snowball Edge and load it into Aurora PostgreSQL during the cutover window.
- C. Use AWS DMS with a full load only, during the cutover window.
- D. Convert the schema and code with AWS DMS Schema Conversion, then use AWS DMS full load plus change data capture (CDC) to keep the target in sync until cutover.

---

### Q63
**Task:** 2.1 · **Difficulty:** medium

A brokerage's Amazon RDS for PostgreSQL database slows down when compliance staff run large reporting queries during trading hours. The reports may use data that is a few seconds old. Which solution reduces the load on the primary database with the least change?

- A. Convert the DB instance to a Multi-AZ DB instance deployment and run reports on the standby.
- B. Increase the instance size until the reports no longer affect trading.
- C. Cache the report results in Amazon ElastiCache.
- D. Create a read replica and point the reporting tool at the replica endpoint.

---

### Q64
**Task:** 3.2 · **Difficulty:** hard

A tax authority processes filings from an Amazon SQS queue with EC2 instances in an Auto Scaling group. Each instance can process about 20 messages per minute, and the agency wants each message picked up within about 5 minutes. CPU utilization does not track the backlog, because many jobs wait on I/O. Which scaling approach meets the requirement?

- A. Publish a custom metric of the queue's ApproximateNumberOfMessagesVisible divided by the number of InService instances, and use a target tracking policy with a target of about 100 messages per instance.
- B. Use target tracking on average CPU utilization of 50%.
- C. Use scheduled scaling that adds instances during office hours.
- D. Use a step scaling policy on ApproximateNumberOfMessagesVisible alone, adding one instance for each alarm.

---

### Q65
**Task:** 4.1 · **Difficulty:** hard

A company stores CloudTrail logs from 120 accounts. Each account has its own trail that writes to a bucket in the account, and an organization trail also delivers to a bucket in the log archive account. Regulations require 7 years of retention. Logs are rarely read after 90 days. The log archive bucket is in S3 Standard, and its log objects average about 2 MB. Which combination of actions reduces cost MOST while keeping compliance? (Choose three.)

- A. Add an S3 Lifecycle rule that transitions log objects in the log archive bucket to S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive after 90 days.
- B. Move the log archive bucket to S3 Intelligent-Tiering so that the small log files tier automatically.
- C. Add an S3 Lifecycle rule that expires the log objects after 7 years.
- D. Turn on CloudTrail data events for all S3 buckets to make the audit trail complete.
- E. Delete the per-account trails and keep only the organization trail.
- F. Copy the logs to Amazon EBS Cold HDD (sc1) volumes after 90 days.

---
