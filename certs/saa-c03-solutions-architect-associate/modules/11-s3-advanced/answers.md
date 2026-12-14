# Answers: Amazon S3: Advanced (Lifecycle, Events, Performance, Batch, Storage Lens)

SAA-C03 · Module 11 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** One lifecycle rule scoped to the logs/ prefix can transition objects to Glacier Flexible Retrieval at 90 days and expire them at 365 days. S3 applies it automatically, with no code or scheduling.

**Why not the others:**
- A: A custom Lambda job adds code and scheduling to maintain, which lifecycle rules make unnecessary.
- C: Intelligent-Tiering doesn't delete objects. The pattern is also known, so lifecycle is cheaper than paying monitoring fees.
- D: Batch Operations works for one-off bulk changes, but monthly jobs add manual work and manifests.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html

---

### Q2
**Answer:** A, D

**Why A and D:** Source photos need instant access for 60 days, then a delay of up to 6 hours is fine. Glacier Flexible Retrieval Standard retrievals take 3-5 hours, so transitioning at 60 days fits (A). Thumbnails can be regenerated, so the cheaper single-AZ One Zone-IA class is acceptable, and expiring them at 60 days removes them automatically (D).

**Why not the others:**
- B: Deep Archive Standard retrievals take up to 12 hours, which breaks the 6-hour requirement.
- C: Glacier Instant Retrieval has a 90-day minimum, so thumbnails deleted at 60 days are billed for 30 more days, and its retrieval fees are high for images that are viewed often.
- E: Keeping thumbnails forever in Standard with versioning only adds cost.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-configuration-examples.html

---

### Q3
**Answer:** C

**Why C:** With versioning, a delete creates a delete marker and the object becomes a noncurrent version. Noncurrent versions in Standard-IA can be restored instantly for 30 days. After that, Deep Archive keeps them cheaply and Bulk retrievals finish within 48 hours. Expiring noncurrent versions at 365 days ends the retention period.

**Why not the others:**
- A: Delete marker replication copies the delete as well, so it doesn't by itself keep the data recoverable, and a second Region doubles the storage.
- B: Keeping daily backups in S3 Standard for a year is far more expensive.
- D: This rule moves current (live) objects to Deep Archive, which breaks normal access and does nothing for deleted objects.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-configuration-examples.html

---

### Q4
**Answer:** D

**Why D:** Parts of an incomplete multipart upload are stored and billed until the upload is completed or aborted. The AbortIncompleteMultipartUpload lifecycle action removes them automatically after the number of days you set.

**Why not the others:**
- A: Versioning doesn't apply to parts of uploads that never completed, and it would add cost.
- B: Transfer Acceleration may speed up uploads, but it doesn't remove leftover parts.
- C: A single PUT is limited to 5 GB, so large videos still need multipart upload.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html

---

### Q5
**Answer:** A

**Why A:** Storage Class Analysis watches access patterns and recommends when to move objects from S3 Standard to S3 Standard-IA. Its results are a good basis for lifecycle rules.

**Why not the others:**
- B: S3 Inventory lists objects and their metadata. It doesn't analyse access frequency.
- C: Replication metrics track replication progress, not access patterns.
- D: Trusted Advisor gives general checks, not per-prefix access analysis for transition timing.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html

---

### Q6
**Answer:** C

**Why C:** With Requester Pays enabled, the requester pays for requests and data transfer out, and the bucket owner pays only for storage. That is designed for sharing large datasets with other AWS accounts.

**Why not the others:**
- A: Deep Archive cuts storage cost, but downloads would need restores, and the institute would still pay for transfer.
- B: CloudFront can lower transfer prices, but the institute still pays for the data delivered.
- D: Transfer Acceleration adds a per-GB fee and doesn't move the cost to the researchers.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html

---

### Q7
**Answer:** B

**Why B:** Requester Pays doesn't allow anonymous access. Requests must be signed by an AWS identity and must include the x-amz-request-payer header (for example, --request-payer requester in the CLI) to accept the charges. Otherwise S3 returns 403.

**Why not the others:**
- A: Requester Pays works from any Region.
- C: Transfer Acceleration is unrelated and isn't required.
- D: Versioning isn't required for Requester Pays.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/ObjectsinRequesterPaysBuckets.html

---

### Q8
**Answer:** D

