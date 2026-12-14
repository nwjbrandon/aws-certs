# Mock Exam 01: Questions

SAA-C03 · Mock Exam 01 · 65 questions · 130 minutes · pass 720/1000 (≈72%) · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.1 · **Difficulty:** medium

A concert ticketing company sells tickets through a web tier on Amazon EC2. When popular events go on sale, order submissions jump to 50 times the normal rate for about 20 minutes. Each order is processed by a backend fleet of EC2 instances that call a payment provider and can take up to 2 minutes per order. During recent sales, the backend fleet was overwhelmed and some orders were lost. Orders do not need to be processed in strict sequence. Which solution will prevent lost orders and let the backend scale with demand?

- A. Publish each order to an Amazon SNS topic and subscribe the backend instances through HTTPS endpoints. Scale the backend Auto Scaling group on average CPU utilization.
- B. Write each order to an Amazon Kinesis Data Streams stream with one shard per backend instance. Have each instance read from its own shard and checkpoint after each order.
- C. Send each order to an Amazon SQS standard queue. Have the backend instances poll the queue, and scale the backend Auto Scaling group on the number of visible messages per instance.
- D. Move the backend to a larger instance type and place it behind a Network Load Balancer with connection draining enabled so that in-flight orders complete.

---

### Q2
**Task:** 1.1 · **Difficulty:** hard

A healthcare provider runs 60 AWS accounts in AWS Organizations, grouped into OUs. Auditors require that nobody in the member accounts, including each account's root user, can stop or delete AWS CloudTrail trails or remove the account from the organization. A central security team operates from a role named SecOpsAdmin and must keep the ability to change CloudTrail configuration. Which solution meets these requirements?

- A. Attach an IAM permissions boundary to every IAM role and user in the member accounts that denies the CloudTrail and Organizations actions.
- B. Attach an SCP to the OUs that denies cloudtrail:StopLogging, cloudtrail:DeleteTrail, cloudtrail:UpdateTrail, and organizations:LeaveOrganization unless aws:PrincipalArn matches the SecOpsAdmin role.
- C. Create an organization trail from the management account so that member accounts cannot modify it, and enable CloudTrail log file validation.
- D. Deploy the AWS Config managed rule cloudtrail-enabled to all accounts with automatic remediation that re-enables any trail that is stopped.

---

### Q3
**Task:** 3.3 · **Difficulty:** medium

A mobile gaming studio needs a global leaderboard for a new title. Millions of score updates arrive every minute, and the game client must fetch a player's rank and the top 100 players with sub-millisecond latency. The leaderboard can be rebuilt from the game's transaction history if it is lost. Which solution meets these requirements?

- A. Store scores in an Amazon DynamoDB table with a global secondary index that uses a constant partition key and the score as the sort key. Query the index in descending order.
- B. Store scores in an Amazon Aurora MySQL cluster with an index on the score column, and run ORDER BY queries against Aurora Replicas.
- C. Store scores in Amazon DynamoDB and place DynamoDB Accelerator (DAX) in front of the table to cache the top-100 query results.
- D. Store scores in Amazon ElastiCache for Valkey and use sorted set data structures to update scores and read ranks.

---

### Q4
**Task:** 4.1 · **Difficulty:** medium

A media company stores 400 TB of finished video clips in Amazon S3 Standard. Clips are accessed heavily for the first 30 days. After that, access is unpredictable: most clips are never viewed again, but some become popular months later and are then requested thousands of times a day. All clips must be retrievable in milliseconds. The company wants the lowest storage cost without building any access analysis. Which solution meets these requirements?

- A. Add an S3 Lifecycle rule that transitions objects to S3 Intelligent-Tiering 30 days after creation.
- B. Add an S3 Lifecycle rule that transitions objects to S3 Standard-Infrequent Access 30 days after creation.
- C. Add an S3 Lifecycle rule that transitions objects to S3 Glacier Instant Retrieval 30 days after creation.
- D. Add an S3 Lifecycle rule that transitions objects to S3 One Zone-Infrequent Access 30 days after creation.

---

### Q5
**Task:** 1.2 · **Difficulty:** medium

A fintech startup exposes a public REST API through an Application Load Balancer. Security logs show SQL injection attempts in query strings and repeated floods of requests from a small, changing set of IP addresses. The company wants to block both threats with the LEAST operational overhead. Which solution meets these requirements?

- A. Subscribe to AWS Shield Advanced for the ALB and ask the Shield Response Team to write mitigation rules for the SQL injection attempts.
- B. Add network ACL deny rules for the offending IP addresses and enable Amazon GuardDuty to detect SQL injection attempts.
- C. Associate an AWS WAF web ACL with the ALB that includes the AWS managed SQL database rule group and a rate-based rule.
- D. Deploy AWS Network Firewall in front of the ALB with custom Suricata rules that match SQL injection signatures and source IP addresses.

---

### Q6
**Task:** 2.2 · **Difficulty:** hard

A logistics company runs its dispatch application on a single Amazon EC2 instance. The instance runs both the PHP web application and a MySQL database. User sessions are already stored in the database. The company wants to remove the single points of failure with minimal changes to the application code. Which combination of steps will meet these requirements? (Choose two.)

- A. Refactor the application into AWS Lambda functions behind Amazon API Gateway.
- B. Migrate the database to Amazon RDS for MySQL with a Multi-AZ deployment and point the application at the RDS endpoint.
- C. Create a MySQL read replica on a second EC2 instance in the same Availability Zone.
- D. Enable EC2 automatic instance recovery on the existing instance with a CloudWatch alarm.
- E. Create an AMI of the web tier and launch it in an Auto Scaling group across two Availability Zones behind an Application Load Balancer.

---

### Q7
**Task:** 3.5 · **Difficulty:** medium

A retail company collects about 20,000 clickstream events per second from its website as JSON. Analysts query the data with Amazon Athena and want it in Apache Parquet format, partitioned by date, and available within a few minutes of each event. The company wants the LEAST operational overhead. Which solution meets these requirements?

- A. Send events to Amazon Kinesis Data Streams and run a consumer application on EC2 instances that batches events into CSV files in Amazon S3.
- B. Send events to an Amazon SQS queue and use an AWS Lambda function to write each event as a separate JSON object in Amazon S3.
- C. Write raw JSON events to Amazon S3 through Amazon API Gateway and run an AWS Glue ETL job once a day to convert them to Parquet.
- D. Send events to Amazon Data Firehose (Kinesis Data Firehose) with record format conversion to Parquet using an AWS Glue Data Catalog table, and deliver to Amazon S3 with date-based prefixes.

