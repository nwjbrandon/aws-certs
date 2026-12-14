# Questions: Amazon S3: Advanced (Lifecycle, Events, Performance, Batch, Storage Lens)

SAA-C03 · Module 11 · 50 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 4.1 · **Difficulty:** easy

A company writes application logs to an S3 bucket under the logs/ prefix. Logs are queried often during the first 90 days, are almost never needed after that, and must be deleted after 1 year. Which solution meets these requirements with the LEAST operational overhead?

- A. Run a nightly AWS Lambda function that copies logs older than 90 days to S3 Glacier Flexible Retrieval and deletes logs older than 1 year.
- B. Create an S3 Lifecycle rule for the logs/ prefix that transitions objects to S3 Glacier Flexible Retrieval after 90 days and expires them after 365 days.
- C. Enable S3 Intelligent-Tiering and configure it to delete objects after 365 days.
- D. Use S3 Batch Operations every month to change the storage class and delete old objects.

---

### Q2
**Task:** 4.1 · **Difficulty:** medium

A social app stores profile photos in Amazon S3, and an application generates thumbnails from them. Thumbnails can be regenerated at any time and are needed for 60 days only. Source photos must be available immediately for 60 days, and after that users accept waiting up to 6 hours. Which combination of actions is the MOST cost-effective? (Choose two.)

- A. Store source photos in S3 Standard with a lifecycle rule that transitions them to S3 Glacier Flexible Retrieval after 60 days.
- B. Store source photos in S3 Standard with a lifecycle rule that transitions them to S3 Glacier Deep Archive after 60 days.
- C. Store thumbnails in S3 Glacier Instant Retrieval and expire them after 60 days.
- D. Store thumbnails in S3 One Zone-IA and expire them after 60 days.
- E. Store thumbnails in S3 Standard with versioning enabled and no expiration.

---

### Q3
**Task:** 4.1 · **Difficulty:** hard

A company policy says deleted S3 objects must be recoverable immediately for 30 days. Between 30 and 365 days after deletion, they must still be recoverable within 48 hours. After 365 days they can be removed permanently. Deletions are rare. Which design is the MOST cost-effective?

- A. Enable Cross-Region Replication with delete marker replication and a lifecycle rule on the destination bucket.
- B. Take daily AWS Backup snapshots of the bucket and keep them for 365 days in S3 Standard.
- C. Enable versioning; add lifecycle rules that transition noncurrent versions to S3 Standard-IA, then to S3 Glacier Deep Archive 30 days after they become noncurrent, and permanently delete noncurrent versions after 365 days.
- D. Enable versioning; add a lifecycle rule that moves current versions to S3 Glacier Deep Archive after 30 days.

---

### Q4
**Task:** 4.1 · **Difficulty:** medium

A media company uploads large video files to Amazon S3 with multipart upload. Many uploads fail midway because of unstable connections. The finance team notices storage charges that are higher than the size of the completed objects. What should a solutions architect do to stop paying for this hidden storage?

- A. Enable S3 Versioning so failed uploads are stored as noncurrent versions.
- B. Enable S3 Transfer Acceleration on the bucket.
- C. Switch the uploads to single PUT requests.
- D. Add a lifecycle rule that aborts incomplete multipart uploads 7 days after they are initiated.

---

### Q5
**Task:** 4.1 · **Difficulty:** medium

A company has 300 TB of objects in S3 Standard and wants to move objects to S3 Standard-IA when they are no longer read often. The company doesn't know when that happens and wants data to support the lifecycle rule. Which feature should it use?

- A. S3 Storage Class Analysis
- B. S3 Inventory
- C. S3 Replication metrics
- D. AWS Trusted Advisor

---

### Q6
**Task:** 4.1 · **Difficulty:** easy

A genomics institute publishes a 2 PB dataset in an S3 bucket for researchers at other organizations, who download it with their own AWS accounts. The institute's data transfer bill has become too high. The institute wants the researchers to pay for their downloads. What should a solutions architect recommend?

- A. Move the dataset to S3 Glacier Deep Archive.
- B. Put Amazon CloudFront in front of the bucket.
- C. Enable Requester Pays on the bucket.
- D. Enable S3 Transfer Acceleration.

---

### Q7
**Task:** 4.1 · **Difficulty:** medium

A bucket has Requester Pays enabled. Some users report that their downloads fail with 403 Forbidden, while researchers using the AWS CLI from their own accounts succeed. Which explanation is MOST likely?

