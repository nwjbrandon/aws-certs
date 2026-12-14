# Answers: Serverless: Lambda, DynamoDB, API Gateway, Step Functions, Cognito

SAA-C03 · Module 17 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** A

**Why A:** EventBridge Scheduler (or an EventBridge scheduled rule) invoking Lambda is the standard serverless cron. You pay only for 96 short invocations per day, which usually fits in the free tier, and there is no instance to patch.

**Why not the others:**
- B: A continuously running Fargate task costs money 24/7 for a job that runs 4 seconds every 15 minutes.
- C: Launching an instance every 15 minutes adds boot time, cost and complexity, and you still manage instances.
- D: A Standard workflow that loops forever charges per state transition and eventually hits the 1-year execution limit. It is also more complex than a schedule.

**Ref:** https://docs.aws.amazon.com/scheduler/latest/UserGuide/what-is-scheduler.html

---

### Q2
**Answer:** B

**Why B:** S3 event notifications invoke Lambda asynchronously within seconds of each upload. Lambda scales with upload volume and costs nothing when idle, and DynamoDB stores the metadata without servers. This is the classic serverless thumbnail pattern.

**Why not the others:**
- A: Polling EC2 instances add servers to manage, cost money at night, and add up to a minute of delay.
- C: A nightly batch does not meet the "within a few seconds" requirement.
- D: Firehose is for streaming records to destinations. Its transformation Lambda handles record batches, not image files uploaded to S3, and it would not record metadata.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html

---

### Q3
**Answer:** C

**Why C:** Lambda allocates CPU in proportion to memory (about one full vCPU at 1,769 MB, up to 6 vCPUs at 10,240 MB). A CPU-bound function speeds up when memory is raised, even if it does not need the RAM, and the shorter duration often offsets the higher per-ms price.

**Why not the others:**
- A: More /tmp storage does not add CPU.
- B: Provisioned concurrency removes cold starts, not the 40 seconds of compute in each invocation.
- D: Reserved concurrency caps or guarantees parallel executions. It does not make each one faster.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html

---

### Q4
**Answer:** D

**Why D:** Lambda functions on arm64 (Graviton) are billed at a lower price per GB-second (about 20% less) and often perform better. Pure-Python code with no native x86 dependencies usually runs unchanged after switching the architecture setting.

**Why not the others:**
- A: EC2 Instance Savings Plans do not apply to Lambda. Only Compute Savings Plans cover Lambda.
- B: Provisioned concurrency adds a charge for keeping environments warm. It raises cost unless utilisation is very high.
- C: Attaching to a VPC does not reduce Lambda compute charges and can add NAT gateway costs.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html

---

### Q5
**Answer:** B

**Why B:** Lambda runs container images up to 10 GB (uncompressed) stored in Amazon ECR, as long as the image implements the Lambda Runtime API. AWS base images include it; for other base images you add the runtime interface client.

**Why not the others:**
- A: 250 MB is the unzipped limit for .zip packages and layers, not for container images.
- C: Lambda pulls images from Amazon ECR, not from Docker Hub URLs.
- D: A 3 GB image cannot fit in a .zip package (250 MB unzipped limit), and conversion is not required.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/images-create.html

---

### Q6
**Answer:** C

**Why C:** A 3-hour single process exceeds Lambda's maximum timeout (15 minutes historically, 30 minutes for Event Functions since Nov 2026), so Lambda is ruled out under either limit. Fargate runs containers with no servers to manage and no time limit, and EventBridge can start the task on a schedule.

**Why not the others:**
- A: Even with the maximum timeout (15 minutes, or 30 minutes since Nov 2026), the function would be stopped long before 3 hours.
- B: Lambda@Edge is for CloudFront request/response events and has a timeout measured in seconds.
- D: Express workflows run for at most 5 minutes, and the Task would still need a compute service to do the work.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html

---

### Q7
**Answer:** A

**Why A:** All functions in a Region share the account concurrency pool. Reserved concurrency on the clickstream function caps it at a set number and leaves the rest of the pool for other functions such as checkout. Reserving concurrency for checkout as well would also guarantee its capacity.

**Why not the others:**
- B: Provisioned concurrency pre-warms environments. It does not limit how far the clickstream function can scale on demand.
- C: Faster executions help a little, but the clickstream function could still consume the whole pool.
- D: Lambda concurrency limits are per Region, not per Availability Zone, and you do not place functions in AZs this way.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html

---

### Q8
**Answer:** B

**Why B:** Limiting concurrency is the simplest way to protect a downstream system. The SQS event source mapping's maximum concurrency setting (or reserved concurrency on the function) caps parallel invocations at 20. Extra messages simply wait in the queue, which is the point of SQS buffering.

**Why not the others:**
- A: A longer visibility timeout delays retries but does not limit how many functions run at once.
- C: SNS pushes messages immediately with no buffering, which makes the spike worse.
- D: Provisioned concurrency keeps environments warm but does not cap scaling above 20.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-scaling.html

---

### Q9
**Answer:** C

**Why C:** Provisioned concurrency keeps initialised environments ready, which removes cold starts for any runtime. Application Auto Scaling scheduled actions raise it only during business hours, so the company does not pay for warm capacity at night and on weekends.

**Why not the others:**
- A: Reserved concurrency caps and guarantees capacity but does not pre-initialise environments, so cold starts remain.
- B: SnapStart supports Java, Python and .NET, not Node.js.
- D: A fixed 24/7 setting removes cold starts but pays for idle capacity outside business hours, so it is not the most cost-effective.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html

---

### Q10
**Answer:** A

