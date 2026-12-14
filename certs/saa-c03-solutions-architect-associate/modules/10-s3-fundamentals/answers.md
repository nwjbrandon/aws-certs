# Answers: Amazon S3: Fundamentals and Storage Classes

SAA-C03 · Module 10 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** S3 Intelligent-Tiering moves each object between access tiers automatically based on its own access history, and it has no retrieval fees. It is designed for unknown or changing access patterns, which is exactly this case.

**Why not the others:**
- A: Standard-IA charges per GB retrieved, so heavily read objects would cost more than in S3 Standard.
- B: Glacier Instant Retrieval has an even higher retrieval fee and a 90-day minimum, which suits data read about once a quarter, not hot objects.
- D: One Zone-IA also charges retrieval fees, and it keeps data in one AZ, so user content could be lost.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-overview.html

---

### Q2
**Answer:** A

**Why A:** S3 Glacier Deep Archive is the lowest-cost storage class. Standard retrievals finish within 12 hours and Bulk within 48 hours, so the 2-day window is met. The 180-day minimum duration is no problem for 10-year retention.

**Why not the others:**
- B: Glacier Flexible Retrieval also works, but it costs more per GB-month than Deep Archive.
- C: Glacier Instant Retrieval gives millisecond access, which isn't needed, and costs more to store.
- D: Standard-IA is much more expensive for data that is almost never read.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html

---

### Q3
**Answer:** D

**Why D:** S3 Glacier Instant Retrieval is built for long-lived data that is accessed about once a quarter but needs millisecond retrieval. It stores data in multiple AZs and costs less to store than Standard-IA.

**Why not the others:**
- A: S3 Standard meets the performance needs, but it costs much more for data read once a quarter.
- B: One Zone-IA keeps data in one AZ, so it fails the requirement to survive an AZ loss.
- C: Glacier Flexible Retrieval needs a restore that takes minutes to hours, so files don't load in milliseconds.

**Ref:** https://aws.amazon.com/s3/storage-classes/glacier/instant-retrieval/

---

### Q4
**Answer:** B

**Why B:** S3 One Zone-IA costs about 20% less than Standard-IA and still gives millisecond access. It stores data in one AZ, which is acceptable for a copy that can be recreated from the primary backups.

**Why not the others:**
- A: Standard-IA works but costs more, paying for multi-AZ resilience that this extra copy doesn't need.
- C: Intelligent-Tiering adds a monitoring fee and is meant for unknown access patterns. The pattern here is known: rarely read.
- D: Express One Zone is a high-performance class that costs far more per GB than the IA classes.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html#sc-infreq-data-access

---

### Q5
**Answer:** C

**Why C:** With versioning enabled, an overwrite creates a new version and keeps the old one, and a delete only adds a delete marker. Users can restore any earlier version.

**Why not the others:**
- A: Transfer Acceleration speeds up uploads over long distances. It doesn't keep old data.
- B: Replication requires versioning on both buckets, so this setup can't be created. Replication alone also doesn't keep earlier versions.
- D: Object Ownership controls who owns uploaded objects and disables ACLs. It doesn't protect against overwrites.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html

---

### Q6
**Answer:** A

**Why A:** Replication requires versioning on both the source and destination buckets, a replication rule, and an IAM role that S3 assumes to read from the source and write to the destination. A destination in another Region makes it Cross-Region Replication.

**Why not the others:**
- B: Both buckets need versioning, and the destination is in another Region, so it isn't Same-Region Replication.
- C: Transfer Acceleration doesn't copy data, and lifecycle rules transition or expire objects. They don't copy them to another bucket.
- D: A custom event-driven copy is more work and less reliable than built-in replication, which handles retries and metadata.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-requirements.html

---

### Q7
**Answer:** D

**Why D:** Replication rules apply only to objects written after the rule exists. S3 Batch Replication replicates existing objects, and objects that failed earlier, as a managed job with retries and a completion report.

