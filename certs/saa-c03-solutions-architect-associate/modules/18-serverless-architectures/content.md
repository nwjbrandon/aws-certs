# Serverless Architectures

SAA-C03, Module 18 · Builds on Module 17 (Lambda, DynamoDB, API Gateway, Cognito), Module 13 (CloudFront) and
Modules 10-12 (S3 and S3 security). This module is about assembling those pieces into complete designs.

## Exam relevance

| Task | What gets tested here |
|---|---|
| 2.1 Scalable, loosely coupled architectures | Serverless REST APIs, event-driven flows (S3 → Lambda, DynamoDB Streams → Lambda), sync vs async microservices |
| 3.4 High-performing network architectures | CloudFront in front of S3 and APIs, caching layers (CloudFront, API Gateway cache, DAX), global distribution, offloading EC2 |
| 1.2 Secure workloads | Cognito for app users, identity pool credentials scoped per user, OAC so S3 is only reachable through CloudFront, least-privilege Lambda roles |

The exam gives you a list of requirements ("mostly reads", "users access their own files", "scale globally",
"send a welcome email", "do not change the application") and asks which combination of services fits. Most answers
are built from the same small set of serverless building blocks. Learn to map each requirement to a block.

## Core concepts

### Requirement-to-building-block map

| Requirement | Building block |
|---|---|
| REST API over HTTPS, serverless | API Gateway → Lambda |
| Database that scales, key-value access, serverless | DynamoDB (on-demand for unknown load) |
| Managed user sign-up/sign-in for app users | Cognito user pool, validated by API Gateway's Cognito authorizer |
| Users read/write their own files directly | Cognito identity pool → temporary credentials for a role restricted to `${cognito-identity.amazonaws.com:sub}/*` |
| Mostly reads, high read throughput on DynamoDB | DAX (microsecond, no app logic change) |
| Same API responses requested repeatedly | API Gateway stage cache (REST APIs only) or CloudFront in front of the API |
| Static content, global, cached | S3 + CloudFront |
| S3 reachable only through CloudFront | Origin access control (OAC) + bucket policy that allows the CloudFront service principal for that distribution |
| Global, low-latency reads and writes of data | DynamoDB global tables (or Aurora Global Database for relational, single writer) |
| React to new data (welcome email) | DynamoDB Streams → Lambda → Amazon SES |
| React to new files (thumbnails) | S3 event notification → Lambda (or SQS/SNS/EventBridge first) |
| Faster uploads from far away | S3 Transfer Acceleration (or uploads through CloudFront) |
| Reduce load and cost on EC2 serving static downloads, no app change | Put CloudFront in front of the existing origin |

### Pattern 1: Mobile app (MyTodoList-style)

Requirements: HTTPS REST API, serverless, managed auth, users access their own S3 folder, mostly reads, high read
throughput.

```
               ┌──────────── sign in ────────────┐
Mobile app ────┤                                 ▼
               │                     Cognito user pool (JWT)
               │                                 │
               │                     Cognito identity pool ── STS temp creds
               │                                 │
               ├── PUT/GET own prefix ──────────►S3  (role: s3:*Object on ${sub}/*)
               │
               └── HTTPS REST ──► API Gateway (Cognito authorizer, stage cache)
                                     └──► Lambda ──► DAX ──► DynamoDB
```

Design notes:
- Cognito user pool authenticates. API Gateway verifies the JWT with no code.
- Identity pool hands out temporary credentials. The same policy-variable technique also restricts DynamoDB
  (`dynamodb:LeadingKeys`) and other services.
- Two caching layers for a read-heavy app: API Gateway cache (avoids Lambda invocations for identical requests)
  and DAX (avoids DynamoDB reads, microsecond latency). Cache invalidation and staleness trade-offs apply to both.
- Uploading files directly to S3 keeps large payloads out of API Gateway (10 MB payload limit) and Lambda
  (6 MB sync payload). Alternative: Lambda returns an S3 **presigned URL**.

### Pattern 2: Global serverless website (MyBlog-style)

Requirements: scale globally, rarely written and often read, part static and part dynamic, cache where possible,
welcome email for new subscribers, thumbnails for uploaded photos.

