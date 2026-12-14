# Questions: Serverless: Lambda, DynamoDB, API Gateway, Step Functions, Cognito

SAA-C03 · Module 17 · 84 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 4.2 · **Difficulty:** easy

A company runs a single t3.micro EC2 instance whose only job is a cron entry that calls an internal REST API every 15 minutes to refresh exchange rates. Each run takes about 4 seconds. The company wants to remove the instance and reduce cost and operational overhead. Which solution meets these requirements?

- A. Create an Amazon EventBridge Scheduler schedule that invokes an AWS Lambda function every 15 minutes.
- B. Move the cron job to an Amazon ECS service on AWS Fargate with one task that runs continuously.
- C. Configure an Auto Scaling group with a scheduled action that launches an instance every 15 minutes.
- D. Use AWS Step Functions Standard workflows with a Wait state that loops forever and calls the API every 15 minutes.

---

### Q2
**Task:** 2.1 · **Difficulty:** easy

Users upload profile photos to an Amazon S3 bucket. The application must create a 200x200 thumbnail of each photo within a few seconds of upload and record the thumbnail location in a database. Upload volume is unpredictable and is near zero at night. Which design meets these requirements with the LEAST operational overhead?

- A. Run a fleet of EC2 instances in an Auto Scaling group that polls the S3 bucket every minute for new objects.
- B. Configure an S3 event notification that invokes an AWS Lambda function to create the thumbnail, write it to S3, and store its metadata in Amazon DynamoDB.
- C. Use S3 Batch Operations on a nightly schedule to create thumbnails for all new objects.
- D. Use Amazon Data Firehose to deliver uploaded images to a second bucket and resize them with a Firehose transformation.

---

### Q3
**Task:** 3.2 · **Difficulty:** medium

A CPU-bound Lambda function that compresses PDF files is configured with 256 MB of memory and uses about 90 MB. The function takes 40 seconds per file, and users complain about latency. How can a solutions architect make the function run faster with the LEAST effort?

- A. Increase the function's ephemeral storage (/tmp) to 10 GB.
- B. Configure provisioned concurrency for the function.
- C. Increase the function's memory setting, which also allocates proportionally more CPU.
- D. Configure reserved concurrency of 100 for the function.

---

### Q4
**Task:** 4.2 · **Difficulty:** medium

A company runs hundreds of Python Lambda functions that use only pure-Python libraries. The company wants to lower its Lambda compute bill without changing function code or reducing memory settings. Which action is MOST cost-effective?

- A. Purchase EC2 Instance Savings Plans for the Region.
- B. Enable provisioned concurrency on every function.
- C. Move the functions into a VPC to avoid data transfer charges.
- D. Change the functions' instruction set architecture to arm64 (AWS Graviton).

---

### Q5
**Task:** 3.2 · **Difficulty:** medium

A team has a 3 GB container image containing a machine learning inference library. They want to run it on AWS Lambda so it scales to zero between requests. What must be true for the image to run on Lambda?

- A. The image must be smaller than 250 MB when uncompressed.
- B. The image must implement the Lambda Runtime API, for example by using an AWS base image or the runtime interface client, and be stored in Amazon ECR.
- C. The image must be pushed to Docker Hub and referenced with a public URL.
- D. The image must be converted to a .zip deployment package and uploaded through Amazon S3.

---

### Q6
**Task:** 3.2 · **Difficulty:** medium

A nightly data reconciliation job reads 200 GB from Amazon S3 and runs for about 3 hours in a single process. The company wants a serverless solution with no instances to manage. Which solution meets these requirements?

- A. Run the job as an AWS Lambda function with the maximum timeout and 10 GB of memory.
- B. Run the job on Lambda@Edge so that it executes close to the data.
- C. Run the job as an Amazon ECS task on AWS Fargate, started by an Amazon EventBridge schedule.
- D. Run the job as a Step Functions Express workflow with a single Task state.

---

### Q7
**Task:** 3.2 · **Difficulty:** medium

A company runs several Lambda functions in one account and Region. During a marketing campaign, a function that processes clickstream events scaled to almost 1,000 concurrent executions, and the customer-facing checkout function was throttled. What should a solutions architect do to prevent this from happening again?

- A. Configure reserved concurrency on the clickstream function to cap its concurrency.
- B. Configure provisioned concurrency on the clickstream function.
- C. Increase the memory of the checkout function so that it finishes faster.
- D. Move the checkout function to a different Availability Zone.

---

### Q8
**Task:** 2.1 · **Difficulty:** medium

A Lambda function consumes messages from an Amazon SQS queue and writes each one to an on-premises database that can handle at most 20 concurrent connections. During spikes the database is overwhelmed. Which change will protect the database with the LEAST development effort?

- A. Increase the SQS visibility timeout to 12 hours.
- B. Set a maximum concurrency of 20 on the SQS event source mapping (or reserved concurrency of 20 on the function).
- C. Replace the SQS queue with an SNS topic.
- D. Enable provisioned concurrency of 20 on the function.

---

### Q9
**Task:** 3.2 · **Difficulty:** hard

A Node.js Lambda function behind Amazon API Gateway loads a large configuration and opens database connections during initialization. Every weekday from 08:00 to 18:00 traffic is high and users report occasional slow first responses. Traffic is near zero at night and on weekends. Which solution removes the cold-start latency during business hours MOST cost-effectively?

- A. Configure reserved concurrency equal to the peak concurrency.
- B. Enable Lambda SnapStart on the function.
- C. Configure provisioned concurrency on a function alias and use Application Auto Scaling scheduled actions to raise it during business hours and lower it at night.
- D. Configure a fixed provisioned concurrency equal to the peak concurrency 24 hours a day.

---

### Q10
**Task:** 3.2 · **Difficulty:** medium

A Java 21 Lambda function using the Spring framework has cold starts of 6-8 seconds because of framework initialization. The team wants to reduce cold-start latency significantly without paying for always-on capacity. Which solution meets these requirements?

