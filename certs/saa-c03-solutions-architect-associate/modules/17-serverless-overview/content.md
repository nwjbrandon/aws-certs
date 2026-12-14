# Serverless: Lambda, DynamoDB, API Gateway, Step Functions, Cognito

## Exam relevance

Serverless services show up across all four domains. The exam rarely asks "what is Lambda"; it asks you to
pick the serverless option that removes operational overhead, scales automatically, and costs nothing when idle.

| Task | What gets tested here |
|---|---|
| 2.1 Scalable, loosely coupled architectures | API Gateway + Lambda + DynamoDB APIs, Step Functions orchestration, event-driven Lambda (S3, EventBridge, SQS, DynamoDB Streams) |
| 3.2 High-performing, elastic compute | Lambda memory/CPU, concurrency (reserved vs provisioned), cold starts, SnapStart, Lambda@Edge vs CloudFront Functions, Lambda in a VPC |
| 3.3 High-performing databases | DynamoDB capacity modes, DAX, global tables, streams, TTL, RDS Proxy for Lambda |
| 1.2 Secure workloads | API Gateway authorizers (IAM, Cognito, Lambda), Cognito user pools vs identity pools, private APIs, resource policies |
| 4.2 Cost-optimized compute | Lambda pay-per-ms pricing, Graviton (arm64), on-demand vs provisioned DynamoDB, Step Functions Standard vs Express |

Typical clues: "no servers to manage", "unpredictable traffic", "scale to zero", "millions of users sign in with
social identity providers", "single-digit millisecond", "microsecond reads", "multi-step workflow with retries and
human approval".

## Core concepts

### Serverless on AWS

"Serverless" means you do not provision or patch servers, capacity scales automatically, and you pay for usage.
On the exam the serverless family includes: Lambda, DynamoDB, API Gateway, Step Functions, Cognito, S3, SNS, SQS,
EventBridge, Data Firehose (Kinesis Data Firehose), Aurora Serverless, and Fargate (serverless containers, covered in
module 16).

### AWS Lambda

**What it is:** run code in response to events, without servers. Short-lived, stateless, scales per request.
EC2 is long-running and you manage the OS and scaling; Lambda is event-driven and managed.

Since October 2026 AWS calls the classic model **Lambda Event Functions**, to tell it apart from the new
**Lambda Web Functions** (HTTP servers on Lambda) and **Lambda MicroVMs** (isolated, longer-running environments).
It is a naming change only. On the exam, "Lambda" means Event Functions.

**Runtimes:** Node.js, Python, Java, .NET, Ruby as managed runtimes. Go and Rust run on the OS-only runtime
(`provided.al2023`) through the Runtime API. **Container images** up to 10 GB are supported if the image
implements the Lambda Runtime API (use a base image or the runtime interface client). An arbitrary container
that does not implement the Runtime API belongs on ECS/Fargate.

**Key quotas (Event Functions, per Region unless noted)**

| Item | Value |
|---|---|
| Memory | 128 MB to 10,240 MB in 1 MB steps. CPU scales with memory (about 1 vCPU at 1,769 MB, up to 6 vCPUs) |
| Timeout | Default 3 s, maximum **1,800 s (30 min)** since Nov 2026 (was 15 min). Managed Instances: up to 90 min for async/ESM |
| `/tmp` ephemeral storage | 512 MB to 10,240 MB |
| Environment variables | 4 KB total |
| Deployment package | 50 MB zipped direct upload (larger via S3), 250 MB unzipped including layers; container image 10 GB |
| Layers | 5 per function |
| Payload | 6 MB sync request/response, 200 MB streamed response, **1 MB async** (was 256 KB) |
| Concurrency | 1,000 concurrent executions per Region by default (soft limit, can go to tens of thousands). New accounts can start lower |
| Scaling rate | Each function can add 1,000 execution environments every 10 seconds |

**Pricing:** per request ($0.20 per million) plus duration in GB-seconds billed per 1 ms. Free tier: 1 million
requests and 400,000 GB-seconds per month. arm64 (Graviton) is about 20% cheaper per GB-second and often faster.
Provisioned concurrency is charged while it is configured.

