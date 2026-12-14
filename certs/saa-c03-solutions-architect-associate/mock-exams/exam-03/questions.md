# Mock Exam 03: Questions

SAA-C03 · Mock Exam 03 · 65 questions · 130 minutes · pass 720/1000 (≈72%)

Answers in [answers.md](answers.md). Theme: hybrid and migration-heavy enterprises.

---

### Q1
**Task:** 1.1 · **Difficulty:** medium

A manufacturing company is moving 40 workloads to AWS. Each workload gets its own account in AWS Organizations. Employees sign in today with a self-managed Microsoft Active Directory in the company's data center, which is connected to AWS through AWS Direct Connect. The company wants employees to access all AWS accounts with their existing AD credentials and receive permissions based on AD group membership. Passwords must not be copied to the cloud. Which solution meets these requirements with the LEAST operational overhead?

- A. Create IAM users with names that match AD usernames in each account, and run a nightly script that syncs AD group membership to IAM groups.
- B. Create an Amazon Cognito user pool federated with the on-premises AD through SAML, and map Cognito groups to IAM roles in each account.
- C. Enable IAM Identity Center in the management account, connect it to the on-premises AD through AD Connector, and assign permission sets to AD groups for each account.
- D. Deploy an AD FS farm on premises, create an IAM SAML identity provider and a set of IAM roles in each of the 40 accounts, and federate the roles with AD FS.

---

### Q2
**Task:** 2.2 · **Difficulty:** medium

A company runs 120 VMware virtual machines in its data center, including Windows and Linux application servers with locally attached databases. The board requires a disaster recovery site in AWS with an RPO measured in seconds and an RTO measured in minutes. The company does not want to pay for full-size standby compute while there is no disaster. Which solution meets these requirements MOST cost-effectively?

- A. Use AWS Elastic Disaster Recovery to continuously replicate the servers' disks to a low-cost staging area in AWS, and launch recovery instances only for drills or a real failover.
- B. Use AWS Application Migration Service to cut over all servers to Amazon EC2, and keep the on-premises VMs as the disaster recovery site.
- C. Use AWS Backup to take nightly backups of the VMware VMs, and restore them to Amazon EC2 when a disaster is declared.
- D. Run a right-sized EC2 copy of every server at all times, and keep it current with rsync jobs and database log shipping.

---

### Q3
**Task:** 3.4 · **Difficulty:** hard

A financial services company has two data centers, each with a 10 Gbps AWS Direct Connect dedicated connection. It has 60 VPCs in us-east-1 and 25 VPCs in eu-west-1, and expects to add about 10 VPCs every quarter. All VPCs must reach the on-premises networks, and selected VPCs in both Regions must reach each other. The network team wants a design that scales without creating a virtual interface or gateway association for every new VPC. Which design meets these requirements?

- A. Create a private virtual interface from each Direct Connect connection to a virtual private gateway in every VPC.
- B. Create a Direct Connect gateway with private virtual interfaces, and associate the virtual private gateway of every VPC with the Direct Connect gateway.
- C. Create full-mesh VPC peering between all VPCs, and send on-premises traffic through a hub VPC that runs a VPN appliance on Amazon EC2.
- D. Create a transit gateway in each Region and attach the VPCs, associate both transit gateways with a Direct Connect gateway through transit virtual interfaces, and peer the two transit gateways.

---

### Q4
**Task:** 4.4 · **Difficulty:** medium

A company sends about 60 TB per month from its data center to Amazon S3 and pulls about 40 TB per month back to on-premises reporting servers. All traffic runs over an AWS Site-to-Site VPN across the internet during business hours. The finance team has flagged the data transfer out charges, and engineers report unpredictable throughput. Which change will reduce cost and improve throughput consistency MOST effectively?

- A. Add a second Site-to-Site VPN connection and use equal-cost multi-path routing through a transit gateway.
- B. Order a 1 Gbps AWS Direct Connect dedicated connection and send the S3 traffic over it instead of the internet VPN.
- C. Enable S3 Transfer Acceleration on the bucket and point the on-premises clients at the accelerated endpoint.
- D. Deploy an AWS DataSync agent on premises and schedule the transfers through DataSync over the existing VPN.

---

### Q5
**Task:** 1.2 · **Difficulty:** hard

A bank connects its data center to a VPC with a 10 Gbps AWS Direct Connect dedicated connection. A new regulation requires that all traffic between the bank's edge router and AWS is encrypted. The bank needs to keep close to the full 10 Gbps of throughput and does not want to operate IPsec tunnels. Which solution meets these requirements?

- A. Create an AWS Site-to-Site VPN connection over a public virtual interface on the Direct Connect connection.
- B. Require TLS in every application, and rely on Direct Connect being a private, dedicated circuit for all other traffic.
- C. Enable MAC Security (MACsec) on the Direct Connect dedicated connection, and configure the matching connectivity association key on the bank's router.
- D. Replace the Direct Connect connection with an AWS Client VPN endpoint that terminates the bank's router traffic.

---

### Q6
**Task:** 2.1 · **Difficulty:** medium

A logistics company is migrating an order management system to AWS. Its components exchange messages through an on-premises Apache ActiveMQ broker by using JMS over the OpenWire protocol. The company wants a managed broker that survives the loss of an Availability Zone, and it does not want to rewrite the messaging code. Which solution meets these requirements?

- A. Replace the broker with Amazon SQS queues and Amazon SNS topics, and update the JMS calls to use the AWS SDK.
- B. Create an Amazon MSK cluster across three Availability Zones, and point the components at the Kafka bootstrap brokers.
- C. Install ActiveMQ on Amazon EC2 instances in an Auto Scaling group across two Availability Zones with the message store on Amazon EBS.
- D. Create an Amazon MQ for ActiveMQ active/standby broker deployment across two Availability Zones, and update the broker endpoint in the components' configuration.

---

### Q7
**Task:** 1.3 · **Difficulty:** hard

A pharmaceutical company is moving regulated research data to Amazon S3. The compliance team requires that the encryption keys live in single-tenant hardware security modules that the company controls, and that every use of the keys is recorded in AWS CloudTrail. The company's data center will close next year, so the HSMs must run in AWS. Developers want to keep using SSE-KMS with S3 default bucket encryption. Which solution meets these requirements?

- A. Create AWS KMS customer managed keys with imported key material that the company generates on premises.
- B. Create an AWS KMS custom key store backed by an AWS CloudHSM cluster, create the KMS keys in it, and use them for SSE-KMS.
- C. Use SSE-C, and generate and store the customer-provided keys in an AWS CloudHSM cluster.
- D. Create an AWS KMS external key store that uses the company's existing on-premises HSMs as the external key manager.