- A. Enable Lambda SnapStart and invoke the function through a published version or alias.
- B. Configure provisioned concurrency of 50 on the function.
- C. Increase the function timeout to its maximum value.
- D. Move the function into a VPC to reduce network latency during initialization.

---

### Q11
**Task:** 2.1 · **Difficulty:** medium

A mobile app calls a Lambda function synchronously through Amazon API Gateway. During a spike, the account's concurrency limit is reached. What happens to the requests that exceed the available concurrency?

- A. Lambda queues the requests internally and retries them for up to 6 hours.
- B. Lambda automatically sends the requests to the function's dead-letter queue.
- C. Lambda increases the account concurrency limit automatically for the duration of the spike.
- D. Lambda returns a throttling error (HTTP 429), and the client is responsible for retrying.

---

### Q12
**Task:** 2.1 · **Difficulty:** hard

An S3 event notification invokes a Lambda function asynchronously for every uploaded invoice. The company must make sure that no invoice event is silently lost if the function keeps failing or is throttled for a long time, and wants to inspect failed events later with full context. Which solution meets these requirements with the LEAST effort?

- A. Configure the S3 bucket to retry event notifications 10 times.
- B. Configure an on-failure destination (for example an SQS queue) for asynchronous invocations of the function.
- C. Enable provisioned concurrency so the function is never throttled.
- D. Write a try/catch block in the function that writes failures to CloudWatch Logs.

---

### Q13
**Task:** 1.2 · **Difficulty:** easy

A Lambda function must query an Amazon RDS for PostgreSQL instance that runs in private subnets of a VPC and is not publicly accessible. What must the solutions architect configure?

- A. Give the function an IAM role with the AmazonRDSFullAccess managed policy.
- B. Enable the RDS Data API on the instance and call it from the function.
- C. Make the RDS instance publicly accessible and restrict the security group to Lambda's IP ranges.
- D. Attach the function to the VPC by specifying private subnets and a security group that the database security group allows.

---

### Q14
**Task:** 1.2 · **Difficulty:** medium

A Lambda function was attached to a VPC so it could reach an Amazon ElastiCache cluster. It now also needs to call a third-party payments API on the internet, but those calls time out. The function is attached to public subnets that have a route to an internet gateway. What should a solutions architect do?

- A. Assign an Elastic IP address to the function's network interface.
- B. Attach the function to private subnets whose route tables send 0.0.0.0/0 to a NAT gateway in a public subnet.
- C. Add an interface VPC endpoint for the third-party API.
- D. Increase the function timeout to its maximum value.

---

### Q15
**Task:** 4.2 · **Difficulty:** medium

A VPC-attached Lambda function in private subnets writes large volumes of data to Amazon S3 and Amazon DynamoDB. It currently uses a NAT gateway, and NAT data processing charges are high. The function needs no other internet access. Which solution is MOST cost-effective?

- A. Create gateway VPC endpoints for Amazon S3 and Amazon DynamoDB and add them to the private subnets' route tables.
- B. Replace the NAT gateway with a NAT instance.
- C. Move the function to public subnets.
- D. Create a VPC peering connection to the S3 and DynamoDB service VPCs.

---

### Q16
**Task:** 3.3 · **Difficulty:** medium

A serverless application uses Lambda functions in a VPC that connect to an Amazon Aurora MySQL cluster. During traffic bursts, the database reports "too many connections" errors and CPU spikes from connection churn. Which solution resolves the issue with the LEAST code change?

- A. Increase the max_connections parameter to the maximum allowed value.
- B. Move the database to Amazon DynamoDB.
- C. Create an Amazon RDS Proxy for the cluster and point the functions at the proxy endpoint.
- D. Add Aurora Replicas and use the reader endpoint for all queries.

---

### Q17
**Task:** 2.1 · **Difficulty:** hard

An Aurora PostgreSQL database stores customer orders. Whenever a row is inserted into the orders table, a Lambda function must be invoked with the order details. The company wants to avoid polling the database. Which solution meets these requirements?

- A. Subscribe to RDS event notifications for the cluster and invoke the function from Amazon SNS.
- B. Enable Aurora Backtrack and trigger the function on each backtrack event.
- C. Use an Amazon EventBridge scheduled rule that runs the function every minute to query new rows.
- D. Create a database trigger that calls the function with the aws_lambda extension, give the cluster an IAM role that allows lambda:InvokeFunction, and allow outbound network access from the cluster to Lambda.

---

### Q18
**Task:** 2.1 · **Difficulty:** easy

The operations team wants to be notified by email whenever an Amazon RDS DB instance fails over, is stopped, or has a snapshot created. Which solution requires the LEAST effort?

- A. Create an RDS event subscription for the relevant event categories that publishes to an Amazon SNS topic with an email subscription.
- B. Write a Lambda function that calls DescribeDBInstances every minute and sends email with Amazon SES.
- C. Enable Enhanced Monitoring and create a CloudWatch alarm on each metric.
- D. Enable Performance Insights and review it daily.

---

### Q19
**Task:** 3.4 · **Difficulty:** medium

A global e-commerce site uses Amazon CloudFront. The marketing team adds random tracking query strings to links, which lowers the cache hit ratio. The company wants to strip these parameters and lowercase the URL path before the cache lookup for millions of requests per second, at the lowest cost. Which solution meets these requirements?

- A. A Lambda@Edge function on the origin request event.
- B. A CloudFront Function on the viewer request event.
- C. An Application Load Balancer listener rule in front of the origin.
- D. An AWS WAF rule that removes query strings.

---

### Q20
**Task:** 3.4 · **Difficulty:** medium

Before a request reaches the origin, a company must inspect the JSON body of POST requests sent through CloudFront and look up the user's subscription tier in Amazon DynamoDB using the AWS SDK. Which solution meets these requirements?