**Why D:** An S3 Event Notification for object-created events can invoke a Lambda function directly. The resize happens seconds after each upload, with no servers or polling.

**Why not the others:**
- A: Polling with an EC2 cron job means a server to manage, and LIST calls cost money and add delay.
- B: Batch Operations is meant for bulk work on existing objects, not near-real-time processing.
- C: Inventory reports are daily or weekly, which is too slow.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html

---

### Q9
**Answer:** A

**Why A:** S3 publishes to SQS using the queue's resource-based access policy. The policy must allow the s3.amazonaws.com service principal to call sqs:SendMessage, ideally with aws:SourceArn and aws:SourceAccount conditions. S3 checks this when the configuration is saved.

**Why not the others:**
- B: You can't attach IAM roles to buckets for event notifications. Destinations are authorised through resource policies.
- C: S3 Event Notifications can't send directly to FIFO queues.
- D: Bucket encryption doesn't affect notification permissions. If the queue is encrypted with a customer managed KMS key, the key policy must allow S3, but that is a separate issue.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/grant-destinations-permissions-to-s3.html

---

### Q10
**Answer:** C

**Why C:** With EventBridge notifications enabled on the bucket, all S3 events go to EventBridge, and an EventBridge rule can target an SQS FIFO queue with a message group ID. This gives ordered, deduplicated processing.

**Why not the others:**
- A: Standard queues don't guarantee order or exactly-once delivery, and sorting in the consumer is complex and unreliable.
- B: A standard SNS topic can't deliver to a FIFO queue. FIFO queues only subscribe to FIFO topics, and S3 can't publish to FIFO topics directly.
- D: The second bucket would have the same limitation.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.html

---

### Q11
**Answer:** B

**Why B:** EventBridge rules can filter on S3 event fields such as object size and key suffix, and they can target Step Functions directly. EventBridge archives keep events so you can replay them later, with no custom code.

**Why not the others:**
- A: A filtering Lambda function is custom code, and CloudWatch Logs can't replay events into the workflow.
- C: S3 Event Notifications can't target Step Functions directly and can't filter on object size.
- D: Daily Inventory reports aren't event-driven and don't support replay.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.html

---

### Q12
**Answer:** D

**Why D:** S3 rejects notification configurations whose prefix and suffix filters overlap for the same event type. One notification to an SNS topic, with the three queues subscribed, fans the event out to every service.

**Why not the others:**
- A: Extra buckets and replication add cost and delay just to work around fan-out.
- B: The services need every new object, so different suffix filters would cause each to miss files.
- C: With a shared queue, each message goes to only one consumer, so each service would see only some of the files.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-filtering.html

---

### Q13
**Answer:** A

**Why A:** S3 supports at least 3,500 write requests per second per prefix. With 9,000 writes per second on one prefix, S3 throttles. Spreading keys across several prefixes multiplies the request rate the bucket can handle.

**Why not the others:**
- B: Transfer Acceleration speeds up long-distance transfers. It doesn't raise per-prefix request limits.
- C: Versioning doesn't increase throughput and can make 503 errors worse for heavily overwritten keys.
- D: Per-prefix limits are the same in every Region.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance.html

---

### Q14
**Answer:** C

**Why C:** S3 supports at least 5,500 GET/HEAD requests per second per partitioned prefix.

**Why not the others:**
- A: 100 is far below S3's baseline.
- B: 3,500 is the baseline for PUT/COPY/POST/DELETE requests.
- D: 55,000 isn't a per-prefix baseline. It could only be reached with many prefixes.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance.html

---

### Q15
**Answer:** B

**Why B:** Each prefix supports at least 5,500 GET requests per second. With reads spread evenly across four prefixes, that is 4 × 5,500 = 22,000 per second.

**Why not the others:**
- A: 5,500 is the rate for one prefix.
- C: 14,000 is 4 × 3,500, which uses the write rate instead of the read rate.
- D: 3,500 is the write rate for one prefix.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance.html

---

### Q16
**Answer:** D

**Why D:** Transfer Acceleration sends uploads to the nearest edge location, then over the AWS backbone to us-east-1. This avoids long public internet paths. It only needs enabling on the bucket and using the accelerate endpoint.

