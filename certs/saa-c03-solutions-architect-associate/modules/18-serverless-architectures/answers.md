# Answers: Serverless Architectures

SAA-C03 · Module 18 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** A

**Why A:** Cognito user pools provide managed sign-up and sign-in, API Gateway exposes the HTTPS REST API and validates user pool tokens with a Cognito authorizer, Lambda runs the logic, and DynamoDB scales automatically. Every component is serverless.

**Why not the others:**
- B: IAM users are not for app end users, and EC2 and RDS require server management.
- C: An identity pool alone does not authenticate users, and a static S3 website cannot run API logic.
- D: IAM Identity Center is for workforce access, and ECS on EC2 and provisioned Aurora need capacity management.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-integrate-with-cognito.html

---

### Q2
**Answer:** C

**Why C:** An identity pool exchanges the user pool token for temporary credentials. The role policy uses the identity ID policy variable so each user can only access their own prefix. Traffic goes straight to S3, not through the API.

**Why not the others:**
- A: An IAM user's long-term keys in the app could be extracted and would expose every bucket. Per-user buckets also hit bucket quotas.
- B: Public objects are readable by anyone who finds or guesses the names.
- D: S3 does not accept Cognito JWTs. Requests must be signed with AWS credentials.

**Ref:** https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html

---

### Q3
**Answer:** B

**Why B:** DAX is an in-memory cache for DynamoDB with microsecond reads. It is API-compatible, so the functions only switch to the DAX client, and it offloads repeated reads from the table.

**Why not the others:**
- A: ElastiCache needs caching logic in the application (lazy loading, invalidation), which changes the data access code.
- C: Maintaining a second table adds complexity and does not give microsecond latency.
- D: Lambda memory does not affect DynamoDB read latency.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html

---

### Q4
**Answer:** D

**Why D:** API Gateway stage caching stores responses for a TTL (up to 3,600 seconds), keyed by the parameters you choose. Repeated GETs for the same country are returned from the cache without invoking Lambda.

**Why not the others:**
- A: Provisioned concurrency reduces cold starts but every request still invokes Lambda.
- B: DAX speeds up DynamoDB reads but Lambda is still invoked for each request.
- C: HTTP APIs do not support caching.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-caching.html

---

### Q5
**Answer:** B, E

**Why B and E:** The API Gateway cache answers repeated requests before Lambda is invoked, and DAX answers repeated item reads before they reach DynamoDB. Together they cut both Lambda invocations and table reads.

**Why not the others:**
- A: Reserved concurrency caps or guarantees capacity but does not reduce the number of invocations.
- C: Capacity mode changes billing, not the number of reads.
- D: Streams record writes and do not serve reads.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-caching.html

---

### Q6
**Answer:** A

**Why A:** CloudFront caches the site at edge locations worldwide. Origin access control signs requests to S3, and the bucket policy allows only that distribution, so the bucket stays private with Block Public Access on.

**Why not the others:**
- B: A public bucket breaks the requirement, and there is no global caching.
- C: Replicating to every Region adds cost and still needs public access or routing logic.
- D: ALBs cannot use S3 buckets as targets.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html

---

### Q7
**Answer:** D

**Why D:** OAC makes CloudFront sign requests as the cloudfront.amazonaws.com service principal. The bucket policy must allow that principal, scoped by AWS:SourceArn to the distribution. This works with Block Public Access because it is not public access.

**Why not the others:**
- A: Disabling Block Public Access is unnecessary and weakens security.
- B: OAC works with the S3 REST endpoint. Website endpoints are treated as custom origins and do not support OAC.
- C: OAI is the legacy mechanism. Using both is not required, and OAC alone works once the policy is in place.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html

---

### Q8
**Answer:** C

**Why C:** Global tables replicate data to every replica Region, and each replica accepts local reads and writes. Deploying the API and Lambda in those Regions puts the full stack close to users.

**Why not the others:**
- A: DAX clusters work only with tables in their own Region and do not serve writes locally.
- B: Edge-optimized endpoints improve connection setup, but every request still runs in us-east-1.
- D: DynamoDB has no read replicas. Global tables are the multi-Region feature.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html

---

### Q9
**Answer:** B

**Why B:** Streams capture the insert, Lambda is invoked asynchronously from the stream, and SES sends the email. The sign-up API returns as soon as the record is written.