- A. A CloudFront Function on the viewer request event.
- B. CloudFront KeyValueStore with a CloudFront Function on the viewer response event.
- C. A Lambda@Edge function on the origin request event.
- D. A CloudFront origin request policy that forwards the body to DynamoDB.

---

### Q21
**Task:** 1.2 · **Difficulty:** hard

A media company wants to block unauthorized requests at CloudFront by validating a signed JSON Web Token (JWT) in the Authorization header. Validation needs only the token and a public key that changes a few times a year. The site serves 2 million requests per second at peak, and the company wants the cheapest edge option with the lowest added latency. Which solution meets these requirements?

- A. A CloudFront Function on the viewer request event that reads the key from a CloudFront KeyValueStore.
- B. A Lambda@Edge function on the viewer request event that fetches the key from AWS Secrets Manager on each request.
- C. An API Gateway Lambda authorizer in front of the CloudFront distribution.
- D. A Lambda@Edge function on the origin response event.

---

### Q22
**Task:** 3.4 · **Difficulty:** easy

A developer is creating a Lambda@Edge function to add security headers to responses from a CloudFront distribution. In which AWS Region must the function be created?

- A. Any Region where the origin is located.
- B. The Region closest to most viewers.
- C. US East (N. Virginia), us-east-1.
- D. Every Region where CloudFront has edge locations.

---

### Q23
**Task:** 3.4 · **Difficulty:** hard

A photo site stores full-size images in Amazon S3 behind CloudFront. When a requested size variant (for example image.jpg?w=300) does not exist, the company wants to generate it on the fly, store it in S3, and return it, so later requests are served from the cache. The resize takes about 1-2 seconds and uses an image library. Which solution meets these requirements?

- A. A CloudFront Function on the viewer response event that resizes the image.
- B. S3 Object Lambda access point used directly by viewers without CloudFront.
- C. A CloudFront Function on the origin response event that resizes the image.
- D. A Lambda@Edge function on the origin response event that resizes the image when S3 returns 404 or 403, writes it to S3, and returns it.

---

### Q24
**Task:** 3.3 · **Difficulty:** easy

A startup is launching a new mobile game. It cannot predict traffic: it could be 10 requests per day or 50,000 requests per second after a social media mention. The team wants a key-value database with no capacity planning. Which solution meets these requirements?

- A. Amazon DynamoDB in provisioned capacity mode with fixed RCUs and WCUs.
- B. Amazon DynamoDB in on-demand capacity mode.
- C. Amazon RDS for MySQL Multi-AZ with read replicas.
- D. Amazon ElastiCache for Redis OSS with a single node.

---

### Q25
**Task:** 4.2 · **Difficulty:** medium

A DynamoDB table has steady traffic of about 3,000 reads and 800 writes per second 24 hours a day, with gradual seasonal changes. The table currently uses on-demand capacity mode. How can the company reduce cost while keeping performance?

- A. Switch to provisioned capacity mode with auto scaling and consider reserved capacity.
- B. Switch the table class to Standard-Infrequent Access.
- C. Add a DAX cluster and keep on-demand mode.
- D. Enable global tables to spread the load across two Regions.

---

### Q26
**Task:** 3.3 · **Difficulty:** medium

An application stores user documents in DynamoDB. Some documents with embedded images are 2-5 MB, and writes of those items fail. What should a solutions architect recommend?

- A. Switch the table to on-demand capacity mode.
- B. Enable DynamoDB compression on the table.
- C. Split each document across multiple global secondary indexes.
- D. Store the documents in Amazon S3 and store the S3 object key and metadata in the DynamoDB item.

---

### Q27
**Task:** 3.3 · **Difficulty:** medium

A gaming leaderboard on DynamoDB receives millions of repeated reads of the same popular items, and some partitions are throttled. The company needs microsecond read latency and wants to avoid rewriting the data access logic. Which solution meets these requirements?

- A. Add Amazon ElastiCache for Memcached and implement a cache-aside pattern in the application.
- B. Enable DynamoDB Streams and replicate reads to a second table.
- C. Deploy a DynamoDB Accelerator (DAX) cluster and point the application's DynamoDB client at the DAX endpoint.
- D. Increase the table's write capacity units.

---

### Q28
**Task:** 3.3 · **Difficulty:** hard

An analytics API runs an expensive DynamoDB Query plus application-side aggregation to compute the top 100 products of the day. The aggregated result is requested thousands of times per minute and can be up to 60 seconds old. Which caching approach is MOST appropriate?

- A. Store the computed aggregation result in Amazon ElastiCache with a 60-second TTL.
- B. Use DAX so the Query results are cached.
- C. Enable DynamoDB Streams to precompute the result.
- D. Increase the read capacity of the table.

---

### Q29
**Task:** 2.1 · **Difficulty:** easy

When a new user record is inserted into a DynamoDB table, the company wants to send a welcome email automatically. The solution must not add latency to the sign-up API and must require minimal code. Which solution meets these requirements?

- A. Have the sign-up API call Amazon SES synchronously before returning.
- B. Enable DynamoDB Streams on the table and configure a Lambda function trigger that sends the email with Amazon SES for INSERT events.
- C. Run a nightly scan of the table and email users created that day.
- D. Enable DynamoDB TTL on the users table.

---

### Q30
**Task:** 2.1 · **Difficulty:** medium

A company needs to capture every change to a DynamoDB table and deliver the changes to an Amazon S3 data lake through Amazon Data Firehose. Several other teams will also consume the changes, and the changes must be replayable for up to 7 days. Which solution meets these requirements?

- A. Enable DynamoDB Streams and have each team read the stream directly.
- B. Schedule a daily DynamoDB export to S3.
- C. Enable Kinesis Data Streams for DynamoDB with a stream retention of 7 days, and attach Data Firehose and the other consumers to the Kinesis stream.
- D. Enable DynamoDB TTL and archive expired items to S3.

