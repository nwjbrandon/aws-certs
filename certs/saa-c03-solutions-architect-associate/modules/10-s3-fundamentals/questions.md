# Questions: Amazon S3: Fundamentals and Storage Classes

SAA-C03 · Module 10 · 63 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 4.1 · **Difficulty:** easy

A company stores user-generated content in Amazon S3. Some objects are read heavily for a few days, others are never read again, and some become popular again months later. The company can't predict which objects will be accessed and doesn't want to pay retrieval fees. Which storage class is the MOST cost-effective?

- A. S3 Standard-IA
- B. S3 Glacier Instant Retrieval
- C. S3 Intelligent-Tiering
- D. S3 One Zone-IA

---

### Q2
**Task:** 4.1 · **Difficulty:** easy

A bank must keep scanned loan documents for 10 years to meet regulatory requirements. The documents are almost never read. When an auditor asks for them, the bank has up to 2 days to produce them. Which storage class meets these requirements at the LOWEST cost?

- A. S3 Glacier Deep Archive
- B. S3 Glacier Flexible Retrieval
- C. S3 Glacier Instant Retrieval
- D. S3 Standard-IA

---

### Q3
**Task:** 4.1 · **Difficulty:** medium

A hospital stores medical imaging files in Amazon S3. Each file is opened about once every three months, when a patient returns for a follow-up. When a doctor opens a file, it must load in milliseconds. The files must be kept for at least 5 years and must survive the loss of an Availability Zone. Which storage class is the MOST cost-effective?

- A. S3 Standard
- B. S3 One Zone-IA
- C. S3 Glacier Flexible Retrieval
- D. S3 Glacier Instant Retrieval

---

### Q4
**Task:** 4.1 · **Difficulty:** medium

A company already keeps its primary backups on premises and in S3 Standard in another Region. It wants an additional low-cost copy in Amazon S3 that it can read within milliseconds if needed. If the copy is lost, it can be recreated from the primary backups. Which storage class should the company use?

- A. S3 Standard-IA
- B. S3 One Zone-IA
- C. S3 Intelligent-Tiering
- D. S3 Express One Zone

---

### Q5
**Task:** 2.2 · **Difficulty:** medium

Several teams share an Amazon S3 bucket of design files. Last week a user overwrote an important file with an empty one, and another user deleted a folder by mistake. The company wants to be able to recover earlier versions of any object after an overwrite or delete. What should a solutions architect do?

- A. Enable S3 Transfer Acceleration on the bucket.
- B. Configure S3 Same-Region Replication to a second bucket without versioning.
- C. Enable S3 Versioning on the bucket.
- D. Use S3 Object Ownership with the bucket owner enforced setting.

---

### Q6
**Task:** 2.2 · **Difficulty:** medium

A company must keep a copy of all new objects that are written to a bucket in us-east-1 in a bucket in eu-west-1 for disaster recovery. Which steps are required to set this up?

- A. Enable versioning on both buckets and create a Cross-Region Replication rule with an IAM role that Amazon S3 can assume.
- B. Enable versioning on the source bucket only and create a Same-Region Replication rule.
- C. Enable S3 Transfer Acceleration on both buckets and create a lifecycle rule that copies objects.
- D. Create an S3 event notification that triggers a copy on every PUT; versioning is not required.

---

### Q7
**Task:** 2.2 · **Difficulty:** medium

A company enabled Cross-Region Replication on a bucket that already held 40 million objects. New objects are replicating correctly, but none of the existing objects appear in the destination bucket. What is the MOST efficient way to replicate the existing objects?

- A. Delete and re-create the replication rule.
- B. Use the AWS CLI on an EC2 instance to run aws s3 sync between the buckets.
- C. Enable S3 Replication Time Control on the existing rule.
- D. Run an S3 Batch Replication job for the existing objects.

---

### Q8
**Task:** 2.2 · **Difficulty:** hard

A company replicates bucket A (us-east-1) to bucket B (us-west-2) with a replication rule. It also set up a replication rule from bucket B to bucket C (eu-west-1). Objects written to bucket A appear in bucket B but never in bucket C. The company needs every object written to bucket A to reach both B and C. What should a solutions architect do?