**Invocation types**
- **Synchronous** (API Gateway, ALB, SDK `RequestResponse`, Cognito triggers): caller waits; caller handles retries.
  A throttled sync call returns HTTP 429 `TooManyRequestsException`.
- **Asynchronous** (S3, SNS, EventBridge, CloudWatch Logs): Lambda queues the event, retries function errors twice,
  and retries throttles and 5xx system errors with backoff for up to 6 hours (configurable maximum event age).
  Send failures to a dead-letter queue (SQS/SNS) or, preferably, an **on-failure destination** (SQS, SNS,
  EventBridge, Lambda, S3).
- **Event source mapping (poll-based)**: Lambda polls SQS, Kinesis, DynamoDB Streams, MSK, Amazon MQ, DocumentDB.

**Concurrency controls**

| Control | What it does | Cost |
|---|---|---|
| Unreserved (account pool) | All functions share the Region limit. One busy function can throttle all others | None |
| **Reserved concurrency** | Guarantees AND caps a function at N. Protects other functions, and protects a downstream DB. Set to 0 to stop a function | Free |
| **Provisioned concurrency** | Pre-initialised environments, no cold start. Can be scaled by Application Auto Scaling (schedule or target tracking) | Charged |
| **SnapStart** | Snapshot of the initialised environment at version publish; restores instead of initialising. Java 11+, Python 3.12+, .NET 8+ | Free for Java; caching + restore charges for Python and .NET |

**Cold start:** first request to a new environment pays for code download and init code (outside the handler).
Fix with provisioned concurrency (any runtime, costs money) or SnapStart (supported runtimes, on published
versions). SnapStart cannot be combined with provisioned concurrency on the same version.

**Lambda networking**
- Default: Lambda runs in an AWS-owned VPC. It reaches the internet and public AWS endpoints, but **not** your
  private resources (RDS in private subnets, ElastiCache, internal ALB).
- **Lambda in your VPC:** configure subnets and a security group. Lambda creates Hyperplane ENIs (shared per
  subnet/security group combination). A VPC-attached function **has no internet access and no public IP**, even in
  a public subnet. For internet access, place it in private subnets that route to a **NAT gateway**. For AWS
  services, use **VPC endpoints** (gateway endpoint for S3/DynamoDB) instead.
- **RDS Proxy:** pools and shares DB connections so thousands of concurrent Lambda invocations do not exhaust
  `max_connections`. Supports IAM authentication and Secrets Manager credentials, and reduces failover time.
  The proxy is never publicly accessible, so the function must run in the VPC.

**Invoking Lambda from the database**
- Aurora MySQL, Aurora PostgreSQL and RDS for PostgreSQL can call Lambda from SQL (stored procedure, trigger,
  `aws_lambda` extension). Needs network egress from the DB to Lambda (NAT or VPC endpoint) and an IAM role on
  the cluster/instance that allows `lambda:InvokeFunction`.
- **RDS event notifications** are different: they tell you about the instance (created, stopped, failover,
  snapshot, parameter group change), not about data changes. Sent to SNS or EventBridge, within minutes.

**Integrations to remember:** API Gateway, ALB, S3 events, DynamoDB Streams, Kinesis, SQS, SNS, EventBridge
(scheduled rules = serverless cron; EventBridge Scheduler for one-time or many schedules), CloudWatch Logs,
Cognito triggers, CloudFront (Lambda@Edge), Step Functions.

### Edge functions: CloudFront Functions vs Lambda@Edge

Both run code in response to CloudFront events, close to users. Typical uses: header manipulation, redirects,
URL rewrites, A/B testing, bot mitigation, user auth at the edge.