---

### Q8
**Task:** 1.3 · **Difficulty:** medium

A government records office stores signed court documents in Amazon S3. A regulation states that each document must be kept for 7 years and that no one, including administrators and the AWS account root user, may delete or overwrite a document during that period. Which solution meets these requirements?

- A. Enable S3 Object Lock on a new versioned bucket with a default retention period of 7 years in compliance mode.
- B. Enable S3 Object Lock on a new versioned bucket with a default retention period of 7 years in governance mode.
- C. Enable S3 Versioning with MFA delete and require MFA for all delete operations on the bucket.
- D. Add a bucket policy that denies s3:DeleteObject and s3:PutObject on existing keys for all principals.

---

### Q9
**Task:** 4.2 · **Difficulty:** medium

An insurance analytics team runs a nightly risk model as hundreds of containerized jobs that take about 4 hours in total. The jobs checkpoint their progress to Amazon S3 and can restart from the last checkpoint if interrupted. The jobs currently run on On-Demand EC2 instances that the team starts and stops with scripts. Which solution is MOST cost-effective?

- A. Purchase 3-year Standard Reserved Instances for the instance type used by the nightly fleet.
- B. Run the jobs in AWS Batch with a managed compute environment that uses Spot Instances, several instance types, and the price-capacity-optimized allocation strategy.
- C. Purchase a Compute Savings Plan that covers the hourly spend of the nightly fleet.
- D. Run the jobs on Amazon EC2 Dedicated Hosts so that the team can reuse its existing licenses.

---

### Q10
**Task:** 2.1 · **Difficulty:** hard

An insurer is automating claims intake. Each uploaded claim document must be analyzed with Amazon Textract. Claims over $10,000 must then wait for a human adjuster to approve them, which can take up to 5 days. Approved claims update a database and send a notification. The company wants built-in retries, a visual view of each claim's progress, and the LEAST custom code. Which solution meets these requirements?

- A. Use an AWS Step Functions Express workflow that calls Textract, waits for the adjuster's decision, and then updates the database.
- B. Chain AWS Lambda functions through Amazon SQS queues and track each claim's status in an Amazon DynamoDB table.
- C. Create Amazon EventBridge rules that invoke a different Lambda function for each step and pass the claim ID in the event detail.
- D. Use an AWS Step Functions Standard workflow that calls Textract and uses a task token callback to pause until the adjuster approves the claim.

---

### Q11
**Task:** 1.1 · **Difficulty:** medium

A university runs 40 AWS accounts in AWS Organizations. Staff sign in with credentials from an on-premises Microsoft Active Directory. The university wants staff to use their existing AD credentials to access the AWS Management Console and CLI in any account they are assigned to, with permissions managed centrally and the LEAST operational overhead. Which combination of steps will meet these requirements? (Choose two.)

- A. Enable AWS IAM Identity Center in the organization's management account.
- B. Create IAM users in each account with names that match the AD user names, and enforce MFA.
- C. Connect IAM Identity Center to the on-premises directory through AWS Directory Service AD Connector, and assign permission sets to AD groups.
- D. Create an Amazon Cognito user pool federated with the on-premises AD through SAML and use it for console access.
- E. Create an IAM SAML identity provider and a set of IAM roles in each of the 40 accounts.

---

### Q12
**Task:** 3.1 · **Difficulty:** medium

A genomics research institute runs a cluster of 200 Linux EC2 instances for sequence alignment. The jobs need a shared POSIX file system with sub-millisecond latency and hundreds of GB/s of aggregate throughput. Input data sets are stored in Amazon S3, and results must be written back to S3 when jobs finish. Which storage solution meets these requirements?

- A. Amazon EFS with Max I/O performance mode and Elastic throughput.
- B. Mountpoint for Amazon S3 on each instance, reading and writing directly to the S3 bucket.
- C. Amazon FSx for Lustre with a data repository association linked to the S3 bucket.
- D. Amazon FSx for Windows File Server with a Multi-AZ deployment and SSD storage.

---

### Q13
**Task:** 2.2 · **Difficulty:** hard

An e-commerce company runs its order database on Amazon Aurora MySQL in us-east-1. The business requires that the database can be recovered in another Region if us-east-1 becomes unavailable, with an RPO of a few seconds and an RTO of less than 15 minutes. Which solution meets these requirements?

- A. Add Aurora Replicas in all three Availability Zones in us-east-1 and enable automatic failover.
- B. Convert the cluster to an Aurora global database with a secondary cluster in us-west-2, and fail over to the secondary Region during a regional outage.
- C. Use AWS Backup to copy Aurora snapshots to us-west-2 every hour and restore the latest snapshot during an outage.
- D. Create a cross-Region read replica that uses MySQL binary log replication and promote it during an outage.

---

### Q14
**Task:** 1.2 · **Difficulty:** medium

An application on EC2 instances in private subnets connects to an Amazon RDS for PostgreSQL database. The database password is hard-coded in the application's configuration file. A security review requires that the credential be removed from the file, rotated automatically every 30 days, and retrieved at runtime without traffic leaving the AWS network. Which solution meets these requirements with the LEAST operational overhead?

- A. Store the credential in AWS Secrets Manager with managed rotation enabled, grant the instance profile permission to read the secret, and create an interface VPC endpoint for Secrets Manager.
- B. Store the credential as a SecureString parameter in AWS Systems Manager Parameter Store and grant the instance profile permission to read it.
- C. Store the credential in an S3 object encrypted with SSE-KMS and use a scheduled Lambda function to change the password and update the object every 30 days.
- D. Pass the credential to the instances in EC2 user data encrypted with an AWS KMS key, and replace the instances every 30 days.

---

### Q15
**Task:** 4.4 · **Difficulty:** medium

A video analytics company runs EC2 instances in private subnets. The instances download about 50 TB per month of source footage from an S3 bucket in the same Region. The monthly bill shows high NAT gateway data processing charges. Which solution reduces cost the MOST without exposing the instances to the internet?

- A. Create an interface VPC endpoint for Amazon S3 and update the application to use the endpoint-specific DNS name.
- B. Replace the NAT gateway with a NAT instance on a large EC2 instance type.
- C. Move the instances to public subnets and assign public IP addresses so that S3 traffic uses the internet gateway.
- D. Create a gateway VPC endpoint for Amazon S3 and add it to the route tables of the private subnets.