```
Users ──► CloudFront ──(OAC)──► S3 static site (HTML/CSS/JS, images)
   │
   └────► API Gateway (public REST, no Cognito needed if content is public)
              └──► Lambda ──► DAX ──► DynamoDB global table (replicas in several Regions)
                                                  │ Streams
                                                  ▼
                                               Lambda (IAM role allows ses:SendEmail) ──► Amazon SES

Photo upload ──► S3 (Transfer Acceleration, or via CloudFront) ──event──► Lambda ──► thumbnails bucket
                                                                  └──► optional SQS / SNS fan-out
```

Design notes:
- **OAC** (origin access control) replaces the legacy origin access identity (OAI). The bucket stays private; its
  bucket policy allows `cloudfront.amazonaws.com` with a condition on the distribution ARN. OAC also supports SSE-KMS
  and all Regions.
- **Global tables** give low-latency reads in every Region; Aurora Global Database is the relational alternative
  (one writer Region, up to 10 secondary read-only Regions).
- **DynamoDB Streams → Lambda → SES** sends welcome emails asynchronously. Lambda needs an execution role that
  allows SES.
- **S3 events** can go directly to Lambda, or to SQS, SNS or EventBridge for buffering, fan-out and filtering.
- If the API is public, Cognito is not needed. Protect it with throttling, WAF and caching instead.

### Pattern 3: Microservices

- Each service can use whatever fits: ALB + ECS + DynamoDB, API Gateway + Lambda + ElastiCache, ALB + EC2 Auto
  Scaling + RDS. Route 53 gives each service a DNS name (service1.example.com).
- **Synchronous** communication: API Gateway, load balancers (ALB/NLB), direct HTTP. Caller waits; failures
  cascade.
- **Asynchronous** communication: SQS, SNS, Kinesis, EventBridge, S3 event triggers. Decouples producers from
  consumers, absorbs spikes, allows retries.
- Microservice challenges: overhead to create each new service, poor server utilisation/density, running many
  versions at once, many client integrations.
- Serverless helps: API Gateway and Lambda scale automatically and charge per use; APIs and stages are easy to clone
  to new environments; API Gateway generates client SDKs from OpenAPI (Swagger) definitions.

### Pattern 4: Offloading software update downloads

An EC2 Auto Scaling group serves large, static software update files from Amazon EFS. Release days create huge
spikes in traffic, CPU and data transfer cost.

```
Before: Clients ──► ALB ──► EC2 ASG (3 AZs) ──► EFS
After:  Clients ──► CloudFront (caches files at edge) ──► ALB ──► EC2 ASG ──► EFS
```

Why CloudFront: no changes to the application, static files cached at edge locations, fewer requests reach the
instances so the ASG scales less, and data transfer out from CloudFront is cheaper than from EC2/ALB (and data
transfer from origins to CloudFront is free). Availability improves because the edge absorbs the spike.

## Decision tables

| Scenario says... | Choose | Not |
|---|---|---|
| App users need direct, per-user S3 access | Cognito identity pool + IAM policy variable | IAM users, shared keys, public bucket |
| Users upload large files through the app | Presigned URL or identity pool credentials straight to S3 | Sending files through API Gateway/Lambda (10 MB / 6 MB limits) |
| Read-heavy API, identical GETs | API Gateway cache or CloudFront | Provisioned concurrency (still invokes Lambda) |
| Read-heavy DynamoDB, microseconds | DAX | ElastiCache (needs app caching logic) |
| Static site, global, private bucket | CloudFront + OAC + private S3 bucket | S3 website endpoint made public |
| Global reads and writes, NoSQL | DynamoDB global tables | Cross-Region read replicas (read-only) |
| Global reads, relational, one writer | Aurora Global Database | DynamoDB (if SQL joins are needed) |
| Send emails on new record | DynamoDB Streams → Lambda → SES | Sending in the API call (adds latency, coupling) |
| Process new uploads | S3 event → Lambda (via SQS for buffering/retries) | Polling S3 from EC2 |
| Services must not fail together; absorb spikes | Async (SQS/SNS/EventBridge) | Synchronous chains of REST calls |
| Reduce cost of serving static files from EC2 without code changes | CloudFront in front | Rewriting the app, bigger instances |
| Long-distance uploads are slow | S3 Transfer Acceleration | Multipart alone (helps parallelism, not distance) |

## Architecture patterns