| | CloudFront Functions | Lambda@Edge |
|---|---|---|
| Runtime | JavaScript (ECMAScript 5.1, runtime 2.0) | Node.js, Python |
| Triggers | Viewer request, viewer response | Viewer request/response **and origin request/response** |
| Scale | Millions of requests per second | Up to 10,000 requests per second per Region |
| Duration | Sub-millisecond | Up to 30 seconds |
| Memory | 2 MB | 128 MB (viewer events), up to 10 GB (origin events) |
| Code size | 10 KB | 50 MB |
| Network access | One call per invocation, only to an origin on the same distribution (`cf.fetch`, 2026) | Any destination, AWS SDK, third-party libraries |
| Request body / file system | No | Yes |
| Extra data store | CloudFront KeyValueStore (up to 5 MB) | Call DynamoDB, S3 etc. |
| Where authored | Entirely in CloudFront | Lambda in **us-east-1**, replicated to edge |
| Price | About 1/6 of Lambda@Edge, free tier | Per request + duration |

Rule of thumb: cache-key normalisation, header add/remove, simple redirect, JWT validation with a key in
KeyValueStore → **CloudFront Functions**. Anything needing the body, an SDK call, a library, origin-side events,
or more than a millisecond → **Lambda@Edge**.

### Amazon DynamoDB

Fully managed, serverless NoSQL key-value and document database. Data is replicated across 3 AZs. Single-digit
millisecond latency at any scale. IAM for authorisation. No patching or maintenance windows.

- **Tables, items, attributes.** Primary key chosen at creation: partition key only, or partition key + sort key.
- **Max item size 400 KB.** Store large objects in S3 and keep a pointer in DynamoDB.
- Types: scalar (String, Number, Binary, Boolean, Null), document (List, Map), sets. Schema is flexible per item.
- Supports ACID **transactions** (`TransactWriteItems`) and conditional writes.
- Table classes: **Standard** and **Standard-Infrequent Access** (cheaper storage, higher request cost).
- Resource-based policies on tables and streams (2024) allow cross-account access without assuming a role.

**Capacity modes**

| Mode | When | Notes |
|---|---|---|
| **On-demand** | Unpredictable or spiky traffic, new apps, scale to zero | Pay per request. Price cut 50% in Nov 2024 and is now the recommended default. Optional maximum throughput cap |
| **Provisioned** | Steady, predictable traffic | Set RCU/WCU, optionally with auto scaling. Reserved capacity discounts. Can switch modes |

1 RCU = one strongly consistent read/s (or two eventually consistent) of up to 4 KB. 1 WCU = one write/s of up to 1 KB.

**DynamoDB Accelerator (DAX):** in-memory, write-through cache in front of DynamoDB, **microsecond** reads,
API-compatible (swap the client SDK, no query logic changes). Default item cache TTL 5 minutes. Runs as a cluster
in your VPC. Solves hot-key read congestion.
**DAX vs ElastiCache:** DAX caches individual items and query/scan results for DynamoDB only. ElastiCache (Valkey,
Redis OSS, Memcached) is for computed or aggregated results, sessions, or data from any source.

**DynamoDB Streams:** ordered, item-level change log (insert/modify/remove), 24 hour retention, consumed by Lambda
triggers (with event filtering) or the KCL adapter. Use for reactive patterns: welcome emails, aggregations,
audit copies.
**Kinesis Data Streams for DynamoDB:** sends changes to a Kinesis stream instead: retention up to 365 days, more
consumers, and Data Firehose / Managed Service for Apache Flink downstream.

**Global tables:** multi-Region, **multi-active** replication. Read and write in any replica Region.
- **MREC** (multi-Region eventual consistency, default): asynchronous, last-writer-wins, usually sub-second.
  Uses Streams internally (enabled automatically, cannot be disabled on MREC replicas).
- **MRSC** (multi-Region strong consistency, GA 2025): RPO of zero, strongly consistent reads in any Region.
  Three Regions (or two plus a witness). No transactions and no TTL on MRSC tables.
- 99.999% availability SLA vs 99.99% single-Region. Multi-account global tables since Feb 2026.

**TTL:** you store an epoch-seconds expiry attribute; DynamoDB deletes expired items in the background at no
write cost (usually within a few days). Deletions appear in Streams, so you can archive them to S3 via Lambda.

**Backups**
- **PITR** (continuous backups): restore to any second in the recovery period, which is configurable from
  **1 to 35 days** (since Jan 2025). Restore always creates a new table.