---

### Q8
**Task:** 3.1 · **Difficulty:** medium

A company is retiring its Windows file servers. It has 300 TB of departmental shares that Windows clients and a .NET application access over SMB. The application relies on NTFS ACLs and DFS Namespaces. All users are in a self-managed Active Directory domain that has been extended into AWS. The new storage must survive the loss of an Availability Zone and deliver consistent sub-millisecond latency. Which solution meets these requirements?

- A. Amazon FSx for Windows File Server with a Multi-AZ SSD file system joined to the self-managed AD domain.
- B. Amazon EFS with the Standard storage class, mounted on the Windows clients.
- C. Amazon S3 accessed through an Amazon S3 File Gateway that exposes SMB shares.
- D. Amazon FSx for Lustre with a persistent SSD file system linked to an S3 bucket.

---

### Q9
**Task:** 4.1 · **Difficulty:** medium

A company's backup application writes weekly full backups to an on-premises LTO tape library, and the tapes are shipped to an offsite vault. Backups must be kept for 10 years. They are restored about twice a year for audits, and the auditors give at least 48 hours notice. The company wants to stop handling physical tapes without changing its backup application. Which solution is the MOST cost-effective?

- A. Deploy an Amazon S3 File Gateway, reconfigure the backup application to write to an SMB share, and store the files in S3 Standard-IA.
- B. Deploy a Volume Gateway in stored mode and keep the backups as Amazon EBS snapshots.
- C. Deploy a Tape Gateway as a virtual tape library, and archive ejected virtual tapes to the S3 Glacier Deep Archive pool.
- D. Use AWS DataSync to copy the backup files from the tape library to S3 Glacier Flexible Retrieval every week.

---

### Q10
**Task:** 1.1 · **Difficulty:** hard

A company uses AWS Organizations with all features enabled. The security team must ensure that no member account can leave the organization, and that workloads can be deployed only in eu-central-1 and eu-west-1. Global services such as IAM, AWS Organizations, Amazon Route 53 and Amazon CloudFront must keep working. Administrators in member accounts have the AdministratorAccess policy. Which combination of actions meets these requirements? (Choose two.)

- A. Attach a permissions boundary to every administrator role that denies organizations:LeaveOrganization.
- B. Attach an SCP to the organization root that denies the organizations:LeaveOrganization action.
- C. Deploy an AWS Config rule that detects resources in other Regions and an automatic remediation that deletes them.
- D. Attach an SCP to the organization root that denies all actions except a NotAction list of global services when aws:RequestedRegion is not eu-central-1 or eu-west-1.
- E. Deactivate the AWS STS Regional endpoints in every Region except eu-central-1 and eu-west-1 in each member account.

---

### Q11
**Task:** 2.2 · **Difficulty:** medium

A licensing server was rehosted onto a single EBS-backed Amazon EC2 instance. The vendor license is bound to the instance's primary private IP address and MAC address, and the license allows only one running copy. The company needs the server to recover automatically if the underlying host hardware fails, without re-licensing. Which solution meets these requirements with the LEAST effort?

- A. Create an Amazon CloudWatch alarm on the StatusCheckFailed_System metric with the EC2 recover action.
- B. Put the instance in an Auto Scaling group with a minimum, maximum and desired capacity of 1 across two Availability Zones.
- C. Create a daily AMI, and use an AWS Lambda function to launch a new instance from the latest AMI when the instance fails.
- D. Run a second instance in another Availability Zone behind a Network Load Balancer in an active/passive configuration.

---

### Q12
**Task:** 3.3 · **Difficulty:** medium

A retailer is migrating a 6 TB on-premises Oracle database to Amazon Aurora PostgreSQL-Compatible Edition to remove Oracle licensing costs. The database has hundreds of PL/SQL stored procedures. The source database must stay online during the migration, and the cutover window must be shorter than 15 minutes. Which approach meets these requirements?

- A. Export the database with Oracle Data Pump, copy the dump files to Amazon S3, and import them into Aurora PostgreSQL during a weekend window.
- B. Convert the schema and code with AWS DMS Schema Conversion, then use AWS DMS with a full load plus ongoing change data capture, and cut over when replication lag is near zero.
- C. Replicate the Oracle server with AWS Application Migration Service, launch it on Amazon EC2, and then point the application at the new instance.
- D. Use AWS DMS in full-load-only mode during a maintenance window after creating the Aurora tables by hand.

---

### Q13
**Task:** 4.2 · **Difficulty:** medium

A company has migrated 400 Amazon EC2 instances from the m5, c5 and r5 families in us-east-1 and eu-west-1. The instances run steadily 24/7. Over the next 3 years, the company plans to move about a third of the workloads to Amazon ECS on AWS Fargate and to switch many of the remaining instances to Graviton-based families. Which purchasing option gives the largest discount that will keep applying as the workloads change?

- A. 3-year Standard Reserved Instances for the current instance types in each Region.
- B. 3-year EC2 Instance Savings Plans for each instance family in each Region.
- C. Spot Instances with Capacity Rebalancing enabled in the Auto Scaling groups.
- D. A 3-year Compute Savings Plan sized to the steady hourly spend.

---

### Q14
**Task:** 1.2 · **Difficulty:** hard

A company's on-premises ETL servers upload data to Amazon S3. The data center connects to a VPC through a private virtual interface on AWS Direct Connect. The security team requires that S3 traffic never crosses the internet and that the on-premises servers reach S3 only through private IP addresses. Which solution meets these requirements with the LEAST changes?

- A. Create an S3 gateway endpoint in the VPC, and add on-premises routes that send S3 traffic to the endpoint.
- B. Deploy a fleet of proxy instances in a public subnet of the VPC that forward requests to S3 through a NAT gateway.
- C. Create an S3 interface endpoint in the VPC, and configure the ETL servers to use the endpoint-specific DNS names over the Direct Connect connection.
- D. Create a public virtual interface on the Direct Connect connection, and route traffic to the S3 public IP prefixes over it.

---

### Q15
**Task:** 2.1 · **Difficulty:** medium

About 300 external partners upload files every day to a company's on-premises SFTP server at sftp.example.com, and they authenticate with SSH keys. The company wants to retire the server, store the files in Amazon S3, and start processing automatically when a file arrives. Partners must not have to change their tools, keys or the hostname. Which combination of steps meets these requirements with the LEAST operational overhead? (Choose two.)

