# Mock Exam 04: Questions

SAA-C03 · Mock Exam 04 · 65 questions · 130 minutes · pass 720/1000 (≈72%)

Answers in [answers.md](answers.md). Theme: startups going serverless, and data and analytics platforms.

---

### Q1
**Task:** 2.1 · **Difficulty:** medium

A photo-sharing startup stores user uploads in Amazon S3. An AWS Lambda function creates thumbnails and calls a third-party moderation API that allows at most 50 concurrent requests. During viral spikes, uploads reach 5,000 per minute, the API returns throttling errors, and some thumbnails are never created. The startup wants every upload processed and the API protected, with the LEAST operational overhead. Which solution meets these requirements?

- A. Raise the Lambda function's reserved concurrency to 1,000 so that more uploads are processed in parallel.
- B. Send the S3 event notifications to an Amazon SQS queue with a dead-letter queue, and set the maximum concurrency of the Lambda event source mapping to 50.
- C. Replace the Lambda function with EC2 instances that run a cron job to list new objects and call the API.
- D. Keep the direct S3-to-Lambda invocation, set the asynchronous retry attempts to 2, and add an on-failure destination.

---

### Q2
**Task:** 1.1 · **Difficulty:** medium

Users of a startup's mobile app sign in with an Amazon Cognito user pool. The app must upload and download private files directly to and from Amazon S3 without a backend service, and each user must be able to access only their own files. No long-term credentials can be stored in the app. Which solution meets these requirements with the LEAST overhead?