---

### Q16
**Task:** 3.2 · **Difficulty:** medium

A real estate website uses an AWS Lambda function to create resized thumbnails of listing photos. The function is CPU-bound, is configured with 512 MB of memory, and averages 9 seconds per invocation. Users complain that thumbnails appear too slowly. Which change will MOST effectively reduce the function's execution time?

- A. Configure provisioned concurrency for the function.
- B. Configure reserved concurrency for the function equal to the peak number of uploads per second.
- C. Increase the function's memory setting to 2,048 MB.
- D. Put an Amazon SQS queue in front of the function and process photos in batches of 10.

---

### Q17
**Task:** 1.3 · **Difficulty:** hard

A pharmaceutical company stores clinical trial data in an S3 bucket in account A. The bucket uses SSE-KMS with a customer managed key in account A. Data scientists in account B assume an IAM role named Analyst that must read objects from the bucket. Requests from the Analyst role currently fail with AccessDenied. Which solution grants access while following the principle of least privilege?

- A. Add a bucket policy statement in account A that allows s3:GetObject for the Analyst role. No other changes are needed because S3 decrypts objects on behalf of the caller.
- B. Add the Analyst role to the KMS key policy with kms:Decrypt, add a bucket policy statement that allows s3:GetObject for the role, and attach an IAM policy to the role in account B that allows s3:GetObject on the bucket and kms:Decrypt on the key.
- C. Re-encrypt the bucket with the AWS managed key aws/s3 and add account B to that key's key policy.
- D. Grant account B full access in the KMS key policy and attach the AdministratorAccess managed policy to the Analyst role.

---

### Q18
**Task:** 2.1 · **Difficulty:** medium

A video-sharing startup stores uploads in an S3 bucket. Each upload must trigger three independent processes: transcoding, thumbnail generation, and content moderation with Amazon Rekognition. Each process is owned by a different team, must scale on its own, and must not be affected if another process fails or slows down. Which combination of steps will meet these requirements? (Choose two.)

- A. Configure an S3 event notification that invokes one Lambda function, which calls the three processes in sequence.
- B. Configure an S3 event notification that publishes to an Amazon SNS topic.
- C. Send all S3 event notifications to a single Amazon SQS queue that all three teams' consumers poll.
- D. Subscribe a separate Amazon SQS queue for each process to the SNS topic, and have each team consume from its own queue.
- E. Configure the bucket to replicate each upload to three separate buckets, one for each team.

---

### Q19
**Task:** 4.3 · **Difficulty:** medium

A marketing agency runs an internal reporting tool on Amazon RDS for MySQL on a db.r6g.xlarge instance that runs 24 hours a day. The tool is used a few times a day during business hours, at unpredictable times, and is idle at night and on weekends. CPU utilization averages 3%. The agency wants to cut database cost with the LEAST operational overhead and without changing the relational schema. Which solution meets these requirements?

- A. Purchase a 1-year Reserved Instance for the db.r6g.xlarge instance.
- B. Migrate the data to Amazon DynamoDB with on-demand capacity mode.
- C. Add a read replica and send all reporting queries to it so that a smaller primary instance can be used.
- D. Migrate the database to Amazon Aurora MySQL Serverless v2 with a low minimum capacity so that capacity scales down automatically when the tool is idle.

---

### Q20
**Task:** 1.1 · **Difficulty:** medium

A fitness company is building a mobile app. Users sign in with a social identity provider and upload workout photos directly from the app to Amazon S3. Each user must be able to read and write objects only under their own prefix in the bucket, and the app must not contain long-term AWS credentials. Which solution meets these requirements?

- A. Use an Amazon Cognito identity pool federated with the social identity provider, and give the authenticated role an IAM policy that limits S3 access to a prefix built from the ${cognito-identity.amazonaws.com:sub} policy variable.
- B. Create an IAM user for each app user during sign-up and store the user's access keys in the device's secure storage.
- C. Embed the access keys of a single IAM user in the app and enforce per-user prefixes in the app code.
- D. Create one S3 access point for each user and add the access point ARN to the user's profile.

---

### Q21
**Task:** 3.4 · **Difficulty:** medium

A game studio runs real-time multiplayer servers that use UDP on EC2 instances behind Network Load Balancers in us-west-2 and eu-west-1. Players around the world report high jitter. The studio wants players to connect to fixed IP addresses, to have their traffic enter the AWS network as close to them as possible, and to fail over automatically to the other Region if one Region becomes unhealthy. Which solution meets these requirements?

- A. Put an Amazon CloudFront distribution in front of both Network Load Balancers with origin failover.
- B. Create an AWS Global Accelerator standard accelerator with an endpoint group in each Region that points to the Network Load Balancers.
- C. Create Amazon Route 53 latency-based records for the two Network Load Balancers with health checks.
- D. Connect the two Regions with AWS Transit Gateway inter-Region peering and advertise a single Elastic IP address.

---

### Q22
**Task:** 2.2 · **Difficulty:** medium

A travel booking company hosts its website on an Application Load Balancer in us-east-1. If the site becomes unavailable, the company wants DNS to automatically send users to a static maintenance page hosted as an S3 static website in us-west-2. Which Amazon Route 53 configuration meets this requirement?

- A. Weighted records that send 100% of traffic to the ALB and 0% to the S3 website endpoint.
- B. Latency-based records for the ALB and the S3 website endpoint without health checks.
- C. Failover records with a primary alias record for the ALB associated with a health check, and a secondary alias record for the S3 website endpoint.
- D. Geolocation records that send North American users to the ALB and all other users to the S3 website endpoint.

---

### Q23
**Task:** 1.2 · **Difficulty:** hard

A three-tier application uses an internet-facing Application Load Balancer in public subnets, EC2 instances in an Auto Scaling group in private subnets, and an Amazon RDS for PostgreSQL DB instance in isolated database subnets. The security team requires that the application instances accept traffic only from the load balancer and that the database accepts traffic only from the application instances. The rules must keep working as instances are added and removed. Which combination of steps will meet these requirements? (Choose two.)