**Why not the others:**
- A: Recreating the rule still only affects new objects.
- B: aws s3 sync from one instance is slow for 40 million objects. It also isn't treated as replication, so replica status and version IDs aren't kept.
- C: Replication Time Control adds an SLA for new objects. It doesn't backfill existing ones.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-batch-replication-batch.html

---

### Q8
**Answer:** B

**Why B:** S3 replication isn't transitive: objects replicated into bucket B aren't replicated again to bucket C. A bucket can have several replication rules with different destinations, so adding a rule from A to C sends every new object from A to both buckets.

**Why not the others:**
- A: RTC adds a time SLA, but replicas still aren't re-replicated by the B → C rule.
- C: Delete marker replication only affects delete markers, not new objects.
- D: Bucket C must already have versioning to be a destination. Turning it on doesn't make chaining work.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-what-is-isnot-replicated.html

---

### Q9
**Answer:** A

**Why A:** An IAM role attached through an instance profile gives the application temporary credentials that are rotated automatically. No long-term keys are stored on the instance.

**Why not the others:**
- B: Access keys in a configuration file are long-term credentials that can leak and must be rotated by hand.
- C: Making the bucket public exposes data to everyone, and security groups can't be attached to S3 buckets.
- D: ACLs are legacy and disabled by default. They don't authenticate the EC2 instance.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html

---

### Q10
**Answer:** A, D

**Why A and D:** Cross-account access needs both sides to allow the request. The bucket owner's account grants access with a bucket policy that names the role (A), and the role's own account grants the role permission to call s3:GetObject on that bucket (D).

**Why not the others:**
- B: Block Public Access only blocks public access. Granting a specific account access isn't public access, so it can stay on.
- C: Replication copies data instead of granting access, which adds cost and a second copy to manage.
- E: ACLs are legacy, disabled by default, and would have to be set object by object.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access-example2.html

---

### Q11
**Answer:** C

**Why C:** Account-level S3 Block Public Access applies to every existing and future bucket in the account and overrides any bucket policy or ACL that would grant public access.

**Why not the others:**
- A: Bucket policies only cover existing buckets. Someone could later change them or create a new public bucket.
- B: Encryption protects data at rest. It doesn't stop public read access through a policy.
- D: Disabling ACLs stops public ACLs, but a bucket policy could still make data public.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html

---

### Q12
**Answer:** B, D

**Why B and D:** A public website needs anonymous read access. Block Public Access is on by default and must be turned off for this bucket (B). Then a bucket policy must allow s3:GetObject for all principals (D). Without both, S3 returns 403.

**Why not the others:**
- A: Versioning has nothing to do with read permissions.
- C: An error document only changes what users see on an error. The request is still forbidden.
- E: Transfer Acceleration speeds up transfers and doesn't grant access.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteAccessPermissionsReqd.html

---

### Q13
**Answer:** D

**Why D:** CloudFront serves the site over HTTPS with an ACM certificate for the custom domain. Origin access control lets only CloudFront read from the bucket, so the bucket can keep Block Public Access on.

**Why not the others:**
- A: S3 website endpoints support only HTTP, and you can't upload a certificate to a bucket.
- B: An alias record changes DNS but not the protocol. DNSSEC signs DNS answers. It doesn't encrypt HTTP traffic.
- C: An ALB can't use an S3 bucket as a target.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html

---

### Q14
**Answer:** A

**Why A:** A single PUT can upload at most 5 GB. Larger objects must use multipart upload, which also uploads parts in parallel and retries only failed parts.

**Why not the others:**
- B: 50 GB is still far above the 5 GB single-PUT limit.
- C: The single-PUT limit is a fixed service limit, not an adjustable quota.
- D: Storage class doesn't change the PUT size limit.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html

---

### Q15
**Answer:** C

**Why C:** A 3 TB file fits in a single S3 object under both the old 5 TB maximum and the current 50 TB maximum (raised in December 2025). Objects larger than 5 GB must be uploaded with multipart upload, which also lets an interrupted upload resume by retrying only the missing parts.