**Why A:** SnapStart takes a snapshot of the initialised execution environment when you publish a version and resumes from it on cold start, which cuts Java startup times dramatically. For Java managed runtimes there is no additional charge, and it works only on published versions or aliases.

**Why not the others:**
- B: Provisioned concurrency also removes cold starts, but you pay for the warm environments all the time, which the team wants to avoid.
- C: Timeout does not affect startup latency.
- D: VPC attachment does not speed up framework initialization.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html

---

### Q11
**Answer:** D

**Why D:** For synchronous invocations, Lambda rejects requests over the concurrency limit with a throttling error (429 TooManyRequestsException). API Gateway passes the error back, and the client must retry, ideally with exponential backoff.

**Why not the others:**
- A: Internal queuing and retries for up to 6 hours apply to asynchronous invocations only.
- B: Dead-letter queues are for asynchronous invocations, not synchronous ones.
- C: Concurrency quotas are raised through a Service Quotas request, not automatically during a spike.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html

---

### Q12
**Answer:** B

**Why B:** For asynchronous invocations, Lambda retries throttles and errors (up to the maximum event age, default 6 hours, and up to 2 retries for function errors). An on-failure destination receives the event and details of the failure after retries are exhausted, so nothing is silently dropped. A dead-letter queue also works but captures less context.

**Why not the others:**
- A: S3 does not expose a configurable retry count for event notifications. Retries are handled by Lambda's async queue.
- C: Provisioned concurrency does not stop failures caused by code errors, and it is still subject to limits.
- D: Logging errors in code does not capture events that fail because of throttling or timeouts, and logs are not a replay mechanism.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html

---

### Q13
**Answer:** D

**Why D:** By default Lambda runs in an AWS-managed VPC and cannot reach private resources. Attaching it to your VPC (subnets plus a security group) creates network interfaces in those subnets, and the database security group must allow traffic from the function's security group.

**Why not the others:**
- A: IAM permissions do not give network reachability to a database endpoint, and RDS control-plane permissions are unrelated to SQL connections.
- B: The RDS Data API is supported for Aurora (and Aurora PostgreSQL/MySQL clusters), not for RDS for PostgreSQL DB instances.
- C: Making the database public weakens security, and Lambda's outbound IPs are not fixed.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html

---

### Q14
**Answer:** B

**Why B:** A VPC-attached Lambda function's network interfaces never receive public IP addresses, so a public subnet with an internet gateway does not give it internet access. Place it in private subnets that route through a NAT gateway.

**Why not the others:**
- A: You cannot assign Elastic IPs to Lambda-managed network interfaces.
- C: Interface endpoints (PrivateLink) work only for services that offer an endpoint service, not arbitrary internet APIs.
- D: The calls fail because there is no route, not because of the timeout.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc-internet.html

---

### Q15
**Answer:** A

**Why A:** Gateway VPC endpoints for S3 and DynamoDB are free and keep traffic on the AWS network, bypassing the NAT gateway and its per-GB processing charge.

**Why not the others:**
- B: A NAT instance still processes the traffic, adds management overhead and is a single point of failure.
- C: VPC-attached functions do not get public IPs, so public subnets give no access at all.
- D: You cannot peer with AWS service VPCs.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html

---

### Q16
**Answer:** C

**Why C:** RDS Proxy keeps a pool of database connections and multiplexes many Lambda connections onto it, which prevents connection exhaustion and reduces churn. The application only changes its endpoint.

**Why not the others:**
- A: Raising max_connections uses more memory and does not solve the churn of opening and closing connections. It just delays the failure.
- B: Migrating to DynamoDB is a major redesign.
- D: Replicas help reads but do not pool connections, and writes still go to the writer.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-proxy.html

---

### Q17
**Answer:** D

**Why D:** Aurora PostgreSQL (and Aurora MySQL, RDS for PostgreSQL) can invoke Lambda from SQL, for example from a trigger, using the aws_lambda extension. The cluster needs an IAM role allowing lambda:InvokeFunction and network egress to the Lambda endpoint (NAT gateway or VPC endpoint).

**Why not the others:**
- A: RDS event notifications describe the DB instance or cluster (failover, backup, configuration), not inserted rows.
- B: Backtrack rewinds a database to a point in time. It does not produce row-level events, and is Aurora MySQL only.
- C: A scheduled query is polling, which the company wants to avoid, and it adds up to a minute of delay.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/PostgreSQL-Lambda.html

---

### Q18
**Answer:** A

**Why A:** RDS event notifications cover instance-level events such as failover, stop/start and snapshot creation. An event subscription publishes them to SNS, which can email the team. No code is required.

**Why not the others:**
- B: Custom polling code works but has much more effort and moving parts.
- C: Enhanced Monitoring gives OS metrics, not lifecycle events like snapshots.
- D: Performance Insights analyses database load and is not a notification mechanism.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.overview.html

---

### Q19
**Answer:** B

**Why B:** CloudFront Functions run on viewer request before the cache lookup, start in under a millisecond, scale to millions of requests per second and cost about one sixth of Lambda@Edge. Cache key normalization is a textbook use case.

**Why not the others:**
- A: Origin request runs only on cache misses, after the cache key is already computed, so it cannot improve the hit ratio. Lambda@Edge is also more expensive.
- C: An ALB sits behind CloudFront and cannot change CloudFront's cache key.
- D: AWS WAF allows, blocks or counts requests. It does not rewrite URLs.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-choosing.html

---

### Q20
**Answer:** C

**Why C:** Lambda@Edge can access the request body, include the AWS SDK and make network calls to any AWS service such as DynamoDB. The origin request event runs before the request goes to the origin.