- A. In the application instances' security group, allow inbound traffic on the application port only from the ALB's security group.
- B. In the database security group, allow inbound traffic on port 5432 from 0.0.0.0/0 and rely on the private subnet to block external access.
- C. Add network ACL rules on the database subnets that allow the IP address of each application instance and update them from a Lambda function on scaling events.
- D. Make the DB instance publicly accessible so the application can reach it through the internet gateway, and restrict access with a network ACL.
- E. In the database security group, allow inbound traffic on port 5432 only from the application instances' security group.

---

### Q24
**Task:** 4.1 · **Difficulty:** medium

A law firm has 300 TB of case archives on on-premises Windows file servers. Most files are rarely opened, but lawyers must keep browsing them through the same SMB file share, and recently used files must open quickly from the office. The firm wants to stop buying on-premises storage and pay the lowest storage cost. Which solution meets these requirements?

- A. Migrate the archives to Amazon FSx for Windows File Server in a Multi-AZ deployment and map the share over AWS Direct Connect.
- B. Deploy AWS Storage Gateway as an Amazon S3 File Gateway on premises with an SMB share, store the files in S3 with a lifecycle rule to S3 Standard-IA, and use the gateway's local cache for recent files.
- C. Deploy AWS Storage Gateway as a Volume Gateway in cached mode and present the volumes to the Windows file servers over iSCSI.
- D. Deploy AWS Storage Gateway as a Tape Gateway and archive the files to S3 Glacier Deep Archive with the existing backup software.

---

### Q25
**Task:** 3.3 · **Difficulty:** hard

A social media application runs thousands of concurrent AWS Lambda function invocations during traffic spikes. Each invocation opens a connection to an Amazon Aurora PostgreSQL cluster. During spikes, the database returns "too many connections" errors and CPU usage rises from connection churn, even though query volume is moderate. Which solution resolves the issue with the LEAST change to the application?

- A. Create an Amazon RDS Proxy for the Aurora cluster and point the Lambda functions at the proxy endpoint.
- B. Scale the Aurora writer up to a larger instance class to raise the max_connections value.
- C. Add Aurora Auto Scaling for Aurora Replicas and send all Lambda connections to the reader endpoint.
- D. Add an Amazon ElastiCache for Redis OSS cluster in front of Aurora and cache all query results.

---

### Q26
**Task:** 2.1 · **Difficulty:** medium

A publishing company is moving a Java web application from on-premises virtual machines to containers on AWS. The application is split into four services that each need different scaling. The company does not want to manage servers or cluster capacity, wants to pay only for the resources each task uses, and wants path-based routing to the services. Which solution meets these requirements?

- A. Amazon EKS with managed node groups of EC2 instances behind a Network Load Balancer.
- B. AWS Elastic Beanstalk with the single-container Docker platform for each service.
- C. AWS Lambda functions packaged as container images for each service, invoked through Lambda function URLs.
- D. Amazon ECS services on AWS Fargate behind an Application Load Balancer with path-based listener rules.

---

### Q27
**Task:** 1.3 · **Difficulty:** medium

A bank encrypts its Amazon EBS volumes with an AWS KMS key. A new compliance rule requires that the key material be rotated every year, that existing volumes stay readable without re-encryption, and that every use of the key be auditable. Which solution meets these requirements with the LEAST operational overhead?

- A. Create a new KMS key every year, create snapshots of all volumes, and copy the snapshots with the new key.
- B. Use the AWS managed key aws/ebs and request annual rotation through AWS Support.
- C. Use a customer managed KMS key with automatic key rotation enabled, and review key usage in AWS CloudTrail.
- D. Use a KMS key in a CloudHSM custom key store and enable automatic key rotation on it.

---

### Q28
**Task:** 3.5 · **Difficulty:** hard

A wealth management firm has a 2 PB data lake in Amazon S3. Analysts from different teams query it with Amazon Athena. The compliance team requires that each team sees only specific columns, such as masking out client tax IDs, and only rows for the regions that team covers. Permissions must be managed centrally in one place. Which solution meets these requirements?

- A. Register the S3 locations with AWS Lake Formation, catalog the tables in the AWS Glue Data Catalog, and grant each team Lake Formation permissions with data filters for columns and rows.
- B. Write S3 bucket policies that grant each team's IAM role access to specific prefixes in the data lake.
- C. Load the data into an Amazon Redshift provisioned cluster and create a separate view for each team.
- D. Enable Amazon Macie on the bucket and configure it to hide sensitive columns from Athena queries.

---

### Q29
**Task:** 2.2 · **Difficulty:** medium

A stateless order-tracking application runs on EC2 instances in an Auto Scaling group behind an Application Load Balancer. Sometimes an instance's application process hangs and returns HTTP 500 errors, but the instance still passes EC2 status checks, so it is not replaced. The team also wants to see which downstream service causes slow requests. Which combination of steps will meet these requirements? (Choose two.)

- A. Increase the Auto Scaling group's health check grace period to 60 minutes.
- B. Enable CloudTrail data events for the ALB to record each failed request.
- C. Turn on Elastic Load Balancing health checks for the Auto Scaling group so that instances that fail the target group health check are replaced.
- D. Instrument the application with AWS X-Ray to trace requests through downstream services.
- E. Replace the Application Load Balancer with a Network Load Balancer that uses TCP health checks.

---

### Q30
**Task:** 1.1 · **Difficulty:** medium

A developer in the company's development account sometimes needs to update Amazon ECS services in the production account. Security policy forbids long-term credentials in the production account and requires MFA for production changes. Which solution meets these requirements?

- A. Create an IAM user for the developer in the production account with access keys, and rotate the keys every 90 days.
- B. Create an IAM role in the production account with ECS permissions and a trust policy that allows the development account and requires aws:MultiFactorAuthPresent. Allow the developer to call sts:AssumeRole on that role.
- C. Share the production account's root user credentials through AWS Secrets Manager and require MFA on the root user.
- D. Use AWS Resource Access Manager to share the ECS cluster from the production account with the development account.

---

### Q31
**Task:** 4.2 · **Difficulty:** medium

A SaaS company runs a web tier of 20 m6i.xlarge On-Demand instances 24 hours a day and expects similar compute spend for the next 3 years. During the next year, it plans to move part of the tier to AWS Fargate and possibly change to Graviton-based instance families. Which purchasing option gives the largest discount while keeping that flexibility?

- A. 3-year Standard Reserved Instances for m6i.xlarge in the current Region.
- B. A 3-year EC2 Instance Savings Plan for the m6i family in the current Region.
- C. Spot Instances for the whole web tier with a capacity-optimized allocation strategy.
- D. A 3-year Compute Savings Plan sized to the steady hourly spend.