---

### Q31
**Task:** 2.1 · **Difficulty:** medium

A global SaaS application must let users in North America, Europe and Asia read and write their data with single-digit millisecond latency in their nearest Region. If one Region fails, the other Regions must keep accepting writes. Which database solution meets these requirements with the LEAST operational overhead?

- A. Amazon DynamoDB global tables with replicas in three Regions.
- B. Amazon RDS for MySQL with cross-Region read replicas.
- C. Amazon DynamoDB in one Region with DAX clusters in the other Regions.
- D. Amazon Aurora Global Database with a primary Region and two secondary Regions.

---

### Q32
**Task:** 3.3 · **Difficulty:** hard

A payment ledger on Amazon DynamoDB must accept reads and writes in two AWS Regions at the same time, with low-latency local writes in each Region. If a Region fails, losing at most a few seconds of the most recent writes is acceptable. The application uses DynamoDB transactions (TransactWriteItems) to update several items atomically. Which configuration meets these requirements?

- A. A global table with the default multi-Region eventual consistency (MREC) mode in two Regions.
- B. A global table with multi-Region strong consistency (MRSC) using three Regions (or two replicas and a witness).
- C. A single-Region table with point-in-time recovery and cross-Region backups in AWS Backup.
- D. A single-Region table with DynamoDB Streams replicating to a second Region through Lambda.

---

### Q33
**Task:** 4.2 · **Difficulty:** easy

A web application stores session records in DynamoDB. Sessions are no longer needed 24 hours after the last activity. The table keeps growing and the company wants to remove old sessions automatically at no extra cost. Which solution meets these requirements?

- A. Enable Time to Live (TTL) on the table using an attribute that holds the session expiry time as a Unix epoch timestamp.
- B. Run a Lambda function every hour that scans the table and deletes old sessions.
- C. Use an S3 Lifecycle rule on the table.
- D. Switch the table class to Standard-Infrequent Access.

---

### Q34
**Task:** 2.1 · **Difficulty:** medium

A developer accidentally ran a script that overwrote thousands of items in a production DynamoDB table 40 minutes ago. Point-in-time recovery is enabled with a 35-day recovery period. What is the expected result of restoring the table to a time just before the script ran?

- A. The existing table is rolled back in place, and the application keeps using the same table name without changes.
- B. Only the overwritten items are restored into the existing table.
- C. The restore is not possible because PITR only restores to the start of each day.
- D. DynamoDB creates a new table with the data as of that time; the application must be pointed at it or the data copied back.

---

### Q35
**Task:** 2.1 · **Difficulty:** medium

A company's compliance policy requires that DynamoDB backups be retained for 7 years and that a copy be stored in another AWS Region and another AWS account managed by the security team. Which solution meets these requirements with the LEAST operational overhead?

- A. Enable PITR with the maximum recovery period.
- B. Use AWS Backup with a backup plan that has a 7-year retention rule and copy actions to a vault in another Region and another account.
- C. Write a Lambda function that exports the table to S3 daily and configure S3 Cross-Region Replication.
- D. Enable DynamoDB global tables in a second Region.

---

### Q36
**Task:** 3.3 · **Difficulty:** medium

Analysts want to run ad hoc SQL queries over a 2 TB production DynamoDB table every week. The queries must not consume the table's read capacity or affect application performance. Which solution meets these requirements with the LEAST operational overhead?

- A. Run Scan operations from an EC2 instance during off-peak hours.
- B. Add a global secondary index for each analyst query.
- C. Enable PITR and use DynamoDB export to S3, then query the exported data with Amazon Athena.
- D. Use DAX to cache the full table and query DAX with SQL.

---

### Q37
**Task:** 3.3 · **Difficulty:** easy

A company has 500 GB of product data in CSV files in Amazon S3 and wants to load it into a new DynamoDB table. They want to avoid writing code and avoid paying for write capacity during the load. Which solution meets these requirements?

- A. Use DynamoDB import from S3 to create a new table from the CSV files.
- B. Use AWS Glue to write the data into an existing provisioned table.
- C. Write a Lambda function that reads the CSV and calls BatchWriteItem.
- D. Use AWS DMS with S3 as the source and DynamoDB as the target.

---

### Q38
**Task:** 2.1 · **Difficulty:** easy

A startup wants to build a REST API for its mobile app that performs CRUD operations on user profiles. It wants no servers to manage, automatic scaling, and payment only for requests served. Which architecture meets these requirements?

- A. Application Load Balancer, EC2 Auto Scaling group, and Amazon RDS.
- B. Amazon API Gateway, AWS Lambda, and Amazon DynamoDB.
- C. Amazon CloudFront, Amazon S3 static website, and Amazon ElastiCache.
- D. Network Load Balancer, Amazon ECS on EC2, and Amazon Aurora.

---

### Q39
**Task:** 2.1 · **Difficulty:** hard

IoT devices send JSON telemetry over HTTPS. The company wants a public HTTPS endpoint with throttling and API keys that writes each record into Amazon Kinesis Data Streams, from which Data Firehose delivers to S3. The company wants to avoid maintaining custom code in the ingestion path. Which solution meets these requirements?

- A. API Gateway REST API with a Lambda proxy integration that calls PutRecord.
- B. Application Load Balancer with a Lambda target that calls PutRecord.
- C. Amazon CloudFront with a Lambda@Edge function that calls PutRecord.
- D. API Gateway REST API with an AWS service integration that maps requests to the Kinesis PutRecord action, with a usage plan and API keys.

---

### Q40
**Task:** 3.4 · **Difficulty:** medium

A company has an API Gateway REST API in us-east-1 used only by clients in that Region. It now wants to put its own Amazon CloudFront distribution in front of the API to control cache behaviors and add AWS WAF rules at the edge. Which endpoint type should the API use?

- A. Edge-optimized
- B. Private
- C. Regional
- D. WebSocket

---