**Why not the others:**
- A: CloudFront Functions cannot read the request body and cannot use the AWS SDK. They originally had no network access at all; since 2026 they can make one call to an origin on the same distribution, which still does not reach DynamoDB.
- B: KeyValueStore holds small key-value data (5 MB per store) managed by you, not a user database, and viewer response runs after the origin responds.
- D: Origin request policies control which headers, cookies and query strings go to the origin. They cannot send data to DynamoDB.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-choosing.html

---

### Q21
**Answer:** A

**Why A:** JWT validation with a known key is a documented CloudFront Functions use case. The function runs in under a millisecond at millions of requests per second, and the key lives in CloudFront KeyValueStore so it can be rotated without redeploying the function. This is the lowest-cost, lowest-latency option.

**Why not the others:**
- B: Lambda@Edge would work but costs more per request, and calling Secrets Manager on every request adds latency and API cost.
- C: API Gateway authorizers protect API Gateway, not a CloudFront distribution. Putting API Gateway in front of CloudFront adds latency and cost.
- D: Origin response runs after the origin has been called, so unauthorized requests would already have reached the origin and cached responses would bypass it.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/kvs-with-functions.html

---

### Q22
**Answer:** C

**Why C:** Lambda@Edge functions must be authored in us-east-1. When you associate a published version with a distribution, CloudFront replicates it to edge locations worldwide.

**Why not the others:**
- A: The origin Region is irrelevant to where Lambda@Edge functions are created.
- B: Viewer proximity is handled by CloudFront replication, not by your Region choice.
- D: You do not create the function in multiple Regions. CloudFront replicates it for you.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-restrictions.html

---

### Q23
**Answer:** D

**Why D:** An origin response Lambda@Edge function sees S3's 404/403 for the missing variant, can run an image library for a few seconds, write the new object to S3, and return it. CloudFront then caches the response, so the function runs only on the first miss.

**Why not the others:**
- A: CloudFront Functions run for under a millisecond with 2 MB of memory and 10 KB of code. They cannot resize images.
- B: Serving viewers directly from S3 Object Lambda loses CloudFront edge caching and transforms every request.
- C: CloudFront Functions support only viewer request and viewer response events, not origin response, and their sub-millisecond, 2 MB memory budget cannot run an image library.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-at-the-edge.html

---

### Q24
**Answer:** B

**Why B:** On-demand mode serves any request rate without capacity planning and charges per request, so a tiny workload costs almost nothing and sudden spikes are absorbed. It is the recommended default for unknown or spiky traffic.

**Why not the others:**
- A: Fixed provisioned capacity either wastes money at low traffic or throttles during spikes.
- C: RDS needs instance sizing and is not a key-value store that scales from 0 to 50,000 rps automatically.
- D: A single cache node is not a durable database and needs sizing.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/capacity-mode.html

---

### Q25
**Answer:** A

**Why A:** For steady, predictable throughput, provisioned capacity with auto scaling is cheaper per request than on-demand, and reserved capacity adds a further discount for long-term commitments. Auto scaling follows the gradual seasonal changes.

**Why not the others:**
- B: Standard-IA lowers storage cost but raises request cost. This workload is throughput-heavy, so it would cost more.
- C: DAX adds node cost. It helps read latency, but the table still pays on-demand prices for writes and cache misses.
- D: Global tables replicate data and add replicated write costs. They do not reduce the bill.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html

---

### Q26
**Answer:** D

**Why D:** DynamoDB items are limited to 400 KB. The standard pattern is to store large objects in S3 and keep the S3 key and searchable metadata in the item.

**Why not the others:**
- A: Capacity mode does not change the item size limit.
- B: DynamoDB has no table-level compression setting. You can compress in the application, but 2-5 MB of images would still exceed 400 KB in many cases.
- C: Indexes project attributes from the base item. They do not let an item exceed 400 KB.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html

---

### Q27
**Answer:** C

**Why C:** DAX is an in-memory, write-through cache for DynamoDB that returns cached items in microseconds. It is API-compatible, so the application only switches to the DAX client and endpoint, and it absorbs hot-key reads.

**Why not the others:**
- A: ElastiCache can be fast, but cache-aside requires rewriting the data access logic.
- B: Streams record changes. They do not serve reads.
- D: The problem is reads on hot items. Write capacity does not help.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html

---

### Q28
**Answer:** A

**Why A:** The expensive part is the application-side aggregation. Caching the final computed result in ElastiCache with a 60-second TTL means the query and aggregation run at most once a minute. ElastiCache is the right tool for storing computed or aggregated results.

**Why not the others:**
- B: DAX caches item and query results, but the application would still perform the aggregation on every request.
- C: Streams could maintain a precomputed table, but that is more development than caching a result that may be 60 seconds stale.
- D: More RCUs pay for the repeated expensive work instead of avoiding it.

**Ref:** https://aws.amazon.com/elasticache/faqs/

---

### Q29
**Answer:** B

**Why B:** DynamoDB Streams captures each insert, and a Lambda trigger (optionally with an event filter for INSERT) sends the email asynchronously. The sign-up API is not slowed down, and the only code is the small email function.

**Why not the others:**
- A: Calling SES inside the request adds latency and couples sign-up success to email delivery.
- C: A nightly scan delays the email by up to a day and consumes read capacity.
- D: TTL deletes expired items. It does not react to inserts.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Lambda.html

---

### Q30
**Answer:** C

**Why C:** Kinesis Data Streams for DynamoDB sends item-level changes to a Kinesis stream whose retention can be set up to 365 days. Kinesis supports many consumers, including Data Firehose for delivery to S3.