---

### Q32
**Task:** 3.4 · **Difficulty:** hard

A manufacturing company has 25 VPCs in one Region and an on-premises data center connected through AWS Direct Connect. Every VPC must reach every other VPC and the data center. The company expects to add more VPCs each quarter and wants simple, centralized routing. Which solution meets these requirements?

- A. Create a full mesh of VPC peering connections and a private virtual interface from Direct Connect to each VPC.
- B. Create a separate AWS Site-to-Site VPN connection from the data center to each VPC and peer the VPCs together.
- C. Attach all VPCs to an AWS Transit Gateway and connect the transit gateway to Direct Connect through a Direct Connect gateway and a transit virtual interface.
- D. Expose services in each VPC through AWS PrivateLink endpoint services and create interface endpoints in every other VPC.

---

### Q33
**Task:** 1.2 · **Difficulty:** medium

A hospital runs an internal staff scheduling application on EC2 instances behind an internal Application Load Balancer in a VPC. The VPC is already connected to the hospital's main campus through AWS Site-to-Site VPN. Nurses who work from home and travel between clinics must also reach the application from their laptops, authenticating with their existing SAML identity provider. The application must not be exposed to the internet. Which solution meets these requirements?

- A. Create an AWS Client VPN endpoint associated with the VPC, use SAML-based federated authentication, and authorize access to the application's subnets.
- B. Create a separate Site-to-Site VPN connection for each nurse's home router.
- C. Change the ALB to internet-facing and allow only the nurses' home IP addresses in its security group.
- D. Order an AWS Direct Connect hosted connection for each clinic and for each nurse's home office.

---

### Q34
**Task:** 2.1 · **Difficulty:** medium

A freight brokerage receives shipment manifests from 300 partners over SFTP. Today a single EC2 instance runs an SFTP server and copies files to Amazon S3, and it has failed twice this year. Partners cannot change their SFTP clients or the host name they connect to, which the brokerage controls in DNS. The brokerage wants a highly available, managed solution that stores files directly in S3 and starts processing when a file arrives. Which solution meets these requirements?

- A. Run the SFTP server in an Auto Scaling group of two instances behind a Network Load Balancer and mount the S3 bucket with Mountpoint for Amazon S3.
- B. Create an AWS Transfer Family SFTP server with Amazon S3 storage, point the partner host name at the server endpoint, and use S3 event notifications to start processing.
- C. Ask partners to upload with presigned S3 URLs generated by an Amazon API Gateway endpoint.
- D. Use AWS DataSync agents at each partner site to copy files to the S3 bucket on a schedule.

---

### Q35
**Task:** 4.4 · **Difficulty:** hard

A broadcaster sends about 20 TB per month of edited video from AWS back to its on-premises playout center and needs consistent network performance for these transfers. Today the traffic uses an AWS Site-to-Site VPN over the internet, and data transfer out charges are a large part of the AWS bill. Which solution will MOST reduce the data transfer cost while improving consistency?

- A. Set up an AWS Direct Connect connection between the playout center and AWS and route the transfers over a private virtual interface.
- B. Add a second Site-to-Site VPN connection and use equal-cost multi-path routing on a transit gateway.
- C. Put an AWS Global Accelerator accelerator in front of the S3 bucket that holds the video.
- D. Serve the video files to the playout center through an Amazon CloudFront distribution.

---

### Q36
**Task:** 3.1 · **Difficulty:** medium

A trading firm is moving a self-managed database to an EC2 instance. The database needs a single block volume that delivers 200,000 provisioned IOPS with sub-millisecond latency, and the data must survive instance stops and failures with the highest durability that EBS offers. Which storage option meets these requirements?

- A. A General Purpose SSD (gp3) volume with the maximum provisioned IOPS.
- B. Instance store NVMe volumes configured in RAID 0.
- C. A Throughput Optimized HDD (st1) volume.
- D. A Provisioned IOPS SSD (io2 Block Express) volume on a supported Nitro-based instance.

---

### Q37
**Task:** 1.3 · **Difficulty:** medium

A health insurance company has 30 AWS accounts in AWS Organizations. It must find every S3 bucket that contains personal health information or other personal data, and it must make sure that no bucket in any account can be made public, now or in the future. Which combination of steps will meet these requirements? (Choose two.)

- A. Enable Amazon GuardDuty S3 Protection in every account to classify the objects in each bucket.
- B. Enable Amazon Macie for the organization from a delegated administrator account and run automated sensitive data discovery.
- C. Run Amazon Inspector scans against all S3 buckets to find sensitive data.
- D. Review the AWS Trusted Advisor S3 bucket permissions check in each account every week.
- E. Turn on S3 Block Public Access at the account level in every account and use an SCP to deny changes to the Block Public Access settings.

---

### Q38
**Task:** 2.2 · **Difficulty:** medium

A shipping company is moving an order management application to AWS. The application uses Apache ActiveMQ with JMS and OpenWire, and the company wants to avoid code changes. The message broker must survive the loss of an Availability Zone without manual work. Which solution meets these requirements?

- A. Replace ActiveMQ with Amazon SQS FIFO queues and update the application to use the AWS SDK.
- B. Run ActiveMQ on an EC2 instance in an Auto Scaling group with a minimum and maximum of one instance.
- C. Use Amazon MQ for ActiveMQ with an active/standby broker deployment across two Availability Zones.
- D. Replace ActiveMQ with Amazon SNS topics and subscribe the application's consumers.

---

### Q39
**Task:** 3.2 · **Difficulty:** hard

A language-learning company serves speech scoring requests from EC2 instances in an Auto Scaling group behind an Application Load Balancer. Load tests show that each instance handles about 1,000 requests per minute before latency degrades, but CPU utilization stays between 30% and 50% at that point because the bottleneck is a native library. Which scaling policy will keep latency stable as traffic changes?

- A. A target tracking policy on the ALBRequestCountPerTarget metric with a target value of about 1,000.
- B. A target tracking policy on average CPU utilization with a target value of 50%.
- C. A scheduled scaling action that doubles capacity during business hours in each time zone.
- D. A step scaling policy on the NetworkIn metric of the Auto Scaling group.

---

### Q40
**Task:** 1.1 · **Difficulty:** hard

A company stores shared software packages in an S3 bucket in its tooling account. Every account in the company's AWS organization must be able to read the packages, and no principal outside the organization may read them. The company adds and removes accounts every month and does not want to update the bucket policy each time. Which bucket policy condition meets these requirements?