- A. Run OpenSSH on Amazon EC2 instances in an Auto Scaling group behind a Network Load Balancer, with S3 mounted through s3fs.
- B. Use AWS DataSync tasks to pull the files from each partner's systems into Amazon S3 every hour.
- C. Create an AWS Transfer Family SFTP server with Amazon S3 storage, import the existing host key and the partners' SSH public keys, and point sftp.example.com at the server endpoint.
- D. Create an IAM user with access keys for each partner, and ask partners to upload with the AWS CLI.
- E. Start the processing from the S3 object-created events, for example with an Amazon EventBridge rule or a Transfer Family managed workflow.

---

### Q16
**Task:** 1.3 · **Difficulty:** medium

After a migration, a company stores about 2 PB of data from file shares and database exports in Amazon S3 buckets across 25 accounts in AWS Organizations. The compliance team must find out which buckets contain personal data such as passport and national ID numbers, keep monitoring new data, and see all findings in one place. Which solution meets these requirements with the LEAST effort?

- A. Use Amazon Athena with regular-expression queries against every bucket, scheduled by Amazon EventBridge.
- B. Enable Amazon GuardDuty S3 Protection in every account and aggregate findings in the security account.
- C. Enable Amazon Inspector in every account and review the findings in a delegated administrator account.
- D. Enable Amazon Macie with a delegated administrator account for the organization, and turn on automated sensitive data discovery for all member accounts.

---

### Q17
**Task:** 3.5 · **Difficulty:** medium

A media company must migrate 200 TB of files from an on-premises NFS NAS to Amazon S3 within 3 weeks. The data center has a 10 Gbps AWS Direct Connect connection that is mostly idle. Users keep changing files until cutover. The company needs integrity verification, bandwidth limits during business hours, and as little custom scripting as possible. Which solution meets these requirements?

- A. Deploy an AWS DataSync agent on premises, create a task from the NFS share to the S3 bucket over Direct Connect, set a bandwidth limit, and run scheduled incremental transfers until cutover.
- B. Order AWS Snowball Edge Storage Optimized devices, copy the data, and ship the devices back to AWS.
- C. Run aws s3 sync scripts in parallel from several on-premises servers, and compare checksums with a custom script.
- D. Deploy an Amazon S3 File Gateway on premises and copy the files to its NFS share with rsync.

---

### Q18
**Task:** 2.2 · **Difficulty:** medium

A company rehosted an application that uses a Single-AZ Amazon RDS for MySQL DB instance. During an Availability Zone outage, the database was unavailable for 3 hours. The company needs automatic failover with no loss of committed transactions. The application connects through the DB instance endpoint, and the code cannot change. Which solution meets these requirements?

- A. Create a read replica in another Availability Zone, and promote it when the primary fails.
- B. Modify the DB instance to a Multi-AZ deployment.
- C. Take hourly snapshots, and restore the latest snapshot into another Availability Zone when needed.
- D. Migrate the data to Amazon DynamoDB global tables.

---

### Q19
**Task:** 1.1 · **Difficulty:** medium

A company has 200 accounts in AWS Organizations and creates new accounts every week. The security team needs a read-only audit role in every account that can be assumed only from the central security account. New accounts must get the role automatically. Which solution meets these requirements with the LEAST operational overhead?

- A. Ask the security team to sign in to each new account and create the role by hand from a runbook.
- B. Create an IAM user with read-only access in every account, and store the access keys in AWS Secrets Manager in the security account.
- C. Use AWS CloudFormation StackSets with service-managed permissions and automatic deployment, targeting the organization root, to create a role that trusts the security account.
- D. Create the role once in the security account and share it with all accounts through AWS Resource Access Manager.

---

### Q20
**Task:** 3.4 · **Difficulty:** medium

A company has migrated workloads into 30 VPCs across several accounts, all connected to the data center through a transit gateway and AWS Direct Connect. EC2 instances must resolve names in the on-premises zone corp.example.local, and on-premises servers must resolve records in a Route 53 private hosted zone named aws.example.internal. Which solution meets these requirements with the LEAST operational overhead?

- A. In a shared-services VPC, create a Route 53 Resolver outbound endpoint with a forwarding rule for corp.example.local and share the rule with all VPCs through AWS RAM. Create an inbound endpoint and point on-premises conditional forwarders for aws.example.internal at its IP addresses.
- B. Run BIND DNS servers on Amazon EC2 in each VPC, and use DHCP options sets to point instances at them.
- C. Convert the private hosted zone to a public hosted zone so that on-premises servers can resolve it.
- D. Associate the private hosted zone with the on-premises network through the Direct Connect gateway.

---

### Q21
**Task:** 4.3 · **Difficulty:** medium

A company rehosted a SQL Server Enterprise application on Amazon EC2 with license-included pricing. SQL Server licensing is now the largest line on the bill. The application uses T-SQL extensively, and the small development team cannot afford a long rewrite. Which solution will reduce cost the MOST with minimal code changes?

- A. Move the database to Amazon RDS for SQL Server Enterprise Edition in a Multi-AZ deployment.
- B. Migrate the database to Amazon Aurora PostgreSQL-Compatible Edition with Babelfish, and point the application at the Babelfish TDS endpoint.
- C. Redesign the data model for Amazon DynamoDB and rewrite the data access layer.
- D. Move the database to SQL Server Standard Edition on EC2 Dedicated Hosts with licenses bought from a reseller.

---

### Q22
**Task:** 1.2 · **Difficulty:** medium

After a migration, a company has 60 accounts in AWS Organizations with internet-facing Application Load Balancers and Amazon API Gateway REST APIs. The security team must make sure every current and future ALB and API has AWS WAF with a company baseline of managed rules for SQL injection, known bad inputs and IP reputation. Account teams must still be able to add their own rules. Which solution meets these requirements with the LEAST operational overhead?

- A. Write a script that runs every night in each account and attaches a baseline web ACL to any unprotected resource.
- B. Subscribe to AWS Shield Advanced and add all ALBs and APIs as protected resources.
- C. Create an AWS Firewall Manager AWS WAF policy from a delegated administrator account with automatic remediation, scoped to ALBs and API Gateway stages, with the baseline in the first rule groups.
- D. Deploy AWS Network Firewall in every VPC with Suricata rules that block SQL injection patterns.

---

### Q23
**Task:** 2.1 · **Difficulty:** medium

An on-premises ERP system sends order events to a processing service in AWS. Volume spikes to 20 times normal at month-end. The processing service must not lose orders, must process each customer's orders in the exact order they were sent, and must process different customers' orders in parallel. Duplicate processing must be avoided. Which solution meets these requirements?