**Why not the others:**
- A: 5 GB is the limit for a single PUT, not the maximum object size. Splitting would also break the tools that read each output by key.
- B: S3 objects can be far larger than 1 TB (5 TB before December 2025, 50 TB since), so moving to EFS isn't needed.
- D: A single PUT is limited to 5 GB whether or not Transfer Acceleration is used, and it can't resume after an interruption.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html

---

### Q16
**Answer:** B

**Why B:** S3 Express One Zone stores data in a directory bucket in one AZ, with single-digit millisecond latency and very high request rates. Putting it in the same AZ as the GPU instances gives the lowest latency. The single-AZ risk is acceptable because the source dataset stays in S3 Standard.

**Why not the others:**
- A: Transfer Acceleration speeds up long-distance transfers through edge locations. It doesn't lower latency for compute in the same Region.
- C: Standard-IA has the same latency as Standard plus retrieval fees, which is costly when files are read many times.
- D: Archive Instant Access is a lower-cost tier for rarely accessed data, not a performance tier.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-high-performance.html

---

### Q17
**Answer:** D

**Why D:** S3 One Zone-IA is designed for 99.5% availability because it uses only one AZ.

**Why not the others:**
- A: S3 Standard is designed for 99.99%.
- B: Standard-IA is designed for 99.9%.
- C: Glacier Instant Retrieval is designed for 99.9%.

**Ref:** https://aws.amazon.com/s3/storage-classes/

---

### Q18
**Answer:** A

**Why A:** S3 Standard has no minimum storage duration and no retrieval fees, so it is the cheapest choice for objects kept only 7 days.

**Why not the others:**
- B: Glacier Instant Retrieval has a 90-day minimum, so each object would be billed for 83 days after it is deleted.
- C: One Zone-IA has the same 30-day minimum as Standard-IA, which caused the higher bill.
- D: Glacier Flexible Retrieval has a 90-day minimum and needs a restore to read objects.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html

---

### Q19
**Answer:** B

**Why B:** Deep Archive is the cheapest class, but every archived object carries about 40 KB of extra billed metadata, and transitions and PUTs are charged per request. Combining many small records into large files cuts both the overhead and the request count, so the data can then go to Deep Archive cheaply.

**Why not the others:**
- A: Each 20 KB object would add about 40 KB of overhead, and 50 million PUTs to Deep Archive per day carry high request charges.
- C: Standard-IA bills each object as at least 128 KB and costs far more per GB than Deep Archive.
- D: Intelligent-Tiering doesn't monitor or tier objects smaller than 128 KB, so these objects would stay in the Frequent Access tier.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html

---

### Q20
**Answer:** C

**Why C:** The aws:SecureTransport condition key is false when a request uses HTTP. A bucket policy that denies all actions in that case forces every client to use TLS.

**Why not the others:**
- A: SSE-S3 encrypts data at rest. It doesn't stop HTTP requests in transit.
- B: Object Lock prevents deletion and overwrites. It doesn't involve transport encryption.
- D: Security groups can't be attached to S3 buckets.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html

---

### Q21
**Answer:** D

**Why D:** A delete without a version ID in a versioned bucket only adds a delete marker as the current version. Deleting that marker makes the previous version current again, so the report reappears right away.

**Why not the others:**
- A: Restoring from AWS Backup is slower and may not even be configured. The data is still in the bucket.
- B: AWS Support isn't needed, and it can't recover permanently deleted objects anyway.
- C: The scenario doesn't mention replication, and the original version is still in the source bucket.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManagingDelMarkers.html

---

### Q22
**Answer:** B

**Why B:** Suspending versioning stops new versions from being created, but every existing version stays in the bucket and keeps being billed. Lifecycle rules for noncurrent versions are needed to remove them.

**Why not the others:**
- A: Suspending doesn't delete anything.
- C: Suspending versioning doesn't change storage classes.
- D: A bucket can't return to unversioned once versioning has been enabled. Only new objects get the null version ID.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/VersionSuspendedBehavior.html

---

### Q23
**Answer:** A

**Why A:** S3 replication never replicates the permanent deletion of a specific object version from the source. This protects the destination against malicious or accidental deletes.