- A. Requester Pays buckets can only be read from the same AWS Region.
- B. The failing users are sending anonymous requests or not including the request-payer header, which Requester Pays doesn't allow.
- C. Requester Pays buckets require S3 Transfer Acceleration.
- D. The bucket owner must enable versioning for Requester Pays to work.

---

### Q8
**Task:** 2.1 · **Difficulty:** easy

An e-commerce site uploads product images to an S3 bucket. Each time an image is uploaded, a resized web version must be created automatically. The company wants a serverless solution with the LEAST operational overhead. What should a solutions architect do?

- A. Run a cron job on an EC2 instance that lists the bucket every minute.
- B. Use S3 Batch Operations to process new images every hour.
- C. Enable S3 Inventory and process the daily report.
- D. Configure an S3 Event Notification for s3:ObjectCreated:* events that invokes an AWS Lambda function.

---

### Q9
**Task:** 2.1 · **Difficulty:** medium

A developer configures an S3 Event Notification that sends s3:ObjectCreated events to an Amazon SQS standard queue. Saving the configuration fails with an error that the destination can't be validated. What should the developer do?

- A. Add a statement to the SQS queue's access policy that allows the s3.amazonaws.com service principal to send messages, scoped to the bucket's ARN.
- B. Attach an IAM role with sqs:SendMessage permission to the S3 bucket.
- C. Change the queue to an SQS FIFO queue.
- D. Enable server-side encryption on the bucket.

---

### Q10
**Task:** 2.1 · **Difficulty:** medium

A company must process uploaded order files in the exact order they arrive for each customer, without duplicates, using an Amazon SQS FIFO queue. The developer finds that an S3 Event Notification can't use the FIFO queue as a destination. Which solution meets the requirement?

- A. Use an SQS standard queue and sort the messages in the consumer.
- B. Send the events to an Amazon SNS standard topic subscribed by the FIFO queue.
- C. Enable Amazon EventBridge notifications on the bucket and create an EventBridge rule that targets the SQS FIFO queue.
- D. Use S3 Replication to copy objects to a second bucket that sends events to the FIFO queue.

---

### Q11
**Task:** 2.1 · **Difficulty:** hard

A video platform wants to start an AWS Step Functions workflow only when an uploaded object is larger than 1 GB and has a key ending in .mp4. The company also wants to keep a copy of all S3 events so it can replay them later after fixing bugs. Which solution meets these requirements with the LEAST custom code?

- A. Send S3 Event Notifications to a Lambda function that checks the size and starts the workflow, and log events to Amazon CloudWatch Logs.
- B. Enable Amazon EventBridge for the bucket, create a rule that matches the object size and key suffix and targets the state machine, and create an event archive.
- C. Send S3 Event Notifications with a .mp4 suffix filter directly to Step Functions.
- D. Configure S3 Inventory and have Step Functions read the daily report.

---

### Q12
**Task:** 2.1 · **Difficulty:** medium

Three independent services must each receive a message whenever a new object is uploaded to the incoming/ prefix of a bucket: a virus scanner, a metadata indexer and an audit logger. Each service reads from its own SQS queue. The developer's attempt to create three event notifications with the same prefix and event type was rejected. What should a solutions architect recommend?

- A. Create three buckets and replicate objects between them.
- B. Use three different suffix filters so the configurations don't overlap.
- C. Point the notification at one SQS queue and have the three services share it.
- D. Send the event notification to an Amazon SNS topic and subscribe the three SQS queues to the topic.

---

### Q13
**Task:** 3.1 · **Difficulty:** medium

An IoT ingestion service writes about 9,000 objects per second to one S3 bucket, all under the single prefix data/. The service receives many HTTP 503 Slow Down errors. Which change will MOST improve write throughput?

- A. Distribute the objects across multiple prefixes, for example by adding a device-based or hash-based prefix to each key.
- B. Enable S3 Transfer Acceleration.
- C. Enable S3 Versioning on the bucket.
- D. Move the bucket to another Region.

---

### Q14
**Task:** 3.1 · **Difficulty:** easy

What is the baseline number of GET/HEAD requests per second that an application can achieve for each prefix in an S3 bucket?

- A. 100
- B. 3,500
- C. 5,500
- D. 55,000

---

### Q15
**Task:** 3.1 · **Difficulty:** medium