**Why not the others:**
- A: Same-Region Replication copies within one Region and doesn't speed up uploads from other continents.
- B: Versioning doesn't affect transfer speed.
- C: Byte-range fetches apply to downloads, not uploads.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html

---

### Q17
**Answer:** A

**Why A:** Multipart upload splits a file into parts that upload in parallel and independently. If a connection drops, only the failed parts are uploaded again, not the whole 2 GB file.

**Why not the others:**
- B: Byte-range fetches are for downloads.
- C: Compression makes the file smaller, but a single PUT still restarts from the beginning after a failure.
- D: Storage class doesn't affect upload reliability.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html

---

### Q18
**Answer:** C

**Why C:** Parallel byte-range GETs fetch different parts of the same object over several connections at once. This multiplies throughput, and only a failed range has to be retried.

**Why not the others:**
- A: Transfer Acceleration helps long-distance transfers, not EC2 in the same Region.
- B: Glacier Instant Retrieval adds retrieval fees and doesn't increase throughput.
- D: Requester Pays changes who pays, not performance.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance-guidelines.html

---

### Q19
**Answer:** B

**Why B:** A GET with a Range header (for example, bytes=0-4095) returns only those bytes, so the service downloads 4 KB per file instead of the whole object.

**Why not the others:**
- A: S3 Select works on structured CSV, JSON or Parquet data, not binary image headers, and it isn't available to new customers.
- C: Object tags hold up to 10 short key/value pairs. They aren't meant for file headers, and they would need a separate extraction step anyway.
- D: Transfer Acceleration doesn't reduce the amount of data downloaded.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance-guidelines.html

---

### Q20
**Answer:** D

**Why D:** S3 Inventory provides the list of objects and their encryption status. A Batch Operations copy job re-encrypts each object in place with SSE-KMS and manages retries, progress and a completion report that lists failures.

**Why not the others:**
- A: A custom list-and-copy script for 400 million objects needs significant engineering for retries, throttling and reporting.
- B: Default encryption applies only to new uploads. It doesn't change existing objects.
- C: Replication only copies new objects (or existing ones through Batch Replication) to another bucket. It changes the bucket name and doubles storage.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html

---

### Q21
**Answer:** A

**Why A:** S3 Batch Operations can invoke a Lambda function for every object in a manifest. S3 manages the job, its retries and progress tracking, and writes a completion report.

**Why not the others:**
- B: Event notifications fire only for new events, not for objects that already exist.
- C: Lifecycle rules support only transition and expiration actions, not custom code.
- D: Storage Lens reports metrics and doesn't run code on objects.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-invoke-lambda.html

---

### Q22
**Answer:** C

**Why C:** S3 Inventory delivers a scheduled CSV, ORC or Parquet report of every object with fields such as encryption status and storage class. Athena can query it with SQL without calling the S3 API billions of times.

**Why not the others:**
- A: Billions of LIST and HEAD calls are slow, cost a lot in requests and need custom code.
- B: Storage Class Analysis analyses access patterns. It doesn't list per-object encryption.
- D: Server access logs record requests, not the current state of every object.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html

---

### Q23
**Answer:** B

**Why B:** S3 Storage Lens gives an organization-wide dashboard across accounts, Regions and buckets. Its free metrics include storage usage, growth trends and data-protection metrics such as whether versioning is enabled.

**Why not the others:**
- A: AWS Config can check versioning, but it doesn't show storage usage and growth, and a custom dashboard is more work.
- C: Inventory per bucket would need setup on thousands of buckets plus custom aggregation.
- D: CloudWatch storage metrics are per account and Region and don't show configuration best practices.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html

---

### Q24
**Answer:** D

**Why D:** The advanced tier keeps metrics available for queries for 15 months and adds prefix aggregation, activity metrics, recommendations and CloudWatch publishing, which makes CloudWatch alarms possible.

**Why not the others:**
- A: Exporting free metrics keeps history, but it doesn't add prefix metrics or CloudWatch alarms.
- B: Free metrics are always available for 14 days in the dashboard. The period can't be changed.
- C: Storage Class Analysis gives transition recommendations, not Storage Lens history or alarms.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_basics_metrics_recommendations.html

---

### Q25
**Answer:** A

**Why A:** The default dashboard (default-account-dashboard) is preconfigured by S3. It can be disabled, which stops daily metrics, but it can't be deleted.