**Why not the others:**
- A: A polling EC2 instance and SMTP server are not serverless and add delay.
- C: Sending synchronously adds latency to sign-up and couples it to email delivery.
- D: Mobile push notifications are not email.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Lambda.Tutorial.html

---

### Q10
**Answer:** A

**Why A:** Lambda calls SES using the credentials of its execution role. The role needs permission for ses:SendEmail or ses:SendRawEmail on the verified identity.

**Why not the others:**
- B: The stream already invokes the function successfully. SES needs permission from the caller's role, not from the stream.
- C: The error is AccessDenied, not a network timeout. Functions outside a VPC can already reach SES.
- D: Concurrency does not affect authorization.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html

---

### Q11
**Answer:** D

**Why D:** An S3 object-created event invokes Lambda as soon as each photo is uploaded. The function writes thumbnails to a separate bucket, which avoids recursive triggers. It scales automatically and costs nothing when idle.

**Why not the others:**
- A: An hourly batch is not event-driven and delays thumbnails.
- B: Rekognition moderates content but does not generate thumbnails.
- C: Polling instances are not serverless.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/with-s3-example.html

---

### Q12
**Answer:** C

**Why C:** Writing the output into the bucket and prefix that triggers the function creates a recursive loop. Use a separate output bucket, or restrict the trigger with a prefix or suffix filter that the output does not match. Lambda can also detect and stop some recursive loops, but the design should avoid them.

**Why not the others:**
- A: Memory does not stop the loop.
- B: Versioning does not prevent new events, and S3 does not deliver every event exactly twice.
- D: More concurrency makes the loop more expensive.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/with-s3-example.html

---

### Q13
**Answer:** B

**Why B:** S3 Transfer Acceleration routes uploads through the nearest CloudFront edge location and then over the AWS backbone to the bucket. It speeds up long-distance transfers of large files, and only the endpoint changes.

**Why not the others:**
- A: Regional buckets with replication add complexity and application changes.
- C: Lambda memory does not affect upload speed into S3.
- D: Direct Connect for individual photographers is impractical and costly.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html

---

### Q14
**Answer:** A

**Why A:** SNS fan-out to SQS queues gives each consumer its own durable queue and retry behaviour, so one failing process does not block the others. (S3 to EventBridge with one rule per consumer is another option.)

**Why not the others:**
- B: S3 rejects event notification configurations that overlap on the same event type and prefix, so this cannot be configured.
- C: A single function couples the three processes, so one failure affects all of them.
- D: With one queue, each message is processed by only one consumer, not all three.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/welcome.html

---

### Q15
**Answer:** D

**Why D:** The update files are static, so CloudFront can cache them at edge locations. Most requests are served from the edge, the instances do far less work, and CloudFront data transfer is cheaper than serving from EC2. The application does not change.

**Why not the others:**
- A: EBS per instance means copying files everywhere, and it does not reduce request load or data transfer.
- B: FSx for Lustre is for HPC throughput and does not reduce network delivery cost.
- C: Larger instances raise cost.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html

---

### Q16
**Answer:** A, D

**Why A and D:** Cached files are served from edge locations near users (lower latency), so far fewer requests reach the origin and the Auto Scaling group needs fewer instances.

**Why not the others:**
- B: CloudFront does not change EFS throughput settings.
- C: No application changes are needed; CloudFront sits in front of the existing endpoint.
- E: CloudFront Functions manipulate requests and responses. They cannot store or serve large files.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html

---

### Q17
**Answer:** C

**Why C:** Publishing to SQS decouples the services. The order service succeeds as soon as the message is queued, and the inventory service processes messages at its own pace, with retries and buffering.

**Why not the others:**
- A: A longer timeout ties up resources and still fails if the inventory service is down.
- B: A shared load balancer does not remove the synchronous dependency.
- D: Merging services gives up the benefits of microservices and does not address the slow component.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html

---

### Q18
**Answer:** B

**Why B:** Microservices can each choose the architecture that fits their needs. Route 53 records (for example service1.example.com) point to each service's load balancer or API.

**Why not the others:**
- A: There is no such requirement; heterogeneity is a key benefit of microservices.
- C: Services can communicate synchronously (API Gateway, ALB) or asynchronously (SQS, SNS, Kinesis).
- D: Separate accounts are optional and not required.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/microservices-on-aws/microservices-on-aws.html