A read-heavy application spreads its objects evenly across four prefixes in one S3 bucket: a/, b/, c/ and d/. Approximately how many GET requests per second can the application achieve at baseline?

- A. 5,500
- B. 22,000
- C. 14,000
- D. 3,500

---

### Q16
**Task:** 3.1 · **Difficulty:** medium

A company's bucket is in us-east-1. Field offices in Australia and Southeast Asia upload multi-gigabyte survey files to it over the internet, and the uploads are slow. What should a solutions architect do to improve upload speed with minimal changes?

- A. Create a bucket in each Region and use Same-Region Replication.
- B. Enable S3 Versioning on the bucket.
- C. Use byte-range fetches for the uploads.
- D. Enable S3 Transfer Acceleration on the bucket and use the accelerate endpoint for uploads.

---

### Q17
**Task:** 3.1 · **Difficulty:** medium

An application uploads 2 GB files to Amazon S3 over an unreliable network. When a connection drops, the whole upload restarts from the beginning, and some uploads take hours. What should the developer do?

- A. Use multipart upload so parts are uploaded in parallel and only failed parts are retried.
- B. Use byte-range fetches.
- C. Compress the files with gzip before a single PUT.
- D. Move the bucket to S3 One Zone-IA.

---

### Q18
**Task:** 3.1 · **Difficulty:** medium

An analytics job on EC2 instances in the same Region as a bucket downloads 50 GB objects one at a time with a single GET request each. The job needs to finish faster. Which approach will MOST improve download throughput?

- A. Enable S3 Transfer Acceleration.
- B. Move the objects to S3 Glacier Instant Retrieval.
- C. Use parallel byte-range GET requests for different parts of each object.
- D. Enable S3 Requester Pays.

---

### Q19
**Task:** 3.1 · **Difficulty:** easy

A catalog service must read the first 4 KB header of millions of large image files to extract metadata. It doesn't need the rest of each file. How can the service minimise the data it downloads?

- A. Use S3 Select on each object.
- B. Use a GET request with a Range header that requests only the first 4 KB.
- C. Store the headers as object tags.
- D. Enable S3 Transfer Acceleration.

---

### Q20
**Task:** 2.1 · **Difficulty:** medium

A company discovered that 400 million older objects in a bucket were uploaded without server-side encryption under an old policy. It now needs to encrypt all of them with SSE-KMS and receive a report of any objects that fail. Which solution requires the LEAST operational effort?

- A. Write a script that lists the bucket and copies each object onto itself.
- B. Enable default encryption with SSE-KMS on the bucket, which re-encrypts existing objects.
- C. Use S3 Replication to copy the objects to a new encrypted bucket.
- D. Generate an S3 Inventory report, filter it to the unencrypted objects, and run an S3 Batch Operations job that copies the objects in place with SSE-KMS.

---

### Q21
**Task:** 2.1 · **Difficulty:** medium

A company must run custom validation code against each of 80 million existing objects in Amazon S3 and write the results to a database. The company wants S3 to manage retries and progress tracking. What should a solutions architect use?

- A. An S3 Batch Operations job that invokes an AWS Lambda function for each object
- B. An S3 Event Notification for s3:ObjectCreated events
- C. An S3 Lifecycle rule with a custom action
- D. S3 Storage Lens advanced metrics

---

### Q22
**Task:** 2.1 · **Difficulty:** medium

A security team needs a list of every object in a bucket with billions of objects, showing each object's encryption status and storage class, so it can query the list with SQL. Which approach is the MOST efficient?

- A. Call ListObjectsV2 and HeadObject for every object from an EC2 instance.
- B. Use S3 Storage Class Analysis.
- C. Configure S3 Inventory to deliver a Parquet report and query it with Amazon Athena.
- D. Enable S3 server access logging.

---

### Q23
**Task:** 4.1 · **Difficulty:** medium

A company has 250 AWS accounts in AWS Organizations and thousands of buckets. The storage team wants a single view of storage usage and growth across all accounts and Regions, and wants to find buckets that don't have versioning enabled. Which solution meets these requirements with the LEAST effort?

- A. Enable AWS Config in every account and build a custom dashboard.
- B. Create an organization-level S3 Storage Lens dashboard.
- C. Configure S3 Inventory on every bucket and query the reports.
- D. Use Amazon CloudWatch BucketSizeBytes metrics in each account.

---

### Q24
**Task:** 4.1 · **Difficulty:** medium