- A. An Amazon SQS standard queue with long polling, consumed by an Auto Scaling group.
- B. An Amazon SNS standard topic that invokes an AWS Lambda function for each order.
- C. An Amazon Kinesis data stream with a single shard, consumed by one AWS Lambda function.
- D. An Amazon SQS FIFO queue that uses the customer ID as the message group ID and a unique deduplication ID per order.

---

### Q24
**Task:** 3.2 · **Difficulty:** medium

An engineering firm is moving tightly coupled computational fluid dynamics (CFD) jobs from an on-premises cluster to Amazon EC2. Each job uses MPI across 64 instances, and performance is limited by the latency between nodes. Which combination of actions will give the HIGHEST job performance? (Choose two.)

- A. Launch the instances for each job in a cluster placement group in one Availability Zone.
- B. Launch the instances in a spread placement group.
- C. Distribute the instances evenly across three Availability Zones.
- D. Use instance types that support Elastic Fabric Adapter (EFA), and attach an EFA to each instance.
- E. Use burstable T-family instances with unlimited mode to absorb CPU spikes.

---

### Q25
**Task:** 1.3 · **Difficulty:** hard

A financial company must keep backups of its Amazon EC2 instances, Amazon EBS volumes, Amazon RDS databases and Amazon DynamoDB tables for 7 years in an immutable form. Nobody, including administrators and the account root user, may delete the backups or shorten their retention. A copy must be kept in a separate account in case the production account is compromised. Which solution meets these requirements?

- A. Use AWS Backup plans that copy recovery points to a backup vault in a dedicated backup account, and apply AWS Backup Vault Lock in compliance mode with a 7-year minimum retention.
- B. Use AWS Backup plans that copy recovery points to a dedicated backup account, and apply AWS Backup Vault Lock in governance mode.
- C. Export all snapshots to an S3 bucket with versioning and MFA delete enabled in the production account.
- D. Use AWS Backup in the production account, and attach an SCP that denies backup:DeleteRecoveryPoint to the production account.

---

### Q26
**Task:** 2.2 · **Difficulty:** medium

After a migration, engineers sometimes edit security groups by hand to allow SSH from 0.0.0.0/0 and make S3 buckets publicly readable while troubleshooting. The company wants these changes detected and reversed automatically, with a history of compliance status for auditors. Which combination of steps meets these requirements? (Choose two.)

- A. Enable AWS CloudTrail Insights to detect unusual API call volumes.
- B. Deploy AWS Config managed rules such as restricted-ssh and s3-bucket-public-read-prohibited.
- C. Review the AWS Trusted Advisor security checks in a weekly email.
- D. Enable Amazon Inspector to scan the instances and buckets.
- E. Configure AWS Config automatic remediation with AWS Systems Manager Automation runbooks that remove the offending access.

---

### Q27
**Task:** 4.1 · **Difficulty:** medium

A company migrated 500 TB of engineering project archives to Amazon EFS Standard. Files are used heavily for about 2 weeks after a project starts and then rarely. Sometimes an old project is reopened, without warning, and used for several days. Linux applications access the files over NFS, and the data must stay in a Multi-AZ file system. Which solution reduces storage cost the MOST without application changes?

- A. Move the archives to Amazon S3 and add a lifecycle rule that transitions objects to S3 Glacier Deep Archive.
- B. Change the throughput mode of the file system from Elastic to Provisioned.
- C. Turn on EFS lifecycle management to move files to Infrequent Access after 14 days and to Archive after 90 days, and to move them back to Standard on first access.
- D. Copy the data to Cold HDD (sc1) EBS volumes attached to an NFS server on Amazon EC2.

---

### Q28
**Task:** 1.1 · **Difficulty:** hard

A platform team wants application developers to create their own IAM roles for AWS Lambda functions and Amazon ECS tasks without opening tickets. Developers must not be able to create a role with more permissions than an approved maximum, and must not be able to use roles to escalate their own permissions. Which solution meets these requirements?

- A. Allow developers iam:* only on role ARNs that start with the path /app/.
- B. Allow iam:CreateRole and role policy actions only when the iam:PermissionsBoundary condition key equals an approved boundary policy, and deny changes to the boundary policy and to role boundaries.
- C. Attach an SCP to the development accounts that denies iam:CreateRole.
- D. Use IAM Access Analyzer policy generation to create a least-privilege policy for each role after it has run for 30 days.

---

### Q29
**Task:** 3.3 · **Difficulty:** medium

A migrated ERP system runs on an Amazon Aurora MySQL DB cluster with one writer and four Aurora Replicas. At month-end, the finance team runs heavy reporting queries through the reader endpoint, and customer-facing read traffic on the same endpoint slows down. The company wants to isolate the reporting workload with minimal changes. Which solution meets these requirements?

- A. Scale the writer instance to a larger instance class.
- B. Add an Amazon ElastiCache cluster in front of the reader endpoint to cache report results.
- C. Create a cross-Region Aurora read replica cluster and run the reports there.
- D. Add two larger Aurora Replicas, create a custom endpoint that includes only those replicas, point the reporting tool at it, and give the application a custom endpoint that excludes them.

---

### Q30
**Task:** 2.1 · **Difficulty:** medium

A company is containerizing 25 Java Spring Boot applications that run on on-premises VMs. The operations team has no Kubernetes experience and does not want to manage servers or cluster capacity. The applications need path-based routing through one load balancer and automatic scaling. Which solution meets these requirements?

- A. Run the applications as Amazon ECS services on AWS Fargate behind an Application Load Balancer with path-based listener rules and ECS Service Auto Scaling.
- B. Run the applications on Amazon EKS with self-managed node groups and the AWS Load Balancer Controller.
- C. Run the applications on Amazon ECS with an EC2 capacity provider and an Auto Scaling group of container instances.
- D. Package the applications as AWS Lambda container images behind an Amazon API Gateway HTTP API.

---

### Q31
**Task:** 1.2 · **Difficulty:** medium

Administrators need shell access to migrated Amazon EC2 instances in private subnets. The subnets have no route to the internet. The security team forbids bastion hosts and inbound ports on the instances, and requires every session to be logged to Amazon S3. Which combination of steps meets these requirements? (Choose two.)

- A. Deploy a hardened bastion host in a public subnet that accepts SSH only from the corporate IP range.
- B. Give the instances public IP addresses and use EC2 Instance Connect from the console.
- C. Attach an instance profile with the AmazonSSMManagedInstanceCore policy, and use AWS Systems Manager Session Manager with session logging to S3 turned on.
- D. Create VPC interface endpoints for ssm, ssmmessages and ec2messages, and an S3 gateway endpoint for the session logs.
- E. Allow inbound TCP port 22 from the corporate CIDR range in the private subnets' network ACLs over AWS Direct Connect.