**Why not the others:**
- A: DynamoDB Streams keeps records for only 24 hours and supports only a small number of simultaneous readers per shard.
- B: A daily export is not a change feed and cannot be replayed per change.
- D: TTL only captures deletions of expired items, not every change.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/kds.html

---

### Q31
**Answer:** A

**Why A:** DynamoDB global tables are multi-active: every replica accepts reads and writes locally with single-digit millisecond latency, and replication is fully managed. If a Region fails, the others keep accepting writes.

**Why not the others:**
- B: RDS cross-Region read replicas are read-only. Writes go to one primary, and failover requires promotion.
- C: DAX caches reads in the Region where the table lives. DAX clusters cannot serve as remote write endpoints.
- D: Aurora Global Database has one writer Region. Secondary Regions are read-only (write forwarding still sends writes to the primary), so a primary-Region failure stops writes until failover.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html

---

### Q32
**Answer:** A

**Why A:** Global tables in the default mode are active-active: each Region accepts local writes with single-digit-millisecond latency, and changes replicate asynchronously, usually within a second, which fits an RPO of a few seconds. Transactions work within the Region where they are called. This has been the global tables behaviour since 2019 and is still the default.

**Why not the others:**
- B: MRSC (GA June 2025) gives an RPO of zero, but it does not support transactions, and synchronous replication adds write latency. The application needs transactions and does not need RPO zero.
- C: Restoring from backups has an RPO and RTO of hours, and the second Region cannot accept writes.
- D: Custom replication with Streams and Lambda is code to build and run, and the second Region is not a managed active-active replica.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html

---

### Q33
**Answer:** A

**Why A:** TTL deletes items after the epoch timestamp in the chosen attribute has passed. The deletes run in the background and do not consume write capacity, so there is no extra cost.

**Why not the others:**
- B: Scanning and deleting consumes read and write capacity and requires code to maintain.
- C: S3 Lifecycle rules apply to S3 objects, not DynamoDB items.
- D: The table class changes pricing but does not delete data.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html

---

### Q34
**Answer:** D

**Why D:** A PITR restore always creates a new table with the data as of the chosen second. The application must be repointed to it, or the needed items must be copied back into the original table.

**Why not the others:**
- A: DynamoDB does not roll back a table in place.
- B: PITR restores the whole table (into a new table), not selected items into the existing one.
- C: PITR restores to any second within the recovery period, not to day boundaries.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Point-in-time-recovery.html

---

### Q35
**Answer:** B

**Why B:** AWS Backup supports DynamoDB with backup plans that set retention (7 years), and copy actions can send recovery points to vaults in other Regions and other accounts in the organization. It is fully managed.

**Why not the others:**
- A: PITR keeps at most 35 days of history, in the same Region and account.
- C: A custom export pipeline works but adds code and operations, and S3 replication alone does not handle the cross-account backup governance.
- D: Global tables replicate changes, including accidental deletes. They are not backups and do not provide 7-year retention.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/backuprestore_HowItWorksAWS.html

---

### Q36
**Answer:** C

**Why C:** DynamoDB export to S3 reads from the PITR backup data, so it consumes no read capacity and does not affect the table. Athena then queries the exported files with SQL, with no infrastructure to manage.

**Why not the others:**
- A: Scans consume read capacity and still affect the table, and an EC2 script adds overhead.
- B: GSIs help known access patterns but do not provide ad hoc SQL and add write cost.
- D: DAX is a cache for the DynamoDB API. It does not offer SQL and is not meant to hold a 2 TB table.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.HowItWorks.html

---

### Q37
**Answer:** A

**Why A:** DynamoDB import from S3 creates a new table from CSV, DynamoDB JSON or Ion files. It does not consume write capacity, and no code is needed. Errors are logged to CloudWatch Logs.

**Why not the others:**
- B: A Glue job writes through the API and consumes write capacity on the target table.
- C: Custom code is required and consumes write capacity.
- D: DMS also writes through the API (consuming capacity) and requires a replication instance or DMS Serverless setup.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.HowItWorks.html

---

### Q38
**Answer:** B

**Why B:** API Gateway, Lambda and DynamoDB are all serverless: no servers, automatic scaling and pay-per-request pricing. This is the standard serverless REST API.

**Why not the others:**
- A: EC2 and RDS require instance management and cost money even when idle.
- C: S3 static hosting cannot perform CRUD logic, and ElastiCache is not a durable profile store.
- D: ECS on EC2 and Aurora provisioned instances require capacity management.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started-with-lambda-integration.html

---

### Q39
**Answer:** D

**Why D:** An API Gateway AWS service integration can call Kinesis PutRecord directly using a mapping template and an IAM role, so there is no Lambda code to maintain. REST APIs support usage plans, API keys and throttling.

**Why not the others:**
- A: Works, but adds a Lambda function to write, maintain and pay for.
- B: An ALB with Lambda also needs custom code and does not provide API keys or usage plans.
- C: Lambda@Edge adds code at the edge and does not provide API keys or usage plans.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/integrating-api-with-aws-services-kinesis.html

---

### Q40
**Answer:** C

**Why C:** A Regional endpoint is intended for clients in the same Region, and it is the type to use when you want to front the API with your own CloudFront distribution and control caching and WAF yourself.

**Why not the others:**
- A: Edge-optimized APIs already use an AWS-managed CloudFront distribution that you cannot configure. Adding your own in front creates two distributions in the path.
- B: Private APIs are reachable only from VPCs through interface endpoints, not from CloudFront.
- D: WebSocket is an API type for persistent connections, not an endpoint type for REST.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-endpoint-types.html