A storage team uses the free S3 Storage Lens metrics. It now needs 12 months of historical data for trend analysis, prefix-level usage metrics, and CloudWatch alarms on Storage Lens metrics. What should the team do?

- A. Export the free metrics every day and keep them in a bucket.
- B. Create a second free dashboard with a longer retention period.
- C. Enable S3 Storage Class Analysis.
- D. Upgrade the dashboard to advanced metrics and recommendations, with CloudWatch publishing and prefix aggregation enabled.

---

### Q25
**Task:** 4.1 · **Difficulty:** easy

An administrator wants to remove the S3 Storage Lens default dashboard from an account. What can the administrator do?

- A. Disable the dashboard; the default dashboard can't be deleted.
- B. Delete the dashboard from the S3 console.
- C. Delete the dashboard with the AWS CLI.
- D. Nothing; the default dashboard can't be disabled or deleted.

---

### Q26
**Task:** 4.1 · **Difficulty:** medium

A FinOps team suspects that several buckets across the organization contain large amounts of storage from incomplete multipart uploads. Which tool will identify these buckets MOST easily?

- A. S3 Storage Class Analysis
- B. S3 Event Notifications
- C. S3 Storage Lens cost optimization metrics
- D. S3 Transfer Acceleration speed comparison tool

---

### Q27
**Task:** 4.1 · **Difficulty:** hard

A versioned bucket has a lifecycle rule that expires current versions 30 days after creation. Months later, the bucket's storage size hasn't gone down. What should a solutions architect add?

- A. A rule that transitions current versions to S3 Glacier Deep Archive.
- B. A NoncurrentVersionExpiration action, plus removal of expired object delete markers.
- C. S3 Transfer Acceleration.
- D. An S3 Batch Operations job that replaces object tags.

---

### Q28
**Task:** 4.1 · **Difficulty:** medium

A shared bucket holds data for many projects. When a project ends, its objects are tagged Project-Status=Closed. Only these objects should move to S3 Glacier Deep Archive 30 days after creation. Which solution meets this requirement?

- A. A lifecycle rule with a prefix filter of closed/
- B. Storage Class Analysis filtered by the tag
- C. S3 Intelligent-Tiering with the Deep Archive Access tier
- D. A lifecycle rule with an object tag filter of Project-Status=Closed

---

### Q29
**Task:** 4.1 · **Difficulty:** medium

A lifecycle rule moved old reports to S3 Glacier Deep Archive. A business unit now needs some of these reports back permanently in S3 Standard. How can this be done?

- A. Restore the objects, then copy them over themselves with the S3 Standard storage class.
- B. Create a lifecycle rule that transitions objects from S3 Glacier Deep Archive to S3 Standard.
- C. Change the storage class in the object properties without restoring.
- D. Use S3 Transfer Acceleration to download and re-upload the objects.

---

### Q30
**Task:** 4.1 · **Difficulty:** hard

A team plans a lifecycle rule that transitions millions of 10-50 KB objects from S3 Standard to S3 Glacier Flexible Retrieval after 90 days to save money. What is the main cost concern a solutions architect should raise?

- A. Lifecycle rules can only transition objects that are larger than 1 MB, so the rule will fail.
- B. Each transition is billed as a request per object, and each archived object adds about 40 KB of metadata billed at Standard and Glacier rates, so for small objects the costs can exceed the savings.
- C. The bucket must have versioning enabled, which doubles the storage cost.
- D. Glacier Flexible Retrieval only accepts objects uploaded with multipart upload, so each object must be re-uploaded.

---

### Q31
**Task:** 4.1 · **Difficulty:** medium

A CI system writes build artifacts to Amazon S3. Each artifact is downloaded a few times on the day it is created and deleted after 14 days. An engineer proposes a lifecycle rule that moves the artifacts to S3 Standard-IA as early as possible to save money. What should a solutions architect recommend?

- A. Transition the artifacts to S3 Standard-IA on day 1.
- B. Keep the artifacts in S3 Standard and only add an expiration action at 14 days.
- C. Transition the artifacts to S3 Glacier Instant Retrieval on day 1.
- D. Transition the artifacts to S3 One Zone-IA on day 1.

---

### Q32
**Task:** 3.1 · **Difficulty:** hard

Engineers in offices on several continents upload 20-50 GB simulation files to a single S3 bucket in eu-west-1. Uploads are slow and often fail. Which combination of actions will MOST improve upload speed and reliability? (Choose two.)