- **On-demand backups:** full backups kept until deleted, no performance impact. Manage with **AWS Backup** for
  schedules, retention, cross-Region and cross-account copy, and vault lock.

**S3 integration**
- **Export to S3** needs PITR. Full export from any point in the PITR window, or incremental export. Consumes no
  read capacity. Formats: DynamoDB JSON or Amazon Ion. Query with Athena.
- **Import from S3** creates a **new** table from CSV, DynamoDB JSON or Ion. Consumes no write capacity. Errors go
  to CloudWatch Logs.
- Zero-ETL integrations with Amazon Redshift and Amazon OpenSearch Service for analytics and search without
  pipelines.

### Amazon API Gateway

Managed front door for APIs. Handles auth, throttling, API keys, usage plans, request validation and transformation,
stages (dev/test/prod), versioning, canary deployments, caching, OpenAPI import/export, SDK generation, and
WebSocket APIs.

**API types**
- **REST API:** full feature set (API keys/usage plans, caching, request validation, WAF, resource policies,
  private endpoints, edge-optimized endpoints, response streaming since Nov 2025).
- **HTTP API:** cheaper and lower latency, JWT/Lambda/IAM authorizers, fewer features (no caching, no usage plans).
- **WebSocket API:** two-way persistent connections (chat, live dashboards).

**Integrations:** Lambda (proxy or custom), HTTP backends (on-premises service, ALB), **AWS service integrations**
(SQS SendMessage, Step Functions StartExecution, Kinesis PutRecord, DynamoDB) with no Lambda in between, mock, and
**VPC link** to private ALB/NLB.

**Endpoint types**

| Type | Use |
|---|---|
| **Edge-optimized** (default for REST) | Global clients; requests enter via CloudFront POPs, API still lives in one Region |
| **Regional** | Clients in the same Region, or when you put your own CloudFront distribution in front for control |
| **Private** | Reachable only from VPCs through an interface VPC endpoint (`execute-api`); control with a resource policy |

**Limits to know:** integration timeout 50 ms to 29 s by default. For Regional and private REST APIs you can request
more than 29 s (trade-off: lower account throttle). Payload 10 MB. Account throttle 10,000 rps with 5,000 burst
per Region (soft). Cache TTL default 300 s, max 3,600 s, cache size 0.5 GB to 237 GB.

**Security**
- **IAM authorization** (SigV4): internal callers, other AWS accounts, services. Combine with resource policies
  for cross-account access or source IP/VPC restrictions.
- **Cognito user pool authorizer:** validates user pool tokens. No custom code.
- **Lambda authorizer** (custom authorizer): your code validates a bearer token (third-party OAuth/JWT, SAML) or
  request parameters and returns an IAM policy. Results can be cached.
- **AWS WAF** web ACL on REST API stages, **usage plans + API keys** for per-customer throttling and quotas (API
  keys are not an authentication mechanism).
- **Custom domains + ACM:** an edge-optimized API needs the certificate in **us-east-1**. A Regional API needs it in
  the API's Region. Point a Route 53 alias (or CNAME) at the API Gateway domain.

### AWS Step Functions

Serverless workflow orchestration with a visual state machine (Amazon States Language, JSON; JSONata and
variables since Nov 2024).
- States: Task, Choice, Parallel, Map (inline or **Distributed Map** for up to 10,000 parallel child executions
  over S3 objects), Wait, Pass, Succeed, Fail.
- Built-in **retry, catch and timeouts** per state, so error handling is not in your code.
- Integrations with 220+ services via SDK integrations (Lambda, ECS/Fargate, Batch, Glue, SageMaker AI, DynamoDB,
  SNS, SQS, EventBridge, API Gateway, Bedrock, HTTPS endpoints).
- **Wait for task token / callback:** pause for a human approval or external system.
- **Standard workflows:** up to 1 year, exactly-once, full execution history, charged per state transition.
- **Express workflows:** up to 5 minutes, very high event rate, at-least-once (async) or at-most-once (sync),
  charged per request and duration. Good for IoT ingestion, streaming, high-volume short jobs.