---

### Q41
**Answer:** A, B

**Why A and B:** A private REST API is reachable only through interface VPC endpoints for execute-api. A resource policy that allows only specific VPC endpoints (aws:SourceVpce) restricts which VPCs can call it.

**Why not the others:**
- C: Edge-optimized APIs are public, and security groups cannot be attached to API Gateway.
- D: Gateway endpoints exist only for S3 and DynamoDB.
- E: API keys identify callers for usage plans but are not an access control mechanism and do not keep the API off the internet.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-private-apis.html

---

### Q42
**Answer:** D

**Why D:** Edge-optimized APIs are served through CloudFront, and CloudFront requires the custom-domain certificate to be in us-east-1, regardless of the API's Region.

**Why not the others:**
- A: That is the rule for Regional custom domains, not edge-optimized ones.
- B: ACM certificates are Regional resources.
- C: The Region of the users does not matter.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-edge-optimized-custom-domain-name.html

---

### Q43
**Answer:** A

**Why A:** IAM authorization lets callers sign requests with their existing IAM role credentials (SigV4), so there are no tokens to manage. A resource policy can grant the partner account's principals access across accounts.

**Why not the others:**
- B: Cognito user pools are for application end users, not service roles.
- C: API keys are not an authorization mechanism. They identify clients for usage plans.
- D: A shared secret must be stored, rotated and protected, which is weaker and more work than IAM.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/permissions.html

---

### Q44
**Answer:** C

**Why C:** A Cognito user pool handles sign-up, sign-in and federation with Google, and issues JWTs. API Gateway's Cognito user pool authorizer validates these tokens without any custom code.

**Why not the others:**
- A: IAM users are not for application end users, and embedding access keys in an app is insecure.
- B: A custom authorizer plus your own user store means writing and securing authentication code.
- D: API keys do not authenticate users.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-integrate-with-cognito.html

---

### Q45
**Answer:** B

**Why B:** A Lambda authorizer runs your logic: it can call the provider's introspection endpoint, map the user to permissions, and return an IAM policy. Result caching (by token, for a TTL) reduces latency and calls to the provider.

**Why not the others:**
- A: A Cognito authorizer validates tokens from a Cognito user pool, not opaque tokens from another provider.
- C: Clients are external users with OAuth tokens, not IAM principals.
- D: The provider does not call the API; the clients do, so filtering by the provider's IPs is meaningless.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-use-lambda-authorizer.html

---

### Q46
**Answer:** D

**Why D:** Usage plans define throttling (rate and burst) and quotas (requests per day, week or month) and are associated with API keys. Each developer gets a key in the plan for their tier.

**Why not the others:**
- A: Stage variables pass configuration to integrations. They do not throttle clients.
- B: Canary deployments shift a percentage of traffic to a new deployment.
- C: Caching authorizer results reduces authorizer calls. It does not enforce tiers.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html

---

### Q47
**Answer:** A

**Why A:** API Gateway REST API caching stores responses at the stage for a configurable TTL (default 300 seconds, up to 3,600). Repeated GETs are served from the cache without invoking Lambda. It is a configuration change only.

**Why not the others:**
- B: Provisioned concurrency removes cold starts but every request still invokes Lambda.
- C: DAX would speed up the database call but Lambda would still be invoked for every request.
- D: HTTP APIs do not support caching.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-caching.html

---

### Q48
**Answer:** C

**Why C:** API Gateway stops waiting for an integration after 29 seconds by default, and edge-optimized APIs cannot raise it. Long work should be asynchronous: accept the request, hand the job to SQS or Step Functions, return a job ID, and let the client poll or receive a notification.

**Why not the others:**
- A: The function can run for up to 15 minutes (30 minutes since Nov 2026), but API Gateway still returns 504 to the client after 29 seconds.
- B: Raising the integration timeout above 29 seconds is possible only for Regional and private REST APIs, and holding a client connection for minutes is fragile.
- D: Provisioned concurrency removes cold starts. It does not make a 2-6 minute job fit in 29 seconds.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-execution-service-limits-table.html

---

### Q49
**Answer:** B

**Why B:** HTTP APIs are cheaper and have lower latency than REST APIs, and they include a built-in JWT authorizer for OIDC/OAuth 2.0 providers. They lack API keys, usage plans and caching, which the team does not need.

**Why not the others:**
- A: REST APIs cost more per request, and a Lambda authorizer adds code and latency when a built-in JWT authorizer exists.
- C: EC2 targets require servers to manage.
- D: WebSocket APIs are for persistent two-way connections, not simple request/response JSON APIs.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html

---

### Q50
**Answer:** D

**Why D:** API Gateway WebSocket APIs keep persistent two-way connections. Lambda handles connect, disconnect and message routes, connection IDs are stored in DynamoDB, and the backend pushes updates with the @connections management API.

**Why not the others:**
- A: Polling every second is inefficient and not truly real time.
- B: Mobile push notifications are for mobile devices, not browsers sending orders back over the same channel.
- C: CloudFront caching does not push data to clients.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api.html

---

### Q51
**Answer:** C

**Why C:** Step Functions Standard workflows run steps in order with built-in Retry (count, backoff) and Catch (route to a compensation step that releases inventory). The functions contain only business logic, and the execution history shows each step.

**Why not the others:**
- A: Function chaining puts orchestration and error handling back into the code and is hard to trace.
- B: Queues decouple steps but do not provide ordered orchestration, conditional compensation or a single view of the process.
- D: EventBridge routes events but does not manage sequence, retries per step and compensation.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html

---

