# Amazon S3: Advanced (Lifecycle, Events, Performance, Batch, Storage Lens)

SAA-C03 · Module 11

## Exam relevance

This module builds on the storage classes from module 10 and covers the features that automate, speed up and analyse S3 at scale. It serves:

- **4.1 Design cost-optimized storage solutions.** Lifecycle rules, noncurrent version expiration, cleaning up incomplete multipart uploads, Storage Class Analysis, Requester Pays, S3 Storage Lens.
- **3.1 Determine high-performing and/or scalable storage solutions.** Request rates per prefix, multipart upload, Transfer Acceleration, byte-range fetches.
- **2.1 Design scalable and loosely coupled architectures.** S3 Event Notifications to SQS, SNS, Lambda and EventBridge; S3 Batch Operations for large-scale changes.

Typical exam patterns:

- "Move objects to cheaper storage after N days and delete them after M days" → lifecycle rule (transition + expiration), scoped by prefix or tag.
- "Old versions are piling up" → noncurrent version transition/expiration.
- "Storage cost includes parts of failed uploads" → lifecycle rule to abort incomplete multipart uploads.
- "Not sure when to transition" → Storage Class Analysis (or Intelligent-Tiering).
- "Partners download our large dataset and we don't want to pay" → Requester Pays.
- "Run code when an object is uploaded" → S3 Event Notifications → Lambda/SQS/SNS, or EventBridge for advanced filtering and many targets.
- "Uploads from distant countries are slow" → Transfer Acceleration (+ multipart).
- "503 Slow Down / need more requests per second" → spread keys across more prefixes.
- "Change encryption/tags/storage class of billions of existing objects" → S3 Batch Operations (manifest from S3 Inventory).
- "Organization-wide view of storage usage and best-practice gaps" → S3 Storage Lens.

## Core concepts

### Moving objects between storage classes

Objects can be changed between classes manually (copy with a new storage class) or automatically with lifecycle rules. Lifecycle transitions follow a "waterfall": they only go downwards to colder classes.

```
S3 Standard
  └─► Standard-IA ─► Intelligent-Tiering ─► One Zone-IA ─► Glacier Instant Retrieval ─► Glacier Flexible Retrieval ─► Glacier Deep Archive
```