---

### Q32
**Task:** 2.2 · **Difficulty:** medium

A company split a migrated monolith into 12 microservices that run on Amazon ECS and AWS Lambda. Users report requests that sometimes take 5 seconds. The team needs to see which downstream call adds the latency or returns errors, follow single requests across services, and view a map of service dependencies. Which solution meets these requirements with the LEAST effort?

- A. Enable VPC Flow Logs on all subnets and analyze them with Amazon Athena.
- B. Instrument the services with the AWS X-Ray SDK, turn on active tracing for the Lambda functions, and run the X-Ray daemon as a sidecar in the ECS tasks.
- C. Enable AWS CloudTrail data events for all services and search the trail for slow calls.
- D. Send every service's logs to Amazon CloudWatch Logs, and correlate requests across log groups by timestamp with CloudWatch Logs Insights.

---

### Q33
**Task:** 3.5 · **Difficulty:** medium

A retailer runs a self-managed Apache Kafka cluster on premises with Kafka producers, Kafka Streams applications and Kafka Connect workers. The retailer is moving the platform to AWS. It wants a managed service that is compatible with Kafka so that no application code changes, and it wants to deliver selected topics to Amazon S3 for analytics without running connector servers. Which solution meets these requirements?

- A. Amazon Kinesis Data Streams with the Kinesis Client Library, and Amazon Data Firehose to deliver to S3.
- B. Amazon MQ for RabbitMQ with a Lambda function that writes messages to S3.
- C. Amazon MSK for the Kafka cluster, and Amazon MSK Connect with an S3 sink connector.
- D. Apache Kafka and Kafka Connect on Amazon EC2 instances in Auto Scaling groups across three Availability Zones.

---

### Q34
**Task:** 4.4 · **Difficulty:** medium

Migrated batch applications in private subnets read about 300 TB per month from Amazon S3 and write to Amazon DynamoDB in the same Region. All of this traffic goes through NAT gateways, and the NAT gateway data processing charge is now the largest item on the bill. Which solution reduces this cost the MOST with the LEAST effort?

- A. Replace the NAT gateways with NAT instances on larger EC2 instance types.
- B. Create interface VPC endpoints for Amazon S3 and Amazon DynamoDB in each Availability Zone.
- C. Move the instances to public subnets and assign them public IP addresses.
- D. Create gateway VPC endpoints for Amazon S3 and Amazon DynamoDB, and add them to the private subnets' route tables.

---

### Q35
**Task:** 1.3 · **Difficulty:** medium

A company migrated its public websites to Application Load Balancers and Amazon CloudFront. It uses certificates from a third-party certificate authority that it imports into AWS Certificate Manager (ACM). Twice this year, a certificate expired and caused an outage. The company wants certificates to renew automatically with the LEAST operational overhead. What should a solutions architect do?

- A. Request ACM public certificates with DNS validation, and keep the validation CNAME records in the Route 53 hosted zone.
- B. Keep importing the certificates, and create an Amazon EventBridge rule that sends an email when ACM reports that a certificate is about to expire.
- C. Request ACM public certificates with email validation, and assign a shared mailbox to approve renewals.
- D. Store the certificates in AWS Secrets Manager with a rotation Lambda function that requests new certificates from the third-party CA.

---

### Q36
**Task:** 2.1 · **Difficulty:** hard

A company keeps several legacy REST services in its data center. The services are reachable from a VPC over AWS Direct Connect. The company wants to expose them to partners through a managed API with API keys and per-partner throttling and quotas. The on-premises servers must not get public endpoints. Which solution meets these requirements with the LEAST operational overhead?

- A. Create an internet-facing Application Load Balancer with IP targets that point to the on-premises servers, and give partners the ALB DNS name.
- B. Create an Amazon API Gateway REST API with a private integration through a VPC link to a Network Load Balancer whose IP targets are the on-premises servers, and create usage plans with API keys.
- C. Create an Amazon CloudFront distribution with the on-premises servers' public IP addresses as a custom origin.
- D. Create an Amazon API Gateway HTTP API that invokes AWS Lambda functions in the VPC, which call the on-premises services, and enable API keys on the HTTP API.

---

### Q37
**Task:** 3.1 · **Difficulty:** medium

A factory application on premises writes inspection images to an NFS share. The images must be stored durably as objects in Amazon S3 so that a machine learning pipeline in AWS can process them. Engineers on site often reopen images from the last few days and need low-latency access to them. The application cannot be changed. Which solution meets these requirements?

- A. Mount an Amazon EFS file system on premises over AWS Site-to-Site VPN.
- B. Deploy an AWS Storage Gateway Volume Gateway in cached mode, and present an iSCSI volume to the application server.
- C. Keep the existing NAS, and schedule an AWS DataSync task every 24 hours to copy new images to S3.
- D. Deploy an Amazon S3 File Gateway on premises with an NFS file share, and let the local cache serve recently used files.

---

### Q38
**Task:** 1.1 · **Difficulty:** medium

A company stores shared software artifacts in an Amazon S3 bucket in a central account. Any IAM principal in any of the company's 150 accounts in AWS Organizations, including accounts created later, must be able to read the artifacts. Nobody outside the organization may read them. Which solution meets these requirements with the LEAST operational overhead?

- A. Add a bucket policy statement that lists all 150 account IDs as principals, and update it when accounts are added.
- B. Make the bucket public and store the artifacts under a long, random prefix.
- C. Add a bucket policy statement that allows s3:GetObject for all principals when the aws:PrincipalOrgID condition key matches the organization ID.
- D. Create an IAM role in the central account, and have every account create policies that let its users assume the role.

---

### Q39
**Task:** 4.2 · **Difficulty:** easy

A company migrated 120 development and test Amazon EC2 instances and Amazon RDS DB instances. They run 24/7, but developers use them only from 07:00 to 19:00 on weekdays. The company wants to cut cost with minimal effort and keep each instance's data and configuration. Which solution meets these requirements?

- A. Deploy the Instance Scheduler on AWS solution, and tag the instances with a schedule that stops them outside working hours.
- B. Buy 1-year Reserved Instances for all development and test instances.
- C. Convert the development and test EC2 and RDS instances to Spot Instances.
- D. Terminate the instances every evening and recreate them from AMIs and snapshots every morning.

---

### Q40
**Task:** 2.2 · **Difficulty:** hard

A migrated order platform runs in us-east-1 on an Application Load Balancer, an EC2 Auto Scaling group and an Amazon Aurora MySQL DB cluster. The DR plan requires failover to us-west-2 with an RPO of less than 1 minute and an RTO of less than 15 minutes. Cost must stay well below a full active-active deployment. Which combination of steps meets these requirements? (Choose three.)