- A. Enable S3 Replication Time Control on the rule from bucket B to bucket C.
- B. Add a second replication rule on bucket A with bucket C as the destination.
- C. Enable delete marker replication on bucket B.
- D. Turn on versioning on bucket C and wait for the next replication cycle.

---

### Q9
**Task:** 1.3 · **Difficulty:** easy

An application running on Amazon EC2 instances needs to read and write objects in an S3 bucket in the same account. What is the MOST secure way to give the application access?

- A. Attach an IAM role with the required S3 permissions to the instances through an instance profile.
- B. Create an IAM user, generate access keys and store them in the application's configuration file.
- C. Make the bucket public and restrict access with a security group.
- D. Grant access with an object ACL for each object the application creates.

---

### Q10
**Task:** 1.3 · **Difficulty:** medium

An analytics team in account 111111111111 uses an IAM role to run reports. The reports must read objects from a bucket owned by account 222222222222. Which actions are required? (Choose two.)

- A. Add a bucket policy in account 222222222222 that allows the role in account 111111111111 to call s3:GetObject on the bucket's objects.
- B. Turn off S3 Block Public Access for the bucket in account 222222222222.
- C. Configure Same-Region Replication from the bucket to a bucket in account 111111111111.
- D. Attach an IAM policy to the role in account 111111111111 that allows s3:GetObject on the bucket's objects.
- E. Enable ACLs on the bucket and grant the account 111111111111 canonical ID READ on each object.

---

### Q11
**Task:** 1.3 · **Difficulty:** easy

A security team wants to make sure that no S3 bucket or object in a production account can ever be made public, including buckets that are created in the future. What should the team do?

- A. Add a bucket policy that denies s3:GetObject to anonymous users on every existing bucket.
- B. Enable default encryption with SSE-KMS on every bucket.
- C. Turn on all four S3 Block Public Access settings at the account level.
- D. Disable ACLs on every bucket with S3 Object Ownership.

---

### Q12
**Task:** 1.3 · **Difficulty:** medium

A marketing team enabled static website hosting on a new S3 bucket and uploaded index.html. When they browse to the website endpoint, they get HTTP 403 Forbidden. Which actions will fix the problem? (Choose two.)

- A. Enable S3 Versioning on the bucket.
- B. Turn off the S3 Block Public Access settings for this bucket.
- C. Add an error document named 403.html.
- D. Add a bucket policy that allows s3:GetObject for all principals on the bucket's objects.
- E. Enable S3 Transfer Acceleration.

---

### Q13
**Task:** 3.1 · **Difficulty:** medium

A company hosts a static marketing site in an S3 bucket using the website endpoint. Security now requires HTTPS with the company's own domain name and certificate, and the bucket must no longer be publicly accessible. Which solution meets these requirements?

- A. Enable HTTPS on the S3 website endpoint and upload the certificate to the bucket.
- B. Create a Route 53 alias record that points the domain to the website endpoint and enable DNSSEC.
- C. Use an Application Load Balancer with the bucket as a target and an ACM certificate.
- D. Put Amazon CloudFront in front of the bucket with an ACM certificate, use origin access control (OAC), and block public access on the bucket.

---

### Q14
**Task:** 3.1 · **Difficulty:** easy

A developer's script uses a single PUT request to upload an 80 GB database export to Amazon S3, and the request fails. What should the developer do?

- A. Use multipart upload.
- B. Compress the file to under 50 GB and retry the single PUT.
- C. Request a quota increase for the maximum object size.
- D. Upload the file to S3 Glacier Deep Archive, which accepts larger single PUTs.

---

### Q15
**Task:** 3.1 · **Difficulty:** medium

A research institute produces individual simulation output files of about 3 TB each. Scientists want each output stored as a single S3 object so that existing tools can read it by key, and uploads must be able to resume after network interruptions. Which approach should a solutions architect recommend?