**Thumbnail pipeline with buffering**
```
S3 (uploads) ──event──► SQS ──► Lambda (resize, batch) ──► S3 (thumbnails)
                                     └── failures ──► SQS DLQ (redrive policy)
```

**Fan-out of one upload to several consumers**
```
S3 (uploads) ──event──► SNS topic ─┬─► SQS ──► Lambda thumbnails
                                   ├─► SQS ──► Lambda virus scan
                                   └─► SQS ──► Lambda metadata index
```
(Or S3 → EventBridge with one rule per consumer, which also allows content filtering.)

**Static + dynamic behind one domain**
```
www.example.com ──► CloudFront
                      ├── /*      ──► S3 (OAC)
                      └── /api/*  ──► API Gateway (Regional) ──► Lambda ──► DynamoDB
```
One distribution serves both, so the browser makes same-origin calls (no CORS) and both paths get edge TLS and WAF.

## Recent changes

- **OAC replaces OAI** (2022 onwards) for S3 origins; OAI is legacy. OAC supports SSE-KMS encrypted objects and
  all S3 Regions. Slides already show OAC.
- **Lambda timeout** raised from 15 to 30 minutes for Event Functions (Nov 2026). It changes little in these
  architectures, because API Gateway still stops waiting at 29 seconds by default.
- **API Gateway REST response streaming** (Nov 2025) and integration timeouts above 29 seconds for Regional and
  private REST APIs (Jun 2024).
- **DynamoDB global tables**: multi-Region strong consistency (2025) and multi-account replication (Feb 2026).
- **CloudFront Functions** can now make one network call per invocation to an origin on the same distribution
  (2026). Use them for light auth and redirects in front of the static site.
- **CloudFront flat-rate pricing plans** (2025) bundle CDN, WAF and DDoS protection for a fixed monthly price, an
  option for static websites with predictable budgets.
- **Amazon SES** is still called Amazon Simple Email Service.

## Exam traps

- **Cognito user pool alone cannot give S3 access.** You need an identity pool (or a backend generating presigned
  URLs).
- **API Gateway caching is a REST API feature.** HTTP APIs have no cache; put CloudFront in front if needed.
- **DAX vs API Gateway cache** solve different layers: DAX reduces database reads, API Gateway cache avoids invoking
  Lambda at all.
- **OAC vs S3 website endpoint.** OAC works with the S3 REST endpoint. If the origin is configured as an S3 static
  website endpoint, it is a custom origin and must be public (use a secret header instead).
- **"No changes to the application"** + static content + cost → CloudFront in front of the existing stack.
- **Welcome email via Streams** is asynchronous. If the question needs the email "before the API responds", that is
  a different (and unusual) requirement.
- **Global tables are multi-active; Aurora Global Database has one writer.**
- **Lambda in the thumbnail flow needs an execution role** with access to both buckets. Writing thumbnails to the
  same bucket and prefix that triggers the function causes an infinite loop: use a separate bucket or prefix
  filters.
- **Synchronous microservice calls cascade failures**; the exam prefers SQS/SNS/EventBridge to decouple.

## Key takeaways

- Serverless REST API = API Gateway + Lambda + DynamoDB; secure it with a Cognito user pool authorizer.
- Per-user S3/DynamoDB access = Cognito identity pool + IAM policy variables.
- Mostly-read apps: cache at API Gateway (responses) and DAX (items) — or CloudFront for public GETs.
- Static global content = S3 + CloudFront + OAC, bucket stays private.
- Global data = DynamoDB global tables (multi-active) or Aurora Global Database (single writer).
- New record → Streams → Lambda → SES; new file → S3 event → Lambda (buffer with SQS, fan out with SNS/EventBridge).
- Upload speed over distance = S3 Transfer Acceleration.
- Microservices: choose per service; prefer async messaging for decoupling.
- Static downloads hammering EC2 = add CloudFront, no app change, lower cost and CPU.
- Avoid S3 → Lambda → same bucket loops.

## Further reading

- https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-integrate-with-cognito.html
- https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-integrating-user-pools-with-identity-pools.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html
- https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-caching.html
- https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html
- https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html
- https://docs.aws.amazon.com/lambda/latest/dg/with-s3-example.html
- https://docs.aws.amazon.com/ses/latest/dg/send-email.html
- https://docs.aws.amazon.com/whitepapers/latest/microservices-on-aws/microservices-on-aws.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html