- A. A condition on aws:SourceVpce that lists the VPC endpoint IDs of all accounts.
- B. A Principal element that lists the account ID of every member account.
- C. A condition on aws:SourceIp that lists the NAT gateway addresses of all accounts.
- D. A condition on aws:PrincipalOrgID that matches the organization ID.

---

### Q41
**Task:** 4.3 · **Difficulty:** medium

A utility company collects a reading every minute from 50,000 smart meters through an HTTPS API. Each reading is about 1 KB and is always queried by meter ID and time range. Readings older than 90 days must be removed. Write traffic is uneven because meters batch their uploads after network outages. Which database design is MOST cost-effective?

- A. An Amazon Aurora PostgreSQL provisioned cluster with a table partitioned by month and a nightly job that drops old partitions.
- B. An Amazon DynamoDB table in on-demand capacity mode with meter ID as the partition key, the reading timestamp as the sort key, and Time to Live set to expire items after 90 days.
- C. An Amazon Redshift provisioned cluster with a daily COPY from S3 and a scheduled DELETE for rows older than 90 days.
- D. An Amazon ElastiCache for Valkey cluster with a 90-day key expiry on each reading.

---

### Q42
**Task:** 2.1 · **Difficulty:** hard

A digital bank exposes a payments API through Amazon API Gateway (REST API) with AWS Lambda. The Lambda function calls a core banking system that can handle at most 100 requests per second. Traffic spikes to 2,000 requests per second during payroll days. Clients only need an acknowledgment, and payments can be processed asynchronously. Which combination of steps will protect the core banking system while making sure no request is lost? (Choose two.)

- A. Integrate API Gateway directly with an Amazon SQS queue so that each request is stored as a message.
- B. Raise the account's Lambda concurrency quota to 3,000 so that the function can absorb the spike.
- C. Enable API Gateway response caching with a 300-second TTL.
- D. Process the queue with a Lambda function whose SQS event source mapping has a maximum concurrency setting sized to stay under the core system's limit.
- E. Configure 2,000 units of provisioned concurrency on the Lambda function.

---

### Q43
**Task:** 1.2 · **Difficulty:** medium

An application in private subnets uses AWS KMS to decrypt data keys and AWS Secrets Manager to read credentials. The VPC has no NAT gateway or internet gateway, and the security team requires that calls to these services stay on the AWS network. The application uses the default AWS SDK endpoints. Which solution meets these requirements?

- A. Create gateway VPC endpoints for AWS KMS and Secrets Manager and add them to the private route tables.
- B. Add an internet gateway and restrict outbound traffic in the security group to the AWS service IP ranges.
- C. Create interface VPC endpoints for AWS KMS and Secrets Manager with private DNS enabled, and allow HTTPS from the application's security group.
- D. Create a VPC peering connection to an AWS-managed VPC that hosts the KMS and Secrets Manager endpoints.

---

### Q44
**Task:** 3.5 · **Difficulty:** medium

A streaming media company processes 50 TB of player logs every night with existing Apache Spark and Apache Hive jobs that use custom JAR files and specific Spark configuration tuning. The jobs run for about 3 hours. The company wants to stop paying for idle cluster capacity during the day. Which solution meets these requirements MOST cost-effectively?

- A. Rewrite the jobs as Amazon Athena queries that run on a schedule.
- B. Launch a transient Amazon EMR cluster each night that runs the jobs and then terminates, with task nodes on Spot Instances.
- C. Rewrite the jobs as AWS Lambda functions that each process one log file.
- D. Load the logs into an Amazon Redshift provisioned cluster and rewrite the jobs as SQL stored procedures.

---

### Q45
**Task:** 4.1 · **Difficulty:** medium

A retail company must keep backups of the EBS volumes for its order system: 7 daily backups, 4 weekly backups, and 12 monthly backups. Monthly backups are rarely restored, and the company wants them stored at the lowest cost. The company wants a managed solution with no custom scripts. Which solution meets these requirements?

- A. Use a scheduled Lambda function to create snapshots and delete old ones based on tags.
- B. Export the snapshots to Amazon S3 Glacier Deep Archive with S3 Lifecycle rules.
- C. Keep all snapshots in the EBS snapshot standard tier and delete them manually when they expire.
- D. Create an AWS Backup plan with daily, weekly, and monthly rules that have the required retention, and move the monthly recovery points to cold storage.

---

### Q46
**Task:** 2.2 · **Difficulty:** hard

A video streaming service stores user watch history in an Amazon DynamoDB table in us-east-1. The service is launching in Australia and needs low-latency reads and writes from ap-southeast-2. Both Regions must accept writes at the same time, and either Region must keep working if the other Region fails. Which solution meets these requirements with the LEAST operational overhead?

- A. Convert the table to a DynamoDB global table with a replica in ap-southeast-2.
- B. Use DynamoDB Streams and a Lambda function to copy each change to a table in ap-southeast-2.
- C. Enable point-in-time recovery and restore the table to ap-southeast-2 every hour.
- D. Deploy a DynamoDB Accelerator (DAX) cluster in ap-southeast-2 that reads from the us-east-1 table.

---

### Q47
**Task:** 1.3 · **Difficulty:** medium

A food delivery company serves its website at www.example.com through an Amazon CloudFront distribution whose origin is an Application Load Balancer in eu-central-1. All traffic must be encrypted in transit from the viewer to CloudFront and from CloudFront to the ALB, and certificates must renew automatically. Which combination of steps will meet these requirements? (Choose two.)

- A. Request a public certificate in AWS Certificate Manager in eu-central-1 and associate it with the CloudFront distribution.
- B. Upload a third-party certificate to IAM and associate it with the CloudFront distribution.
- C. Request a public certificate in AWS Certificate Manager in us-east-1 and associate it with the CloudFront distribution, with the viewer protocol policy set to redirect HTTP to HTTPS.
- D. Create a self-signed certificate on the EC2 instances and set the origin protocol policy to HTTP only.
- E. Request a public certificate in AWS Certificate Manager in eu-central-1, attach it to an HTTPS listener on the ALB, and set the origin protocol policy to HTTPS only.

---

### Q48
**Task:** 3.3 · **Difficulty:** medium

An online retailer runs its product catalog on Amazon Aurora MySQL. During seasonal sales, read traffic increases fivefold, and long-running reporting queries slow down the writer instance. The retailer wants to keep write performance stable and scale reads automatically. Which solution meets these requirements?