- A. Split each file into 5 GB chunks and store each chunk as a separate object, because 5 GB is the maximum object size.
- B. Store the files in Amazon EFS, because Amazon S3 can't store objects larger than 1 TB.
- C. Upload each file as a single object using multipart upload.
- D. Upload each file with a single PUT request with S3 Transfer Acceleration enabled.

---

### Q16
**Task:** 3.1 · **Difficulty:** hard

A machine learning team runs training jobs on a fleet of GPU instances in one Availability Zone. Each job reads millions of small files many times, and the team needs single-digit millisecond latency and very high request rates. The source dataset is kept in S3 Standard and can be copied again if needed. Which storage solution gives the BEST performance for the training data?

- A. S3 Standard with S3 Transfer Acceleration
- B. S3 Express One Zone in a directory bucket in the same Availability Zone as the instances
- C. S3 Standard-IA with byte-range fetches
- D. S3 Intelligent-Tiering with the Archive Instant Access tier

---

### Q17
**Task:** 2.2 · **Difficulty:** easy

Which S3 storage class has the LOWEST designed availability?

- A. S3 Standard
- B. S3 Standard-IA
- C. S3 Glacier Instant Retrieval
- D. S3 One Zone-IA

---

### Q18
**Task:** 4.1 · **Difficulty:** medium

A team stores temporary build artifacts in Amazon S3 and deletes them after 7 days. To save money, an engineer moved new uploads to S3 Standard-IA, but the monthly bill went up. Which storage class should the team use for these objects?

- A. S3 Standard
- B. S3 Glacier Instant Retrieval
- C. S3 One Zone-IA
- D. S3 Glacier Flexible Retrieval

---

### Q19
**Task:** 4.1 · **Difficulty:** hard

An IoT platform writes about 50 million log records per day as individual 20 KB objects. The logs must be kept for 5 years for compliance. They are almost never read, and when they are, a retrieval time of up to 48 hours is acceptable. Which approach is the MOST cost-effective?

- A. Store each 20 KB object directly in S3 Glacier Deep Archive.
- B. Aggregate the records into large archive files (for example, one compressed file per hour) and store those in S3 Glacier Deep Archive.
- C. Store each 20 KB object in S3 Standard-IA.
- D. Store each 20 KB object in S3 Intelligent-Tiering with the Deep Archive Access tier enabled.

---

### Q20
**Task:** 1.3 · **Difficulty:** medium

A company's security policy states that data in an S3 bucket must never travel over unencrypted connections. How should a solutions architect enforce this?

- A. Enable default encryption with SSE-S3 on the bucket.
- B. Enable S3 Object Lock in compliance mode.
- C. Add a bucket policy that denies all S3 actions when the aws:SecureTransport condition key is false.
- D. Attach a security group to the bucket that only allows port 443.

---

### Q21
**Task:** 2.2 · **Difficulty:** medium

A user deleted a report from a versioned S3 bucket by using the console without specifying a version ID. The report no longer appears in the bucket listing. How can the company restore the report MOST quickly?

- A. Restore the bucket from the latest AWS Backup recovery point.
- B. Contact AWS Support to recover the deleted object.
- C. Copy the object from the destination bucket of a replication rule.
- D. Delete the delete marker that is now the current version of the object.

---

### Q22
**Task:** 2.2 · **Difficulty:** easy

A company enabled versioning on a bucket a year ago. To reduce costs, an administrator now suspends versioning. What happens to the object versions that already exist in the bucket?

- A. All noncurrent versions are deleted immediately.
- B. Existing versions remain in the bucket and continue to incur storage charges.
- C. Existing versions are moved to S3 Glacier Flexible Retrieval.
- D. The bucket returns to the unversioned state and every version ID becomes null.

---

### Q23
**Task:** 2.2 · **Difficulty:** medium

A company replicates a production bucket to a backup bucket in another Region. Delete marker replication is not enabled. An attacker with access to the source bucket permanently deletes specific object versions by version ID. What happens in the destination bucket?