### Q52
**Answer:** D

**Why D:** Express workflows are built for high-volume, short-duration workflows (up to 5 minutes) and are charged by request count and duration instead of per state transition. At-least-once semantics are acceptable because the functions are idempotent.

**Why not the others:**
- A: Standard workflows charge per state transition and have lower start rates, which is expensive at 50,000 events per second.
- B: Distributed Map is for large parallel batch processing over a dataset, not per-event streaming.
- C: Activities with EC2 workers add servers to manage.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html

---

### Q53
**Answer:** A

**Why A:** The wait-for-task-token (callback) pattern pauses the Task state until an external system returns the token with SendTaskSuccess or SendTaskFailure. Standard workflows can wait up to a year, and you are not charged while waiting.

**Why not the others:**
- B: A fixed 5-day wait delays every decision until day 5 and still needs another lookup.
- C: Express workflows run for at most 5 minutes.
- D: Lambda's maximum timeout is 15 minutes (30 minutes for Event Functions since Nov 2026), far short of 5 days.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html

---

### Q54
**Answer:** B

**Why B:** A Distributed Map state reads items directly from S3 (object listing or a manifest), runs up to 10,000 parallel child executions, supports a tolerated failure threshold and writes results, including failures, to S3. This is managed large-scale parallel processing with minimal code.

**Why not the others:**
- A: A single function cannot process 3 million files within its timeout, and you would build tracking yourself.
- C: An inline Map has limited concurrency and Express workflows last at most 5 minutes.
- D: An EC2 script means managing servers, parallelism and failure tracking.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/state-map-distributed.html

---

### Q55
**Answer:** D

**Why D:** Cognito user pools are a managed user directory for customer-facing apps, with sign-up, email verification, social IdP federation (Apple, Facebook, Google), MFA and password reset, scaling to millions of users.

**Why not the others:**
- A: IAM Identity Center is for workforce access to AWS accounts and business applications, not consumer app users.
- B: IAM users are for managing access to AWS, not millions of app users.
- C: Managed Microsoft AD is an enterprise directory, not a consumer sign-up and social login service.

**Ref:** https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools.html

---

### Q56
**Answer:** C

**Why C:** An identity pool exchanges the user pool token for temporary, scoped AWS credentials. The IAM role policy uses the identity ID policy variable so each user can write only to their own prefix. No long-term keys are stored in the app.

**Why not the others:**
- A: Embedded long-term keys can be extracted and would allow every user to write anywhere in the bucket.
- B: Public write access is insecure.
- D: User pool tokens are JWTs for your app or API. AWS SDKs need AWS credentials, which come from an identity pool (or STS).

**Ref:** https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html

---

### Q57
**Answer:** B, D

**Why B and D:** The identity pool gives each signed-in user temporary credentials for the authenticated role. The dynamodb:LeadingKeys condition with the identity ID policy variable limits every request to items whose partition key equals that user's ID, which gives per-user row-level access.

**Why not the others:**
- A: IAM users do not scale to app users, and access keys embedded in an app are a security risk.
- C: Encryption keys protect data at rest. They do not restrict which items a caller can read.
- E: GSIs are for alternative query patterns. Thousands of per-user indexes are impossible (quota of 20 GSIs per table) and do not restrict access.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/specifying-conditions.html

---

### Q58
**Answer:** B

**Why B:** ALB listener rules support an authenticate-cognito action. The ALB redirects unauthenticated users to the user pool (which federates to the SAML IdP), then forwards authenticated requests with user claims in headers. No application code changes are needed.

**Why not the others:**
- A: ALBs do not support Lambda authorizers. That is an API Gateway feature.
- C: Adding API Gateway in front of an ALB for a web app adds cost and complexity. API Gateway also has a 10 MB payload limit and a 29-second default timeout.
- D: Identity pools give AWS credentials to app users, not sign-in for a web app.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/listener-authenticate-users.html

---

### Q59
**Answer:** C

**Why C:** Cognito identity pools support unauthenticated (guest) identities with their own IAM role. The guest role can be limited to a single action on the likes table, while signed-in users assume the authenticated role with broader permissions.

**Why not the others:**
- A: Embedded long-term keys can be extracted and abused.
- B: API keys do not grant AWS credentials to call DynamoDB directly.
- D: A shared account is insecure and does not separate guests from real users properly.

**Ref:** https://docs.aws.amazon.com/cognito/latest/developerguide/identity-pools.html

---

### Q60
**Answer:** A, C

**Why A and C:** Lambda memory is limited to 10,240 MB, so 16 GB is not possible. A 45-minute uninterrupted run exceeds the maximum timeout under both the long-standing 15-minute limit and the 30-minute limit for Event Functions introduced in Nov 2026.

**Why not the others:**
- B: Ephemeral storage (/tmp) can be configured up to 10,240 MB.
- D: Container images can be up to 10 GB.
- E: Environment variables can total 4 KB.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html

---

### Q61
**Answer:** B, E

**Why B and E:** SnapStart supports Python 3.12 and later, restoring from a snapshot of the initialised environment (with caching and restore charges for Python). Provisioned concurrency keeps pre-initialised environments ready. Both reduce cold-start latency. They cannot be used on the same function version, so the team would choose one.

**Why not the others:**
- A: Reserved concurrency guarantees and caps capacity but does not pre-initialise environments.
- C: Timeout affects how long a function may run, not startup time.
- D: VPC attachment does not reduce library import time.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html

---

### Q62
**Answer:** C, D

**Why C and D:** PITR's recovery period can be set from 1 to 35 days, so 14 days meets the per-second restore requirement. An AWS Backup plan with a monthly rule and 1-year retention handles the audit backups automatically.