### Q41
**Task:** 1.2 · **Difficulty:** medium

An internal HR API built on API Gateway must be reachable only from applications running in two VPCs. It must not be reachable from the internet. Which solution meets these requirements? (Choose two.)

- A. Create the API as a private REST API.
- B. Create interface VPC endpoints for execute-api in the VPCs and attach a resource policy to the API that allows access only from those VPC endpoints.
- C. Create an edge-optimized API and restrict access with security groups.
- D. Create gateway VPC endpoints for API Gateway in each VPC.
- E. Use API keys to identify the internal applications.

---

### Q42
**Task:** 1.2 · **Difficulty:** medium

A company wants its edge-optimized API Gateway REST API, deployed in eu-west-1, to be reachable at https://api.example.com. It has requested a certificate from AWS Certificate Manager (ACM). Where must the certificate be issued or imported?

- A. In eu-west-1, the Region of the API.
- B. In any Region, because ACM certificates are global.
- C. In the Region closest to most users.
- D. In us-east-1 (N. Virginia).

---

### Q43
**Task:** 1.2 · **Difficulty:** medium

An API Gateway REST API is called only by backend services that run on Amazon EC2 and Lambda in the same AWS account and in a partner's AWS account. The company wants to use existing AWS identities and avoid managing tokens. Which authorization method should be used?

- A. IAM authorization with Signature Version 4, plus a resource policy that grants the partner account access.
- B. A Cognito user pool authorizer.
- C. API keys in a usage plan.
- D. A Lambda authorizer that checks a shared secret header.

---

### Q44
**Task:** 1.2 · **Difficulty:** easy

A mobile app lets users sign up and sign in with email and password or with Google. The app calls an API Gateway REST API, which must accept only requests from signed-in users. The company wants to avoid writing authentication code. Which solution meets these requirements?

- A. IAM users for each app user with access keys stored in the app.
- B. A Lambda authorizer that queries a users table in DynamoDB.
- C. An Amazon Cognito user pool with Google federation, and a Cognito user pool authorizer on the API.
- D. API keys distributed to each user.

---

### Q45
**Task:** 1.2 · **Difficulty:** medium

A company is moving an API to API Gateway. Clients already authenticate with a third-party OAuth provider that issues opaque bearer tokens, which must be validated by calling the provider's introspection endpoint. Valid users must then be mapped to custom permissions. Which solution meets these requirements?

- A. A Cognito user pool authorizer.
- B. A Lambda authorizer (token type) that validates the token with the provider and returns an IAM policy, with authorizer result caching enabled.
- C. IAM authorization with SigV4.
- D. A resource policy that allows only the provider's IP addresses.

---

### Q46
**Task:** 4.2 · **Difficulty:** medium

A company sells access to its public API to third-party developers in three tiers: Free (10 requests per second, 10,000 requests per month), Pro and Enterprise. Each developer must be throttled and limited according to their tier. Which API Gateway feature meets these requirements?

- A. Stage variables.
- B. Canary deployments.
- C. Lambda authorizer caching.
- D. Usage plans with API keys.

---

### Q47
**Task:** 3.2 · **Difficulty:** medium

A product catalog API on API Gateway (REST) and Lambda returns the same responses for most GET requests, and the catalog changes only every few minutes. The company wants to reduce Lambda invocations and response latency with the LEAST effort. Which solution meets these requirements?

- A. Enable API Gateway caching on the stage with a TTL of a few minutes.
- B. Configure provisioned concurrency on the Lambda function.
- C. Add DAX in front of the DynamoDB table.
- D. Switch the API to an HTTP API.

---

### Q48
**Task:** 2.1 · **Difficulty:** hard

A REST API on API Gateway (edge-optimized) triggers report generation in Lambda. Reports take 2-6 minutes, and clients receive 504 errors after about 29 seconds. The company wants a reliable design without managing servers. Which solution meets these requirements?

- A. Increase the Lambda function timeout to its maximum value.
- B. Increase the API Gateway integration timeout to 10 minutes on the edge-optimized endpoint.
- C. Have the API accept the request, start the work asynchronously (for example through SQS or a Step Functions execution), return a job ID immediately, and let clients poll a status endpoint or receive a notification.
- D. Configure provisioned concurrency so the function finishes faster.

---

### Q49
**Task:** 4.2 · **Difficulty:** medium

A team is building a simple JSON API that proxies requests to Lambda functions and authorizes users with JWTs from an OIDC provider. It does not need API keys, usage plans, request validation or caching. The team wants the lowest cost and latency. Which option should it choose?

- A. API Gateway REST API with a Lambda authorizer.
- B. API Gateway HTTP API with a JWT authorizer.
- C. Application Load Balancer with EC2 targets.
- D. API Gateway WebSocket API.

---

### Q50
**Task:** 2.1 · **Difficulty:** medium

A trading dashboard needs to push price updates from the backend to thousands of connected browsers in real time, and browsers also send orders over the same connection. The company wants a serverless solution. Which solution meets these requirements?

- A. API Gateway REST API with clients polling every second.
- B. Amazon SNS mobile push notifications.
- C. Amazon CloudFront with a short TTL.
- D. API Gateway WebSocket API with Lambda integrations and connection IDs stored in DynamoDB.

---

### Q51
**Task:** 2.1 · **Difficulty:** medium

An order process has five steps implemented as Lambda functions: validate, reserve inventory, charge card, ship, and notify. Steps must run in order, failed payment calls must be retried 3 times with backoff, and if shipping fails the inventory reservation must be released. The team wants to remove the orchestration code from the functions. Which solution meets these requirements with the LEAST operational overhead?

- A. Chain the functions by having each function invoke the next one asynchronously.
- B. Put an SQS queue between each pair of functions.
- C. Use an AWS Step Functions Standard workflow with Retry and Catch fields on the Task states.
- D. Use Amazon EventBridge rules to trigger each function in sequence.

