# Questions: Serverless Architectures

SAA-C03 · Module 18 · 36 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.1 · **Difficulty:** easy

A company is building a to-do list mobile app. It needs an HTTPS REST API, no servers to manage, a database that scales automatically, and managed user sign-up and sign-in. Which architecture meets these requirements?

- A. Amazon Cognito user pool for sign-in, Amazon API Gateway with a Cognito authorizer, AWS Lambda, and Amazon DynamoDB.
- B. IAM users for each app user, an Application Load Balancer, Amazon EC2, and Amazon RDS.
- C. Amazon Cognito identity pool, Amazon CloudFront, Amazon S3 static website, and Amazon ElastiCache.
- D. AWS IAM Identity Center, Network Load Balancer, Amazon ECS on EC2, and Amazon Aurora.

---

### Q2
**Task:** 1.2 · **Difficulty:** medium

In the same mobile app, each user must be able to upload and download attachments directly to and from Amazon S3, without the traffic going through the API, and must never see other users' files. Users already sign in with a Cognito user pool. Which solution meets these requirements MOST securely?

- A. Create one S3 bucket per user and give the app an IAM user with access to all buckets.
- B. Make the bucket readable by everyone and use random object names.
- C. Use a Cognito identity pool to obtain temporary credentials for an IAM role whose policy limits S3 access to the prefix ${cognito-identity.amazonaws.com:sub}/*.
- D. Send the user pool ID token in the Authorization header of S3 requests.

---

### Q3
**Task:** 3.3 · **Difficulty:** medium

Users of the to-do app read their lists far more often than they change them. DynamoDB read throughput is growing quickly, and the team wants microsecond read latency without changing how the application queries the table. Which solution should be added?

- A. Amazon ElastiCache for Redis OSS with a lazy-loading pattern in Lambda.
- B. DynamoDB Accelerator (DAX) between the Lambda functions and DynamoDB.
- C. DynamoDB Streams with a second read-only table.
- D. A larger Lambda memory setting.

---

### Q4
**Task:** 3.4 · **Difficulty:** medium

A REST API on Amazon API Gateway returns a list of public holidays per country. The data changes once a year, and millions of identical GET requests invoke the backing Lambda function every day. How can the company reduce Lambda invocations and latency with the LEAST effort?

- A. Configure provisioned concurrency on the Lambda function.
- B. Move the data to DynamoDB and add DAX.
- C. Convert the API to an HTTP API.
- D. Enable caching on the API Gateway stage with a long TTL, with the country parameter included in the cache key.

---

### Q5
**Task:** 3.4 · **Difficulty:** hard

A read-heavy serverless app uses API Gateway (REST), Lambda and DynamoDB. The team wants to reduce both the number of Lambda invocations and the read load on DynamoDB for repeated reads. Which combination of steps meets these requirements? (Choose two.)

- A. Configure reserved concurrency on the Lambda functions.
- B. Enable API Gateway stage caching for the GET methods.
- C. Switch the DynamoDB table to provisioned capacity mode.
- D. Enable DynamoDB Streams.
- E. Add a DAX cluster and use the DAX client in the Lambda functions.

---

### Q6
**Task:** 1.2 · **Difficulty:** easy

A company hosts a static marketing website (HTML, CSS, JavaScript, images) in an S3 bucket. It must load quickly for users worldwide, and the bucket must not be publicly accessible. Which solution meets these requirements?

- A. Serve the site through an Amazon CloudFront distribution with origin access control (OAC) and a bucket policy that allows only that distribution.
- B. Enable S3 static website hosting and make the bucket public.
- C. Use S3 Cross-Region Replication to copy the bucket to every Region.
- D. Put an Application Load Balancer in front of the bucket.

---

### Q7
**Task:** 1.2 · **Difficulty:** medium

A solutions architect configured a CloudFront distribution with origin access control (OAC) for a private S3 bucket, but viewers get 403 Access Denied. Block Public Access is enabled on the bucket, as required. What is missing?

- A. Disable Block Public Access on the bucket.
- B. Enable S3 static website hosting on the bucket.
- C. Add an origin access identity (OAI) in addition to OAC.
- D. A bucket policy that allows s3:GetObject for the cloudfront.amazonaws.com service principal, with a condition that AWS:SourceArn equals the distribution's ARN.

---

### Q8
**Task:** 3.4 · **Difficulty:** medium

A blogging platform's dynamic API and DynamoDB table run in us-east-1. Readers in Europe and Asia complain about slow page loads for dynamic content, and authors in all Regions publish posts. The company wants low-latency reads and writes in each Region with minimal operational effort. Which solution meets these requirements?

- A. Add DAX clusters in Europe and Asia that point to the us-east-1 table.
- B. Use an edge-optimized API in us-east-1.
- C. Convert the table to a DynamoDB global table with replicas in Europe and Asia, and deploy the API and Lambda functions in those Regions.
- D. Create DynamoDB read replicas in Europe and Asia.

---

### Q9
**Task:** 2.1 · **Difficulty:** easy

When a new subscriber is written to a DynamoDB table, the company wants to send them a welcome email. The sign-up API must stay fast, and the solution must be serverless. Which solution meets these requirements?

- A. An EC2 instance that queries the table every 5 minutes and sends emails through an SMTP server.
- B. DynamoDB Streams invoking a Lambda function that sends the email with Amazon SES.
- C. API Gateway sending the email synchronously before inserting the record.
- D. Amazon SNS mobile push to the user's device.

---

### Q10
**Task:** 1.2 · **Difficulty:** medium

A Lambda function triggered by DynamoDB Streams calls Amazon SES to send welcome emails, but every invocation fails with an AccessDenied error from SES. The SES identity is verified. What should the solutions architect do?

- A. Add a policy that allows ses:SendEmail (or ses:SendRawEmail) on the SES identity to the Lambda function's execution role.
- B. Add a resource-based policy to the DynamoDB stream that allows SES.
- C. Move the function into a VPC with a NAT gateway.
- D. Increase the function's reserved concurrency.

---

### Q11
**Task:** 2.1 · **Difficulty:** easy

Bloggers upload photos to an S3 bucket. Each photo needs a thumbnail generated automatically and stored for the website. The company wants an event-driven, serverless solution. Which solution meets these requirements?

- A. A scheduled AWS Batch job that processes all photos each hour.
- B. Amazon Rekognition image moderation on each upload.
- C. An EC2 Auto Scaling group that polls the bucket.
- D. An S3 event notification for object creation that invokes a Lambda function that writes the thumbnail to a separate bucket.

---

### Q12
**Task:** 2.1 · **Difficulty:** medium

A Lambda function triggered by s3:ObjectCreated:* events on a bucket resizes the image and writes the thumbnail back to the same bucket. After deployment, Lambda invocations and costs grow uncontrollably. What is the cause and the BEST fix?

- A. The function has too little memory. Increase it to 10 GB.
- B. S3 delivers each event twice. Enable S3 Versioning.
- C. Each thumbnail write triggers the function again, creating a loop. Write thumbnails to a separate bucket (or use a prefix filter so only the upload prefix triggers the function).
- D. The function lacks reserved concurrency. Set it to 1,000.

---

### Q13
**Task:** 3.4 · **Difficulty:** medium

Photographers around the world upload large RAW image files (200-500 MB) to a single S3 bucket in us-east-1. Uploads from Asia and Australia are slow. Which solution improves upload speed with the LEAST change?

- A. Create buckets in each Region and use Cross-Region Replication.
- B. Enable S3 Transfer Acceleration on the bucket and use the accelerate endpoint.
- C. Increase the Lambda memory of the thumbnail function.
- D. Use AWS Direct Connect from each photographer's location.

---

### Q14
**Task:** 2.1 · **Difficulty:** medium

When a video is uploaded to S3, three independent processes must run: thumbnail generation, malware scanning, and metadata indexing. Each process must be able to fail and retry without affecting the others. Which design meets these requirements?

- A. Send the S3 event to an Amazon SNS topic that fans out to three SQS queues, each consumed by its own Lambda function.
- B. Configure three S3 event notifications with the same event type and prefix, each to a different Lambda function.
- C. Invoke one Lambda function that runs all three processes in sequence.
- D. Use a single SQS queue with three Lambda functions polling it.

---

### Q15
**Task:** 4.2 · **Difficulty:** medium

A company distributes software update files (static, never changing once published) from EC2 instances in an Auto Scaling group across three Availability Zones, reading from Amazon EFS. On release days the instances scale out heavily and data transfer costs spike. The company wants to reduce cost and CPU load without changing the application. Which solution meets these requirements?

- A. Move the files to Amazon EBS gp3 volumes on each instance.
- B. Replace EFS with Amazon FSx for Lustre.
- C. Use larger instances in the Auto Scaling group.
- D. Put an Amazon CloudFront distribution in front of the existing load balancer to cache the update files at edge locations.

---

### Q16
**Task:** 3.4 · **Difficulty:** medium

A company serves static software update files from EC2 instances in an Auto Scaling group and adds an Amazon CloudFront distribution in front of its load balancer, without changing the application. Which benefits does CloudFront provide? (Choose two.)

- A. Fewer requests reach the EC2 instances, so the Auto Scaling group scales out less.
- B. EFS throughput is automatically increased.
- C. The application must be rewritten to use the CloudFront API.
- D. Files are cached at edge locations close to users, which reduces latency.
- E. EC2 instances can be replaced by CloudFront Functions to serve the files.

---

### Q17
**Task:** 2.1 · **Difficulty:** medium

An order microservice calls an inventory microservice synchronously through a REST API. When the inventory service is slow, orders fail and the order service times out. Orders do not need an immediate inventory response. Which change MOST improves resilience?

- A. Increase the order service's HTTP timeout to 5 minutes.
- B. Put both services behind the same Application Load Balancer.
- C. Have the order service publish an order message to an Amazon SQS queue that the inventory service consumes asynchronously.
- D. Merge the two services into one monolith.

---

### Q18
**Task:** 2.1 · **Difficulty:** easy

A company is splitting a monolith into microservices. One team wants containers with a load balancer, another wants Lambda functions, and a third wants EC2 with a relational database. Clients must reach each service at its own DNS name. Which statement about this design is correct?

- A. All microservices must use the same compute platform.
- B. Each microservice can use the stack that fits it best (for example ALB + ECS, API Gateway + Lambda, ALB + EC2 + RDS), and Route 53 records can expose each one at its own name.
- C. Microservices must communicate only through Amazon SQS.
- D. Each microservice requires its own AWS account.

---

### Q19
**Task:** 3.4 · **Difficulty:** hard

A single-page application is hosted on S3 and calls a REST API on API Gateway (Regional). The company wants both to be served from https://www.example.com so the browser makes same-origin calls without CORS, with edge caching for static assets and AWS WAF in front of both. Which solution meets these requirements?

- A. One CloudFront distribution with two origins: S3 (with OAC) as the default behavior and the API Gateway endpoint for the /api/* path pattern behavior, with a WAF web ACL on the distribution.
- B. Two CloudFront distributions, one for S3 and one for API Gateway, both using www.example.com.
- C. Route 53 weighted routing between the S3 website endpoint and API Gateway.
- D. An edge-optimized API with an S3 proxy integration for all static files.

---

### Q20
**Task:** 3.3 · **Difficulty:** medium

A blog platform needs complex SQL queries with joins, and writes from all Regions can go to a single primary Region. Readers in three continents need low-latency reads, and the company needs fast cross-Region disaster recovery. Which database solution fits best?

- A. DynamoDB global tables.
- B. Amazon RDS Multi-AZ in one Region.
- C. DynamoDB with DAX in each Region.
- D. Amazon Aurora Global Database with secondary Regions on each continent.

---

### Q21
**Task:** 1.2 · **Difficulty:** medium

A public, unauthenticated blog API on API Gateway (REST) serves posts to anonymous readers. Bots are scraping it aggressively and occasionally sending malicious payloads. Which steps should the company take? (Choose two.)

- A. Add a Cognito user pool authorizer so that only signed-in users can read posts.
- B. Associate an AWS WAF web ACL with the API stage, using managed rule groups and a rate-based rule.
- C. Configure API Gateway stage throttling limits.
- D. Move the API into a VPC and use security groups.
- E. Disable HTTPS to reduce CPU load.

---

### Q22
**Task:** 3.4 · **Difficulty:** medium

A mobile app uploads videos of up to 2 GB by sending them to an API Gateway endpoint that invokes a Lambda function, which writes them to S3. Uploads larger than a few megabytes fail. Which solution fixes this with the LEAST effort?

- A. Increase the Lambda function's memory to 10 GB.
- B. Increase the API Gateway payload limit through a quota request.
- C. Have the API return an S3 presigned URL (or presigned multipart URLs) so the app uploads directly to S3.
- D. Switch the API to a WebSocket API.

---

### Q23
**Task:** 1.2 · **Difficulty:** easy

A public news website lets anyone read articles through a serverless REST API (API Gateway, Lambda, DynamoDB). There are no user accounts. Which component of the typical serverless mobile app architecture is NOT required here?

- A. Amazon API Gateway
- B. Amazon Cognito
- C. AWS Lambda
- D. Amazon DynamoDB

---

### Q24
**Task:** 2.1 · **Difficulty:** medium

A thumbnail Lambda function is triggered directly by S3 events. During bulk uploads of 100,000 images, some invocations are throttled and the team wants better control over concurrency, batching and failed-message handling. Which design meets these requirements?

- A. Enable S3 Versioning so failed events are retried.
- B. Increase the Lambda timeout to its maximum value.
- C. Replace Lambda with Lambda@Edge.
- D. Send S3 events to an SQS queue, configure the queue as a Lambda event source with batch size and maximum concurrency settings, and attach a dead-letter queue with a redrive policy.

---

### Q25
**Task:** 1.2 · **Difficulty:** medium

A company serves its static website through CloudFront at https://www.example.com and its Regional REST API in eu-central-1 at https://api.example.com. Where must the ACM certificates be created?

- A. Both certificates in eu-central-1.
- B. Both certificates in us-east-1.
- C. The CloudFront certificate in us-east-1 and the Regional API certificate in eu-central-1.
- D. The CloudFront certificate in eu-central-1 and the API certificate in us-east-1.

---

### Q26
**Task:** 3.4 · **Difficulty:** hard

A team built its API on API Gateway HTTP APIs to reduce cost. It now wants to cache popular GET responses close to global users for 60 seconds. Which solution meets these requirements?

- A. Put an Amazon CloudFront distribution in front of the HTTP API with a cache policy that sets a 60-second TTL and includes the required query strings in the cache key.
- B. Enable stage caching on the HTTP API.
- C. Add DAX to the HTTP API.
- D. Use Lambda provisioned concurrency.

---

### Q27
**Task:** 2.1 · **Difficulty:** medium

A company runs many microservices behind API Gateway. Client teams complain that writing and maintaining HTTP client code for each service is slow. Which API Gateway capability helps MOST?

- A. Usage plans
- B. Canary deployments
- C. Mutual TLS
- D. Generating client SDKs from the API's OpenAPI (Swagger) definition

---

### Q28
**Task:** 2.1 · **Difficulty:** medium

A microservices team needs identical dev, test and prod environments for each serverless API, with each environment calling a different Lambda function alias. They want to avoid duplicating API definitions. Which solution meets these requirements?

- A. Create a separate API Gateway API by hand for each environment.
- B. Use one API with a single stage and change the integration before each release.
- C. Use API Gateway stages (dev, test, prod) with stage variables that select the Lambda alias for each stage.
- D. Use Route 53 weighted records to switch environments.

---

### Q29
**Task:** 1.2 · **Difficulty:** hard

A learning platform serves premium videos from a private S3 bucket through CloudFront with OAC. Only signed-in subscribers may watch, and each video is made of hundreds of segment files. Which solution restricts access with the LEAST effort for the client?

- A. Make the bucket public and hide the URLs.
- B. After the user signs in, the backend issues CloudFront signed cookies that grant access to the premium path.
- C. Generate an S3 presigned URL for each segment file.
- D. Add a Cognito user pool authorizer to the CloudFront distribution.

---

### Q30
**Task:** 2.1 · **Difficulty:** hard

A company is designing a globally scaled, mostly-read blog. Static pages must be cached worldwide from a private bucket, dynamic data must be readable and writable with low latency in several Regions, and new subscribers must automatically receive a welcome email. Which combination of components meets these requirements? (Choose three.)

- A. Amazon CloudFront with an S3 origin using origin access control.
- B. A public S3 bucket with static website hosting and no CDN.
- C. A DynamoDB global table with replicas in the Regions that host the API.
- D. Amazon RDS for MySQL with a cross-Region read replica for writes.
- E. DynamoDB Streams invoking a Lambda function that sends the email through Amazon SES.
- F. An EC2 instance running a mail server that polls the database.

---

### Q31
**Task:** 3.4 · **Difficulty:** hard

A company put CloudFront in front of its EC2-based download site to cache software update files under /downloads/*. The same site also has a /account/* section with personalized pages that must never be cached. How should the distribution be configured?

- A. Create a cache behavior for /downloads/* with a long TTL caching policy and a cache behavior for /account/* using the CachingDisabled managed policy that forwards the needed cookies and headers.
- B. Set the default TTL to 0 for the whole distribution.
- C. Create two distributions with the same alternate domain name.
- D. Use CloudFront Functions to delete the cache after each request.

---

### Q32
**Task:** 2.1 · **Difficulty:** medium

A Lambda function attached to a DynamoDB stream sends welcome emails. Users who update their profile receive the welcome email again because MODIFY events also invoke the function. Which solution fixes this with the LEAST code change?

- A. Disable DynamoDB Streams and send emails from the API.
- B. Change the stream view type to KEYS_ONLY.
- C. Add an event filter to the Lambda event source mapping so that only INSERT events invoke the function.
- D. Add a TTL attribute to the users table.

---

### Q33
**Task:** 2.1 · **Difficulty:** easy

A static website hosted on S3 and CloudFront needs a "Contact us" form that emails the support team. The company wants no servers. Which solution meets these requirements?

- A. Run a PHP mail script on an EC2 instance.
- B. Use S3 event notifications on form submissions.
- C. Use CloudFront Functions to send the email.
- D. Post the form to an API Gateway endpoint that invokes a Lambda function, which sends the message through Amazon SES.

---

### Q34
**Task:** 2.1 · **Difficulty:** medium

A photo-processing pipeline uses S3 event notifications to invoke a Lambda function. The company wants the pipeline to absorb bursts and keep failed images for later reprocessing. Which combination of steps meets these requirements? (Choose two.)

- A. Enable S3 Object Lock on the upload bucket.
- B. Route S3 event notifications to an Amazon SQS queue that the Lambda function consumes.
- C. Increase the Lambda function timeout to its maximum value.
- D. Configure a dead-letter queue with a redrive policy on the SQS queue.
- E. Enable S3 Transfer Acceleration.

---

### Q35
**Task:** 3.4 · **Difficulty:** medium

A REST API in us-west-2 serves clients spread across many countries. The company wants to reduce connection latency for these global clients with the LEAST effort and without deploying to more Regions. Which solution meets these requirements?

- A. Change the API to a private endpoint.
- B. Use an edge-optimized endpoint so requests enter through the nearest CloudFront point of presence.
- C. Use a DynamoDB global table.
- D. Deploy the API in every Region with Route 53 latency routing.

---

### Q36
**Task:** 3.3 · **Difficulty:** hard

A serverless app in us-east-1 uses API Gateway, Lambda and DynamoDB. A new customer base in Asia needs fast reads and writes of its own data, and the Asia deployment must keep working if us-east-1 is unavailable. Which solution meets these requirements?

- A. Add an ap-southeast-1 replica to make the table a DynamoDB global table, and deploy API Gateway and Lambda in ap-southeast-1 that use the local replica.
- B. Add a DAX cluster in ap-southeast-1 that caches the us-east-1 table.
- C. Use an edge-optimized API in us-east-1.
- D. Schedule daily exports of the table to S3 in ap-southeast-1.

---