**Why not the others:**
- B: Version deletes aren't replicated, with or without RTC.
- C: Delete markers are created only for deletes without a version ID, and delete marker replication is off in this scenario anyway.
- D: Replication keeps running. Deletions don't pause it.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-what-is-isnot-replicated.html

---

### Q24
**Answer:** C

**Why C:** S3 Replication Time Control is designed to replicate 99.99% of new objects within 15 minutes, backed by an SLA. It includes replication metrics and event notifications for objects that miss the threshold, which supports both proof and alerting.

**Why not the others:**
- A: Transfer Acceleration speeds up client uploads through edge locations. It doesn't make replication time predictable.
- B: A daily batch job can't deliver objects within 15 minutes.
- D: Object created events on the destination show that replicas arrived, but they give no SLA and no alert when replication is late.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html

---

### Q25
**Answer:** B

**Why B:** With Object Ownership set to bucket owner enforced, ACLs are disabled and the bucket owner automatically owns every object, whoever uploads it. Access is then managed only through policies.

**Why not the others:**
- A: The bucket-owner-full-control ACL relies on every partner doing it every time. The uploader still owns the object, and ACLs remain in use.
- C: Copying objects onto themselves is a workaround that adds cost and complexity.
- D: Block Public Access controls public access, not object ownership.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html

---

### Q26
**Answer:** D

**Why D:** The aws:PrincipalOrgID condition key matches any principal from an account in the organization. Accounts that join later are covered automatically, and everyone outside is excluded.

**Why not the others:**
- A: Listing 300 accounts is hard to maintain and can run into policy size limits.
- B: Creating IAM users for each account adds long-term credentials and a lot of management.
- C: ACLs are legacy, disabled by default, and would have to be applied object by object.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-principalorgid

---

### Q27
**Answer:** A

**Why A:** Expedited retrievals from Glacier Flexible Retrieval usually finish in 1-5 minutes. Provisioned capacity guarantees that Expedited requests are accepted when needed. Storage stays at archive prices, which suits footage that is rarely needed.

**Why not the others:**
- B: Deep Archive Standard retrievals take up to 12 hours.
- C: Bulk retrievals take 5-12 hours.
- D: S3 Standard gives instant access but costs far more to store for a rarely used archive.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects-retrieval-options.html

---

### Q28
**Answer:** C

**Why C:** Bulk retrievals from Glacier Flexible Retrieval are free and usually complete within 5-12 hours, which fits the one-day deadline.

**Why not the others:**
- A: Expedited is the most expensive option and is meant for small urgent requests, not 500 TB.
- B: Standard (3-5 hours) costs more than Bulk, and the extra speed isn't needed.
- D: Archived objects must be restored before they can be copied.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects-retrieval-options.html

---

### Q29
**Answer:** B

**Why B:** Same-Region Replication copies new objects automatically to a bucket in the same Region, and the destination can be in another account. Log aggregation is a typical SRR use case.

**Why not the others:**
- A: CRR would move the logs to another Region, which isn't required and adds transfer cost.
- C: A custom Lambda copy job adds code to maintain and runs only daily.
- D: Hourly batch jobs need scheduling and manifests, which is more overhead than a replication rule.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html

---

### Q30
**Answer:** D

**Why D:** In S3 Intelligent-Tiering, objects not accessed for 30 consecutive days move automatically from the Frequent Access tier to the Infrequent Access tier.

**Why not the others:**
- A: Archive Access is an optional tier that must be activated, and its minimum is 90 days.
- B: Intelligent-Tiering never deletes objects.
- C: The move to Infrequent Access happens after 30 days without access. 90 days is when objects move to Archive Instant Access.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-overview.html

---

### Q31
**Answer:** A, C

**Why A and C:** The optional Archive Access and Deep Archive Access tiers store untouched objects at Glacier Flexible Retrieval and Deep Archive prices. Objects in them must be restored, which takes hours, and the researchers accept that.