- A. The object versions remain in the destination bucket, because deletes of specific versions are not replicated.
- B. The same object versions are deleted in the destination bucket within 15 minutes.
- C. Delete markers are added in the destination bucket.
- D. Replication stops until the deleted versions are restored in the source bucket.

---

### Q24
**Task:** 2.2 · **Difficulty:** hard

A financial company replicates trading records from a bucket in us-east-1 to a bucket in us-west-2. A regulator requires proof that new objects reach the second Region within 15 minutes, and the company wants to be alerted when replication falls behind. Which feature should the company enable?

- A. S3 Transfer Acceleration on the destination bucket
- B. S3 Batch Replication on a daily schedule
- C. S3 Replication Time Control with replication metrics and event notifications
- D. Amazon S3 Event Notifications for s3:ObjectCreated on the destination bucket

---

### Q25
**Task:** 1.3 · **Difficulty:** medium

A company receives data files from partners, who upload them with their own AWS accounts into the company's bucket. The company's analysts sometimes can't read these files because the partner accounts own the objects. The company wants to own every object in the bucket and manage access only with policies. What should a solutions architect do?

- A. Ask each partner to add a bucket-owner-full-control ACL to every upload.
- B. Set S3 Object Ownership on the bucket to bucket owner enforced.
- C. Enable S3 Versioning and copy each object onto itself after upload.
- D. Turn on S3 Block Public Access for the bucket.

---

### Q26
**Task:** 1.3 · **Difficulty:** medium

A company has 300 AWS accounts in AWS Organizations. A shared S3 bucket must be readable by any principal in any of the organization's accounts, including accounts added in the future, and by no one outside the organization. What is the SIMPLEST way to do this?

- A. List all 300 account IDs as principals in the bucket policy and update it when accounts are added.
- B. Create an IAM user in the bucket's account for each member account.
- C. Use object ACLs that grant read access to each account's canonical user ID.
- D. Add a bucket policy that allows s3:GetObject with the aws:PrincipalOrgID condition key set to the organization ID.

---

### Q27
**Task:** 4.1 · **Difficulty:** medium

A broadcaster archives raw footage in Amazon S3. Footage is rarely needed, but when a breaking story needs a clip, editors must have it within 5 minutes, and the request must not be rejected for lack of capacity. Which solution is the MOST cost-effective?

- A. S3 Glacier Flexible Retrieval with Expedited retrievals and purchased provisioned retrieval capacity
- B. S3 Glacier Deep Archive with Standard retrievals
- C. S3 Glacier Flexible Retrieval with Bulk retrievals
- D. S3 Standard

---

### Q28
**Task:** 4.1 · **Difficulty:** medium

A company must restore 500 TB of data from S3 Glacier Flexible Retrieval for a migration project. The project starts next week, so the data must be available within a day, and cost is the main concern. Which retrieval option should the company use?

- A. Expedited
- B. Standard
- C. Bulk
- D. Copy the objects directly to S3 Standard without a restore

---

### Q29
**Task:** 2.2 · **Difficulty:** medium

A company has application log buckets in five accounts, all in eu-central-1. The security team wants every new log object copied automatically into a central log bucket in a security account in the same Region. Which solution meets this requirement with the LEAST operational overhead?

- A. Cross-Region Replication to a bucket in eu-west-1
- B. Same-Region Replication from each log bucket to the central bucket
- C. A daily AWS Lambda function that copies new objects
- D. S3 Batch Operations copy jobs that run every hour

---

### Q30
**Task:** 4.1 · **Difficulty:** easy

An object stored in S3 Intelligent-Tiering has not been accessed for 30 consecutive days. Only the default automatic access tiers are enabled. What happens to the object?

- A. It is moved to the Archive Access tier.
- B. It is deleted unless a lifecycle rule prevents it.
- C. It stays in the Frequent Access tier until it is 90 days old.
- D. It is moved to the Infrequent Access tier.

---

### Q31
**Task:** 4.1 · **Difficulty:** medium