**Why not the others:**
- B: Deleting the default dashboard isn't allowed in the console.
- C: Deleting it isn't allowed through the CLI either.
- D: The default dashboard can be disabled.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_basics_metrics_recommendations.html

---

### Q26
**Answer:** C

**Why C:** Storage Lens cost optimisation metrics include incomplete multipart upload storage, including uploads older than 7 days, broken down by account, Region and bucket. This shows where to add abort lifecycle rules.

**Why not the others:**
- A: Storage Class Analysis looks at access patterns, not incomplete uploads.
- B: Event notifications report object events and don't measure leftover upload parts.
- D: The Transfer Acceleration speed comparison tool tests upload speed only.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html

---

### Q27
**Answer:** B

**Why B:** In a versioned bucket, expiring a current version only adds a delete marker and turns the data into a noncurrent version, which is still billed. NoncurrentVersionExpiration permanently removes those versions. Cleaning up expired object delete markers removes the markers that are left behind.

**Why not the others:**
- A: Transitions make storage cheaper but don't delete the noncurrent versions that are piling up.
- C: Transfer Acceleration doesn't affect stored data.
- D: Replacing tags doesn't delete anything.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-configuration-examples.html

---

### Q28
**Answer:** D

**Why D:** Lifecycle rules can filter on object tags, so a rule with Project-Status=Closed applies only to those objects, wherever they are in the bucket.

**Why not the others:**
- A: The objects are identified by tag, not a closed/ prefix. Using a prefix would mean moving the objects to new keys.
- B: Storage Class Analysis makes recommendations but doesn't move objects.
- C: Intelligent-Tiering decides based on access, not tags, and would affect every object in that class.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/intro-lifecycle-rules.html

---

### Q29
**Answer:** A

**Why A:** Lifecycle transitions only go to colder classes. To bring an object back up, restore a temporary copy from Deep Archive, then copy the object (for example, onto itself) with the S3 Standard storage class. Batch Operations can do this at scale.

**Why not the others:**
- B: Lifecycle can't transition objects from Deep Archive to any other class.
- C: An archived object's storage class can't be changed without restoring it first.
- D: Transfer Acceleration doesn't restore archived objects. They can't be downloaded before a restore.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html

---

### Q30
**Answer:** B

**Why B:** Lifecycle transition requests are charged per object, and S3 adds about 32 KB of Glacier-priced data plus 8 KB of Standard-priced metadata for every archived object. For objects of a few tens of KB, these charges can exceed the storage savings. This is why, since September 2024, lifecycle rules by default skip objects smaller than 128 KB unless an object size filter includes them. The cost concern is the same either way.

**Why not the others:**
- A: There is no 1 MB limit for transitions.
- C: Versioning isn't required for lifecycle transitions.
- D: The upload method doesn't affect lifecycle transitions.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html

---

### Q31
**Answer:** B

**Why B:** The artifacts live for only 14 days. Standard-IA, One Zone-IA and Glacier Instant Retrieval all bill a minimum storage duration (30 or 90 days), so moving them would cost more than leaving them in S3 Standard. An expiration action at 14 days is all that is needed. This holds under both the old rule, where lifecycle couldn't move objects to the IA classes before day 30, and the July 2026 change that allows transitions from day 0, because the 30-day minimum charge still applies.

**Why not the others:**
- A: Standard-IA would bill each artifact for 30 days and charge for the downloads. Before July 2026, a day-1 transition to Standard-IA couldn't even be configured.
- C: Glacier Instant Retrieval has a 90-day minimum and higher retrieval fees.
- D: One Zone-IA has the same 30-day minimum charge and less resilience.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html

---

### Q32
**Answer:** A, E

**Why A and E:** Multipart upload sends parts in parallel and retries only failed parts, which improves speed and reliability for 20-50 GB files (A). Transfer Acceleration sends data from distant offices to nearby edge locations and then over the AWS backbone to eu-west-1 (E). The two work together.

**Why not the others:**
- B: Byte-range fetches speed up downloads, not uploads.
- C: Versioning keeps old versions and doesn't help transfers.
- D: Express One Zone lowers latency for compute in the same AZ. It doesn't help uploads from other continents and is a single-AZ class.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html

---

### Q33
**Answer:** B, C, E