**Why not the others:**
- B: One Zone-IA isn't Intelligent-Tiering, adds retrieval fees and puts data at risk of an AZ loss.
- D: The monitoring and automation charge can't be turned off for Intelligent-Tiering objects.
- E: Versioning adds stored versions and raises cost.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-managing.html

---

### Q32
**Answer:** C

**Why C:** s3:ListBucket is a bucket-level action, so its resource is the bucket ARN (arn:aws:s3:::finance-data). Object actions like s3:GetObject use the object ARN (arn:aws:s3:::finance-data/*). The policy only lists the object ARN.

**Why not the others:**
- A: Block Public Access doesn't affect an authenticated IAM user in the same account.
- B: Listing permissions are granted with policies, not object ACLs.
- D: s3:ListAllMyBuckets lists the buckets in the account. It isn't required to list objects in one bucket.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-policy-actions.html

---

### Q33
**Answer:** B

**Why B:** In AWS policy evaluation, an explicit deny in any applicable policy overrides every allow. The bucket policy denies DeleteObject without MFA, so the request fails.

**Why not the others:**
- A: An allow can't override an explicit deny.
- C: Bucket policies apply to principals in the same account as well as other accounts.
- D: The request is denied before anything happens, so no delete marker is created.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html

---

### Q34
**Answer:** D

**Why D:** S3 buckets are created in a specific Region, and data never leaves that Region unless the customer replicates or copies it. Only bucket names in the default global namespace are global.

**Why not the others:**
- A: S3 doesn't replicate data across Regions by default. Durability comes from multiple AZs within the Region.
- B: Standard buckets don't span Regions. Express One Zone isn't a data residency feature.
- C: Block Public Access controls public access, not where data is stored.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html

---

### Q35
**Answer:** A

**Why A:** Since December 2020, S3 gives strong read-after-write consistency for all PUTs, including overwrites, and for deletes. A read after a successful write returns the new data.

**Why not the others:**
- B: Eventual consistency for overwrites was the old behaviour and is out of date.
- C: The object exists, so the read doesn't return 404, and no replication is involved.
- D: There is no 15-minute delay. That number belongs to Replication Time Control.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html#ConsistencyModel

---

### Q36
**Answer:** C

**Why C:** A bucket policy that allows s3:GetObject for "Principal": "*" on every object is the recommended way to make a whole website bucket readable. ACLs stay disabled. Block Public Access must be turned off for that bucket.

**Why not the others:**
- A: ACLs are disabled by default on new buckets. Per-object ACLs are legacy and easy to forget.
- B: Anonymous website visitors don't sign requests with IAM credentials.
- D: Transfer Acceleration doesn't change permissions.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteAccessPermissionsReqd.html

---

### Q37
**Answer:** B

**Why B:** The whole dataset is read every month. Glacier Instant Retrieval has cheaper storage but charges about three times more per GB retrieved than Standard-IA, so monthly full reads make Standard-IA cheaper overall. Standard-IA also gives millisecond access across multiple AZs.

**Why not the others:**
- A: Glacier Instant Retrieval suits data read about once a quarter. At monthly full reads, its retrieval fees outweigh the storage savings.
- C: Glacier Flexible Retrieval needs a restore that takes minutes to hours, so reads aren't in milliseconds.
- D: One Zone-IA doesn't survive the loss of an AZ.

**Ref:** https://aws.amazon.com/s3/pricing/

---

### Q38
**Answer:** D

**Why D:** S3 Express One Zone keeps data in one AZ. It is designed for 11 nines durability within that AZ, but if the AZ is destroyed the data is lost. The only copy of a curated dataset should stay in a multi-AZ class, with Express One Zone used as a high-performance working copy.

**Why not the others:**
- A: Express One Zone has the same designed durability figure. The risk is the single AZ, not a lower durability number.
- B: EC2 instances access Express One Zone directly. That is its main use case.
- C: Express One Zone isn't an archive class. Objects are read directly in milliseconds.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-high-performance.html

---

### Q39
**Answer:** A

**Why A:** A directory bucket name includes the AZ ID (use1-az4) where the data lives. Running compute in the AZ with that AZ ID keeps requests inside one AZ for the lowest latency.

**Why not the others:**
- B: Directory buckets for Express One Zone are in a single AZ, not spread across all zones.
- C: A Local Zone outside the Region adds network distance.
- D: AZ names such as us-east-1a map to different physical AZs in different accounts. The AZ ID is the consistent identifier.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html

---

### Q40
**Answer:** C

**Why C:** For a principal in the same account as the bucket, access is granted if the identity policy or the bucket policy allows it and nothing explicitly denies it. The IAM policy's allow is enough.

**Why not the others:**
- A: Both policies are needed only for cross-account access.
- B: ACLs aren't required and are disabled by default.
- D: Block Public Access only affects public access, not access by authenticated IAM users.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-policy-language-overview.html

---

### Q41
**Answer:** A, D

**Why A and D:** Replication requires versioning on both buckets (A). For a destination in another account, the destination bucket policy must allow the source account's replication role to replicate objects (D).

**Why not the others:**
- B: Transfer Acceleration isn't related to replication.
- C: Cross-Region Replication is designed for buckets in different Regions.
- E: MFA Delete isn't a replication requirement.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-walkthrough-2.html

---

### Q42
**Answer:** B

**Why B:** Objects in Glacier Flexible Retrieval have a 90-day minimum storage duration. If they are deleted earlier, a pro-rated charge for the remaining days is billed.

**Why not the others:**
- A: There is no separate per-request deletion fee. The charge is for the remaining minimum duration.
- C: S3 doesn't have a recycle bin for deleted objects.
- D: Deletes don't trigger retrievals.

**Ref:** https://aws.amazon.com/s3/pricing/

---

### Q43
**Answer:** D

**Why D:** To serve a custom domain directly from an S3 website endpoint, the bucket name must match the domain name (www.example.com). A Route 53 alias record then points the domain to the website endpoint for that Region.

**Why not the others:**
- A: The bucket name must match the host name, and DNS records can't point to an ARN.
- B: Website hosting works in any Region, and directory buckets don't support website hosting.
- C: MX records are for email.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/website-hosting-custom-domain-walkthrough.html

---

### Q44
**Answer:** A

**Why A:** Every S3 storage class is designed for 11 nines of durability. The single-AZ classes keep that design inside one AZ, so they lose data if the AZ is destroyed.

**Why not the others:**
- B: All classes share the same durability design.
- C: The Glacier classes have the same design figure, not a higher one.
- D: Availability varies by class, from 99.5% to 99.99%.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/DataDurability.html

---

### Q45
**Answer:** B, D

**Why B and D:** A deny-unless-aws:SourceVpce bucket policy rejects any request that doesn't come through the company's gateway endpoint (B). Block Public Access at the bucket and account level stops any policy or ACL from making the data public (D).

**Why not the others:**
- A: Requests through a VPC endpoint don't carry a public source IP, and aws:SourceIp doesn't match private VPC addresses through an endpoint. aws:SourceVpce or aws:SourceVpc must be used.
- C: ACLs can't grant access to a VPC.
- E: Transfer Acceleration sends traffic through public edge locations and has nothing to do with VPC-only access.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html

---

### Q46
**Answer:** C

**Why C:** Objects smaller than 128 KB are never moved to the cheaper tiers. They are billed at the Frequent Access rate, though no monitoring fee is charged for them. 50 KB thumbnails therefore cost the same as in S3 Standard.

**Why not the others:**
- A: Objects move to Infrequent Access after 30 days without access, not 180 days.
- B: Objects under 128 KB have no monitoring fee at all.
- D: Intelligent-Tiering moves objects automatically without lifecycle rules.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-overview.html

---

### Q47
**Answer:** B

**Why B:** Amazon S3 is object storage with virtually unlimited capacity, 11 nines durability and HTTPS API access from any application.

**Why not the others:**
- A: EBS volumes are block storage attached to instances in one AZ, with a fixed size that must be planned.
- C: Instance store is temporary and lost when the instance stops.
- D: EFS One Zone is a file system in one AZ and isn't accessed through an HTTPS object API.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html

---

### Q48
**Answer:** D

**Why D:** Glacier Instant Retrieval has the lowest storage price of the millisecond-access classes and stores data across multiple AZs. A DR copy that is read only in a disaster fits it, and the higher retrieval fee is paid only then.

**Why not the others:**
- A: S3 Standard costs several times more to store a copy that is rarely read.
- B: One Zone-IA doesn't survive the loss of an AZ.
- C: Deep Archive needs a restore of 12 hours or more, so it fails the millisecond requirement.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html

---

### Q49
**Answer:** B

**Why B:** An account ID is unique to the team's account, so a name built from a team prefix, the account ID and the Region code is predictable and practically can't be taken by another customer. Since March 2026, S3 also offers an opt-in account regional namespace that reserves names with an account-ID-and-Region suffix for your account, which formalises the same pattern. The answer is the same with or without that feature.

**Why not the others:**
- A: Random strings avoid most collisions, but the names are no longer predictable from the account and Region.
- C: Directory buckets are a different bucket type for S3 Express One Zone and don't suit general workloads.
- D: A quota increase raises how many buckets the account can have. It doesn't prevent name collisions.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/gpbucketnamespaces.html

---

### Q50
**Answer:** D

**Why D:** acme-logs-2026 uses only lowercase letters, numbers and hyphens, starts and ends with a letter or number, and is between 3 and 63 characters.

**Why not the others:**
- A: Uppercase letters and underscores aren't allowed.
- B: Bucket names can't be formatted as IP addresses.
- C: Names can't start with the reserved prefix xn--.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html

---

### Q51
**Answer:** A

**Why A:** Glacier Flexible Retrieval Standard retrievals finish in 3-5 hours, inside the 6-hour limit, and storage is cheap for data read once a year.

**Why not the others:**
- B: Deep Archive is cheaper, but its fastest retrieval (Standard) takes up to 12 hours, which misses the 6-hour requirement.
- C: Standard-IA costs much more to store data that is accessed once a year.
- D: One Zone-IA also costs more than Glacier for this pattern and doesn't survive an AZ loss.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects-retrieval-options.html

---

### Q52
**Answer:** C

**Why C:** Standard-IA gives millisecond access, stores data across multiple AZs and costs less than S3 Standard for data that is read a few times a month.

**Why not the others:**
- A: One Zone-IA doesn't survive an AZ loss, and the data can't be recreated.
- B: Glacier Flexible Retrieval needs a restore, so reads aren't in milliseconds.
- D: Express One Zone is single-AZ and is priced for high-performance workloads.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html

---

### Q53
**Answer:** A, C, D

**Why A, C and D:** New general purpose buckets have all four Block Public Access settings turned on (A), Object Ownership set to bucket owner enforced so that ACLs are disabled (D), and SSE-S3 default encryption for all new objects (C).

**Why not the others:**
- B: Versioning is off (unversioned) by default and must be enabled.
- E: Static website hosting must be enabled explicitly.
- F: Transfer Acceleration is off by default.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-bucket-overview.html

---

### Q54
**Answer:** B

**Why B:** Two replication rules, one in each direction, keep both buckets complete. Replica modification sync also replicates metadata changes such as tags and ACLs that are made on replicas, so changes in either Region reach the other.

**Why not the others:**
- A: One-way replication only copies objects from the first bucket to the second.
- C: Same-Region Replication doesn't copy data between the two Regions.
- D: Daily batch copies leave the buckets out of sync for up to a day and need custom scheduling.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-for-metadata-changes.html

---

### Q55
**Answer:** C

**Why C:** Objects in Glacier Flexible Retrieval (and Deep Archive) are archived. A restore request must create a temporary readable copy before the object can be read with GET.

**Why not the others:**
- A: Glacier Instant Retrieval objects are read directly in milliseconds.
- B: Standard-IA objects are read directly.
- D: The Archive Instant Access tier of Intelligent-Tiering provides millisecond access without a restore.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects.html

---

### Q56
**Answer:** D

**Why D:** Intelligent-Tiering's automatic tiers (Frequent, Infrequent, Archive Instant Access) all provide millisecond access, so Athena can query any partition in seconds. Cold partitions are moved to cheaper tiers with no lifecycle analysis, and there are no retrieval fees.

**Why not the others:**
- A: Objects in the Deep Archive Access tier must be restored first, which takes hours, so Athena queries on them would fail.
- B: Standard-IA charges retrieval fees on the daily-queried partitions, which can cost more than S3 Standard.
- C: Glacier Instant Retrieval has high retrieval fees, which are expensive for partitions queried every day.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-overview.html

---

### Q57
**Answer:** A

**Why A:** A lifecycle rule with NoncurrentVersionExpiration of 7 days keeps a week of previous versions for recovery and then removes them permanently, which stops the storage from growing.

**Why not the others:**
- B: Suspending versioning removes the 7-day recovery ability and doesn't delete the existing versions.
- C: Transfer Acceleration doesn't affect stored versions.
- D: One Zone-IA reduces resilience and, with a 30-day minimum, would charge more for versions that are replaced every hour.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-configuration-examples.html

---

### Q58
**Answer:** A

**Why A:** IAM policy variables such as ${aws:username} are replaced with the caller's user name when the policy is evaluated. One group policy limits listing (through the s3:prefix condition) and object actions (through the resource ARN) to home/<username>/ for every employee.

**Why not the others:**
- B: One bucket per employee doesn't scale well and complicates management.
- C: A policy per employee works, but it is hard to maintain as people join and leave.
- D: ACLs are legacy, are disabled by default, and can't control listing by prefix.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_home-directory-console.html

---

### Q59
**Answer:** D

**Why D:** The key is raw/2026/clip.mp4. The prefix is the part before the object name, raw/2026/. S3 has no real folders. Prefixes are just part of the key.

**Why not the others:**
- A: media-assets is the bucket name, not part of the key.
- B: clip.mp4 is the object name at the end of the key.
- C: s3://media-assets/ is the URI scheme and bucket.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-prefixes.html

---

### Q60
**Answer:** C

**Why C:** Standard-IA has a 30-day minimum storage duration, which 60-day retention easily meets. It gives millisecond reads at a lower storage price than S3 Standard, and a few reads keep retrieval fees small.

**Why not the others:**
- A: Glacier Instant Retrieval has a 90-day minimum, so each file deleted at 60 days would be billed for 30 extra days.
- B: Glacier Flexible Retrieval needs a restore and also has a 90-day minimum.
- D: Express One Zone costs much more per GB and is single-AZ.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html

---

### Q61
**Answer:** B, D

**Why B and D:** S3 One Zone-IA and S3 Express One Zone each store data in one AZ.

**Why not the others:**
- A: S3 Standard stores data in at least three AZs.
- C: Glacier Instant Retrieval stores data in at least three AZs.
- E: Intelligent-Tiering stores data in at least three AZs.

**Ref:** https://aws.amazon.com/s3/storage-classes/

---

### Q62
**Answer:** A, B, C

**Why A, B and C:** Standard-IA charges a per-GB retrieval fee (A), bills small objects as 128 KB (B) and bills at least 30 days for each object (C). For frequently read, tiny or short-lived data these charges can exceed what S3 Standard costs.

**Why not the others:**
- D: Both classes are designed for 11 nines durability.
- E: Both give millisecond first-byte latency, and latency has no effect on cost anyway.
- F: Per-object monitoring and automation fees belong to Intelligent-Tiering, not Standard-IA.

**Ref:** https://aws.amazon.com/s3/storage-classes/

---

### Q63
**Answer:** C, E

**Why C and E:** Versioning keeps earlier versions so accidental deletes and overwrites can be undone (C). Cross-Region Replication keeps a copy in another Region in case of a Regional outage (E). CRR also requires versioning, so the two work together.

**Why not the others:**
- A: One Zone-IA reduces resilience and protects against neither risk.
- B: Transfer Acceleration only speeds up uploads.
- D: Requester Pays changes who pays for requests and data transfer. It doesn't protect data.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html

---