A company keeps 2 PB of research data in S3 Intelligent-Tiering. Most of it is untouched for many months, but the access pattern is unpredictable. Researchers say they can wait several hours for data that hasn't been used in over 6 months. Which actions would reduce storage cost further while keeping the data in Intelligent-Tiering? (Choose two.)

- A. Activate the optional Archive Access tier for objects not accessed for 180 days.
- B. Move the data to S3 One Zone-IA.
- C. Activate the optional Deep Archive Access tier for objects not accessed for a longer period, such as 365 days.
- D. Turn off the monitoring and automation charge for the bucket.
- E. Enable S3 Versioning on the bucket.

---

### Q32
**Task:** 1.3 · **Difficulty:** medium

An IAM policy grants a user s3:ListBucket and s3:GetObject with the single resource arn:aws:s3:::finance-data/*. The user can download objects when given their keys but gets Access Denied when listing the bucket. What is the cause?

- A. The bucket has S3 Block Public Access enabled.
- B. s3:ListBucket must be granted through an object ACL.
- C. s3:ListBucket applies to the bucket resource, so the policy must also include arn:aws:s3:::finance-data.
- D. The user needs s3:ListAllMyBuckets to list objects in any bucket.

---

### Q33
**Task:** 1.3 · **Difficulty:** hard

An IAM user's identity policy allows s3:* on all resources. The bucket policy of the archive bucket contains a statement that denies s3:DeleteObject to all principals when aws:MultiFactorAuthPresent is false. The user signs in without MFA and tries to delete an object in the archive bucket. What is the result?

- A. The delete succeeds, because the identity policy allows s3:*.
- B. The delete is denied, because an explicit deny overrides any allow.
- C. The delete succeeds, because bucket policies apply only to other accounts.
- D. The delete creates a delete marker but doesn't remove data.

---

### Q34
**Task:** 2.2 · **Difficulty:** medium

A European company must keep customer documents stored only within the EU (Frankfurt) Region. A new developer worries that Amazon S3 is a global service and might copy the data to other Regions. What should a solutions architect explain?

- A. Amazon S3 replicates all buckets to us-east-1 by default for durability.
- B. Data residency requires S3 Express One Zone, because standard buckets span Regions.
- C. The company must enable S3 Block Public Access to keep data in the Region.
- D. Objects stay in the Region where the bucket is created unless the company configures replication or copies them elsewhere.

---

### Q35
**Task:** 3.1 · **Difficulty:** easy

An application overwrites an existing S3 object and, immediately after the PUT succeeds, another process reads the same key. What does the read return?

- A. The new version of the object
- B. Either the old or the new version, because overwrites are eventually consistent
- C. An HTTP 404 error until replication finishes
- D. The old version for up to 15 minutes

---

### Q36
**Task:** 1.3 · **Difficulty:** easy

A company hosts a public static website on S3 and needs every object in the bucket to be readable by anyone. Which is the recommended way to grant this access?

- A. Set a public-read ACL on every object when it is uploaded.
- B. Create an IAM user named anonymous with s3:GetObject permission.
- C. Use a bucket policy that allows s3:GetObject for all principals on arn:aws:s3:::bucket-name/*.
- D. Enable S3 Transfer Acceleration, which makes objects public.

---

### Q37
**Task:** 4.1 · **Difficulty:** hard

A company has a 1 TB dataset that it reads in full once a month for a reconciliation job. Reads must take milliseconds, the data must survive the loss of an Availability Zone, and it is kept for several years. Which storage class is the MOST cost-effective?

- A. S3 Glacier Instant Retrieval
- B. S3 Standard-IA
- C. S3 Glacier Flexible Retrieval
- D. S3 One Zone-IA

---

### Q38
**Task:** 2.2 · **Difficulty:** medium

A data science team plans to move its only copy of a 400 TB curated training dataset from S3 Standard to S3 Express One Zone to speed up training. What is the MOST important risk to point out?

- A. S3 Express One Zone has lower designed durability than S3 Standard.
- B. S3 Express One Zone can't be accessed from EC2 instances.
- C. S3 Express One Zone objects must be restored before they can be read.
- D. Data in S3 Express One Zone is stored in a single Availability Zone and can be lost if that Availability Zone is destroyed, so a copy should remain in a multi-AZ storage class.

---

### Q39
**Task:** 3.1 · **Difficulty:** medium

A company created an S3 Express One Zone directory bucket named training--use1-az4--x-s3. Where should the company run its EC2 compute to get the lowest latency?

- A. In the Availability Zone whose AZ ID is use1-az4
- B. In any Availability Zone in us-east-1, because directory buckets span all zones
- C. In an AWS Local Zone outside us-east-1
- D. In the Availability Zone that has the name us-east-1a in every account

---

### Q40
**Task:** 1.3 · **Difficulty:** medium

An IAM user's policy allows s3:GetObject on arn:aws:s3:::reports/*. The reports bucket is in the same account, and its bucket policy doesn't mention the user at all. There are no deny statements anywhere. Can the user download objects from the bucket?

- A. No, because the bucket policy must also allow the user.
- B. No, because same-account access requires an ACL grant.
- C. Yes, because within one account an allow in either the IAM policy or the bucket policy is enough when there is no explicit deny.
- D. Yes, but only if the bucket has S3 Block Public Access turned off.

---

### Q41
**Task:** 2.2 · **Difficulty:** hard

A company wants to replicate objects from a bucket in account A (ap-southeast-2) to a bucket in account B (ap-northeast-1). Which steps are required? (Choose two.)

- A. Enable versioning on both the source and destination buckets.
- B. Enable S3 Transfer Acceleration on the source bucket.
- C. Move both buckets into the same Region.
- D. Add a bucket policy on the destination bucket that allows the replication IAM role from account A to replicate objects.
- E. Enable MFA Delete on the destination bucket.

---

### Q42
**Task:** 4.1 · **Difficulty:** medium

A company moved 100 TB of old backups to S3 Glacier Flexible Retrieval. Thirty days later it decided the data was no longer needed and deleted it. The next bill showed extra charges for the deleted data. What explains the charges?

- A. Glacier Flexible Retrieval charges a deletion fee per request.
- B. Glacier Flexible Retrieval has a 90-day minimum storage duration, so the remaining 60 days are billed.
- C. Deleted objects in Glacier are kept for 90 days in a recycle bin.
- D. Bulk retrievals were triggered automatically before deletion.

---

### Q43
**Task:** 3.1 · **Difficulty:** medium

A company wants www.example.com to serve a static site directly from an S3 website endpoint, with DNS hosted in Amazon Route 53. What is required?

- A. The bucket can have any name, and a Route 53 CNAME record must point to the bucket ARN.
- B. The bucket must be in us-east-1 and use S3 Express One Zone.
- C. A Route 53 MX record must point to the website endpoint.
- D. The bucket must be named www.example.com, and a Route 53 alias record must point to the bucket's website endpoint.

---

### Q44
**Task:** 2.2 · **Difficulty:** easy

Which statement about the designed durability of S3 storage classes is correct?

- A. All S3 storage classes are designed for 99.999999999% (11 nines) durability of objects.
- B. Only S3 Standard is designed for 11 nines durability.
- C. S3 Glacier storage classes are designed for higher durability than S3 Standard.
- D. Durability and availability are the same for every storage class.

---

### Q45
**Task:** 1.3 · **Difficulty:** hard

A data lake bucket must be accessible only from workloads in the company's VPC, which reach S3 through a gateway VPC endpoint. The bucket must also never become public. Which actions meet these requirements? (Choose two.)

- A. Add a bucket policy condition on aws:SourceIp that allows the VPC's private CIDR range.
- B. Add a bucket policy that denies access unless the request comes through the VPC endpoint (aws:SourceVpce).
- C. Grant object ACLs to the VPC.
- D. Keep S3 Block Public Access turned on for the bucket and the account.
- E. Enable S3 Transfer Acceleration so traffic stays inside AWS.

---

### Q46
**Task:** 4.1 · **Difficulty:** medium

A company stores 200 million thumbnails of about 50 KB each in S3 Intelligent-Tiering, expecting them to move to cheaper tiers. After six months, the bill shows no savings. What is the reason?

- A. Intelligent-Tiering moves objects only after 180 days.
- B. The monitoring fee for small objects is higher than for large ones.
- C. Objects smaller than 128 KB are not monitored or auto-tiered and are always billed at the Frequent Access tier rate.
- D. Intelligent-Tiering needs a lifecycle rule before it can move objects.

---

### Q47
**Task:** 3.1 · **Difficulty:** medium

A company needs to store billions of images, videos and documents for many applications. The storage must scale without capacity planning, be reachable over HTTPS through an API, and be highly durable. Which AWS storage service fits BEST?

- A. Amazon EBS gp3 volumes
- B. Amazon S3
- C. EC2 instance store volumes
- D. Amazon EFS One Zone

---

### Q48
**Task:** 4.1 · **Difficulty:** medium

A company uses Cross-Region Replication to keep a disaster recovery copy of 300 TB of data. The copy is read only during a disaster, it must be readable in milliseconds when needed, and it must survive the loss of an Availability Zone in the recovery Region. Which storage class should the replication rule set for the replicas to minimise cost?

- A. S3 Standard
- B. S3 One Zone-IA
- C. S3 Glacier Deep Archive
- D. S3 Glacier Instant Retrieval

---

### Q49
**Task:** 1.3 · **Difficulty:** medium

A platform team creates buckets automatically in many accounts and Regions. Deployments often fail because the chosen bucket name is already taken by someone else. The team wants bucket names that are predictable from the account and Region and that won't collide with other customers' buckets. What should the team do?

- A. Add a random string to every bucket name at creation time.
- B. Build each bucket name from a team prefix plus the AWS account ID and the Region code.
- C. Use S3 Express One Zone directory buckets for all workloads.
- D. Request a bucket quota increase through Service Quotas.

---

### Q50
**Task:** 3.1 · **Difficulty:** easy

Which of the following is a valid name for a new general purpose S3 bucket?

- A. Acme_Logs_2026
- B. 192.168.10.20
- C. xn--acme-logs
- D. acme-logs-2026

---

### Q51
**Task:** 4.1 · **Difficulty:** medium

A company archives engineering drawings that are accessed about once a year. When a drawing is requested, it must be available within 6 hours. The drawings are kept for 8 years. Which storage class is the MOST cost-effective that meets the retrieval requirement?

- A. S3 Glacier Flexible Retrieval
- B. S3 Glacier Deep Archive
- C. S3 Standard-IA
- D. S3 One Zone-IA

---

### Q52
**Task:** 4.1 · **Difficulty:** medium

A company stores monthly financial statements that are read a few times a month. They can't be recreated, must survive the loss of an Availability Zone, and must be readable in milliseconds. Which storage class is the MOST cost-effective?

- A. S3 One Zone-IA
- B. S3 Glacier Flexible Retrieval
- C. S3 Standard-IA
- D. S3 Express One Zone

---

### Q53
**Task:** 1.3 · **Difficulty:** medium

An administrator creates a new S3 general purpose bucket with all default settings. Which settings are applied to the bucket by default? (Choose three.)

- A. All four S3 Block Public Access settings are turned on.
- B. S3 Versioning is enabled.
- C. Server-side encryption with Amazon S3 managed keys (SSE-S3) is applied to new objects.
- D. S3 Object Ownership is set to bucket owner enforced, so ACLs are disabled.
- E. Static website hosting is enabled.
- F. S3 Transfer Acceleration is enabled.

---

### Q54
**Task:** 2.2 · **Difficulty:** hard

A company runs an active-active application in two Regions. Each Region writes objects to its own S3 bucket, and both buckets must contain all objects, including metadata and tag changes made in either Region. Which configuration meets this requirement?

- A. One-way Cross-Region Replication from the first bucket to the second
- B. Two Cross-Region Replication rules, one in each direction, with replica modification sync enabled
- C. Same-Region Replication in each Region
- D. A daily S3 Batch Operations copy job in each direction

---

### Q55
**Task:** 4.1 · **Difficulty:** easy

From which storage class must an object be restored before it can be read with a GET request?

- A. S3 Glacier Instant Retrieval
- B. S3 Standard-IA
- C. S3 Glacier Flexible Retrieval
- D. S3 Intelligent-Tiering Archive Instant Access tier

---

### Q56
**Task:** 3.1 · **Difficulty:** hard

A company runs Amazon Athena queries on a 900 TB data lake in S3. Some partitions are queried daily and others go untouched for months, but any partition may be queried at any time and the query must return in seconds. The company wants to reduce cost with no ongoing analysis effort. What should a solutions architect recommend?

- A. S3 Intelligent-Tiering with the Deep Archive Access tier activated
- B. S3 Standard-IA for all data
- C. S3 Glacier Instant Retrieval for all data
- D. S3 Intelligent-Tiering with only the automatic access tiers (no optional archive tiers)

---

### Q57
**Task:** 2.2 · **Difficulty:** medium

After a company enabled versioning on a bucket, the stored data grew from 5 TB to 40 TB within a few months, because an application overwrites the same keys every hour. The company needs to keep previous versions for 7 days for recovery. What should a solutions architect do?

- A. Add a lifecycle rule that permanently deletes noncurrent versions 7 days after they become noncurrent.
- B. Suspend versioning on the bucket.
- C. Enable S3 Transfer Acceleration.
- D. Move the bucket to S3 One Zone-IA.

---

### Q58
**Task:** 1.3 · **Difficulty:** medium

A company gives each employee a private folder in a shared bucket at home/<username>/. Employees must be able to list and manage only their own folder. Which approach is the MOST scalable?

- A. Attach one IAM policy to a group that uses the ${aws:username} policy variable in the s3:prefix condition and in the object resource ARN.
- B. Create one bucket per employee.
- C. Write a separate IAM policy for each employee with their folder name.
- D. Grant each employee object ACLs on their files.

---

### Q59
**Task:** 3.1 · **Difficulty:** easy

An object is stored at s3://media-assets/raw/2026/clip.mp4. Which part of the key is its prefix?

- A. media-assets/
- B. clip.mp4
- C. s3://media-assets/
- D. raw/2026/

---

### Q60
**Task:** 4.1 · **Difficulty:** medium

A compliance team generates monthly evidence files that must be kept for exactly 60 days and then deleted. The files are read a few times during that period, and reads must be in milliseconds. Which storage class is the MOST cost-effective?

- A. S3 Glacier Instant Retrieval
- B. S3 Glacier Flexible Retrieval
- C. S3 Standard-IA
- D. S3 Express One Zone

---

### Q61
**Task:** 2.2 · **Difficulty:** medium

Which storage classes store data in a single Availability Zone? (Choose two.)

- A. S3 Standard
- B. S3 One Zone-IA
- C. S3 Glacier Instant Retrieval
- D. S3 Express One Zone
- E. S3 Intelligent-Tiering

---

### Q62
**Task:** 4.1 · **Difficulty:** hard

A team is comparing S3 Standard-IA with S3 Standard for a dataset. Which factors can make S3 Standard-IA MORE expensive than S3 Standard? (Choose three.)

- A. A per-GB retrieval fee for data that is read
- B. A minimum billable object size of 128 KB
- C. A minimum storage duration of 30 days
- D. Lower designed durability than S3 Standard
- E. Higher first-byte latency than S3 Standard
- F. A per-object monitoring and automation fee

---

### Q63
**Task:** 2.2 · **Difficulty:** medium

A company stores critical contracts in an S3 bucket in us-east-1. It wants to protect them against accidental deletion and against a Regional outage. Which actions should a solutions architect take? (Choose two.)

- A. Move the contracts to S3 One Zone-IA.
- B. Enable S3 Transfer Acceleration.
- C. Enable S3 Versioning on the bucket.
- D. Enable Requester Pays on the bucket.
- E. Configure Cross-Region Replication to a bucket in another Region.

---