- **Lambda durable functions** (Dec 2025) are an in-code alternative: multi-step workflows inside a Lambda
  function that checkpoint, wait without compute charges, and run for up to a year. Step Functions is still the
  answer when the question wants a visual workflow orchestrating many AWS services.

### Amazon Cognito

Gives your web and mobile app users an identity.

**User pools (CUP)**: a user directory and OIDC/OAuth 2.0 identity provider. **Authentication.**
- Sign-up, sign-in, password reset, email/phone verification, MFA, passkeys and passwordless (2024+),
  compromised-credential and adaptive authentication (threat protection, Plus plan).
- Federation with social IdPs (Google, Apple, Facebook, Amazon) and enterprise SAML/OIDC IdPs.
- Issues **JWTs** (ID, access, refresh tokens). Lambda triggers customise flows.
- Integrates with **API Gateway** (Cognito authorizer) and **ALB** (authenticate action on a listener rule).
- **Managed login** (new hosted UI with branding editor) and feature plans **Lite / Essentials / Plus** (Nov 2024;
  Essentials is the default for new pools).

**Identity pools (federated identities)**: exchange an identity (user pool token, social login, SAML, or
unauthenticated guest) for **temporary AWS credentials** via STS. **Authorization to AWS resources.**
- Map users to IAM roles (default authenticated/unauthenticated roles, or rules based on token claims).
- Fine-grained access with policy variables, for example `${cognito-identity.amazonaws.com:sub}` in an S3 prefix
  or the `dynamodb:LeadingKeys` condition so each user only touches their own rows.

Cognito vs IAM: IAM users are for people and systems that administer AWS. Cognito is for **application end
users** (hundreds to millions, external, "mobile users", "social login").

## Decision tables

| If the scenario says... | Pick |
|---|---|
| Run code on an event, no servers, under 30 minutes | Lambda |
| Job runs for hours, or needs GPUs, or a long-lived process | ECS/Fargate, AWS Batch, EC2 (or Step Functions to split it) |
| Run code every N minutes without a server | EventBridge (Scheduler or scheduled rule) → Lambda |
| One function is starving others of concurrency | Reserved concurrency on the noisy function |
| Protect a database from too many Lambda connections | RDS Proxy (and/or reserved concurrency as a cap) |
| Eliminate cold starts for a latency-sensitive API, any runtime | Provisioned concurrency (auto scaled on schedule) |
| Cut Java/Python/.NET cold starts at low or no cost | SnapStart |
| Lambda must reach a private RDS instance | Put Lambda in the VPC (subnets + SG) |
| VPC Lambda needs internet | Private subnet + NAT gateway (not a public subnet) |
| VPC Lambda needs only S3/DynamoDB | Gateway VPC endpoint |
| Header rewrite, redirect, cache key at millions rps | CloudFront Functions |
| Edge logic needing body, SDK, origin events, seconds of compute | Lambda@Edge |
| NoSQL, key lookups, massive scale, serverless | DynamoDB |
| Unpredictable traffic, minimal capacity management | DynamoDB on-demand |
| Steady, predictable traffic, lowest cost | DynamoDB provisioned + auto scaling (+ reserved capacity) |
| Microsecond reads on DynamoDB, no code rewrite | DAX |
| Cache computed aggregates from DynamoDB or other sources | ElastiCache |
| React to item changes with Lambda | DynamoDB Streams |
| Change data for more than 24 h or many consumers / Firehose | Kinesis Data Streams for DynamoDB |
| Active-active writes in several Regions | DynamoDB global tables (MRSC if RPO = 0 and strong reads) |
| Auto-delete sessions/old items for free | DynamoDB TTL |
| Restore table to any second in last N days | PITR (1-35 days) |
| Long-term or cross-Region/account backups, compliance | On-demand backups via AWS Backup |
| Analyse DynamoDB data with SQL without hurting the table | Export to S3 (needs PITR) + Athena |
| Load a large CSV into a new table without WCU | Import from S3 |
| Expose Lambda as REST API with keys, throttling, caching | API Gateway REST API |
| Cheapest simple HTTP proxy to Lambda with JWT auth | API Gateway HTTP API |
| API only callable from inside VPCs | Private REST API + interface endpoint + resource policy |
| Put messages to SQS/Kinesis from an HTTPS API without code | API Gateway AWS service integration |
| Auth for internal AWS principals | IAM authorization (SigV4) |
| Auth for app end users | Cognito user pool authorizer |
| Validate a third-party token or custom logic | Lambda authorizer |
| Users need temporary AWS credentials to upload to S3 | Cognito identity pool |
| Coordinate multi-step workflow with retries, branches, approvals | Step Functions Standard |
| Very high-volume, short (≤5 min) workflows | Step Functions Express |