---

### Q52
**Task:** 4.2 · **Difficulty:** hard

A company processes 50,000 IoT events per second. Each event runs through a short workflow of three Lambda functions that finishes in under 2 seconds. Duplicate processing is acceptable because the functions are idempotent. Which Step Functions configuration is MOST cost-effective?

- A. Standard workflows started for each event.
- B. Standard workflows using a Distributed Map state.
- C. Activities with workers on EC2.
- D. Express workflows started for each event.

---

### Q53
**Task:** 2.1 · **Difficulty:** medium

A loan approval workflow in Step Functions must pause until a human underwriter approves or rejects the application in an internal web app, which can take up to 5 days. The workflow must then resume with the decision. How should this be implemented?

- A. Use a Task state with the .waitForTaskToken integration pattern, send the token to the web app, and have the app call SendTaskSuccess or SendTaskFailure.
- B. Use a Wait state of 5 days and then read the decision from DynamoDB.
- C. Use an Express workflow with a Lambda function that polls for the decision.
- D. Use a Lambda function with a 5-day timeout.

---

### Q54
**Task:** 3.2 · **Difficulty:** hard

A company must process 3 million image files stored in an S3 bucket by running a Lambda function on each file, with high parallelism, and track which files failed. The team wants a managed solution with minimal code. Which solution meets these requirements?

- A. A single Lambda function that lists the bucket and loops over every object.
- B. A Step Functions workflow with a Distributed Map state that iterates over the S3 objects and invokes the Lambda function for each item, with a tolerated failure threshold and results written to S3.
- C. A Step Functions Express workflow with an inline Map state.
- D. An EC2 instance running a multithreaded script.

---

### Q55
**Task:** 1.2 · **Difficulty:** easy

A company is building a consumer web app that must support sign-up with email verification, sign-in with Apple or Facebook, multi-factor authentication and password reset for up to 5 million users. Which AWS service should it use?

- A. AWS IAM Identity Center
- B. IAM users and groups
- C. AWS Directory Service for Microsoft AD
- D. Amazon Cognito user pools

---

### Q56
**Task:** 1.2 · **Difficulty:** medium

Users of a mobile photo app must upload pictures directly to Amazon S3 without going through the backend. Each user must be able to write only to their own folder in the bucket. Users already sign in through a Cognito user pool. Which solution meets these requirements MOST securely?