**Why B, C and E:** S3 Event Notifications can deliver directly to SNS topics, SQS standard queues and Lambda functions. EventBridge is the fourth option, and through it events can reach many more targets.

**Why not the others:**
- A: Kinesis Data Streams can only be reached through EventBridge.
- D: Step Functions can only be reached through EventBridge.
- F: Amazon Data Firehose (Kinesis Data Firehose) can only be reached through EventBridge.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html

---

### Q34
**Answer:** D

**Why D:** S3 Event Notifications can, rarely, be delivered more than once. Consumers should be idempotent, for example by using the bucket, key and version ID (or the event's sequencer) as a unique key, so a repeated event doesn't create a second row.

**Why not the others:**
- A: S3 can't send events directly to FIFO queues.
- B: Versioning doesn't deduplicate notifications.
- C: A shorter timeout can cause more retries and more duplicates.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-content-structure.html

---

### Q35
**Answer:** A

**Why A:** Storage Class Analysis observes access to a bucket, prefix or tag group and recommends the age at which objects can move from S3 Standard to S3 Standard-IA.

**Why not the others:**
- B: It only recommends. Lifecycle rules or Intelligent-Tiering move the objects.
- C: It gives no recommendations for One Zone-IA or the Glacier classes.
- D: An organization-wide dashboard is S3 Storage Lens.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html

---

### Q36
**Answer:** C

**Why C:** For same-Region EC2 access, throughput scales with parallelism: multiple connections, multiple instances and parallel byte-range GETs. Transfer Acceleration is designed for clients far from the bucket's Region and wouldn't help here.

**Why not the others:**
- A: Transfer Acceleration only helps over long distances, and S3 doesn't charge for it when it gives no speed benefit.
- B: Moving the bucket away from the instances adds latency and transfer cost.
- D: Requester Pays doesn't affect performance.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance-guidelines.html

---

### Q37
**Answer:** B

**Why B:** A Batch Operations restore job can submit millions of restore requests using the Bulk tier, the cheapest option for Deep Archive (within 48 hours). A second Batch Operations copy job then writes the restored objects as S3 Standard. Both jobs include retries and completion reports.

**Why not the others:**
- A: Deep Archive doesn't support Expedited retrievals, and a custom script needs its own retry and tracking logic.
- C: Lifecycle can't move objects from Deep Archive back to Standard.
- D: Objects in Deep Archive can't be downloaded until they are restored.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-initiate-restore-object.html

---

### Q38
**Answer:** D

**Why D:** With Requester Pays, requesters pay for requests and data transfer, but the bucket owner always pays for storage.

**Why not the others:**
- A: Storage isn't charged to requesters.
- B: AWS doesn't store data for free.
- C: There is no cost split. Storage goes to the owner and request and transfer costs go to the requester.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html

---

### Q39
**Answer:** A

**Why A:** 10,000 / 3,500 ≈ 2.9, so at least three prefixes with evenly spread writes are needed (3 × 3,500 = 10,500).

**Why not the others:**
- B: Two prefixes support about 7,000 writes per second.
- C: Ten prefixes work but aren't the minimum.
- D: One prefix supports about 3,500 writes per second.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance.html

---

### Q40
**Answer:** C

**Why C:** s3:ObjectRestore:Completed fires when the temporary restored copy of an archived object is ready to read.

**Why not the others:**
- A: A restore doesn't create a new object with a PUT, so ObjectCreated:Put doesn't fire.
- B: LifecycleTransition fires when lifecycle changes an object's storage class, not when a restore finishes.
- D: ObjectRemoved:Delete fires on deletes.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html

---

### Q41
**Answer:** B

**Why B:** A single lifecycle rule can't move objects out of a class before that class's minimum storage duration. Glacier Instant Retrieval has a 90-day minimum, so the Deep Archive transition must come at least 90 days after the day-30 transition, which is day 120 or later.

**Why not the others:**
- A: Adding Standard-IA doesn't remove the Glacier Instant Retrieval constraint.
- C: Versioning isn't related to transition timing.
- D: This changes the design rather than fixing the rule, and Intelligent-Tiering can't be combined this way to reach Deep Archive at day 60 either.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html

---

### Q42
**Answer:** D

**Why D:** S3 Batch Operations has a built-in replace all object tags operation. One job covers all 300 million objects, with retries, progress tracking and a completion report.

**Why not the others:**
- A: Lifecycle rules can't change tags.
- B: Event notifications only fire for new events and don't change existing objects.
- C: A custom script works but needs engineering for scale, throttling, retries and tracking.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-put-object-tagging.html

---

### Q43
**Answer:** A

**Why A:** Storage Lens can send a daily metrics export in CSV or Parquet to an S3 bucket, where Athena can query it and join it with other data. Since December 2025, the metrics can also be exported to an AWS-managed S3 table bucket, which Athena can query as well. Either way the answer is a metrics export.

**Why not the others:**
- B: Server access logs record individual requests, not Storage Lens metrics.
- C: Storage Class Analysis exports contain access-pattern analysis, not Storage Lens metrics.
- D: Storage Lens dashboards don't write to CloudWatch Logs. CloudWatch publishing creates metrics, not logs.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_view_metrics_export.html

---

### Q44
**Answer:** B, D

**Why B and D:** A 503 Slow Down means the request rate is above what the partition can handle right now. Retrying with exponential backoff gives S3 time to scale (B). Spreading keys over more prefixes raises the total request rate the bucket can handle (D).

**Why not the others:**
- A: Versioning doesn't increase capacity and can add to 503 errors on heavily overwritten keys.
- C: Transfer Acceleration doesn't change request-rate limits.
- E: A larger instance doesn't change S3's per-prefix limits.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance.html

---

### Q45
**Answer:** A, C

**Why A and C:** Expiring noncurrent versions removes old versions that are still billed (A). Aborting incomplete multipart uploads removes parts of failed uploads that are also billed (C). Both are lifecycle actions.

**Why not the others:**
- B: Replication Time Control adds cost and is about replication speed.
- D: Requester Pays for internal applications only moves cost between internal accounts and doesn't reduce stored data.
- E: Transfer Acceleration adds transfer charges.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-configuration-examples.html

---

### Q46
**Answer:** C

**Why C:** Putting an SQS queue between S3 and Lambda absorbs the bursts. The maximum concurrency setting on the SQS event source limits how many function instances run at once, so the database isn't overwhelmed, and messages wait in the queue until they are processed.

**Why not the others:**
- A: More memory makes each invocation faster but doesn't limit concurrency.
- B: Transfer Acceleration affects upload speed, not processing.
- D: Daily batches add a long delay and still need throttling to protect the database.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-scaling.html

---

### Q47
**Answer:** B

**Why B:** Transfer Acceleration sends client traffic to the nearest edge location, and from there over the optimised AWS global network to the bucket's Region.

**Why not the others:**
- A: It doesn't cache objects or copy them to another Region.
- C: It doesn't compress data.
- D: It doesn't split objects across buckets. Multipart upload splits objects into parts within one bucket.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html

---

### Q48
**Answer:** D

**Why D:** Intelligent-Tiering moves objects between access tiers automatically as their access patterns change, with no analysis, lifecycle rules or retrieval fees.

**Why not the others:**
- A: Storage Class Analysis and lifecycle rules need staff time and ongoing maintenance, and changing patterns make fixed rules go stale.
- B: Standard-IA adds retrieval fees for objects that turn out to be read often.
- C: One Zone-IA adds retrieval fees and the risk of losing an AZ.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-overview.html

---

### Q49
**Answer:** B, C

**Why B and C:** Lifecycle rule filters can use a key prefix, object tags, object size (greater than or less than) or a combination of these.

**Why not the others:**
- A: Lifecycle can't filter on who uploaded the object.
- D: Lifecycle can't filter on the Content-Type header or other metadata.
- E: Lifecycle actions are based on age since creation (or since becoming noncurrent), not on last access. Intelligent-Tiering is the feature that reacts to access.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/intro-lifecycle-rules.html

---

### Q50
**Answer:** A, D

**Why A and D:** Sending object-created events to an SQS standard queue keeps each event stored durably (up to 14 days) until a worker processes it, so an hour of downtime loses nothing (A). A dead-letter queue with a maximum receive count moves messages that keep failing aside for investigation (D).

**Why not the others:**
- B: Polling with LIST is inefficient, costs requests and is hard to make reliable.
- C: S3 can't send events directly to FIFO queues.
- E: Storage Lens gives daily aggregate metrics, not per-object events.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/ways-to-add-notification-config-to-bucket.html

---