- A. Scale the writer instance to the largest instance class before each sale.
- B. Migrate the catalog to Amazon DynamoDB and rewrite the reporting queries.
- C. Add Aurora Replicas with Aurora Auto Scaling, send catalog reads to the reader endpoint, and run reports on a custom endpoint for specific replicas.
- D. Enable Aurora Backtrack so that reporting queries can run against an earlier point in time.

---

### Q49
**Task:** 1.1 · **Difficulty:** easy

A nonprofit is moving its donor database from a self-managed MySQL server to Amazon RDS for MySQL. Its board asks which security tasks the nonprofit will still own after the migration, under the AWS shared responsibility model. Which task remains the nonprofit's responsibility?

- A. Applying operating system patches to the hosts that run the DB instance.
- B. Physically securing the data center hardware that stores the database.
- C. Replacing failed storage hardware under the DB instance.
- D. Managing database user accounts, security group rules, and whether encryption at rest is enabled.

---

### Q50
**Task:** 2.1 · **Difficulty:** medium

A news publisher serves readers worldwide. Article pages are generated by an Application Load Balancer and EC2 fleet in eu-west-2, and images, CSS, and scripts are stored in an S3 bucket. Readers far from Europe see slow page loads, and the origin is overloaded during breaking news. The S3 bucket must not be publicly accessible. Which solution meets these requirements?

- A. Enable S3 Transfer Acceleration on the bucket and add more EC2 instances to the Auto Scaling group.
- B. Create an Amazon CloudFront distribution with the ALB and the S3 bucket as origins, use cache behaviors for static paths, and restrict the bucket to CloudFront with origin access control.
- C. Create an AWS Global Accelerator accelerator for the ALB and make the S3 bucket public for static assets.
- D. Use S3 Cross-Region Replication to copy static assets to buckets in four other Regions and use Route 53 geolocation routing.

---

### Q51
**Task:** 4.2 · **Difficulty:** hard

A software company gives each developer a large EC2 instance for a development environment. The environments are used from 8 AM to 6 PM on weekdays. When an environment starts, it takes 20 minutes to load caches and in-memory indexes, and developers want to resume where they left off each morning. Which solution reduces cost the MOST while meeting these requirements?

- A. Run the development environments on Spot Instances so that they cost less during the day.
- B. Purchase 1-year Reserved Instances for the development instances.
- C. Enable hibernation on the instances and hibernate them every evening and weekend on a schedule, resuming them each workday morning.
- D. Move each environment to a smaller burstable instance type that runs 24 hours a day.

---

### Q52
**Task:** 3.4 · **Difficulty:** medium

A market data provider streams price updates to clients over long-lived TCP connections. The service must handle millions of requests per second with very low latency, expose one static IP address per Availability Zone so that clients can allow-list it, and preserve the clients' source IP addresses for the backend. Which load balancing option meets these requirements?

- A. A Network Load Balancer with an Elastic IP address in each enabled Availability Zone.
- B. An Application Load Balancer with sticky sessions enabled.
- C. A Gateway Load Balancer with GENEVE encapsulation to the backend.
- D. An Application Load Balancer fronted by Amazon CloudFront.

---

### Q53
**Task:** 1.2 · **Difficulty:** hard

A financial services company has 15 VPCs attached to an AWS Transit Gateway. A new policy requires that all traffic between VPCs, and all internet egress, pass through a fleet of third-party next-generation firewall appliances that must scale out and stay highly available without changes to the workloads. Which combination of steps will meet these requirements? (Choose two.)

- A. Add network ACL rules in each VPC that copy the firewall vendor's rule set.
- B. Deploy the firewall appliances behind a Gateway Load Balancer in a central inspection VPC and create Gateway Load Balancer endpoints.
- C. Attach the inspection VPC to the transit gateway with appliance mode enabled and configure transit gateway route tables to send inter-VPC and egress traffic through it.
- D. Associate an AWS WAF web ACL with every VPC to inspect east-west traffic.
- E. Enable AWS Shield Advanced on each VPC's NAT gateway.

---

### Q54
**Task:** 2.2 · **Difficulty:** medium

An online education platform runs in eu-west-1 on EC2 instances and Amazon RDS for PostgreSQL. The business sets an RPO of 5 minutes and an RTO of 2 hours for a regional disaster, and asks for the lowest-cost strategy that meets both targets. Which disaster recovery strategy should a solutions architect recommend?

- A. Multi-site active/active with full production capacity running in a second Region behind Route 53 latency routing.
- B. Backup and restore using daily AWS Backup copies of the database and AMIs to a second Region.
- C. Warm standby with a scaled-down but fully running copy of the application in a second Region.
- D. Pilot light with a cross-Region read replica of the database running in a second Region, AMIs copied to that Region, and the application tier launched from infrastructure as code during failover.

---

### Q55
**Task:** 4.4 · **Difficulty:** medium

A marketing analytics company runs a nightly batch cluster of 40 EC2 instances that exchange several hundred terabytes of shuffle data each month. The instances are spread across three Availability Zones, and inter-AZ data transfer is now one of the largest items on the bill. The batch job can simply be rerun the next night if an Availability Zone fails. Which change reduces the data transfer cost the MOST?

- A. Connect the subnets in the three Availability Zones with VPC peering.
- B. Launch the whole batch cluster in a single Availability Zone.
- C. Route traffic between the instances through an AWS Transit Gateway.
- D. Create interface VPC endpoints in each Availability Zone for the cluster's internal traffic.

---

### Q56
**Task:** 3.1 · **Difficulty:** medium

A recipe-sharing website runs on Linux EC2 instances in an Auto Scaling group across three Availability Zones. All instances must read and write the same user-uploaded images through a shared file system. Storage needs grow unpredictably, and throughput spikes when a recipe goes viral. The company wants no capacity planning. Which solution meets these requirements?

- A. Amazon EFS with the Elastic throughput mode, mounted on every instance.
- B. An Amazon EBS io2 volume with Multi-Attach enabled and attached to every instance.
- C. Amazon FSx for Windows File Server mounted over SMB on every instance.
- D. Instance store volumes on each instance, synchronized with rsync every minute.

---

### Q57
**Task:** 1.3 · **Difficulty:** hard