- Standard can go to any class below it. Standard-IA can go to Intelligent-Tiering, One Zone-IA or any Glacier class. One Zone-IA can go to Glacier Flexible Retrieval or Deep Archive. Glacier Flexible can only go to Deep Archive. Nothing transitions back up with lifecycle; to move an archived object up, restore it and copy it.
- **Objects smaller than 128 KB are not transitioned by default** (since September 2024), because per-object transition request charges would exceed the savings. An object size filter can override this.
- **30-day wait for IA removed (July 2026):** lifecycle rules can now transition objects to Standard-IA or One Zone-IA from day 0. The 30-day **minimum storage duration charge** of the IA classes still applies.
- A single rule can't move an object out of a class before that class's minimum duration (for example, a Glacier IR transition at day 4 and a Deep Archive transition at day 20 isn't allowed; Deep Archive must be ≥ day 94).
- Each transition is a billed request (per 1,000 objects), and transitions to Glacier Flexible/Deep Archive add 40 KB of metadata per object.

### Lifecycle rules

A lifecycle configuration (up to 1,000 rules per bucket) contains rules with:

- **Filter:** whole bucket, a **prefix** (`logs/`), one or more **object tags** (`Department=Finance`), object size (greater/less than), or combinations.
- **Transition actions:** move current versions to another storage class N days after creation.
- **Expiration actions:** delete current versions N days after creation (in a versioned bucket this adds a delete marker).
- **Noncurrent version actions:** transition or permanently expire noncurrent versions N days after they become noncurrent, optionally keeping the newest N noncurrent versions.
- **Expired object delete marker cleanup:** remove delete markers that have no remaining versions.
- **Abort incomplete multipart uploads** N days after initiation (parts of failed uploads are otherwise billed forever).
- Lifecycle actions are asynchronous; billing changes when the rule is satisfied.
- S3 Express One Zone directory buckets support lifecycle **expiration** only.

Classic scenarios:

1. **Thumbnails and source images:** source images in Standard, transition to Glacier Flexible Retrieval after 60 days (users accept hours of delay later). Thumbnails can be recreated, so store them in One Zone-IA and expire them after 60 days.
2. **Recover deleted objects:** enable versioning so deletes become delete markers; transition noncurrent versions to Standard-IA (instant recovery for 30 days), then to Glacier Deep Archive (recoverable within 48 hours up to 365 days), then expire noncurrent versions.

### S3 Storage Class Analysis (S3 Analytics)

- Watches access patterns for a bucket, prefix or tag filter and recommends when to transition objects **from Standard to Standard-IA**.
- Doesn't give recommendations for One Zone-IA or Glacier classes.
- Daily-updated report; first results appear after 24-48 hours, with useful recommendations after roughly 30 days of observation.
- Can export results as CSV to a bucket for Amazon Quick (QuickSight) or other BI tools.
- A good first step before writing lifecycle rules. (If you want no analysis at all, use Intelligent-Tiering.)

### Requester Pays

- Normally the bucket owner pays for storage, requests and data transfer out.
- With **Requester Pays** enabled, the **requester** pays for requests and data transfer; the owner still pays for storage.
- Use it to share large datasets (genomics, research, market data) with other AWS accounts without paying their download costs.
- Requesters must be **authenticated** AWS identities (no anonymous access) and must include the `x-amz-request-payer: requester` header (or `--request-payer requester`) to show they accept the charges.
- If the requester assumes a role in the bucket owner's account, the owner pays.

### S3 Event Notifications

- Events: `s3:ObjectCreated:*` (Put, Post, Copy, CompleteMultipartUpload), `s3:ObjectRemoved:*` (Delete, DeleteMarkerCreated), `s3:ObjectRestore:*` (Post, Completed, Delete), `s3:Replication:*` (failed, missed threshold…), `s3:LifecycleTransition`, `s3:LifecycleExpiration:*`, `s3:IntelligentTiering`, `s3:ObjectTagging:*`, `s3:ObjectAcl:Put`, `s3:ReducedRedundancyLostObject`.
- Filter by key **prefix** and **suffix** (for example, `.jpg`).
- **Destinations:** Amazon SNS topic, Amazon SQS **standard** queue (FIFO queues aren't supported as direct destinations), AWS Lambda function, and **Amazon EventBridge**.
- Delivery is typically within seconds but can take a minute or more. At-least-once delivery; design idempotent consumers.
- **Permissions:** the destination needs a **resource-based policy** allowing S3 to publish: SNS topic access policy, SQS queue access policy, Lambda resource-based policy (function permission). Not an IAM role.
- A bucket can have many notification rules, but overlapping prefix/suffix filters for the same event type to different destinations are rejected.
- **EventBridge integration:** turn it on once per bucket and **all** events go to EventBridge. Then use EventBridge rules for **advanced filtering** (metadata, object size, key patterns), **multiple destinations** (over 20 target types such as Step Functions, Kinesis Data Streams, Amazon Data Firehose (Kinesis Data Firehose), ECS tasks, API destinations), **archive and replay**, and reliable delivery with retries.
- Since July 2026, event notifications also carry system-generated tags (for example, tags applied by CloudFormation).

### S3 baseline performance

- S3 scales automatically to high request rates; first-byte latency for S3 Standard is typically 100-200 ms.
- At least **3,500 PUT/COPY/POST/DELETE** and **5,500 GET/HEAD** requests per second **per prefix** per partition. There is no limit to the number of prefixes.
- Example: `bucket/folder1/sub1/file` → prefix `folder1/sub1/`. Spreading reads evenly across 4 prefixes allows about 22,000 GET/HEAD requests per second.
- When request rates rise quickly, S3 may return **HTTP 503 Slow Down** while it scales; use exponential backoff and spread load over more prefixes.
- Directory buckets (S3 Express One Zone) support hundreds of thousands of requests per second per bucket.

### Performance optimisations

- **Multipart upload:** recommended above 100 MB, required above 5 GB (single PUT limit). Parts (5 MiB to 5 GiB, up to 10,000) upload in parallel, and only failed parts are retried.
- **S3 Transfer Acceleration:** uploads and downloads go to the nearest **CloudFront edge location**, then travel over the AWS backbone to the bucket's Region. Works with multipart upload. Uses a distinct endpoint (`bucket.s3-accelerate.amazonaws.com`); you pay only when it actually speeds up the transfer. Bucket names can't contain dots.
- **Byte-range fetches:** GET specific byte ranges (`Range` header) in parallel to speed up downloads, and retry only the failed range. Also useful to read just part of a file, such as a header.
- **Many clients / instances in parallel** and keeping connections close to the Region (same-Region EC2) increase throughput.
- For KMS-encrypted objects, every GET/PUT calls KMS; very high request rates may hit KMS quotas (S3 Bucket Keys reduce KMS calls; covered in module 12).

### S3 Batch Operations

- Performs one operation on billions of **existing** objects with one request (a **job**).
- Operations: copy objects (between buckets, changing storage class, encryption or metadata), replace or delete object tags, replace ACLs, restore objects from Glacier classes, set Object Lock retention or legal hold, invoke an **AWS Lambda** function for custom actions, **Batch Replication**, compute checksums, update encryption (SSE-S3 to SSE-KMS in place, January 2026).
- A job = **manifest** (list of objects: an **S3 Inventory** report, a CSV file, or a generated list from a bucket/prefix/filter), the **operation** and its parameters, and an **IAM role**.
- Batch Operations handles retries, tracks progress, sends completion notifications and writes a **completion report**.
- Typical workflow: S3 Inventory → (optional) query with Amazon Athena to filter, for example unencrypted objects → S3 Batch Operations job.
- Performance improved up to 10x for large jobs (December 2025); console can target a whole bucket or prefix without a manifest (September 2025).

### S3 Inventory

- Scheduled (daily or weekly) CSV, ORC or Parquet listing of objects and their metadata (size, storage class, encryption status, replication status, Object Lock state).
- Cheaper and faster than calling LIST on billions of objects. Feeds Batch Operations and Athena.

### S3 Storage Lens

- Organization-wide analytics for object storage: understand, analyse and optimise storage across **AWS Organizations**, accounts, Regions, buckets, prefixes and Storage Lens groups.
- Detects anomalies, finds cost-efficiency opportunities and data-protection gaps, and gives contextual recommendations (advanced tier).
- **Default dashboard** (`default-account-dashboard`): preconfigured, shows multi-Region data for the account. It **can be disabled but not deleted**. Organization-wide dashboards need trusted access from the management account (or a delegated administrator).
- Up to 50 dashboards per home Region. Daily metrics export in **CSV or Parquet** to a general purpose bucket, or (since December 2025) to an AWS-managed **S3 table bucket** (`aws-s3`) for SQL queries with Athena.
- **Metric categories:** summary (StorageBytes, ObjectCount), cost optimisation (NonCurrentVersionStorageBytes, IncompleteMultipartUploadStorageBytes older than 7 days), data protection (VersioningEnabledBucketCount, MFADeleteEnabledBucketCount, SSEKMSEnabledBucketCount, replication), access management (Object Ownership settings), event metrics (buckets with Event Notifications), performance metrics (buckets with Transfer Acceleration), activity (requests, bytes downloaded; advanced), detailed status codes (200, 403, 404, 503; advanced), advanced performance metrics (I/O patterns, cross-Region access; December 2025), Intelligent-Tiering access tier breakdown.
- **Free tier:** about 28+ usage metrics, available automatically to all customers, **14 days** of data for queries.
- **Advanced tier (paid):** activity, advanced cost-optimisation and data-protection metrics, detailed status codes, performance metrics, recommendations, **CloudWatch publishing**, **prefix aggregation** and the expanded prefixes report (billions of prefixes), Storage Lens groups, **15 months** of data for queries.

## Decision tables

### Cost tools

| Scenario says | Pick |
|---------------|------|
| Known pattern: hot for 30 days, cold after, delete after a year | Lifecycle transition + expiration |
| Only objects under `logs/` or tagged `Temp=true` | Lifecycle rule with prefix or tag filter |
| Keep 30 days of old versions, then delete | Noncurrent version expiration |
| Hidden cost from failed large uploads | Lifecycle abort incomplete multipart uploads (find them with Storage Lens) |
| Don't know when objects become cold; want data first | Storage Class Analysis (Standard → Standard-IA) |
| Don't know and don't want to analyse | S3 Intelligent-Tiering |
| Other accounts download big datasets; owner shouldn't pay transfer | Requester Pays |
| Organization-wide visibility, find buckets without versioning/encryption | S3 Storage Lens |
| Per-object list of encryption status for a bucket | S3 Inventory |

### Events

| Need | Pick |
|------|------|
| Run a function per upload | Event Notification → Lambda |
| Buffer uploads for a worker fleet | Event Notification → SQS standard queue |
| Fan out one event to several consumers | Event Notification → SNS → several SQS queues (or EventBridge) |
| Filter on object size or metadata, many targets, replay | EventBridge |
| Ordered processing in a FIFO queue | EventBridge rule → SQS FIFO (S3 can't target FIFO directly) |
| Start a Step Functions workflow on upload | EventBridge |

### Performance

| Symptom | Fix |
|---------|-----|
| 503 Slow Down at high request rates on one prefix | Spread keys over more prefixes, retry with backoff |
| Large file uploads fail midway or are slow | Multipart upload (parallel parts) |
| Uploads from far away continents are slow | Transfer Acceleration (+ multipart) |
| Download of a huge object is slow | Parallel byte-range fetches |
| Need only the first bytes of objects | Byte-range GET |
| Single-digit ms latency, very high request rate | S3 Express One Zone (module 10) |

### Bulk changes

| Need | Pick |
|------|------|
| Encrypt / re-tag / change storage class of existing objects at scale | S3 Batch Operations |
| Restore millions of archived objects | Batch Operations restore job |
| Custom per-object processing of existing objects | Batch Operations → invoke Lambda |
| Replicate objects that existed before a replication rule | Batch Replication |
| Process objects as they arrive | Event Notifications (not Batch Operations) |

## Architecture patterns

### Event-driven thumbnail pipeline

```
Upload (uploads/*.jpg) ─► S3 bucket ─ObjectCreated─► SQS queue ─► Lambda / workers ─► thumbnails/ (One Zone-IA, expire after 60 days)
                                                                   DLQ for failures
```

### EventBridge fan-out

```
S3 bucket (EventBridge enabled) ─► EventBridge bus
          rule: size > 1 GB      ─► Step Functions (video workflow)
          rule: suffix .csv      ─► Amazon Data Firehose
          archive (replay later)
```

### Inventory + Athena + Batch Operations

```
S3 Inventory (daily, Parquet) ─► Athena: SELECT key WHERE encryption_status = 'NOT-SSE' ─► CSV manifest
                                ─► S3 Batch Operations (Copy with SSE-KMS / Update encryption) ─► completion report
```

### Lifecycle for versioned data

```
Current version: Standard ──30d──► Standard-IA ──90d──► Glacier Flexible Retrieval ──365d──► expire
Noncurrent:      Standard-IA (0-30d) ──► Glacier Deep Archive (30-365d) ──► permanently deleted
Incomplete multipart uploads aborted after 7 days
```

## Recent changes

- **30-day wait for lifecycle transitions to Standard-IA/One Zone-IA removed (July 2026):** rules can transition from day 0. The 30-day minimum storage charge remains. Slides that say "objects must be in Standard for 30 days first" are out of date.
- **Default 128 KB minimum object size for lifecycle transitions (September 2024);** override with an object size filter.
- **S3 Storage Lens (December 2025):** advanced performance metrics, expanded prefixes report (billions of prefixes), export to S3 Tables; Intelligent-Tiering access-tier breakdown metrics.
- **S3 Batch Operations:** up to 10x faster for very large jobs (December 2025), bucket/prefix scope without a manifest in the console (September 2025), Update encryption job type (January 2026).
- **S3 Event Notifications:** include system-generated tags (July 2026).
- **S3 server access logs** can be delivered to CloudWatch Logs and S3 Tables (June 2026).
- Renames you may see: Amazon Data Firehose (Kinesis Data Firehose), Amazon Quick (QuickSight).

## Exam traps

- **Lifecycle only goes down the waterfall.** No rule moves Glacier objects back to Standard; restore + copy instead.
- **Minimum storage durations still bill** even when a rule can transition early.
- **Small objects** (< 128 KB) aren't transitioned by default and are expensive to archive one by one.
- **Expiration in a versioned bucket** only adds a delete marker; to free storage you also need noncurrent version expiration.
- **Storage Class Analysis** only recommends Standard → Standard-IA, not One Zone-IA or Glacier.
- **Requester Pays** needs authenticated requesters; it doesn't work for anonymous public access. The owner still pays storage.
- **S3 events can't target SQS FIFO queues directly** (use EventBridge). Destinations need resource policies, not IAM roles.
- **Overlapping notification filters** for the same event type are rejected; use SNS fan-out or EventBridge.
- **The 3,500/5,500 rate is per prefix,** not per bucket. More prefixes = more throughput.
- **Transfer Acceleration helps long-distance transfers;** it doesn't help EC2 in the same Region, and it isn't CloudFront caching.
- **Byte-range fetches speed up downloads,** multipart speeds up uploads.
- **Batch Operations acts on existing objects;** Event Notifications act on new events.
- **Storage Lens vs Storage Class Analysis vs Inventory vs CloudWatch:** Lens = organization-wide dashboard and best-practice metrics; Analysis = when to move to IA; Inventory = per-object list; CloudWatch = per-bucket storage/request metrics and alarms.
- **Storage Lens free metrics = 14 days; advanced = 15 months.** Default dashboard can't be deleted.

## Key takeaways

- Lifecycle rules = transitions + expirations, filtered by prefix, tags or size.
- Use noncurrent version actions in versioned buckets and abort incomplete multipart uploads.
- Lifecycle can move to IA from day 0 (2026), but the 30-day minimum charge still applies; 128 KB default minimum size.
- Storage Class Analysis recommends Standard → Standard-IA after observing access.
- Requester Pays: requester pays requests and transfer, must be authenticated.
- Event Notifications → SNS, SQS (standard), Lambda, EventBridge; filter by prefix/suffix; resource policies.
- EventBridge = advanced filters, many targets, archive/replay.
- 3,500 writes and 5,500 reads per second per prefix; scale out with prefixes.
- Multipart upload (>100 MB recommended, >5 GB required), Transfer Acceleration (edge → backbone), byte-range fetches (parallel GETs).
- Batch Operations = one job over billions of existing objects; manifest from Inventory; Lambda for custom actions.
- Storage Lens = organization-wide storage analytics; free 14 days, advanced 15 months, CloudWatch publishing, prefix metrics; export CSV/Parquet or to S3 Tables.

## Further reading

- https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-configuration-examples.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html
- https://aws.amazon.com/about-aws/whats-new/2026/07/s3-removes-30-day-transitions-standard-ia-one-zone-ia/