- A. Use multipart upload with parallel part uploads.
- B. Use byte-range fetches.
- C. Enable S3 Versioning.
- D. Move the bucket to S3 Express One Zone.
- E. Enable S3 Transfer Acceleration and upload through the accelerate endpoint.

---

### Q33
**Task:** 2.1 · **Difficulty:** medium

Which destinations can an S3 Event Notification configuration send events to directly, without Amazon EventBridge? (Choose three.)

- A. Amazon Kinesis Data Streams
- B. Amazon SNS topic
- C. Amazon SQS standard queue
- D. AWS Step Functions state machine
- E. AWS Lambda function
- F. Amazon Data Firehose stream

---

### Q34
**Task:** 2.1 · **Difficulty:** medium

A Lambda function processes S3 Event Notifications and inserts a row into a database for each new object. Occasionally the same object appears twice in the database. What should the developer do?

- A. Switch the destination to an SQS FIFO queue directly from S3.
- B. Enable S3 Versioning so that duplicates are ignored.
- C. Reduce the Lambda function's timeout.
- D. Make the processing idempotent, for example by using the object key and version ID or sequencer as a unique key.

---

### Q35
**Task:** 4.1 · **Difficulty:** medium

What does S3 Storage Class Analysis provide?

- A. Recommendations on when to transition objects from S3 Standard to S3 Standard-IA, based on observed access patterns
- B. Automatic movement of objects to cheaper storage classes
- C. Recommendations for moving objects to S3 Glacier Deep Archive
- D. An organization-wide dashboard of storage across all accounts

---

### Q36
**Task:** 3.1 · **Difficulty:** medium

An application on EC2 instances in us-west-2 downloads many large objects from a bucket in us-west-2 and needs higher throughput. An engineer suggests S3 Transfer Acceleration. What should a solutions architect recommend instead?

- A. Enable Transfer Acceleration, because it speeds up all transfers.
- B. Move the bucket to another Region.
- C. Increase parallelism with multiple connections and byte-range GETs, because Transfer Acceleration helps long-distance transfers rather than same-Region access.
- D. Use S3 Requester Pays.

---

### Q37
**Task:** 2.1 · **Difficulty:** hard

A company must bring back 30 million objects from S3 Glacier Deep Archive into S3 Standard for a legal case. It wants a managed process with retries and a completion report, and the lowest retrieval cost. What should a solutions architect do?

- A. Write a script that calls RestoreObject with Expedited retrieval for each object.
- B. Run an S3 Batch Operations restore job with the Bulk retrieval tier, then run a Batch Operations copy job that writes the restored objects to S3 Standard.
- C. Create a lifecycle rule that transitions the objects back to S3 Standard.
- D. Enable S3 Transfer Acceleration and download the objects.

---

### Q38
**Task:** 4.1 · **Difficulty:** medium

A research bucket has Requester Pays enabled. Who pays for storing the objects?

- A. The requesters, in proportion to their downloads
- B. AWS, because Requester Pays buckets are free to store
- C. Split evenly between the bucket owner and the requesters
- D. The bucket owner

---

### Q39
**Task:** 3.1 · **Difficulty:** medium

A logging service needs to write about 10,000 objects per second to a bucket. Each prefix supports at least 3,500 write requests per second. What is the minimum number of prefixes, with evenly distributed writes, that the service should use?

- A. 3
- B. 2
- C. 10
- D. 1

---

### Q40
**Task:** 2.1 · **Difficulty:** medium

A compliance team restores archived objects from S3 Glacier Flexible Retrieval. A downstream process must start automatically as soon as each restored copy is available. Which event type should trigger the process?

- A. s3:ObjectCreated:Put
- B. s3:LifecycleTransition
- C. s3:ObjectRestore:Completed
- D. s3:ObjectRemoved:Delete

---

### Q41
**Task:** 4.1 · **Difficulty:** hard

A solutions architect writes a single lifecycle rule that transitions objects to S3 Glacier Instant Retrieval after 30 days and to S3 Glacier Deep Archive after 60 days. S3 rejects the configuration. What change will fix the rule?

- A. Transition to S3 Standard-IA first.
- B. Set the Deep Archive transition to at least 120 days after creation, because Glacier Instant Retrieval has a 90-day minimum storage duration.
- C. Enable S3 Versioning on the bucket.
- D. Use S3 Intelligent-Tiering instead of Glacier Instant Retrieval.