## Architecture patterns

**Serverless REST API**
```
Client ──HTTPS──> API Gateway (REST, Cognito authorizer, cache, WAF)
                     └──> Lambda ──> DynamoDB (+ DAX for hot reads)
```

**Serverless thumbnail pipeline (async, event-driven)**
```
S3 upload ──event──> Lambda (resize) ──> S3 thumbnails bucket
                            └──> DynamoDB (metadata)      on failure ──> SQS / destination
```

**Serverless cron**
```
EventBridge Scheduler (rate(1 hour)) ──> Lambda ──> task
```

**Lambda to RDS at scale**
```
API Gateway ──> Lambda (in VPC, private subnets) ──> RDS Proxy ──> RDS / Aurora
                                                        └─ IAM auth, Secrets Manager
```

**Direct service integration (no Lambda)**
```
Client ──> API Gateway ──(AWS integration)──> Kinesis Data Streams ──> Data Firehose ──> S3
```

**Mobile users write straight to their own S3 prefix**
```
App ──sign in──> Cognito user pool ──JWT──> Cognito identity pool ──STS──> temp creds
App ──PutObject s3://bucket/${cognito-identity.amazonaws.com:sub}/*──> S3
```

**Workflow**
```
Step Functions: Validate (Lambda) ─> Choice ─> Charge (Lambda, Retry x3) ─> Wait for approval (task token)
                                             └> Catch ─> Notify (SNS) ─> Fail
```

## Recent changes

- **Nov 2026:** Lambda maximum timeout for on-demand (Event) functions raised from **15 to 30 minutes**.
  The slides still say 900 seconds. Lambda Managed Instances allow 90 minutes for async and event source mapping
  invocations (Sep 2026).
- **Oct 2026:** classic Lambda functions renamed **Lambda Event Functions**; new **Lambda Web Functions** (run
  standard HTTP frameworks on Lambda) and **Lambda MicroVMs**. Not yet exam material, but explains new console
  wording.
- **2026:** CloudFront Functions can make **one network call** per invocation to an origin on the same distribution.
  The slide line "no network access" for CloudFront Functions is now only partly true.
- **Lambda@Edge** function timeout is now up to 30 seconds for all four event types (slides show 5-10 s).
- **Feb 2026:** DynamoDB global tables can replicate across AWS accounts.
- **Dec 2025:** **Lambda durable functions** (checkpointed workflows up to 1 year) and **Lambda Managed Instances**
  (Lambda on EC2 instances you choose, with EC2 pricing models).
- **Late 2025:** API Gateway REST APIs support **response streaming** (Nov 2025). Lambda async payload raised to
  **1 MB** (was 256 KB); streamed responses up to 200 MB.
- **2025:** DynamoDB **MRSC** global tables (zero RPO); PITR recovery period configurable 1-35 days.
- **Nov 2024:** DynamoDB on-demand price cut ~50% and global table replication cost cut; Lambda **SnapStart for
  Python and .NET** (Java was 2022). The slide's "no extra cost" applies to Java only: Python and .NET pay caching
  and restore charges. Cognito feature plans Lite/Essentials/Plus and managed login; passkeys. Step Functions
  JSONata and variables.
- **Jun 2024:** API Gateway integration timeout can be raised above 29 s for Regional and private REST APIs.
- **Nov 2023:** Lambda per-function scaling of 1,000 environments every 10 seconds (was per-Region burst limits).
- Go 1.x runtime retired: Go now runs on `provided.al2023` (custom runtime), as the slides say.
- Slides say global tables "must enable Streams first". In the current version (2019.11.21) DynamoDB manages this
  for you; MREC replicas have Streams enabled automatically.