- A. Copy Aurora snapshots to us-west-2 every night with AWS Backup.
- B. Convert the cluster to an Aurora global database with a secondary cluster in us-west-2.
- C. Run a full-size Auto Scaling group in us-west-2, and send 50% of traffic to each Region with weighted routing.
- D. Deploy an ALB and an Auto Scaling group in us-west-2 from the same launch template with a small minimum capacity, and scale it out during failover.
- E. Use S3 Cross-Region Replication to copy the instances' EBS volumes to us-west-2.
- F. Use Amazon Route 53 failover routing with a health check on the us-east-1 endpoint.

---

### Q41
**Task:** 1.2 · **Difficulty:** hard

A company connects 40 VPCs and its data center through a transit gateway and AWS Direct Connect. Security requires that all traffic between VPCs, and between VPCs and the data center, passes through a stateful firewall with intrusion prevention and domain filtering. The firewall must be managed centrally, be highly available across Availability Zones, and keep routing symmetric. Which solution meets these requirements?

- A. Tighten the security groups and network ACLs in every VPC, and review them with AWS Config.
- B. Build an inspection VPC with AWS Network Firewall endpoints in each Availability Zone, attach it to the transit gateway with appliance mode turned on, and route spoke and on-premises traffic through it with transit gateway route tables.
- C. Attach AWS WAF web ACLs to every Application Load Balancer in the VPCs.
- D. Enable Amazon GuardDuty in all accounts with an automated response that blocks malicious IP addresses.

---

### Q42
**Task:** 3.2 · **Difficulty:** medium

A bank is moving its nightly risk calculations off an on-premises scheduler. Each night it runs thousands of containerized jobs that take 10-90 minutes each. Some jobs depend on others, and every job can be retried if interrupted. All jobs must finish within an 8-hour window. The bank wants the lowest cost and the least infrastructure management. Which solution meets these requirements?

- A. Run each job as an AWS Lambda function orchestrated by AWS Step Functions.
- B. Run an On-Demand EC2 fleet and start the jobs with cron from a scheduler instance.
- C. Use AWS Batch with a managed compute environment that uses Spot Instances, job queues, job dependencies and a retry strategy.
- D. Run the jobs on a long-running Amazon EMR cluster with Apache Spark.

---

### Q43
**Task:** 4.3 · **Difficulty:** medium

A migrated OLTP application runs on an Amazon Aurora PostgreSQL DB cluster with the Aurora Standard storage configuration. Cost Explorer shows that I/O charges are about 60% of the cluster's monthly cost, and the I/O-heavy workload is steady. The company wants to reduce the database cost without changing the application. What should a solutions architect do?

- A. Add Aurora Replicas to spread the read I/O.
- B. Migrate the database to Amazon RDS for PostgreSQL on gp3 storage.
- C. Add an Amazon ElastiCache cluster to cache query results.
- D. Change the cluster's storage configuration to Aurora I/O-Optimized.

---

### Q44
**Task:** 2.1 · **Difficulty:** medium

On-premises systems upload daily inventory files to an Amazon S3 bucket. Three teams must each process every file independently: a Lambda pipeline, an Amazon ECS service that can be down for maintenance for up to 6 hours, and an analytics service. A failure in one consumer must not affect the others. Which solution meets these requirements with the LEAST operational overhead?

- A. Send S3 event notifications to an Amazon SNS topic, and subscribe one Amazon SQS queue for each consumer to the topic.
- B. Configure three S3 event notifications for the same event type and prefix, each sending to a different SQS queue.
- C. Send S3 event notifications to one SQS queue that all three consumers poll.
- D. Run a Lambda function every minute that lists new objects and calls each consumer's API.

---

### Q45
**Task:** 1.3 · **Difficulty:** medium

A broker-dealer must store trade records in write once, read many (WORM) storage for 6 years to meet regulatory rules. Nobody, including the root user, may overwrite or delete a record during that time. Some records must be kept longer, for as long as related litigation lasts. Which solution meets these requirements?

- A. Turn on S3 Versioning with MFA delete, and allow only the security team to delete objects.
- B. Turn on S3 Object Lock in governance mode with a 6-year default retention period.
- C. Turn on S3 Object Lock in compliance mode with a 6-year default retention period, and place legal holds on records under litigation.
- D. Add a lifecycle rule to S3 Glacier Flexible Retrieval and a bucket policy that denies s3:DeleteObject.

---

### Q46
**Task:** 3.4 · **Difficulty:** medium

A company migrated a real-time voice collaboration service that uses UDP to Amazon EC2 instances behind Network Load Balancers in us-east-1 and eu-central-1. Enterprise customers allow-list destination IP addresses in their firewalls and rarely update them. The company wants users to enter the AWS global network as close to them as possible, and wants traffic to fail over between Regions within seconds. Which solution meets these requirements?

- A. Put an Amazon CloudFront distribution in front of both Network Load Balancers, and give customers the CloudFront IP ranges.
- B. Create an AWS Global Accelerator standard accelerator with an endpoint group for each Region's Network Load Balancer, and give customers its two static anycast IP addresses.
- C. Create Amazon Route 53 latency-based records with health checks for the two Network Load Balancers.
- D. Assign Elastic IP addresses to the Network Load Balancers, give customers all of the addresses, and use Route 53 failover routing.

---

### Q47
**Task:** 2.2 · **Difficulty:** medium

A company runs a pilot light disaster recovery environment in us-west-2 for a migrated application. In the last DR test, the RDS read replica was promoted successfully, but the Auto Scaling group could not launch the 200 instances it needed because of the On-Demand vCPU quota. The company wants the DR environment to scale during a real event and wants early warning of future quota gaps. Which combination of actions meets these requirements? (Choose two.)

- A. Use Service Quotas to request increases in us-west-2 for the EC2 On-Demand vCPU quota and the other quotas that the production workload uses.
- B. Request a higher EC2 On-Demand vCPU quota in us-east-1, because quotas apply to the whole account.
- C. Change the DR Auto Scaling group to use only Spot Instances so that the On-Demand quota does not apply.
- D. Move the DR environment to a newly created AWS account to get fresh default quotas.
- E. Create Amazon CloudWatch alarms on the Service Quotas usage metrics in us-west-2, and include quota checks in regular DR tests.

---

### Q48
**Task:** 1.1 · **Difficulty:** medium