**Why not the others:**
- A: DynamoDB Streams retention is fixed at 24 hours, and a stream is not a restore mechanism.
- B: TTL deletes data. It does not back it up.
- E: A global table replica copies accidental writes too, so it does not protect against them.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Point-in-time-recovery.html

---

### Q63
**Answer:** D

**Why D:** Secrets Manager encrypts secrets with KMS, rotates database credentials automatically with managed rotation, and lets the function fetch them at runtime (the Parameters and Secrets extension caches them). Nothing sensitive is stored in the function configuration.

**Why not the others:**
- A: Environment variables are already encrypted at rest, but the secret still lives in the function configuration and there is no rotation.
- B: A layer is part of the deployment package, so the secret is still stored with the code and not rotated.
- C: Hard-coded secrets are the problem being solved. Code signing verifies integrity, not secrecy.

**Ref:** https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieving-secrets_lambda.html

---

### Q64
**Answer:** A

**Why A:** Lambda's /tmp storage is configurable from 512 MB to 10,240 MB. Raising it above 6 GB lets the function hold the file.

**Why not the others:**
- B: Memory does not increase /tmp storage.
- C: Lambda cannot mount EBS volumes (it can mount EFS, which is more setup than needed here).
- D: Layers are read-only, are part of the deployment package (250 MB unzipped), and cannot hold per-invocation data.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-ephemeral-storage.html

---

### Q65
**Answer:** C

**Why C:** Container images can be up to 10 GB, so packaging the function as an image in Amazon ECR removes the 250 MB unzipped limit while staying on Lambda.

**Why not the others:**
- A: The 250 MB unzipped limit applies to the function and all its layers combined.
- B: Uploading through S3 raises the zipped upload size but the 250 MB unzipped limit still applies.
- D: SnapStart speeds up startup. It does not change package size limits.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/images-create.html

---

### Q66
**Answer:** B

**Why B:** A 6-10 minute, 4 GB job fits within Lambda's limits (memory up to 10,240 MB; timeout up to 900 seconds, raised to 1,800 seconds for Event Functions in Nov 2026). S3 invokes the function directly, it is pay-per-use, and there is no infrastructure to manage. A job that ran for hours would need Fargate or AWS Batch instead.

**Why not the others:**
- A: A continuously running instance costs money all day for a few jobs, and Spot interruptions could kill a 25-minute job.
- C: Lambda@Edge runs on CloudFront viewer and origin events with a timeout of seconds, not on S3 uploads.
- D: Express workflows last at most 5 minutes and do not run code themselves.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html

---

### Q67
**Answer:** A

**Why A:** If the visibility timeout is shorter than the time the function takes, the message becomes visible again while still being processed, and another invocation picks it up. AWS recommends a visibility timeout of at least six times the function timeout for SQS event sources.

**Why not the others:**
- B: Standard queues are at-least-once, which means occasional duplicates, not exactly twice. The timing change points to visibility timeout.
- C: Batch size does not cause messages to reappear. 10,000 is the maximum for standard queues but needs a batching window and does not fix this.
- D: Setting concurrency to 1 slows processing and does not stop messages from becoming visible again.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html

---

### Q68
**Answer:** D

**Why D:** EventBridge Scheduler supports millions of one-time schedules, each invoking a target such as Lambda at an exact time, and can delete schedules after they run. No polling is needed.

**Why not the others:**
- A: Scanning every minute is polling and consumes read capacity.
- B: SQS delay queues support a maximum delay of 15 minutes.
- C: An EC2 cron job adds servers to manage and still has to poll.

**Ref:** https://docs.aws.amazon.com/scheduler/latest/UserGuide/schedule-types.html

---

### Q69
**Answer:** C

**Why C:** Lambda destinations for asynchronous invocations can send records of successful or failed invocations, including the function's response, to SQS, SNS, Lambda, EventBridge or S3. An on-success destination to an event bus needs no publishing code.

**Why not the others:**
- A: A dead-letter queue captures only failed events.
- B: DynamoDB Streams is a feature of DynamoDB tables, not Lambda functions.
- D: Provisioned concurrency has no targets. It controls warm capacity.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html

---

### Q70
**Answer:** B

**Why B:** TransactWriteItems performs all its actions atomically (all or nothing). A condition expression on the sender's update (balance >= amount) cancels the whole transaction if funds are insufficient.

**Why not the others:**
- A: Two separate calls can leave one applied and the other failed.
- C: BatchWriteItem is not atomic; individual puts can fail, and it does not support condition expressions.
- D: Compensating after the fact allows temporary inconsistencies and negative balances.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html

---

### Q71
**Answer:** A

**Why A:** The Standard-IA table class lowers storage cost substantially in exchange for higher read/write request prices, with the same performance and availability. It suits tables where storage dominates cost.

**Why not the others:**
- B: Capacity mode affects throughput cost, not storage, which is the main cost here.
- C: Deleting records breaks the requirement to keep them available.
- D: DAX adds cost and helps only read latency.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.TableClasses.html

---

### Q72
**Answer:** A, B

**Why A and B:** Deploying the full stack (Regional API Gateway plus Lambda) in each Region with the same custom domain lets either Region serve traffic using its local global-table replica. Route 53 latency-based routing with health checks sends users to the closest healthy Region and fails over automatically.

**Why not the others:**
- C: A single-Region API is not active-active and fails with that Region.
- D: DAX clusters are Regional and cannot span Regions.
- E: Global tables are multi-active. Forcing a single writer Region would defeat active-active writes.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-latency.html