---

### Q42
**Task:** 2.1 · **Difficulty:** medium

A company reorganised its cost centers and must replace the CostCenter tag on 300 million existing objects. Which solution requires the LEAST operational effort?

- A. Create a lifecycle rule that rewrites tags.
- B. Use S3 Event Notifications to update tags.
- C. Write a multithreaded script on an EC2 instance that calls PutObjectTagging.
- D. Run an S3 Batch Operations job with the replace all object tags operation.

---

### Q43
**Task:** 4.1 · **Difficulty:** medium

A FinOps team wants to combine daily S3 Storage Lens metrics with its own cost data and query them with SQL in Amazon Athena. What should the team configure?

- A. A daily Storage Lens metrics export in Parquet or CSV format, then query the export with Athena.
- B. S3 server access logs.
- C. S3 Storage Class Analysis exports.
- D. Amazon CloudWatch Logs Insights queries on the Storage Lens dashboard.

---

### Q44
**Task:** 3.1 · **Difficulty:** medium

An application that writes to Amazon S3 at high rates receives intermittent HTTP 503 Slow Down responses. Which actions should a solutions architect recommend? (Choose two.)

- A. Enable S3 Versioning.
- B. Retry failed requests with exponential backoff.
- C. Enable S3 Transfer Acceleration.
- D. Spread the object keys across more prefixes.
- E. Switch to a larger EC2 instance type.

---

### Q45
**Task:** 4.1 · **Difficulty:** medium

A versioned bucket for a document management system has growing storage costs. Analysis shows large amounts of noncurrent versions older than 90 days and many incomplete multipart uploads. Which lifecycle actions will reduce cost? (Choose two.)

- A. Expire noncurrent versions 90 days after they become noncurrent.
- B. Enable S3 Replication Time Control.
- C. Abort incomplete multipart uploads after 7 days.
- D. Enable Requester Pays for internal applications.
- E. Enable S3 Transfer Acceleration.

---

### Q46
**Task:** 2.1 · **Difficulty:** hard

Partners upload thousands of files to Amazon S3 in sudden bursts. An S3 Event Notification invokes a Lambda function for each file, and the function writes to a database that can handle only 50 concurrent connections. During bursts the database is overwhelmed. Which solution protects the database while still processing every file?

- A. Increase the Lambda function's memory.
- B. Enable S3 Transfer Acceleration.
- C. Send the events to an Amazon SQS queue and have the Lambda function consume from the queue with a maximum concurrency setting.
- D. Use S3 Batch Operations once a day.

---

### Q47
**Task:** 3.1 · **Difficulty:** easy

How does S3 Transfer Acceleration speed up transfers?

- A. It caches objects in a second Region.
- B. It routes data through the nearest edge location and then over the AWS network to the bucket's Region.
- C. It compresses objects automatically.
- D. It splits objects into parts and uploads them to several buckets.

---

### Q48
**Task:** 4.1 · **Difficulty:** medium

A small company stores 80 TB in S3 Standard. Access patterns are unknown and change often, and the company has no staff to analyse access data or maintain lifecycle rules. Which option reduces cost with the LEAST operational effort?

- A. Run S3 Storage Class Analysis and write lifecycle rules from its findings.
- B. Move all data to S3 Standard-IA.
- C. Move all data to S3 One Zone-IA.
- D. Use S3 Intelligent-Tiering.

---

### Q49
**Task:** 4.1 · **Difficulty:** easy

Which filters can an S3 Lifecycle rule use to select the objects it applies to? (Choose two.)

- A. The IAM user who uploaded the object
- B. A key prefix
- C. Object tags
- D. The object's Content-Type header
- E. The date the object was last read

---

### Q50
**Task:** 2.1 · **Difficulty:** medium

A company processes files uploaded to Amazon S3 with a fleet of EC2 workers. No upload may be lost, even if workers are down for an hour, and files that fail processing repeatedly must be set aside for investigation. Which combination of actions meets these requirements? (Choose two.)

- A. Configure an S3 Event Notification that sends s3:ObjectCreated events to an Amazon SQS standard queue that the workers poll.
- B. Have the workers call ListObjectsV2 every minute to find new files.
- C. Configure an S3 Event Notification that sends events directly to an SQS FIFO queue.
- D. Configure a dead-letter queue with a maximum receive count on the SQS queue.
- E. Use S3 Storage Lens to track new uploads.

---