A company has 300 member accounts in AWS Organizations. An auditor found that every member account has a root user password and that some have no MFA. The security team wants to make sure that, even if a member account's root password is stolen, the root user cannot change resources in that account. The control must cover all current and future member accounts. Which solution meets these requirements with the LEAST operational overhead?

- A. Buy a hardware MFA device for each member account's root user, and store the devices in a safe.
- B. Apply an IAM password policy in each member account that requires long, complex passwords.
- C. Reset every root user password each quarter with a script, and store the passwords in AWS Secrets Manager.
- D. Attach an SCP to the organization root that denies all actions to the root user in member accounts.

---

### Q49
**Task:** 4.1 · **Difficulty:** medium

After a migration, 12 business units share 5 AWS accounts. Finance must charge each business unit and project for its Amazon S3, Amazon EBS and Amazon EFS costs every month, and wants a budget alert for each business unit. Which solution meets these requirements with the LEAST effort?

- A. Enforce a cost-center tag with tag policies, activate it as a cost allocation tag in the management account, report by tag in Cost Explorer and the Cost and Usage Report, and create AWS Budgets filtered by the tag.
- B. Use Amazon S3 Storage Lens to view usage by bucket, and calculate each unit's share of the bill in a spreadsheet.
- C. Create a CloudWatch billing alarm in each account for each business unit.
- D. Move every business unit into its own new AWS account before the next billing cycle.

---

### Q50
**Task:** 3.3 · **Difficulty:** medium

A migrated e-commerce application uses Amazon RDS for PostgreSQL. About 90% of its queries are identical product-detail lookups, and database CPU reaches 85% at peak. Product data changes only a few times a day, and the business accepts data that is up to 5 minutes old. The company wants sub-millisecond read latency for these lookups. Which solution meets these requirements?

- A. Move the DB instance to a larger instance class with Provisioned IOPS storage.
- B. Add RDS read replicas and send the product lookups to them.
- C. Migrate the product catalog to Amazon DynamoDB and add DynamoDB Accelerator (DAX).
- D. Add an Amazon ElastiCache cluster, and use a cache-aside (lazy loading) pattern with a 5-minute TTL for product details.

---

### Q51
**Task:** 1.2 · **Difficulty:** medium

Migrated Java applications on Amazon EC2 read Amazon RDS for MySQL credentials from a properties file that is baked into the AMI. Security now requires that credentials are not stored on the instances, that they rotate every 30 days without application downtime, and that access to them is audited. Which solution meets these requirements?

- A. Store the credentials as an AWS Systems Manager Parameter Store SecureString parameter, and change the password with a monthly cron job.
- B. Store the credentials in AWS Secrets Manager with automatic rotation every 30 days using the alternating-users strategy, and have the applications read the secret at runtime with their instance role.
- C. Encrypt the properties file with an AWS KMS key, and decrypt it at boot with the instance role.
- D. Store the credentials in an S3 bucket with SSE-S3, download them at startup, and replace the file every month.

---

### Q52
**Task:** 2.1 · **Difficulty:** medium

A bank is migrating a loan approval process. It calls a credit-check API, runs a fraud-scoring Lambda function, waits for a human underwriter's approval (which can take up to 5 days), and then creates the account through an API on the on-premises core banking system. Each step needs retries with backoff, and auditors want a visual history of every run. Which solution meets these requirements with the LEAST custom code?

- A. Chain AWS Lambda functions that invoke each other asynchronously, and store the process state in Amazon DynamoDB.
- B. Put an Amazon SQS queue between each step, and process each queue with EC2 workers.
- C. Build an AWS Step Functions Standard workflow with Retry policies, and use a .waitForTaskToken task for the underwriter approval.
- D. Build an AWS Step Functions Express workflow, and use a Wait state for the underwriter approval.

---

### Q53
**Task:** 2.2 · **Difficulty:** medium

A company writes backups of its on-premises databases to an Amazon S3 bucket in us-east-1, and must replicate them to eu-west-1 for compliance. The contract requires that 99.99% of new objects are replicated within 15 minutes, and the company wants alerts for any object that misses that target. Which solution meets these requirements?

- A. Configure S3 Cross-Region Replication with S3 Replication Time Control, and turn on replication metrics and event notifications.
- B. Configure S3 Cross-Region Replication without additional options, and monitor the bucket's replication status.
- C. Run S3 Batch Replication once a day to copy new objects to eu-west-1.
- D. Schedule an AWS DataSync task every 15 minutes from the source bucket to the destination bucket.

---

### Q54
**Task:** 3.5 · **Difficulty:** hard

A company wants to analyze data from an on-premises SQL Server OLTP database without affecting production. Changes must reach an Amazon S3 data lake within minutes, be stored as Apache Parquet, and be queryable with Amazon Athena. The company wants minimal infrastructure to manage. Which solution meets these requirements?

- A. Export the tables to CSV every night with bcp, and upload the files to S3 with the AWS CLI.
- B. Run an AWS Glue JDBC crawler against the production database every 5 minutes.
- C. Restore a nightly backup to Amazon RDS for SQL Server, and query it with Athena federated queries.
- D. Use AWS DMS with a full load and ongoing change data capture to an S3 target in Parquet format, catalog the data in the AWS Glue Data Catalog, and query it with Athena.

---

### Q55
**Task:** 1.3 · **Difficulty:** hard

A company copies encrypted Amazon EBS snapshots from its production account to a separate disaster recovery account in AWS Organizations. The volumes are encrypted with the AWS managed key aws/ebs, and the snapshot share fails. Which combination of steps will let the DR account copy the snapshots? (Choose two.)

- A. Edit the key policy of the aws/ebs AWS managed key to allow the DR account.
- B. Re-encrypt the snapshots with a customer managed KMS key by copying them in the production account.
- C. Add the DR account to the customer managed key's key policy with permissions such as kms:Decrypt, kms:DescribeKey and kms:CreateGrant, and share the snapshots with the DR account.
- D. Turn off EBS encryption by default in both accounts, and share unencrypted copies of the snapshots.
- E. Make the snapshots public, and copy them from the DR account.

---

### Q56
**Task:** 4.4 · **Difficulty:** medium

A company connects 50 VPCs in one Region with a transit gateway. Two of the VPCs, a data processing VPC and a data warehouse VPC, exchange about 400 TB per month, which creates large transit gateway data processing charges. The other VPCs must stay on the transit gateway. Which solution reduces cost the MOST?

- A. Replace the transit gateway with AWS PrivateLink endpoint services between all VPCs.
- B. Create a VPC peering connection between the two VPCs, and add routes for each other's CIDR blocks that are more specific than the transit gateway route.
- C. Create an AWS Site-to-Site VPN connection between the two VPCs.
- D. Move the data warehouse VPC to another Region and connect it with inter-Region transit gateway peering.