---

### Q19
**Answer:** A

**Why A:** One distribution can have several origins with path-based cache behaviors. Static content comes from S3 through OAC, and /api/* goes to API Gateway. Both share one domain (no CORS), edge TLS and a single WAF web ACL.

**Why not the others:**
- B: An alternate domain name can be associated with only one distribution.
- C: Weighted routing sends random requests to either target, which breaks the app.
- D: Proxying all static files through API Gateway costs more and loses CloudFront's edge caching.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html

---

### Q20
**Answer:** D

**Why D:** Aurora Global Database supports full SQL, replicates to secondary Regions with typically under a second of lag for low-latency local reads, and can promote a secondary Region for disaster recovery. Writes go to the primary Region, which is acceptable here.

**Why not the others:**
- A: DynamoDB does not support SQL joins.
- B: Multi-AZ protects within one Region and does not give low-latency reads on other continents.
- C: DynamoDB does not support joins, and DAX is a Regional cache.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html

---

### Q21
**Answer:** B, C

**Why B and C:** AWS WAF managed rule groups block malicious payloads and rate-based rules block aggressive IPs. Stage throttling caps the overall request rate so the backend is protected. Readers stay anonymous.

**Why not the others:**
- A: Requiring sign-in breaks the requirement for anonymous readers.
- D: Public REST APIs do not run in your VPC, and security groups cannot be attached to them.
- E: Disabling HTTPS is insecure, and API Gateway only serves HTTPS.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-control-access-aws-waf.html

---

### Q22
**Answer:** C

**Why C:** API Gateway has a 10 MB payload limit and Lambda a 6 MB synchronous payload limit. Returning a presigned URL lets the app upload directly to S3 (with multipart upload for large files), bypassing both limits.

**Why not the others:**
- A: Memory does not change the payload limits.
- B: The 10 MB payload size is a hard limit.
- D: WebSocket messages are limited to 128 KB (32 KB frames), so they are not suitable for 2 GB uploads.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/PresignedUrlUploadObject.html

---

### Q23
**Answer:** B

**Why B:** Cognito provides user authentication and temporary credentials. With a public API and no user accounts, it is not needed. Protect the API with throttling, caching and WAF instead.

**Why not the others:**
- A: API Gateway exposes the REST API.
- C: Lambda runs the API logic.
- D: DynamoDB stores the articles.

**Ref:** https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html

---

### Q24
**Answer:** D

**Why D:** Putting SQS between S3 and Lambda buffers bursts. The event source mapping controls batch size and maximum concurrency, and a dead-letter queue with a redrive policy keeps messages that repeatedly fail.

**Why not the others:**
- A: Versioning keeps object versions and does not retry events.
- B: A longer timeout (whether the old 15-minute or the current 30-minute maximum) does not reduce throttling or add batching.
- C: Lambda@Edge runs on CloudFront events, not S3 events.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-scaling.html

---

### Q25
**Answer:** C

**Why C:** CloudFront requires its certificate in us-east-1. A Regional API Gateway custom domain uses a certificate in the API's own Region, here eu-central-1.

**Why not the others:**
- A: CloudFront cannot use a certificate from eu-central-1.
- B: A Regional API in eu-central-1 cannot use a us-east-1 certificate.
- D: This swaps the two rules.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-regional-api-custom-domain-create.html

---

### Q26
**Answer:** A

**Why A:** HTTP APIs have no built-in cache. A CloudFront distribution in front of the API can cache GET responses at edge locations for 60 seconds, with the cache key including the query strings that vary the response.

**Why not the others:**
- B: Stage caching is available only for REST APIs.
- C: DAX caches DynamoDB, not API responses, and does not attach to an API.
- D: Provisioned concurrency does not cache responses.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html

---

### Q27
**Answer:** D

**Why D:** API Gateway can generate client SDKs (for example JavaScript, Java, iOS, Android) from an API's definition, and APIs can be exported as OpenAPI. Client teams use generated SDKs instead of hand-written HTTP code.

**Why not the others:**
- A: Usage plans meter and throttle clients.
- B: Canary deployments shift traffic between deployments.
- C: Mutual TLS authenticates clients with certificates.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-generate-sdk.html

---

### Q28
**Answer:** C

**Why C:** Stages let one API definition be deployed as dev, test and prod. Stage variables can be referenced in the Lambda integration ARN, so each stage calls its own function alias.

**Why not the others:**
- A: Hand-built copies drift apart and duplicate work.
- B: Changing a single stage's integration does not give parallel environments.
- D: DNS weighting does not create separate environments.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/stage-variables.html

---

### Q29
**Answer:** B

**Why B:** CloudFront signed cookies grant access to many files (for example, every segment under a premium path) without changing each URL. The backend sets them after sign-in, and OAC keeps the bucket private.

**Why not the others:**
- A: Public objects can be shared and downloaded by anyone.
- C: S3 presigned URLs bypass CloudFront, and generating one per segment is heavy for the client.
- D: CloudFront has no Cognito authorizer. Authorizers are an API Gateway feature.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-cookies.html

---

### Q30
**Answer:** A, C, E

**Why A, C and E:** CloudFront with OAC caches static pages globally while the bucket stays private. A global table gives low-latency reads and writes in several Regions. Streams invoking Lambda with SES sends welcome emails without servers.

**Why not the others:**
- B: A public bucket without a CDN breaks the private-bucket and global-caching requirements.
- D: Read replicas are read-only, so they cannot accept writes.
- F: A mail server on EC2 is not serverless and polling adds delay.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html

---

### Q31
**Answer:** A

**Why A:** Cache behaviors let each path pattern have its own cache and origin request policies. /downloads/* gets long TTLs, and /account/* uses CachingDisabled with an origin request policy that forwards the cookies and headers the app needs.

**Why not the others:**
- B: A TTL of 0 everywhere would stop caching the downloads, which is the whole point.
- C: One alternate domain name can belong to only one distribution.
- D: CloudFront Functions cannot purge the cache. Invalidations are a separate API and are not per request.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html

---

### Q32
**Answer:** C

**Why C:** Event source mappings support filter criteria. Filtering on eventName = INSERT means only new users invoke the function, with no change to the function code and no charge for filtered events.

**Why not the others:**
- A: Moving email sending into the API adds latency and coupling.
- B: KEYS_ONLY changes what each record contains, not which events are delivered.
- D: TTL deletes items. It does not filter stream events.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html

---

### Q33
**Answer:** D

**Why D:** The static page posts to an API Gateway endpoint, and a Lambda function sends the message through SES. All components are serverless and cost almost nothing at low volume.

**Why not the others:**
- A: An EC2 instance is a server to manage.
- B: Form posts do not create S3 objects unless you build an upload flow, and S3 events alone do not send email.
- C: CloudFront Functions cannot use the AWS SDK or call SES. Originally they had no network access; since 2026 they can call only an origin on the same distribution.

**Ref:** https://docs.aws.amazon.com/ses/latest/dg/send-email.html

---

### Q34
**Answer:** B, D

**Why B and D:** An SQS queue between S3 and Lambda absorbs bursts and lets Lambda process at a controlled rate. A dead-letter queue with a redrive policy stores messages that fail repeatedly so they can be reprocessed later.

**Why not the others:**
- A: Object Lock prevents deletion of objects. It does not handle processing failures.
- C: A longer timeout (15 minutes, or 30 minutes since Nov 2026) does not buffer bursts or keep failed events.
- E: Transfer Acceleration speeds up uploads, not processing.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html

---

### Q35
**Answer:** B

**Why B:** Edge-optimized endpoints route clients through the nearest CloudFront point of presence and then over the AWS network to the API's Region, which lowers connection latency for distributed clients. It is a configuration choice with no extra Regions.

**Why not the others:**
- A: Private endpoints are reachable only from VPCs.
- C: Global tables replicate data but do not change how clients reach the API.
- D: Multi-Region deployment is more effort and the requirement rules out extra Regions.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-endpoint-types.html

---

### Q36
**Answer:** A

**Why A:** Adding an ap-southeast-1 replica turns the table into a global table that accepts local reads and writes. Deploying the API and Lambda functions in that Region lets the Asia stack keep running if us-east-1 fails.

**Why not the others:**
- B: DAX is Regional, cannot cache a table in another Region, and does not accept local writes.
- C: An edge-optimized API still runs entirely in us-east-1, so it fails with that Region.
- D: Daily exports are not a live database and cannot serve writes.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html

---