## Exam traps

- **Reserved vs provisioned concurrency.** Reserved = guarantee and cap, free, does not remove cold starts.
  Provisioned = pre-warmed, costs money, removes cold starts.
- **Lambda in a public subnet does not get internet.** Use private subnets + NAT gateway.
- **"Lambda timeout" scenarios.** If work takes hours, Lambda is wrong regardless of 15 vs 30 minutes. Use Fargate,
  Batch, or split with Step Functions. And API Gateway still stops waiting at 29 s by default even if Lambda can run
  longer: use async patterns.
- **Throttle (429) on synchronous calls is not retried by Lambda.** The client retries. Async events are retried
  by Lambda for up to 6 hours.
- **DAX vs ElastiCache.** DAX only for DynamoDB and needs no code logic change. ElastiCache for anything else or
  for aggregated results.
- **DAX does not help write-heavy workloads or strongly consistent reads** (they pass through to DynamoDB).
- **DynamoDB Streams 24 h vs Kinesis Data Streams up to 1 year.**
- **TTL deletes are not instant** (typically within days). Filter expired items in queries if accuracy matters.
- **Restores (PITR or backup) always create a new table.** Import from S3 also creates a new table.
- **Export to S3 requires PITR.**
- **400 KB item limit** → put large blobs in S3.
- **Edge-optimized API custom domain certificate must be in us-east-1**, same as CloudFront. Regional API uses a
  certificate in its own Region.
- **API keys are for usage plans/throttling, not authentication.**
- **User pool = who you are (authentication, JWT). Identity pool = AWS credentials (authorization to AWS).**
- **Lambda@Edge functions are created in us-east-1** and only support Node.js and Python.
- **CloudFront Functions cannot trigger on origin request/response** and cannot read the body.
- **Step Functions Express is at-least-once (async)**; use Standard for exactly-once and long workflows.
- **RDS event notifications do not contain row data.** To react to data changes, invoke Lambda from Aurora/RDS for
  PostgreSQL, or use DMS/CDC.
- **SnapStart is not available with provisioned concurrency, EFS, or ephemeral storage above 512 MB**, and works on
  published versions.

## Key takeaways

- Lambda: 128 MB-10 GB memory, CPU scales with memory, 30 min max (Event Functions, Nov 2026), 10 GB `/tmp`,
  10 GB container image.
- Default 1,000 concurrent executions per Region, shared by all functions. Reserved concurrency isolates.
- Provisioned concurrency removes cold starts; SnapStart cuts them for Java, Python, .NET.
- Throttles: sync → 429 to the caller; async → Lambda retries up to 6 hours, then DLQ/destination.
- VPC Lambda: private subnets + NAT for internet; RDS Proxy for database connection pooling.
- CloudFront Functions: viewer events, JS, sub-ms, cheap. Lambda@Edge: all four events, Node/Python, more power.
- DynamoDB: serverless NoSQL, 400 KB items, on-demand for spiky, provisioned for steady.
- DAX = microsecond read cache for DynamoDB without app logic changes.
- Streams (24 h) → Lambda for event-driven reactions; Kinesis Data Streams for longer retention.
- Global tables: active-active multi-Region; MRSC for zero RPO.
- TTL: free background expiry; PITR: 1-35 days; AWS Backup for cross-Region/account and long retention.
- Export to S3 (needs PITR) + Athena for analytics; import from S3 creates a new table.
- API Gateway: edge-optimized (default), Regional, private; 29 s default integration timeout; 10 MB payload.
- API Gateway auth: IAM (internal), Cognito (users), Lambda authorizer (custom tokens).
- Step Functions Standard (1 year, exactly-once) vs Express (5 min, high volume).
- Cognito user pools authenticate; identity pools hand out temporary AWS credentials.

## Further reading

- https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html
- https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html
- https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html
- https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html
- https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html
- https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-choosing.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html
- https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html
- https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html
- https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html
- https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Point-in-time-recovery.html
- https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-endpoint-types.html
- https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-control-access-to-api.html
- https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html
- https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html