- A. Embed an IAM user's access keys in the app with write access to the bucket.
- B. Make the bucket public for writes and validate uploads later with a Lambda function.
- C. Use a Cognito identity pool to exchange the user pool token for temporary AWS credentials for an IAM role whose policy allows s3:PutObject only on the prefix ${cognito-identity.amazonaws.com:sub}/*.
- D. Use the Cognito user pool ID token directly as AWS credentials in the S3 SDK.

---

### Q57
**Task:** 1.2 · **Difficulty:** hard

A mobile note-taking app stores notes in a DynamoDB table whose partition key is the user's Cognito identity ID. The app must read and write DynamoDB directly with the AWS SDK, and each user must be able to access only their own items. Which combination of steps meets these requirements? (Choose two.)

- A. Create one IAM user per app user and store the access keys in the app.
- B. Configure a Cognito identity pool that gives signed-in users temporary credentials for an authenticated IAM role.
- C. Enable DynamoDB encryption with a customer managed KMS key per user.
- D. In the authenticated role's policy, add a dynamodb:LeadingKeys condition that matches ${cognito-identity.amazonaws.com:sub}.
- E. Create a global secondary index per user.

---

### Q58
**Task:** 1.2 · **Difficulty:** medium

A company runs an internal web application on EC2 instances behind an Application Load Balancer. It wants users to sign in through a Cognito user pool, federated with the corporate SAML IdP, before any request reaches the instances, without changing application code. Which solution meets these requirements?

- A. Add a Lambda authorizer to the ALB.
- B. Configure an ALB listener rule with an authenticate-cognito action that uses the user pool, followed by a forward action to the target group.
- C. Put API Gateway in front of the ALB with a Cognito authorizer.
- D. Use a Cognito identity pool to issue AWS credentials to the instances.

---

### Q59
**Task:** 1.2 · **Difficulty:** medium

A news app lets visitors read articles without signing in, but anonymous visitors must be able to record "likes" in a DynamoDB table using the AWS SDK with tightly limited permissions. Signed-in users get broader permissions. Which solution meets these requirements?

- A. Embed a read-only IAM user's access keys in the app for anonymous visitors.
- B. Create an API key for anonymous visitors.
- C. Enable unauthenticated (guest) identities in a Cognito identity pool and attach a restricted IAM role for guests and a separate role for authenticated users.
- D. Use a Cognito user pool with a shared "guest" username and password.

---

### Q60
**Task:** 3.2 · **Difficulty:** medium

A team is deciding whether several workloads can run as AWS Lambda functions (Event Functions). Which TWO workload requirements rule out Lambda as the compute service? (Choose two.)

- A. The process needs 16 GB of memory.
- B. The process needs 8 GB of scratch disk space during execution.
- C. The process runs for 45 minutes without interruption.
- D. The code is packaged as a 4 GB container image.
- E. The function needs 2 KB of environment variables.

---

### Q61
**Task:** 3.2 · **Difficulty:** medium

A Python 3.13 Lambda function behind API Gateway has cold starts of several seconds caused by importing large libraries. Which actions reduce cold-start latency? (Choose two.)

- A. Configure reserved concurrency for the function.
- B. Enable Lambda SnapStart on published versions of the function.
- C. Increase the function timeout.
- D. Attach the function to a VPC.
- E. Configure provisioned concurrency on an alias of the function.

---

### Q62
**Task:** 2.1 · **Difficulty:** medium

A company must be able to restore a DynamoDB table to any second within the last 14 days after accidental writes, and must keep monthly backups for one year for audits. Which combination of steps meets these requirements with the LEAST operational overhead? (Choose two.)

- A. Enable DynamoDB Streams with a 14-day retention.
- B. Enable TTL with a 1-year expiry on all items.
- C. Enable point-in-time recovery with a recovery period of 14 days.
- D. Create an AWS Backup plan that takes a monthly backup with 1-year retention.
- E. Create a global table replica in a second Region.

---

### Q63
**Task:** 1.2 · **Difficulty:** medium

A Lambda function currently stores a third-party API secret and a database password in plaintext environment variables. The security team requires encrypted storage, automatic rotation of the database password, and no secrets in the function configuration. Which solution meets these requirements?

- A. Encrypt the environment variables with the default Lambda service key.
- B. Store the secrets in a Lambda layer.
- C. Hard-code the secrets in the deployment package and enable code signing.
- D. Store the secrets in AWS Secrets Manager with rotation enabled for the database password, and retrieve them at runtime (for example with the Parameters and Secrets Lambda extension).

---

### Q64
**Task:** 3.2 · **Difficulty:** easy

A Lambda function downloads a 6 GB video file from Amazon S3, transcodes a 30-second preview clip, and uploads the result. The function fails with "No space left on device." What is the simplest fix?

- A. Increase the function's ephemeral storage (/tmp) to a value above 6 GB, up to 10 GB.
- B. Increase the function's memory to 10 GB.
- C. Mount an Amazon EBS volume to the function.
- D. Use a Lambda layer to hold the video file.

---

### Q65
**Task:** 3.2 · **Difficulty:** medium

A data science team's Lambda function depends on libraries that total 900 MB unzipped. Deployment fails because the package is too large. The team wants to keep using Lambda. What should they do?

- A. Split the libraries across five Lambda layers.
- B. Upload the .zip package through Amazon S3 instead of directly.
- C. Package the function as a container image (up to 10 GB) and store it in Amazon ECR.
- D. Enable SnapStart to compress the package.

---

### Q66
**Task:** 3.2 · **Difficulty:** medium

When a CAD file is uploaded to Amazon S3, a conversion process must run that takes 6-10 minutes and needs 4 GB of memory. Uploads happen a few times a day. The company wants to pay only when work runs and to have the LEAST operational overhead. Which solution meets these requirements?

- A. An EC2 Spot Instance that runs continuously and polls the bucket.
- B. An AWS Lambda function triggered by the S3 event, with its timeout set to 900 seconds and memory set to 4 GB or more.
- C. A Lambda@Edge function triggered when the file is uploaded through CloudFront.
- D. A Step Functions Express workflow that runs the conversion code inline.

---

### Q67
**Task:** 2.1 · **Difficulty:** hard

A Lambda function processes messages from an SQS standard queue through an event source mapping. The function timeout was recently raised from 2 minutes to 10 minutes. Since then, some messages are processed twice. What is the MOST likely cause and fix?

- A. The queue's visibility timeout is shorter than the function timeout. Set it to at least six times the function timeout.
- B. Standard queues always deliver every message exactly twice. Switch to Kinesis.
- C. The batch size is too small. Increase it to 10,000.
- D. The function's reserved concurrency is too high. Set it to 1.

---

### Q68
**Task:** 2.1 · **Difficulty:** medium

A SaaS application must send each customer a reminder exactly 72 hours after they start a free trial. Millions of customers start trials, each at a different time. The company wants a serverless solution that invokes a Lambda function at each customer's time, without polling. Which solution meets these requirements?

- A. One EventBridge scheduled rule that runs every minute and scans DynamoDB for due reminders.
- B. An SQS delay queue with a 72-hour delay.
- C. A cron job on an EC2 instance.
- D. Amazon EventBridge Scheduler one-time schedules created per customer that invoke the Lambda function, with automatic deletion after completion.

---

### Q69
**Task:** 2.1 · **Difficulty:** medium

An asynchronously invoked Lambda function processes insurance claims. The company wants to publish the result of every successful invocation to an event bus so other services can react, without adding publishing code to the function. Which solution meets these requirements?

- A. Configure a dead-letter queue on the function.
- B. Enable DynamoDB Streams on the function.
- C. Configure an on-success destination for asynchronous invocations that targets an Amazon EventBridge event bus.
- D. Configure provisioned concurrency with an EventBridge target.

---

### Q70
**Task:** 3.3 · **Difficulty:** medium

A loyalty application stores customer point balances in DynamoDB. When a customer transfers points to another customer, the debit and credit must both succeed or both fail, and a balance must never go negative. Which solution meets these requirements?

- A. Two separate UpdateItem calls with a retry loop.
- B. A TransactWriteItems call with two Update actions, using a condition expression that requires the sender's balance to be sufficient.
- C. A BatchWriteItem call with two PutRequest entries.
- D. DynamoDB Streams with a Lambda function that reverses failed transfers.

---

### Q71
**Task:** 4.2 · **Difficulty:** medium

A DynamoDB table stores 40 TB of historical order records that are rarely read. Storage is about 70% of the table's monthly cost, and the table must stay online for occasional lookups with the same latency. Which action is MOST cost-effective?

- A. Change the table class to DynamoDB Standard-Infrequent Access.
- B. Switch the table to provisioned capacity with low RCUs.
- C. Enable TTL to delete records after 30 days.
- D. Add a DAX cluster.

---

### Q72
**Task:** 3.4 · **Difficulty:** hard

A company is building a multi-Region active-active serverless API in us-east-1 and eu-west-1 on top of a DynamoDB global table. Users must be routed to the Region with the lowest latency, and traffic must move to the other Region if one Region's API becomes unhealthy. Which combination of steps meets these requirements? (Choose two.)

- A. Deploy a Regional API Gateway API and Lambda functions in each Region, using the same custom domain name in both Regions.
- B. Create Route 53 latency-based alias records for the custom domain pointing to each Regional API, with health checks.
- C. Deploy a single edge-optimized API in us-east-1.
- D. Create a DAX cluster that spans both Regions.
- E. Configure the DynamoDB global table with a single writer Region.

---

### Q73
**Task:** 3.2 · **Difficulty:** medium

A Lambda function receives a steady 200 requests per second, and each invocation runs for 500 ms on average. Approximately how many concurrent executions does the function need?

- A. 20
- B. 40
- C. 400
- D. 100

---

### Q74
**Task:** 2.1 · **Difficulty:** medium

A Step Functions workflow must run three independent checks (fraud, credit and identity) on a loan application at the same time, then continue only after all three finish. Which state type should be used?

- A. Choice
- B. Map
- C. Parallel
- D. Wait

---

### Q75
**Task:** 1.2 · **Difficulty:** easy

Which statement correctly describes the difference between Amazon Cognito user pools and identity pools?

- A. User pools issue temporary AWS credentials; identity pools store user profiles and passwords.
- B. User pools authenticate users and issue JWTs; identity pools exchange identities for temporary AWS credentials mapped to IAM roles.
- C. User pools are for workforce users; identity pools are for consumer users.
- D. Both provide the same features, but identity pools are the newer version.

---

### Q76
**Task:** 3.4 · **Difficulty:** medium

A retailer's CloudFront distribution must redirect viewers from Germany and France to the /eu/ path and everyone else to /intl/, using the CloudFront-Viewer-Country header. The redirect logic is a few lines of code and runs on every request. Which option is MOST cost-effective?

- A. A CloudFront Function on the viewer request event.
- B. A Lambda@Edge function on the origin response event.
- C. Route 53 geolocation routing to two distributions.
- D. An AWS WAF geo match rule that rewrites the URL.

---

### Q77
**Task:** 2.1 · **Difficulty:** medium

A public REST API on API Gateway is backed by Lambda functions that write to a legacy order system that can handle at most 500 requests per second. During flash sales, the order system becomes unstable. Which change protects the backend with the LEAST effort?

- A. Increase the Lambda account concurrency limit.
- B. Enable API Gateway caching for POST requests.
- C. Move the API to an edge-optimized endpoint.
- D. Configure stage or method-level throttling on the API (for example, rate 500 requests per second with an appropriate burst), so excess requests receive 429 responses.

---

### Q78
**Task:** 1.2 · **Difficulty:** medium

A public REST API on API Gateway is receiving SQL injection attempts and floods of requests from a small set of IP addresses. Which steps should a solutions architect take to protect the API? (Choose two.)

- A. Attach a security group to the API Gateway stage that blocks the IP addresses.
- B. Associate an AWS WAF web ACL with the API stage that includes the SQL injection managed rule group.
- C. Convert the API to a private API.
- D. Add a network ACL to the API Gateway subnet.
- E. Add a rate-based rule to the AWS WAF web ACL to block IP addresses that exceed a request threshold.

---

### Q79
**Task:** 4.2 · **Difficulty:** medium

A startup wants its new application to cost almost nothing when idle and to scale automatically when busy, with no servers or clusters to size. Which services meet these requirements? (Choose three.)

- A. AWS Lambda
- B. Amazon RDS for PostgreSQL Multi-AZ
- C. Amazon EC2 Auto Scaling group with a minimum of one instance
- D. Amazon API Gateway
- E. Amazon DynamoDB in on-demand mode
- F. Amazon ElastiCache node-based cluster

---

### Q80
**Task:** 1.2 · **Difficulty:** hard

A Lambda function must read from an Amazon RDS instance in private subnets and must also download files from a public website. Which steps are required? (Choose two.)

- A. Attach the function to public subnets so that it can reach the internet.
- B. Attach the function to private subnets whose route table sends internet traffic to a NAT gateway.
- C. Allow inbound traffic on the database port in the RDS security group from the function's security group.
- D. Assign a public IP address to the function.
- E. Create an S3 gateway endpoint for the website.

---

### Q81
**Task:** 1.2 · **Difficulty:** easy

Which capabilities are provided by an Amazon Cognito user pool? (Choose two.)

- A. Temporary AWS credentials for calling Amazon S3 directly
- B. Automatic encryption of S3 buckets
- C. Multi-factor authentication for app users
- D. IAM role creation for each user
- E. Federation with SAML and OIDC identity providers

---

### Q82
**Task:** 3.3 · **Difficulty:** hard

A team is evaluating whether DynamoDB Accelerator (DAX) will help several workloads. For which workloads is DAX a good fit? (Choose two.)

- A. A product page that repeatedly reads the same items with eventually consistent reads and needs microsecond latency.
- B. A write-heavy logging workload that rarely reads data.
- C. An application that requires strongly consistent reads for every request.
- D. A read-heavy workload with bursty traffic to a few hot items that causes throttling.
- E. A nightly full-table analytics scan.

---

### Q83
**Task:** 1.2 · **Difficulty:** medium

Hundreds of Lambda functions connect to an Amazon RDS for MySQL database using a username and password stored in code. The company wants to stop storing database passwords in functions, use IAM to control which functions can connect, and handle connection surges. Which solution meets these requirements?

- A. Store the password in an S3 object encrypted with SSE-S3.
- B. Place an RDS Proxy in front of the database, store the database credentials in Secrets Manager for the proxy, and have the functions connect to the proxy using IAM authentication.
- C. Enable RDS Multi-AZ and use the standby for Lambda connections.
- D. Move the functions out of the VPC so they can use the public endpoint with SSL.

---

### Q84
**Task:** 2.1 · **Difficulty:** medium

A payment workflow runs for up to 2 hours, must never execute a payment step twice, and auditors need a visual history of every execution for 90 days. Which Step Functions workflow type should be used?

- A. Express workflow, asynchronous
- B. Express workflow, synchronous
- C. Standard workflow
- D. Express workflow with CloudWatch Logs disabled

---