- A. Embed the access keys of an IAM user that has access to the bucket in the app, and encrypt them with the app's signing key.
- B. Build an Amazon API Gateway API with a Lambda function that returns presigned URLs for each file.
- C. Add a bucket policy that allows public read and write to a prefix for each user, named after a random ID.
- D. Use a Cognito identity pool to exchange the user pool token for temporary AWS credentials, with an authenticated role policy that allows access only to the S3 prefix private/${cognito-identity.amazonaws.com:sub}/*.

---

### Q3
**Task:** 3.5 · **Difficulty:** hard

An ad-tech startup ingests about 200,000 click events per second. It must detect click-fraud patterns over sliding 1-minute windows and raise alerts within seconds. All raw events must also land in Amazon S3 for later analysis. The startup wants to manage as little infrastructure as possible. Which solution meets these requirements?

- A. Ingest into Amazon Kinesis Data Streams, run an Amazon Managed Service for Apache Flink application that computes the windowed aggregations and sends alerts, and add an Amazon Data Firehose stream that reads from the same data stream and delivers raw events to S3.
- B. Ingest with Amazon Data Firehose into S3, and run an Amazon Athena query every minute to look for fraud patterns.
- C. Send the events to an Amazon SQS standard queue, and have Lambda functions update per-minute counters in Amazon DynamoDB.
- D. Run Apache Spark Streaming on a long-running Amazon EMR cluster on EC2 that reads from self-managed Kafka on EC2.

---

### Q4
**Task:** 4.3 · **Difficulty:** medium

A year after launch, a SaaS startup's Amazon DynamoDB table uses on-demand capacity. Traffic is now predictable: a steady baseline of about 8,000 write capacity units and 20,000 read capacity units 24/7, with daily peaks about 30% above the baseline that build gradually. Which change will reduce the table's cost the MOST?

- A. Keep on-demand capacity, because it always costs the least for production workloads.
- B. Change the table class to DynamoDB Standard-Infrequent Access.
- C. Switch to provisioned capacity with auto scaling, and buy DynamoDB reserved capacity for the baseline.
- D. Put a DynamoDB Accelerator (DAX) cluster in front of the table.

---

### Q5
**Task:** 1.2 · **Difficulty:** hard

A startup hosts a single-page application in an Amazon S3 bucket and serves it through Amazon CloudFront. A penetration test showed that objects can also be fetched directly from S3. The objects are encrypted with SSE-KMS using a customer managed key. Content must be reachable only through CloudFront. Which solution meets these requirements?

- A. Use the bucket's REST endpoint as the origin with an origin access control (OAC). Allow the cloudfront.amazonaws.com service principal in the bucket policy with an AWS:SourceArn condition for the distribution, allow it in the KMS key policy, and turn on S3 Block Public Access.
- B. Keep the S3 website endpoint as the origin, and add a bucket policy that allows requests only when the Referer header contains a secret value that CloudFront adds.
- C. Create a legacy origin access identity (OAI), and grant it s3:GetObject in the bucket policy.
- D. Add a bucket policy that allows s3:GetObject only from the published CloudFront IP address ranges.

---

### Q6
**Task:** 2.2 · **Difficulty:** medium

A startup's serverless API uses AWS Lambda functions that connect to an Amazon RDS for PostgreSQL DB instance. During a marketing campaign, Lambda concurrency jumped to 2,000, the database ran out of connections, and requests failed. A Multi-AZ failover during the same week took a long time to recover because every function reconnected at once. Which solution improves resilience with the fewest code changes?

- A. Increase the max_connections parameter and move the DB instance to a larger instance class.
- B. Open the database connection outside the Lambda handler so that each execution environment reuses it.
- C. Migrate the data to Amazon DynamoDB, and rewrite the data access layer.
- D. Create an Amazon RDS Proxy for the DB instance, and point the Lambda functions at the proxy endpoint.

---

### Q7
**Task:** 3.3 · **Difficulty:** medium

A social fitness startup wants to show "people you may know" suggestions by traversing friends of friends three to four hops away and by finding users who share clubs. The data has 50 million users and 1 billion relationships. The current relational queries with many self-joins take seconds. Which database should the startup use for this feature?

- A. Amazon Aurora MySQL with additional Aurora Replicas.
- B. Amazon Neptune, with queries written in Gremlin or openCypher.
- C. Amazon DynamoDB, with an adjacency-list design and a global secondary index.
- D. Amazon OpenSearch Service, with one document for each user's friend list.

---

### Q8
**Task:** 1.3 · **Difficulty:** medium

A data platform writes about 50 million small objects per day to Amazon S3 with SSE-KMS and a customer managed key. AWS KMS request charges are high, and some PUT requests fail with KMS ThrottlingException errors. The company must keep using SSE-KMS with the same key. Which solution meets these requirements?

- A. Change the bucket default encryption to SSE-S3.
- B. Request an increase to the KMS cryptographic operations quota, and change nothing else.
- C. Turn on S3 Bucket Keys in the bucket's default encryption configuration.
- D. Switch to client-side encryption with a data key that each writer caches for an hour.

---

### Q9
**Task:** 2.1 · **Difficulty:** medium

A startup's API accepts video uploads. Transcoding each video with FFmpeg takes 45-90 minutes and needs 8 vCPUs. The current AWS Lambda function times out. The startup wants to stay serverless, track the status of each job, and notify the user when the job finishes. Which solution meets these requirements?

- A. Start an AWS Step Functions workflow for each upload that runs an Amazon ECS task on AWS Fargate with the .sync integration, then updates the job status in Amazon DynamoDB and publishes to an Amazon SNS topic.
- B. Increase the Lambda function timeout to 90 minutes.
- C. Increase the Lambda function memory to 10,240 MB so that it gets more vCPUs and finishes faster.
- D. Run an EC2 instance with FFmpeg that polls the S3 bucket for new videos every minute.

---

### Q10
**Task:** 4.2 · **Difficulty:** medium

A startup runs 300 AWS Lambda functions written in Python and Node.js on the x86_64 architecture. Many functions were copied from a template and use 3,008 MB of memory whether they need it or not. The startup wants to reduce its Lambda bill with little effort. Which combination of actions meets these requirements? (Choose two.)

- A. Move all functions to a fleet of Amazon EC2 instances.
- B. Change the functions' architecture to arm64 (AWS Graviton) after checking that their dependencies support it.
- C. Configure provisioned concurrency for all functions.
- D. Increase every function's timeout to the maximum allowed value to avoid retries.
- E. Use AWS Compute Optimizer recommendations to right-size each function's memory.

---

### Q11
**Task:** 1.1 · **Difficulty:** medium

A startup deploys to AWS from GitHub Actions with IAM user access keys stored as GitHub secrets. The security team wants no long-lived AWS credentials in the CI system, and only the main branch of one repository may deploy to production. Which solution meets these requirements?

- A. Rotate the IAM user access keys every 30 days with a scheduled Lambda function.
- B. Store the access keys in AWS Secrets Manager, and have the workflow retrieve them at the start of each run.
- C. Create an IAM OIDC identity provider for GitHub, and create a deployment role whose trust policy allows sts:AssumeRoleWithWebIdentity only when the token's sub claim matches the repository's main branch.
- D. Create an IAM Identity Center user for the GitHub runner, and have the workflow sign in through the AWS access portal.

---

### Q12
**Task:** 2.2 · **Difficulty:** hard

A fintech startup's serverless API runs in us-east-1 on Amazon API Gateway (Regional endpoint), AWS Lambda and Amazon DynamoDB. It must become active-active in us-east-1 and eu-west-1. Users must be routed to the nearest healthy Region, and both Regions must accept writes. Which combination of steps meets these requirements? (Choose two.)

- A. Create a DynamoDB cross-Region read replica of the table in eu-west-1.
- B. Move the data to an Amazon Aurora global database, and write to the primary cluster from both Regions.
- C. Convert the table to a DynamoDB global table with a replica in eu-west-1.
- D. Put Amazon CloudFront in front of the API with an origin group that fails over from us-east-1 to eu-west-1.
- E. Deploy the API stack in eu-west-1, and use Amazon Route 53 latency-based routing with health checks for the custom domain names of both Regional APIs.

---

### Q13
**Task:** 3.1 · **Difficulty:** hard

A machine learning startup trains models on GPU instances in one Availability Zone. Each training epoch reads millions of 100 KB objects through the S3 API, and request latency dominates the training time. The startup needs single-digit millisecond access and very high request rates. The training data is a copy that can be recreated from S3 Standard. Which storage option meets these requirements?

- A. S3 Standard with S3 Transfer Acceleration turned on.
- B. An S3 Express One Zone directory bucket in the same Availability Zone as the instances.
- C. S3 Standard-Infrequent Access, with the data copied from S3 Standard before each run.
- D. A gp3 EBS volume on each instance, with the data copied to each volume before training.

---

### Q14
**Task:** 1.2 · **Difficulty:** medium

A startup's public REST API on Amazon API Gateway is being hit by scrapers that send thousands of requests per IP address every 5 minutes. The API also receives requests with SQL injection payloads. The startup wants abusive IP addresses blocked automatically and SQL injection attempts stopped, with the LEAST effort. Which solution meets these requirements?

- A. Lower the default throttling limits on the API stage.
- B. Write a Lambda authorizer that counts requests per IP address in Amazon DynamoDB and rejects IP addresses over a threshold.
- C. Attach a security group to the API Gateway stage that denies the scrapers' IP addresses.
- D. Associate an AWS WAF web ACL with the API stage that has a rate-based rule keyed on IP address and the AWS managed SQL database rule group.

---

### Q15
**Task:** 4.1 · **Difficulty:** medium

An analytics startup's data lake has 2 PB of objects in Amazon S3, mostly Parquet files between 10 MB and 500 MB. Some datasets are hot for weeks; others are untouched for months and then suddenly queried. Access patterns cannot be predicted. Data scientists need millisecond access whenever they query, and the startup wants to avoid retrieval fees. Which storage approach is MOST cost-effective?

- A. Add a lifecycle rule that moves objects to S3 Standard-IA after 30 days.
- B. Store the objects in S3 Intelligent-Tiering.
- C. Add a lifecycle rule that moves objects to S3 Glacier Flexible Retrieval after 90 days.
- D. Store the objects in S3 One Zone-IA.

---

### Q16
**Task:** 2.1 · **Difficulty:** medium

A startup's order service publishes order events. Billing, shipping, analytics and future services each want only some events, selected by content, for example orders over 1,000 USD or orders shipped to Germany. A SaaS payment provider also sends events that must be routed the same way. New consumers must be added without changing the producer. Which solution meets these requirements with the LEAST custom code?

- A. Create an Amazon SQS queue for each consumer, and have the order service send each event to the queues that need it.
- B. Write all events to an Amazon Kinesis data stream, and have each consumer read every record and filter in code.
- C. Create an Amazon EventBridge custom event bus with rules that use content-based event patterns, and receive the payment provider's events through its SaaS partner event source.
- D. Publish all events to an Amazon SNS standard topic, and have each consumer poll the topic for the events it needs.

---

### Q17
**Task:** 1.3 · **Difficulty:** medium

Two hours ago, a faulty deployment overwrote attributes in thousands of items in an Amazon DynamoDB table. Point-in-time recovery (PITR) is turned on, and the last on-demand backup was taken 20 hours ago. The startup wants to recover the data as it was just before the deployment, losing as few legitimate writes as possible. What should a solutions architect do?

- A. Use PITR to restore the table to a new table at a time just before the deployment, and then copy the correct item values back into the production table.
- B. Restore last night's on-demand backup over the production table.
- C. Read the change history for the last 2 hours from Amazon CloudTrail management events and reverse each change.
- D. Use PITR to restore the production table in place, overwriting it with its earlier state.

---

### Q18
**Task:** 3.2 · **Difficulty:** medium

A CPU-bound AWS Lambda function that hashes images is configured with 512 MB of memory and takes about 9 seconds per invocation. It uses only about 200 MB of memory. The team wants faster invocations and expects the cost to stay about the same or go down. What should a solutions architect recommend?

- A. Configure provisioned concurrency for the function.
- B. Increase the function's reserved concurrency.
- C. Increase the function's timeout.
- D. Increase the function's memory setting, for example to 2,048 MB, and measure duration and cost with a few settings to find the best one.

---

### Q19
**Task:** 2.2 · **Difficulty:** medium

In one AWS account, a batch ingestion Lambda function sometimes scales out to use almost all of the account's concurrency. When that happens, the customer-facing checkout function is throttled. The checkout function must always be able to run 300 concurrent executions. Which solution meets this requirement?

- A. Configure provisioned concurrency on the batch ingestion function.
- B. Configure reserved concurrency of 300 on the checkout function, and set a reserved concurrency limit on the batch ingestion function.
- C. Increase the timeout of the checkout function.
- D. Deploy the checkout function in a second Region and route half of the traffic there.

---

### Q20
**Task:** 1.1 · **Difficulty:** easy

A startup is growing from 2 to about 20 AWS accounts. It wants a central log archive account, a security audit account, preventive and detective guardrails applied to every account, and self-service creation of new accounts with a standard configuration. It wants this set up quickly with the LEAST effort. Which solution meets these requirements?

- A. Set up an AWS Control Tower landing zone, turn on the required controls, and create new accounts with Account Factory.
- B. Create the accounts by hand in AWS Organizations, and write SCPs and AWS Config rules for each account.
- C. Enable IAM Identity Center and create permission sets for each team.
- D. Keep a single account and create a separate VPC for each team.

---

### Q21
**Task:** 3.5 · **Difficulty:** medium

A startup sends about 5 MB per second of JSON application events. It wants the events stored in Amazon S3 as Apache Parquet, partitioned by date, for Amazon Athena queries. It wants as little code as possible and no servers to manage. Which solution meets these requirements?

- A. Invoke an AWS Lambda function for each event that writes a Parquet file to S3.
- B. Deliver the raw JSON to S3 with Amazon Data Firehose, and convert it to Parquet each night on a long-running Amazon EMR cluster.
- C. Use Amazon Data Firehose with record format conversion to Parquet based on an AWS Glue Data Catalog table, and a date-based S3 prefix.
- D. Write the events to Amazon Kinesis Data Streams, and run a Kinesis Client Library application on EC2 that writes Parquet files.

---

### Q22
**Task:** 4.4 · **Difficulty:** medium

A startup sells access to its API in three tiers. For example, the Free tier allows 10 requests per second and 10,000 requests per month. Backend costs grow with every call. The startup must enforce each customer's rate limit and monthly quota and protect the backend from overuse. Which solution meets these requirements?

- A. Set reserved concurrency on the backend Lambda functions for each tier.
- B. Create AWS WAF rate-based rules for each customer's IP address range.
- C. Put Amazon CloudFront in front of the API and cache responses for 1 hour.
- D. Create an Amazon API Gateway usage plan for each tier with throttling and quota limits, and give each customer an API key associated with their tier's plan.

---

### Q23
**Task:** 2.1 · **Difficulty:** medium

A delivery startup's mobile app sends vehicle telemetry events. Events must be processed in order for each vehicle. Three independent applications read the same events, each at its own pace. The data must be kept for 7 days so that an application can replay it after a bug fix. Which service meets these requirements?

- A. Amazon Kinesis Data Streams with the vehicle ID as the partition key, a 7-day retention period, and enhanced fan-out consumers.
- B. An Amazon SQS FIFO queue with the vehicle ID as the message group ID.
- C. An Amazon SNS standard topic with three Amazon SQS standard queues subscribed.
- D. An Amazon EventBridge event bus with an archive, and a rule for each application.

---

### Q24
**Task:** 1.2 · **Difficulty:** medium

A Lambda function must query an Amazon RDS database in private subnets and call a partner's payment API on the internet. The partner allows requests only from a single static public IP address that the startup registers. Which combination of steps meets these requirements? (Choose two.)

- A. Assign an Elastic IP address directly to the Lambda function.
- B. Attach the Lambda function to private subnets in the VPC, with a security group that the RDS security group allows.
- C. Attach the Lambda function to public subnets that have a route to an internet gateway.
- D. Create a NAT gateway with an Elastic IP address in a public subnet, route the private subnets' default route to it, and register the Elastic IP address with the partner.
- E. Create an interface VPC endpoint for the partner's API.

---

### Q25
**Task:** 2.2 · **Difficulty:** medium

A startup's internal analytics dashboard runs on Amazon EC2, Amazon RDS for MySQL and Amazon S3. The business accepts an RTO of 24 hours and an RPO of 24 hours if the Region fails. The startup wants the lowest-cost DR solution in another Region. Which solution meets these requirements?

- A. Run a warm standby copy of the stack in the second Region at reduced capacity.
- B. Use an AWS Backup plan with daily backups of the EC2 instances and RDS database copied to the second Region, replicate the S3 bucket, and keep infrastructure as code templates to rebuild the stack.
- C. Run the stack active-active in both Regions with Route 53 latency-based routing.
- D. Create an RDS cross-Region read replica and keep a minimal copy of the EC2 instances running in the second Region.

---

### Q26
**Task:** 3.3 · **Difficulty:** hard

A ticketing startup records ticket scans in an Amazon DynamoDB table. The partition key is event_date and the sort key is scan_time. On days with big events, writes are throttled, even though the table's total consumed capacity is far below its limits. Which change will resolve the throttling?

- A. Switch the table from provisioned capacity to on-demand capacity.
- B. Add a global secondary index with event_date as its partition key.
- C. Use a high-cardinality partition key, such as the ticket ID or event_date with a calculated suffix, so that writes are spread across many partitions.
- D. Add a DynamoDB Accelerator (DAX) cluster in front of the table.

---

### Q27
**Task:** 1.3 · **Difficulty:** medium

A compliance policy requires that the encryption keys protecting customer data in Amazon S3 and Amazon DynamoDB rotate automatically every 180 days. Data encrypted before a rotation must still be readable without re-encrypting it. Which solution meets these requirements with the LEAST operational overhead?

- A. Use the AWS managed keys for S3 and DynamoDB.
- B. Create a new customer managed key every 180 days, and update the key alias and each resource to use it.
- C. Use customer managed keys with imported key material that expires after 180 days.
- D. Use customer managed keys with automatic rotation turned on and a rotation period of 180 days.

---

### Q28
**Task:** 4.2 · **Difficulty:** medium

A startup runs nightly containerized report jobs on Amazon ECS with AWS Fargate. Each job runs for about 2 hours and saves checkpoints, so it can restart from the last checkpoint if interrupted. The startup wants to minimize the cost of these jobs without managing EC2 instances. Which solution meets these requirements?

- A. Run the jobs with the FARGATE_SPOT capacity provider.
- B. Run the jobs on Amazon ECS on EC2 Reserved Instances.
- C. Rewrite the jobs as AWS Lambda functions.
- D. Buy a 3-year Compute Savings Plan sized to the peak Fargate usage of the jobs.

---

### Q29
**Task:** 3.4 · **Difficulty:** medium

A startup serves a single-page application from Amazon S3 and a REST API from Amazon API Gateway on different domains. Browsers send CORS preflight requests that add latency. The startup wants one domain, www.example.com, with static assets cached at the edge, API responses never cached, and low latency for users worldwide. Which solution meets these requirements?

- A. Create Route 53 weighted records that point www.example.com at the S3 bucket and the API.
- B. Create one Amazon CloudFront distribution with an S3 origin (with OAC) as the default cache behavior and an /api/* cache behavior that points to API Gateway with caching disabled.
- C. Put AWS Global Accelerator in front of the S3 bucket and the API Gateway endpoint.
- D. Create an Application Load Balancer with path-based rules that forward to the S3 bucket and the API Gateway endpoint.

---

### Q30
**Task:** 1.1 · **Difficulty:** medium

A SaaS monitoring vendor needs read-only access to Amazon CloudWatch metrics in a startup's AWS account. The vendor serves many customers from its own AWS account. The startup wants to avoid long-term credentials and protect against the confused deputy problem. Which solution meets these requirements?

- A. Create an IAM user with read-only access keys and give them to the vendor.
- B. Create an IAM role that trusts the vendor's AWS account with no conditions.
- C. Create an IAM role that trusts the vendor's AWS account and requires an sts:ExternalId condition that matches the unique ID the vendor assigns to the startup.
- D. Share the CloudWatch metrics with the vendor's account through AWS Resource Access Manager.

---

### Q31
**Task:** 3.4 · **Difficulty:** medium

A startup's Amazon CloudFront distribution serves millions of requests per second. For every request, at every edge location, the startup wants to redirect viewers to a country-specific path based on the CloudFront-Viewer-Country header, rewrite clean URLs such as /pricing to /pricing/index.html, and add security headers to responses. The logic is simple and must add almost no latency at the lowest cost. Which solution meets these requirements?

- A. CloudFront Functions on the viewer request and viewer response events.
- B. Lambda@Edge functions on the origin request and origin response events.
- C. A Lambda function behind Amazon API Gateway that the distribution uses as its origin for all paths.
- D. Amazon Route 53 geolocation routing records for each country.

---

### Q32
**Task:** 2.2 · **Difficulty:** easy

A social media startup must automatically flag inappropriate images and toxic text comments before they are published. The team has little machine learning expertise and wants managed services. Which combination of AWS services should it use? (Choose two.)

- A. Amazon Textract
- B. Amazon Rekognition content moderation
- C. Amazon Polly
- D. Amazon Comprehend toxicity detection
- E. Amazon Translate

---

### Q33
**Task:** 4.1 · **Difficulty:** medium

A genomics startup publishes a 500 TB dataset in Amazon S3 for researchers at other organizations, who download it with their own AWS accounts. The startup wants to stop paying for the data transfer and request costs of these downloads, while still controlling who can access the data. Which solution meets these requirements?

- A. Make the bucket public, and serve it through an Amazon CloudFront distribution.
- B. Move the dataset to S3 Glacier Deep Archive.
- C. Generate presigned URLs for each researcher.
- D. Turn on Requester Pays for the bucket, and grant the researchers' accounts access in the bucket policy.

---

### Q34
**Task:** 1.2 · **Difficulty:** medium

A startup wants to detect any Amazon EC2 instance that communicates with known cryptocurrency mining pools or command-and-control servers. Within minutes, the instance must be isolated automatically by replacing its security groups with a quarantine security group. The startup wants as little custom infrastructure as possible. Which solution meets these requirements?

- A. Send VPC Flow Logs to Amazon CloudWatch Logs, and create metric filters for a list of malicious IP addresses that the team maintains.
- B. Enable Amazon Inspector, and isolate instances that have critical vulnerability findings.
- C. Enable Amazon GuardDuty, and create an Amazon EventBridge rule for the relevant finding types that invokes a Lambda function to swap the instance's security groups.
- D. Enable Amazon Macie, and send its findings to AWS Security Hub.

---

### Q35
**Task:** 3.5 · **Difficulty:** hard

A startup's data lake is stored in Amazon S3 and cataloged in the AWS Glue Data Catalog. Analysts who query with Amazon Athena must see only the non-PII columns of the customer table. The data science team must see all columns. The marketing team must see only rows for its own country. Permissions must be managed centrally with the LEAST overhead. Which combination of steps meets these requirements? (Choose two.)

- A. Register the S3 locations with AWS Lake Formation, and use Lake Formation permissions for the Data Catalog instead of IAM-only access.
- B. Create a separate copy of the data in its own bucket for each team, with only the columns and rows that team may see.
- C. Write IAM policies with s3:prefix conditions that allow each team to read only certain columns.
- D. Create a separate Athena workgroup for each team, with query result encryption turned on.
- E. Grant Lake Formation column-level permissions and row-level data filters to each team's IAM principals.

---

### Q36
**Task:** 2.1 · **Difficulty:** medium

An e-commerce startup publishes all order events to one Amazon SNS topic. The fraud service needs only card payments over 500 USD, and the email service needs only events with a status of shipped. Today each subscribing Lambda function receives every event and discards about 90% of them, which adds cost. Which solution meets these requirements with the LEAST change?

- A. Create a separate SNS topic for each event type, and change the producer to publish to the right topic.
- B. Add a subscription filter policy to each subscription that matches only the events that subscriber needs.
- C. Replace the SNS topic with one Amazon SQS queue that all services poll.
- D. Increase the batch size of each Lambda function's SNS trigger.

---

### Q37
**Task:** 4.3 · **Difficulty:** medium

A startup has 12 development and test Amazon Aurora PostgreSQL clusters. Each runs a provisioned db.r6g.large instance 24/7, but each cluster is used only a few hours a day at unpredictable times. Developers accept waiting several seconds for the first connection after an idle period. The startup wants to reduce cost without changing the applications. Which solution meets these requirements?

- A. Buy Reserved Instances for all development and test DB instances.
- B. Migrate the development and test databases to Amazon DynamoDB on-demand tables.
- C. Stop the clusters every night with a scheduled Lambda function.
- D. Convert the clusters to Aurora Serverless v2 with a low minimum capacity so that capacity scales down automatically when they are idle.

---

### Q38
**Task:** 1.3 · **Difficulty:** easy

A security policy requires that all access to a data lake bucket in Amazon S3 uses HTTPS. Requests over plain HTTP must be refused, whatever IAM permissions the caller has. Which solution meets this requirement?

- A. Add a bucket policy statement that denies all S3 actions when the aws:SecureTransport condition key is false.
- B. Turn on default bucket encryption with SSE-KMS.
- C. Turn on S3 Object Lock for the bucket.
- D. Turn on S3 Block Public Access for the bucket.

---

### Q39
**Task:** 3.2 · **Difficulty:** medium

A Java 21 Lambda function that uses the Spring framework backs a synchronous API. During traffic surges, new execution environments take 6-8 seconds to initialize, and users notice. Traffic is unpredictable. The startup wants to reduce cold-start latency at the lowest cost. Which solution meets these requirements?

- A. Configure provisioned concurrency sized for the peak traffic.
- B. Increase the function's memory to the maximum.
- C. Turn on Lambda SnapStart for the function, and invoke a published version through an alias.
- D. Rewrite the function in a compiled language such as Rust.

---

### Q40
**Task:** 2.2 · **Difficulty:** hard

Workers process messages from an Amazon SQS standard queue. Processing a message takes up to 4 minutes, and the queue's visibility timeout is 30 seconds. Some orders are processed more than once, and a few malformed messages are retried forever and keep workers busy. Which combination of changes will fix these problems? (Choose two.)

- A. Turn on long polling by setting the receive message wait time to 20 seconds.
- B. Reduce the queue's message retention period to 1 minute.
- C. Set the visibility timeout higher than the maximum processing time, for example 6 minutes.
- D. Configure a dead-letter queue with a redrive policy that has a maxReceiveCount of 5.
- E. Set a delivery delay of 5 minutes on the queue.

---

### Q41
**Task:** 1.1 · **Difficulty:** hard

A data lake bucket in account A is encrypted with SSE-KMS using a customer managed key in account A. An AWS Glue job in analytics account B runs with an IAM role in account B and must read the objects. Which combination of steps is required? (Choose three.)

- A. Add a bucket policy statement in account A that allows the account B role s3:GetObject and s3:ListBucket.
- B. Update the account B role's trust policy to trust account A.
- C. Add a statement to the KMS key policy in account A that allows the account B role (or account B) to use kms:Decrypt.
- D. Share the KMS key with account B through AWS Resource Access Manager.
- E. Attach an identity-based policy to the account B role that allows s3:GetObject and s3:ListBucket on the bucket and kms:Decrypt on the key ARN.
- F. Re-encrypt the objects with the AWS managed key aws/s3 so that account B can decrypt them.

---

### Q42
**Task:** 4.4 · **Difficulty:** medium

A media startup serves about 300 TB of downloads per month directly from an Amazon S3 bucket in us-east-1 to users around the world. Data transfer out costs are high, and users far from us-east-1 report slow downloads. Most downloads are of a few hundred popular files. Which solution will reduce cost and improve performance the MOST?

- A. Turn on S3 Transfer Acceleration for the bucket.
- B. Create an Amazon CloudFront distribution with the bucket as its origin (using OAC), and serve downloads through it.
- C. Replicate the bucket to five Regions with S3 Cross-Region Replication, and use Route 53 latency-based routing.
- D. Create an AWS Global Accelerator accelerator with the S3 bucket as its endpoint.

---

### Q43
**Task:** 3.1 · **Difficulty:** medium

Inference Lambda functions must load a 20 GB set of reference model files when they start. A training pipeline updates the files every week. Thousands of concurrent invocations read the same files, and the deployment packages must stay small. Which solution meets these requirements?

- A. Package the model files in the function's container image.
- B. Download the files from Amazon S3 to /tmp on every invocation.
- C. Publish the model files as Lambda layers.
- D. Store the files on Amazon EFS, mount the file system in the functions through an access point, and have the training pipeline write updates to it.

---

### Q44
**Task:** 2.1 · **Difficulty:** medium

A startup's API starts report generation that takes 2-10 minutes per request. Clients keep the HTTP connection open and often get timeouts. The startup wants reliable processing, a way for clients to check the status later, and a serverless design. Which solution meets these requirements?

- A. Have Amazon API Gateway send each request to an Amazon SQS queue and return 202 with a job ID. Process the queue with Lambda, store the status and result location in Amazon DynamoDB, and let clients poll a status endpoint.
- B. Keep the synchronous design, and raise the timeouts on the clients and on the Lambda function.
- C. Put Amazon CloudFront in front of the API, and cache generated reports.
- D. Increase the Lambda function's memory so that every report finishes in under 29 seconds.

---

### Q45
**Task:** 1.2 · **Difficulty:** medium

An internal admin API on Amazon API Gateway must be reachable only from the startup's VPC, including office users who connect to the VPC over AWS Site-to-Site VPN. It must never be reachable from the internet. Which solution meets these requirements?

- A. Use a Regional REST API with an AWS WAF rule that allows only the NAT gateway's IP address.
- B. Use an edge-optimized REST API with a resource policy that allows only the office's public IP range.
- C. Use a private REST API with an interface VPC endpoint for execute-api, and a resource policy that allows requests only from that endpoint (aws:SourceVpce).
- D. Use an HTTP API with an Amazon Cognito JWT authorizer.

---

### Q46
**Task:** 2.2 · **Difficulty:** medium

A startup runs Amazon ECS tasks on AWS Fargate in private subnets across three Availability Zones behind an Application Load Balancer. All private subnets send 0.0.0.0/0 traffic to one NAT gateway in AZ-a. During an outage in AZ-a, tasks in the other two AZs could not reach a third-party API. Which change removes this single point of failure?

- A. Replace the NAT gateway with a NAT instance on a larger instance type in AZ-a.
- B. Create a NAT gateway in a public subnet in each AZ, and route each private subnet to the NAT gateway in its own AZ.
- C. Add a second default route to an internet gateway in each private subnet's route table.
- D. Move the tasks to public subnets and assign them public IP addresses.

---

### Q47
**Task:** 3.3 · **Difficulty:** medium

A startup's product catalog API reads the same popular items from Amazon DynamoDB again and again. During flash sales, reads of hot items are throttled, and the business wants microsecond read latency for them. Eventually consistent reads are acceptable, and the code should change as little as possible. Which solution meets these requirements?

- A. Add an Amazon ElastiCache cluster, and write cache-aside logic in the application.
- B. Switch the table to on-demand capacity mode.
- C. Add a global secondary index for the popular items.
- D. Add a DynamoDB Accelerator (DAX) cluster, and replace the DynamoDB client with the DAX client.

---

### Q48
**Task:** 1.3 · **Difficulty:** medium

A startup has 15 accounts in AWS Organizations. Auditors require that API activity for every account is kept for 7 years in tamper-evident form, and that administrators in member accounts cannot delete or alter the logs. Which combination of steps meets these requirements? (Choose two.)

- A. Create a trail in each account that writes to an S3 bucket in the same account.
- B. Turn on AWS CloudTrail Insights for all accounts.
- C. Create an organization trail from the management account that delivers to an S3 bucket in a dedicated log archive account.
- D. Send the logs to Amazon CloudWatch Logs in each account with a 7-year retention setting.
- E. Turn on CloudTrail log file integrity validation, and apply S3 Object Lock in compliance mode with 7-year retention to the log bucket.

---

### Q49
**Task:** 4.1 · **Difficulty:** medium

An analytics startup stores 400 TB of raw, gzip-compressed CSV clickstream logs under a single flat S3 prefix. Dashboards run Amazon Athena queries that filter by date and read only a few columns. The Athena bill is high. Which change will reduce the Athena cost the MOST?

- A. Convert the data to Apache Parquet partitioned by date, for example with AWS Glue ETL or Athena CTAS, and filter on the partition column in the queries.
- B. Move the logs to S3 Standard-IA.
- C. Set a lower per-query data scan limit in the Athena workgroup.
- D. Load all the logs into an Amazon Redshift provisioned cluster that runs 24/7.

---

### Q50
**Task:** 3.5 · **Difficulty:** medium

A data startup runs existing Apache Spark and Apache Hive jobs every night for about 2 hours on a self-managed Hadoop cluster on Amazon EC2. The cluster is idle the other 22 hours. The jobs depend on specific open-source Spark settings. The startup wants no cluster management and wants to pay only while jobs run. Which solution meets these requirements?

- A. Amazon Redshift Serverless.
- B. A persistent Amazon EMR on EC2 cluster with Reserved Instances.
- C. Amazon EMR Serverless applications for Spark and Hive.
- D. AWS Lambda functions orchestrated by AWS Step Functions.

---

### Q51
**Task:** 1.1 · **Difficulty:** medium

A startup uses Okta as its workforce identity provider and has 20 AWS accounts. Employees must sign in once and get role-based permissions in the accounts they need. Users and groups must be created and removed in AWS automatically when they change in Okta. No IAM users are allowed. Which solution meets these requirements?

- A. Create an IAM SAML identity provider and IAM roles in each of the 20 accounts.
- B. Create an Amazon Cognito user pool federated with Okta, and map groups to IAM roles.
- C. Deploy AWS Managed Microsoft AD, and synchronize it with Okta.
- D. Connect IAM Identity Center to Okta as an external identity provider with SAML 2.0 and SCIM automatic provisioning, and assign permission sets to groups.

---

### Q52
**Task:** 4.1 · **Difficulty:** hard

Application logs arrive in Amazon S3 at about 5 TB per month in 50 MB objects. They are read often for 30 days. For the rest of the first year, they are rarely read but must be retrievable in milliseconds for incident investigations. After that, they must be kept for 6 more years with retrieval within 48 hours, and then deleted. Which lifecycle configuration is MOST cost-effective?

- A. Store the logs in S3 Intelligent-Tiering with no expiration.
- B. Transition to S3 Glacier Instant Retrieval after 30 days, to S3 Glacier Deep Archive after 365 days, and expire objects after 7 years.
- C. Transition to S3 One Zone-IA after 30 days, to S3 Glacier Flexible Retrieval after 365 days, and expire objects after 7 years.
- D. Transition to S3 Glacier Deep Archive after 30 days, and expire objects after 7 years.

---

### Q53
**Task:** 2.2 · **Difficulty:** medium

A bug in a consumer of an Amazon Kinesis data stream corrupted its processed output for the last 3 days. The stream uses the default 24-hour retention, so the data could not be reprocessed. Next time, the startup wants to be able to reprocess up to 7 days of data without building a separate storage pipeline. What should a solutions architect do?

- A. Increase the stream's data retention period to 7 days, and replay from a timestamp with an AT_TIMESTAMP shard iterator when needed.
- B. Turn on enhanced fan-out for the consumer.
- C. Double the number of shards in the stream.
- D. Replace the stream with an Amazon SQS queue that has a 14-day message retention period.

---

### Q54
**Task:** 4.2 · **Difficulty:** medium

A startup runs a transient Amazon EMR on EC2 cluster for 3 hours every day to build ML features with Spark. Intermediate data is stored in HDFS on the core nodes. The startup wants to cut cost without risking job failure from lost HDFS data. Which solution meets these requirements?

- A. Run all nodes, including the primary node, on Spot Instances.
- B. Run all nodes On-Demand and cover them with a Compute Savings Plan.
- C. Run the primary and core nodes On-Demand, and run task nodes on Spot Instances through an instance fleet with several instance types.
- D. Use fewer, larger On-Demand instances for every node type.

---

### Q55
**Task:** 1.2 · **Difficulty:** medium

An online learning startup serves premium courses through Amazon CloudFront from Amazon S3. Each course is made of thousands of HLS video segment files. Only paying subscribers may access the content, and the startup does not want to change the URL of every segment. Which solution meets these requirements?

- A. Generate a CloudFront signed URL for every segment file.
- B. Use CloudFront signed cookies with a trusted key group, and set the cookies after a subscriber signs in.
- C. Generate an S3 presigned URL for every segment file.
- D. Turn on CloudFront geographic restrictions for the distribution.

---

### Q56
**Task:** 3.4 · **Difficulty:** medium

A startup created its VPC with the CIDR block 10.0.0.0/24. Its Amazon ECS tasks use awsvpc network mode, so each task uses an IP address, and the VPC is running out of addresses. The startup needs more address space without downtime and without recreating existing resources. What should a solutions architect do?

- A. Change the VPC's primary CIDR block to 10.0.0.0/16.
- B. Create a new, larger VPC and migrate all resources to it.
- C. Turn on ENI trunking for the ECS account settings.
- D. Associate a secondary IPv4 CIDR block, such as 10.1.0.0/16, with the VPC, and create new subnets for the tasks.

---

### Q57
**Task:** 2.1 · **Difficulty:** medium

When a user's subscription item in Amazon DynamoDB changes from trial to paid, the startup must send a welcome email and update its CRM. This must not add latency to the write path, and changes must be processed in order for each item. Which solution meets these requirements?

- A. Turn on DynamoDB Streams with NEW_AND_OLD_IMAGES, and trigger a Lambda function with an event filter that matches the status change.
- B. Have the API write to DynamoDB and then call the email service and the CRM synchronously before it responds.
- C. Run a scheduled Lambda function every 5 minutes that scans the table for new paid users.
- D. Turn on CloudTrail data events for the table, and send them to Amazon EventBridge.

---

### Q58
**Task:** 4.3 · **Difficulty:** hard

A startup's Amazon DynamoDB table stores chat messages. It holds 40 TB, and storage is now about 70% of the table's cost. Messages older than 90 days are rarely read, and policy allows messages to be deleted after 1 year. Which combination of steps will reduce cost with the LEAST effort? (Choose two.)

- A. Change the table class to DynamoDB Standard-Infrequent Access.
- B. Switch the table from on-demand to provisioned capacity.
- C. Run a nightly Lambda function that scans the table and deletes items older than 1 year.
- D. Turn on Time to Live (TTL) with an expiry attribute set to 1 year after each message is created.
- E. Add a DynamoDB Accelerator (DAX) cluster.

---

### Q59
**Task:** 1.1 · **Difficulty:** medium

An Amazon S3 bucket in account A must invoke a Lambda function in account B when objects are created. The startup wants least-privilege access. What should a solutions architect configure?

- A. An IAM role in account B that the S3 service assumes to invoke the function.
- B. A bucket policy in account A that grants the Lambda function access to the bucket.
- C. A resource-based policy on the Lambda function that allows the s3.amazonaws.com principal to call lambda:InvokeFunction, with aws:SourceArn set to the bucket ARN and aws:SourceAccount set to account A.
- D. A Lambda function URL with the auth type set to NONE that the bucket calls.

---

### Q60
**Task:** 2.2 · **Difficulty:** medium

A startup's revenue depends on its checkout journey: web UI, then API, then payment provider. The business requires that the team learns within 5 minutes when customers cannot complete a checkout, even at night when there is almost no traffic. During the last outage, the existing alarms on EC2 CPU did not fire. Which solution meets these requirements?

- A. Add more CPU alarms with lower thresholds.
- B. Create an alarm on the error rate of AWS CloudTrail events.
- C. Create an alarm on the ALB HTTPCode_Target_5XX_Count metric.
- D. Create an Amazon CloudWatch Synthetics canary that runs the checkout journey every minute, and alarm on its SuccessPercent metric.

---

### Q61
**Task:** 3.2 · **Difficulty:** medium

A startup's Amazon ECS service on AWS Fargate runs behind an Application Load Balancer. Each task handles about 200 requests per second comfortably. The workload is I/O-bound, so CPU use does not track load well. The startup wants scaling that keeps latency steady as traffic changes. Which scaling policy should it use?

- A. Target tracking on the ALBRequestCountPerTarget metric with a target value of about 200.
- B. Target tracking on average CPU utilization at 70%.
- C. Scheduled scaling for the expected busy hours.
- D. Step scaling on average memory utilization.

---

### Q62
**Task:** 1.3 · **Difficulty:** hard

A startup must replicate SSE-KMS encrypted objects from a bucket in us-east-1 to a bucket in eu-central-1 for disaster recovery. If us-east-1 fails, applications in eu-central-1 must decrypt the replicas with the same key material without calling KMS in us-east-1. Which solution meets these requirements with the LEAST overhead?

- A. Use the AWS managed key aws/s3 in both Regions.
- B. Keep a single-Region KMS key in us-east-1, and have applications in eu-central-1 call it to decrypt.
- C. Create an AWS KMS multi-Region primary key in us-east-1 and a replica key in eu-central-1, and configure S3 Cross-Region Replication to encrypt replicas with the replica key.
- D. Export the key material from the us-east-1 key, and import it into a new key in eu-central-1.

---

### Q63
**Task:** 4.4 · **Difficulty:** medium

An analytics startup's collectors write about 30 TB per month of raw data to Amazon S3 in eu-west-1, close to its European customers. Amazon EMR and Amazon Redshift process the data in us-east-1, so the data is copied across Regions every day. The inter-Region data transfer cost is high, and there are no data residency constraints. Which solution reduces this cost the MOST?

- A. Turn on S3 Transfer Acceleration for the daily copy.
- B. Run the EMR and Redshift processing in eu-west-1, where the data lands.
- C. Peer VPCs across the two Regions, and copy the data over the peering connection.
- D. Use AWS DataSync to copy the data between the Regions.

---

### Q64
**Task:** 2.1 · **Difficulty:** medium

A startup is adding real-time chat to its mobile app. The backend must push messages to connected clients instantly, must be serverless, and must scale to 100,000 concurrent connections. Which solution meets these requirements?

- A. A REST API on Amazon API Gateway that clients poll every second for new messages.
- B. An Amazon SQS queue for each user that the app polls.
- C. An Application Load Balancer in front of EC2 instances that run a WebSocket server.
- D. An Amazon API Gateway WebSocket API with Lambda integrations for the $connect, $disconnect and sendMessage routes, connection IDs stored in Amazon DynamoDB, and messages pushed through the @connections API.

---

### Q65
**Task:** 1.2 · **Difficulty:** medium

A B2B startup exposes an Amazon API Gateway REST API to partners' backend systems; there are no human users. Each partner system must authenticate with OAuth 2.0 and be limited to specific scopes, such as read:orders or write:orders. Which solution meets these requirements with the LEAST custom code?

- A. Create an IAM user for each partner, and require SigV4-signed requests.
- B. Create an Amazon Cognito user pool with a resource server that defines custom scopes and an app client for each partner that uses the client credentials grant, and protect the API methods with a Cognito authorizer that checks scopes.
- C. Write a Lambda authorizer that checks a static shared secret sent in a header by each partner.
- D. Issue API keys to each partner, and attach them to a usage plan.

---