A healthcare SaaS provider backs up Amazon RDS databases and Amazon DynamoDB tables. After a ransomware incident at a peer company, the provider requires that backups cannot be deleted or have their retention shortened, even by someone who has gained administrator access to the production account. Which solution meets these requirements?

- A. Take manual RDS snapshots and DynamoDB on-demand backups, and attach an IAM policy that denies delete actions to all administrator roles.
- B. Increase the RDS automated backup retention period to 35 days and enable DynamoDB point-in-time recovery.
- C. Use AWS Backup with cross-account copies to a vault in a separate backup account, and apply AWS Backup Vault Lock in compliance mode to that vault.
- D. Export the snapshots to an S3 bucket in the production account and enable S3 Versioning on the bucket.

---

### Q58
**Task:** 2.1 · **Difficulty:** hard

An online marketplace's order service emits order events. Several internal teams want to receive only the events that match conditions on fields such as order value and country. A SaaS fraud-scoring partner must receive selected events through its HTTPS API with an API key. Teams also want to discover event schemas and replay past events after deploying bug fixes. Which solution meets these requirements with the LEAST custom code?

- A. Publish events to an Amazon EventBridge custom event bus, use rules with event patterns for each team, an API destination for the partner, the schema registry, and an event archive for replay.
- B. Publish events to an Amazon SNS standard topic with subscription filter policies and an HTTPS subscription for the partner.
- C. Publish events to an Amazon SQS standard queue that every team polls, discarding events they do not need.
- D. Publish events to an Amazon Kinesis Data Streams stream and have each team write a consumer application that filters records.

---

### Q59
**Task:** 4.3 · **Difficulty:** hard

A logistics company runs a 5 TB on-premises Oracle database and wants to eliminate Oracle license costs as part of moving to AWS. The application uses standard SQL and a moderate number of PL/SQL stored procedures, and the company can spend some effort converting them. Which approach gives the lowest long-term database cost?

- A. Migrate to Amazon RDS for Oracle with the Bring Your Own License model.
- B. Convert the schema and code with AWS DMS Schema Conversion and migrate the data to Amazon Aurora PostgreSQL with AWS DMS.
- C. Migrate to Amazon RDS for Oracle with the License Included model.
- D. Lift and shift the database to Oracle on EC2 instances with Dedicated Hosts.

---

### Q60
**Task:** 1.1 · **Difficulty:** medium

A fast-growing gaming company wants to set up a multi-account AWS environment. It needs preventive and detective guardrails, a central log archive account, a separate audit account, and a self-service way to create new accounts that already follow the company's baseline. It wants the LEAST operational overhead. Which solution meets these requirements?

- A. Create accounts in AWS Organizations manually, write SCPs for each guardrail, and build a CloudFormation StackSet for logging.
- B. Use AWS Service Catalog to publish a product that creates IAM users in a single shared account for each team.
- C. Set up an AWS Control Tower landing zone and use Account Factory to provision new accounts.
- D. Enable IAM Identity Center and create a permission set for each team in the management account.

---

### Q61
**Task:** 3.2 · **Difficulty:** medium

An automotive engineering firm must run 10,000 independent crash simulations each week. Each simulation is packaged as a container, needs one GPU, and runs for 1 to 3 hours. The firm wants a managed job queue that schedules the simulations and provisions the right instances automatically. Which solution meets these requirements?

- A. Run each simulation as an AWS Lambda function with 10,240 MB of memory.
- B. Run each simulation as an Amazon ECS task on AWS Fargate.
- C. Run the simulations as steps on a long-running Amazon EMR cluster.
- D. Submit the simulations to AWS Batch job queues backed by a managed compute environment of GPU instances.

---

### Q62
**Task:** 2.2 · **Difficulty:** hard

A tour operator is moving a legacy web application to EC2 instances behind an Application Load Balancer. The application keeps user sessions in local memory and stores uploaded documents on the local disk. The operator wants the application to keep working if an instance or an entire Availability Zone fails, with as few code changes as possible. Which combination of steps will meet these requirements? (Choose three.)

- A. Store user sessions in Amazon ElastiCache so that any instance can serve any user.
- B. Enable sticky sessions on the ALB as the only change for session handling.
- C. Mount an Amazon EFS file system at the existing upload directory on every instance.
- D. Launch the instances in a cluster placement group to reduce latency between them.
- E. Store uploads on an EBS volume shared between instances with Multi-Attach.
- F. Run the instances in an Auto Scaling group that spans at least two Availability Zones.

---

### Q63
**Task:** 1.2 · **Difficulty:** medium

An online retailer's website runs behind Amazon CloudFront and an Application Load Balancer. During a recent sale, it was hit by a large application-layer DDoS attack. Leadership wants 24/7 access to AWS DDoS response experts during attacks and protection against the extra scaling charges an attack causes. Which solution meets these requirements?

- A. Rely on AWS Shield Standard, which is enabled automatically on CloudFront.
- B. Subscribe to AWS Shield Advanced and add the CloudFront distribution and the ALB as protected resources.
- C. Add AWS WAF rate-based rules to the CloudFront distribution.
- D. Enable Amazon GuardDuty and send findings to the security team through Amazon SNS.

---

### Q64
**Task:** 4.1 · **Difficulty:** medium

A climate research institute publishes several hundred terabytes of model output in an S3 bucket. Partner universities download large parts of the data with their own AWS accounts, and the institute's data transfer bill has grown sharply. The institute wants the partners to pay for the requests and data transfer they cause, with minimal changes. Which solution meets these requirements?

- A. Put an Amazon CloudFront distribution in front of the bucket and require signed URLs.
- B. Generate presigned URLs for each partner that expire after 7 days.
- C. Enable S3 Transfer Acceleration on the bucket.
- D. Enable Requester Pays on the bucket and have partners send requests from their own authenticated AWS accounts.

---

### Q65
**Task:** 2.1 · **Difficulty:** medium

A sports statistics company serves a read-heavy REST API through Amazon API Gateway, AWS Lambda, and Amazon RDS. Most requests ask for the same few hundred player records, and the data can be up to 60 seconds old. The database is under heavy load during live matches. The company wants to reduce the load with the fewest code changes. Which solution meets these requirements?

- A. Enable API Gateway caching on the production stage with a TTL of 60 seconds.
- B. Add DynamoDB Accelerator (DAX) in front of the RDS database.
- C. Add an RDS read replica and change the Lambda function to read from the replica.
- D. Increase the Lambda function's reserved concurrency so that more requests run in parallel.