---

### Q73
**Answer:** D

**Why D:** Concurrency is roughly requests per second multiplied by average duration in seconds: 200 x 0.5 = 100 concurrent executions.

**Why not the others:**
- A: 20 would only handle 40 requests per second at 500 ms.
- B: 40 would only handle 80 requests per second at 500 ms.
- C: 400 assumes a 2-second duration.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html

---

### Q74
**Answer:** C

**Why C:** A Parallel state runs several branches at the same time and continues only when all branches complete, combining their outputs.

**Why not the others:**
- A: Choice selects one branch based on input.
- B: Map runs the same steps for each item in an array, not three different checks.
- D: Wait pauses for a time.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/state-parallel.html

---

### Q75
**Answer:** B

**Why B:** User pools are directories that authenticate users and issue ID, access and refresh tokens (JWTs). Identity pools exchange identities (user pool tokens, social, SAML, or guests) for temporary AWS credentials for IAM roles.

**Why not the others:**
- A: This reverses the two roles.
- C: Both are designed for application (customer) users. Workforce access to AWS uses IAM Identity Center.
- D: They serve different purposes and are often used together.

**Ref:** https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html

---

### Q76
**Answer:** A

**Why A:** A short redirect based on a CloudFront header is a typical CloudFront Functions use case. Viewer request functions can read geolocation headers, run in under a millisecond and cost about one sixth of Lambda@Edge.

**Why not the others:**
- B: Lambda@Edge costs more, and origin response runs only after a cache miss, so cached responses would not be redirected.
- C: Two distributions and DNS routing are far more complex for a simple path redirect.
- D: AWS WAF can block or allow by country, but it does not issue redirects to different paths.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-functions.html

---

### Q77
**Answer:** D

**Why D:** API Gateway throttling at the stage or method level limits the rate passed to the backend. Clients over the limit receive 429 Too Many Requests and can retry, while the order system stays within its capacity. It is configuration only.

**Why not the others:**
- A: More Lambda concurrency sends even more traffic to the fragile backend.
- B: POST requests that create orders cannot be cached.
- C: Endpoint type affects network path, not backend rate.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-request-throttling.html

---

### Q78
**Answer:** B, E

**Why B and E:** AWS WAF integrates with API Gateway REST API stages. Managed rule groups block SQL injection patterns, and rate-based rules block IP addresses that exceed a request threshold in a time window.

**Why not the others:**
- A: API Gateway endpoints do not support security groups.
- C: A private API would also block legitimate public users.
- D: API Gateway is not deployed in your subnets, so network ACLs do not apply.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-control-access-aws-waf.html

---

### Q79
**Answer:** A, D, E

**Why A, D and E:** Lambda, API Gateway and DynamoDB on-demand all charge per request (plus storage), scale automatically and need no capacity sizing, so idle cost is close to zero.

**Why not the others:**
- B: RDS Multi-AZ runs two instances continuously and must be sized.
- C: An Auto Scaling group with a minimum of one instance always runs at least one server.
- F: A node-based ElastiCache cluster runs and bills nodes all the time. (ElastiCache Serverless exists, but this option is node-based.)

**Ref:** https://aws.amazon.com/serverless/

---

### Q80
**Answer:** B, C

**Why B and C:** VPC-attached functions have no public IP, so internet access must go through a NAT gateway from private subnets. The database security group must allow the database port from the function's security group so the function can connect.

**Why not the others:**
- A: Public subnets do not give a Lambda function internet access because its network interfaces have no public IP.
- D: You cannot assign public IPs to Lambda functions.
- E: Gateway endpoints are for S3 and DynamoDB only, not public websites.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc-internet.html

---

### Q81
**Answer:** C, E

**Why C and E:** User pools provide sign-up and sign-in features including MFA, and they federate with social, SAML and OIDC identity providers.

**Why not the others:**
- A: Temporary AWS credentials come from identity pools.
- B: S3 default encryption is an S3 feature unrelated to Cognito.
- D: Cognito maps users to existing IAM roles through identity pools. It does not create a role per user.

**Ref:** https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools.html

---

### Q82
**Answer:** A, D

**Why A and D:** DAX is designed for read-heavy workloads that need microsecond response times for eventually consistent reads, and for bursty reads of hot items that would otherwise throttle partitions.

**Why not the others:**
- B: DAX writes go through to DynamoDB, so write-heavy workloads gain nothing.
- C: Strongly consistent reads are passed through to DynamoDB and are not served from the cache.
- E: A full-table scan reads each item once, so caching gives little benefit. Export to S3 is better for analytics.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html

---

### Q83
**Answer:** B

**Why B:** RDS Proxy pools connections to absorb surges. The proxy reads database credentials from Secrets Manager, and clients can authenticate to the proxy with IAM database authentication, so functions need only IAM permissions (rds-db:connect) and no stored password.

**Why not the others:**
- A: The password would still be retrieved and used by every function. SSE-S3 does not add IAM-controlled DB access or pooling.
- C: A Multi-AZ standby is not readable and does not accept connections.
- D: Making the database public increases exposure and still uses passwords.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html

---

### Q84
**Answer:** C

**Why C:** Standard workflows run for up to one year, use exactly-once execution of each step, and keep a full visual execution history (retrievable for 90 days after completion) in the console.

**Why not the others:**
- A: Express workflows last at most 5 minutes, and asynchronous Express is at-least-once.
- B: Synchronous Express is at-most-once but still limited to 5 minutes.
- D: Express workflows rely on CloudWatch Logs for history. Disabling logs removes it, and the 5-minute limit still applies.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html

---