---

### Q57
**Task:** 3.2 · **Difficulty:** hard

Migrated document conversion workers run in an EC2 Auto Scaling group and poll an Amazon SQS queue. Each message takes about 2 minutes to process, and the business wants every message processed within 10 minutes of arriving. CPU-based scaling works badly, because CPU stays high whether the backlog is 10 messages or 10,000. Which scaling approach meets these requirements?

- A. Publish a custom CloudWatch metric for backlog per instance (visible messages divided by in-service instances), and use a target tracking policy with a target value of 5.
- B. Use a target tracking policy that keeps average CPU utilization at 50%.
- C. Use scheduled scaling that adds instances during business hours.
- D. Use a target tracking policy on the queue's ApproximateNumberOfMessagesVisible metric with a target value of 100.

---

### Q58
**Task:** 4.1 · **Difficulty:** medium

After a lift-and-shift, a company has 2,000 Amazon EBS volumes. Most are 500 GiB gp2 volumes, and the rest are io1 volumes provisioned with 3,000 IOPS for application servers that peak at 2,500 IOPS and 150 MiB/s. The company wants to lower block storage cost without downtime or loss of performance. Which solution meets these requirements?

- A. Change all volumes to Throughput Optimized HDD (st1).
- B. Snapshot the volumes, move the snapshots to the EBS Snapshots Archive tier, and restore volumes when they are needed.
- C. Change the io1 volumes to io2 and keep the gp2 volumes.
- D. Use Elastic Volumes to change the gp2 and io1 volumes to gp3, and provision extra throughput only where 150 MiB/s is needed.

---

### Q59
**Task:** 1.1 · **Difficulty:** hard

A company has 400 projects, and new projects start every week. Engineers sign in through IAM Identity Center from an external identity provider, where each user has a project attribute. Engineers must manage only the EC2 instances and EBS volumes that are tagged with their own project. The company does not want to write new policies for every new project. Which solution meets these requirements?

- A. Create a permission set for each project, and assign it to the project's engineers in every account.
- B. Turn on attributes for access control in IAM Identity Center to pass the project attribute as a session tag, and use one permission set whose policy compares aws:ResourceTag/project with ${aws:PrincipalTag/project} and requires the tag when resources are created.
- C. Create an IAM group for each project in each account, and add IAM users to the groups.
- D. Create an SCP for each project that allows actions only on resources with the matching project tag.

---

### Q60
**Task:** 2.2 · **Difficulty:** easy

An insurance company moved its contact center to the cloud and stores about 10,000 call recordings per day in Amazon S3. It wants a text transcript of each call and the customer's sentiment and key phrases for each call. The company has no machine learning expertise. Which combination of AWS services should it use? (Choose two.)

- A. Amazon Polly
- B. Amazon Rekognition
- C. Amazon Transcribe
- D. Amazon Textract
- E. Amazon Comprehend

---

### Q61
**Task:** 4.2 · **Difficulty:** medium

After a lift-and-shift, a company has 600 Amazon EC2 instances across 20 accounts, sized to match the old physical servers. Average CPU use is 8%. The company wants rightsizing recommendations based on real data, including memory utilization, for all accounts with the least effort. Which solution meets these requirements?

- A. Review the AWS Trusted Advisor low-utilization EC2 check in each account.
- B. Buy the Savings Plans that AWS Cost Explorer recommends for the current usage.
- C. Opt in to AWS Compute Optimizer for the organization, install the CloudWatch agent to publish memory metrics, and act on its EC2 recommendations.
- D. Build CloudWatch dashboards for every instance, and ask application owners to resize their instances by hand.

---

### Q62
**Task:** 1.2 · **Difficulty:** medium

A migrated three-tier application has an internet-facing Application Load Balancer, application EC2 instances in private subnets, and an Amazon RDS for MySQL database in private database subnets. The database must accept connections only from the application tier on port 3306, and the application tier must accept traffic only from the ALB on port 8080. Rules must not need updates when the Auto Scaling group adds or removes instances. Which combination of steps meets these requirements? (Choose two.)

- A. In the database security group, allow inbound TCP 3306 from the application tier's security group.
- B. In the database subnets' network ACL, allow inbound TCP 3306 from the application subnets and deny all other inbound and outbound traffic, including ephemeral ports.
- C. In the application tier security group, allow inbound TCP 8080 from 0.0.0.0/0, because the instances are in private subnets.
- D. In the application tier security group, allow inbound TCP 8080 from the ALB's security group.
- E. In the database security group, allow inbound TCP 3306 from each application instance's private IP address, updated by a Lambda function on scaling events.

---

### Q63
**Task:** 3.1 · **Difficulty:** medium

A migrated SQL Server OLTP database runs on a Nitro-based Amazon EC2 instance. It needs a single 20 TiB volume that sustains 150,000 IOPS with sub-millisecond latency and 99.999% durability. Which storage option meets these requirements?

- A. One General Purpose SSD (gp3) volume with the maximum provisioned IOPS.
- B. A RAID 0 array of Throughput Optimized HDD (st1) volumes.
- C. The instance's NVMe instance store volumes.
- D. One Provisioned IOPS SSD (io2) Block Express volume.

---

### Q64
**Task:** 2.1 · **Difficulty:** medium

A migrated web application runs on EC2 instances in an Auto Scaling group behind an Application Load Balancer. It keeps user sessions in memory and relies on sticky sessions. When the group scales in, users are logged out, and load across instances is uneven. The company wants a stateless web tier with low-latency session access. Which solution meets these requirements?

- A. Store sessions in Amazon ElastiCache (or Amazon DynamoDB), and turn off sticky sessions on the target group.
- B. Increase the stickiness duration on the target group to 7 days.
- C. Store sessions as files on an Amazon EFS file system mounted on every instance.
- D. Set the target group deregistration delay to 1 hour so that sessions can finish before scale-in.

---

### Q65
**Task:** 4.3 · **Difficulty:** medium

A company is migrating an 8 TB on-premises data warehouse. Analysts run ad hoc SQL queries only a few hours a week, at unpredictable times, with BI tools that use PostgreSQL drivers. The company wants the lowest cost and does not want to manage clusters. Which solution meets these requirements?

- A. An Amazon Redshift provisioned RA3 cluster that runs 24/7 with Reserved Nodes.
- B. Amazon Redshift Serverless.
- C. A large Amazon Aurora PostgreSQL provisioned DB instance.
- D. A persistent Amazon EMR cluster that runs Apache Hive.

---
