# Amazon S3: Fundamentals and Storage Classes

SAA-C03 · Module 10

## Exam relevance

Amazon S3 appears in more SAA-C03 questions than almost any other service. This module covers the basics that every later S3 topic builds on. It serves:

- **3.1 Determine high-performing and/or scalable storage solutions.** Object storage vs block and file storage, S3 Express One Zone for low-latency workloads, object size limits.
- **4.1 Design cost-optimized storage solutions.** Picking the right storage class from access frequency, retrieval time, durability needs and minimum storage durations.
- **1.3 Determine appropriate data security controls.** Bucket policies, IAM policies, Block Public Access, ACLs and Object Ownership, cross-account access.
- **2.2 Design highly available and/or fault-tolerant architectures.** Versioning, Cross-Region and Same-Region Replication, durability vs availability, single-AZ classes.

Typical exam patterns:

- "Data is accessed rarely but must be available in milliseconds" → S3 Standard-IA or S3 Glacier Instant Retrieval (depending on frequency).
- "Unknown or changing access patterns" → S3 Intelligent-Tiering.
- "Archive for 7-10 years, retrieval within 12/48 hours is fine, lowest cost" → S3 Glacier Deep Archive.
- "Data can be recreated" or "secondary copy" → S3 One Zone-IA.
- "Single-digit millisecond latency for ML training / analytics in one AZ" → S3 Express One Zone.
- "Protect against accidental deletes/overwrites" → versioning (plus MFA Delete or Object Lock, covered in module 12).
- "Copy to another Region for compliance/DR or lower latency" → CRR. "Aggregate logs / prod-to-test in the same Region" → SRR.
- "Bucket must never be public" → S3 Block Public Access (account level).

## Core concepts

### Buckets

- Objects (files) live in **buckets**. A bucket is created in one **AWS Region**, even though the S3 console looks global.
- **Global namespace (default):** general purpose bucket names must be unique across all AWS accounts and Regions in the partition.
- **Account regional namespace (March 2026):** you can opt in to creating general purpose buckets in a namespace reserved for your account and Region. The bucket name carries a suffix with the account ID and Region (for example `logs-111122223333-eu-west-1-an`), so you no longer compete for globally unique names. Existing buckets can't be moved into it. The `s3:x-amz-bucket-namespace` condition key can force principals to use it.
- **Naming rules:** 3-63 characters; lowercase letters, numbers, dots and hyphens; no uppercase or underscores; must start and end with a letter or number; must not look like an IP address; must not start with `xn--` or end with `-s3alias` (and a few other reserved prefixes/suffixes).
- **Quota:** 10,000 general purpose buckets per account by default (since Nov 2024), raisable to 1 million through Service Quotas.
- **Bucket types:** general purpose buckets (all storage classes except Express One Zone), **directory buckets** (S3 Express One Zone, single AZ or Dedicated Local Zone), table buckets (S3 Tables) and vector buckets (S3 Vectors). The exam mainly tests general purpose and directory buckets.

### Objects

- An object has a **key**: the full path, such as `reports/2026/q1.csv`. The key is a **prefix** (`reports/2026/`) plus an object name. There are no real directories. The console shows "folders" by splitting keys on `/`.
- **Value** (the content): up to **50 TB** per object (raised from 5 TB in December 2025). A single PUT can upload up to **5 GB**; larger objects must use **multipart upload** (recommended above 100 MB). Multipart allows up to 10,000 parts.
- **Metadata:** system metadata and user-defined key/value pairs (headers prefixed `x-amz-meta-`).
- **Tags:** up to **10** key/value tags per object. Useful for lifecycle rules, access control (ABAC conditions) and cost analysis.
- **Version ID** if versioning is enabled.
- **Consistency:** S3 gives **strong read-after-write consistency** for PUTs, overwrites, deletes and LIST operations, automatically and at no cost.
- **Encryption at rest:** every new object is encrypted with SSE-S3 by default since January 2023 (details in module 12).

### Security: who can access what

Access is decided by combining policies:

- **User-based:** **IAM policies** attached to users, groups or roles say which S3 API calls a principal may make.
- **Resource-based:**
  - **Bucket policies**: JSON documents attached to the bucket. They can grant access to other accounts (cross-account), to the public (anonymous `"Principal": "*"`), or add conditions (require TLS with `aws:SecureTransport`, restrict to a VPC endpoint with `aws:SourceVpce`, restrict to an organization with `aws:PrincipalOrgID`, require encryption headers).
  - **Access control lists (ACLs)**: legacy object and bucket ACLs. Since April 2023 new buckets have **Object Ownership = Bucket owner enforced**, which **disables ACLs**. AWS recommends keeping them disabled and using policies.
- **Evaluation (same account):** a principal can access an object if an IAM policy **or** the bucket policy allows it, **and** there is no explicit deny anywhere.
- **Cross-account:** the requester's IAM policy must allow the action **and** the bucket policy (resource policy) must grant the other account access. Both sides must allow.
- **EC2 and other services:** attach an **IAM role** (instance profile) with S3 permissions. Never store access keys on instances.
- Bucket policy elements: `Effect`, `Principal`, `Action`, `Resource` (bucket ARN `arn:aws:s3:::bucket` for bucket-level actions like ListBucket, object ARN `arn:aws:s3:::bucket/*` for GetObject/PutObject), `Condition`.

### S3 Block Public Access

- Four settings that override any policy or ACL that would make data public: block public ACLs (new), ignore public ACLs (all), block new public bucket policies, restrict public buckets (cross-account and public access through policies).
- Can be set at the **bucket** level and at the **account** level. An organization-level policy through AWS Organizations is also available. Account-level settings override bucket-level ones.
- **On by default** for new buckets (and new accounts). If a bucket should never be public, leave it on everywhere.

### Static website hosting

- A bucket can serve a static website (HTML, CSS, JS, images) over **HTTP** through a website endpoint:
  - `http://bucket-name.s3-website-region.amazonaws.com` or `http://bucket-name.s3-website.region.amazonaws.com` (format depends on the Region).
- Requirements: enable static website hosting, set an index document (and optional error document), turn off Block Public Access for that bucket, and add a bucket policy that allows public `s3:GetObject`. A **403 Forbidden** usually means the bucket policy or Block Public Access is still blocking reads.
- Website endpoints don't support HTTPS. For HTTPS, a custom domain with TLS, and keeping the bucket private, put **Amazon CloudFront** in front with **Origin Access Control (OAC)** (module 13). Route 53 alias records can point a domain at the website endpoint (bucket name must match the domain) or at CloudFront.
- Redirect rules can send requests to another host or prefix.

### Versioning

- Enabled at the **bucket** level. States: unversioned (default) → enabled → suspended. Once enabled, it can't return to unversioned.
- Overwriting a key creates a new version. Deleting without a version ID adds a **delete marker** (the object seems gone but older versions remain); deleting the marker "undeletes" the object. Deleting a specific version ID removes it permanently.
- Objects stored before versioning was enabled have version ID **`null`**.
- **Suspending** versioning stops creating new versions but does **not** delete existing versions.
- You pay for every stored version. Use lifecycle rules on noncurrent versions to control cost (module 11).
- Versioning is a prerequisite for replication, Object Lock and MFA Delete.

### Replication (CRR and SRR)

- **Cross-Region Replication (CRR):** to a bucket in a different Region. Use cases: compliance, DR, lower-latency access for users in another Region, replication into another account.
- **Same-Region Replication (SRR):** to a bucket in the same Region. Use cases: aggregate logs from several buckets, live replication between production and test accounts, keep a copy under a different owner to meet data sovereignty rules.
- Requirements: **versioning enabled on source and destination**, an IAM role that S3 assumes to replicate, and (for cross-account) a destination bucket policy allowing the role. Buckets can be in different accounts. Replication is **asynchronous**.
- **Only new objects** are replicated after the rule is created. Use **S3 Batch Replication** to copy existing objects and objects that previously failed.
- **Deletes:** delete markers can optionally be replicated (off by default). Deleting a specific version is **never** replicated, which protects against malicious deletes.
- **No chaining:** if A replicates to B and B replicates to C, objects written to A are not replicated to C.
- Options: filter by prefix or tag, change storage class at the destination, change replica ownership to the destination account, replicate SSE-KMS objects (specify the destination key), **S3 Replication Time Control (RTC)**: 99.99% of objects replicated within **15 minutes**, backed by an SLA, plus replication metrics. Two-way (bidirectional) replication rules with replica modification sync are possible for active-active setups.

### Storage classes

**Durability** (chance of losing an object) is designed for 99.999999999% (11 nines) for all classes. Lose on average one object in 10,000 years if you store 10 million objects. Single-AZ classes lose data if the AZ is destroyed. **Availability** (how often the service can be reached) varies by class.

| Class | Designed availability (SLA) | AZs | Min storage duration | Min billable size | Retrieval | Typical use |
|-------|----------------|-----|----------------------|-------------------|-----------|-------------|
| S3 Standard | 99.99% (99.9%) | ≥3 | none | none | ms, no retrieval fee | Frequently accessed data, websites, analytics, mobile/gaming |
| S3 Intelligent-Tiering | 99.9% (99%) | ≥3 | none | objects < 128 KB stay in Frequent tier and aren't monitored | ms for automatic tiers, no retrieval fee | Unknown or changing access patterns |
| S3 Express One Zone | 99.95% (99.9%) | 1 (directory bucket) | 1 hour | none | single-digit ms | Latency-sensitive, request-heavy workloads co-located with compute |
| S3 Standard-IA | 99.9% (99%) | ≥3 | 30 days | 128 KB | ms, per-GB retrieval fee | Backups, DR copies, data accessed about monthly |
| S3 One Zone-IA | 99.5% (99%) | 1 | 30 days | 128 KB | ms, per-GB retrieval fee | Secondary backup copies, data you can recreate |
| S3 Glacier Instant Retrieval | 99.9% (99%) | ≥3 | 90 days | 128 KB | ms, higher per-GB retrieval fee | Archive accessed about once a quarter, needs instant access (medical images, news archives) |
| S3 Glacier Flexible Retrieval | 99.99% (99.9%) | ≥3 | 90 days | 40 KB metadata overhead per object | Expedited 1-5 min, Standard 3-5 h, Bulk 5-12 h (free) | Archives accessed 1-2 times a year, backups |
| S3 Glacier Deep Archive | 99.99% (99.9%) | ≥3 | 180 days | 40 KB metadata overhead per object | Standard within 12 h, Bulk within 48 h | Long-term retention 7-10+ years, compliance, tape replacement |

Indicative us-east-1 storage prices per GB-month (check the pricing page; they change): Standard ≈ $0.023, Standard-IA ≈ $0.0125, One Zone-IA ≈ $0.01, Glacier IR ≈ $0.004, Glacier Flexible ≈ $0.0036, Deep Archive ≈ $0.00099, Express One Zone ≈ $0.11 (after the April 2025 price cut).

Notes:
- Objects deleted, overwritten or transitioned before the minimum storage duration are charged for the remaining days.
- Objects in Glacier Flexible Retrieval and Deep Archive must be **restored** (a temporary copy is created for a set number of days) before they can be read. Glacier Instant Retrieval objects are read directly.
- Provisioned capacity units guarantee Expedited retrievals for Glacier Flexible Retrieval.

### S3 Intelligent-Tiering

- Small monthly **monitoring and automation fee** per object (objects ≥ 128 KB). **No retrieval fees** and no minimum storage duration.
- Automatic tiers:
  - **Frequent Access** (default)
  - **Infrequent Access**: objects not accessed for **30 days**
  - **Archive Instant Access**: not accessed for **90 days**
- Optional tiers you opt into (asynchronous access, must restore):
  - **Archive Access**: configurable from 90 to 730 days
  - **Deep Archive Access**: configurable from 180 to 730 days
- When an object in an automatic tier is accessed, it moves back to Frequent Access.

### Amazon S3 Glacier storage classes vs the Amazon Glacier service

- "S3 Glacier" on the exam means the S3 storage classes (Instant Retrieval, Flexible Retrieval, Deep Archive) used through the S3 API, lifecycle rules and Object Lock.
- The original standalone vault-based service (now called **Amazon Glacier**, with vaults, archives and Vault Lock) stopped accepting new customers on 15 December 2025. Existing vaults keep working. New designs should use the S3 Glacier storage classes.

### S3 Express One Zone

- High-performance storage class in a single AZ, stored in a **directory bucket** whose name includes the AZ ID: `bucket-base-name--usw2-az1--x-s3`.
- Single-digit millisecond first-byte latency, hundreds of thousands of requests per second per directory bucket, up to 10x faster data access than S3 Standard, and request costs lower than S3 Standard.
- Durability 11 nines within the AZ, availability 99.95%. Data is lost if the AZ is lost.
- Uses session-based authentication (`CreateSession`) for low-latency auth.
- Put compute (EC2, EKS, SageMaker AI training, EMR, Athena) in the **same AZ** to get the lowest latency.
- Supports append to existing objects, atomic `RenameObject` (June 2025), lifecycle **expiration** (not transitions), SSE-S3/SSE-KMS. It doesn't support versioning or replication.
- Use cases: ML training and inference data, interactive analytics, HPC, media processing, request-heavy small-object workloads.

## Decision tables

### Which storage class?

| Scenario says | Pick |
|---------------|------|
| Frequent access, millisecond, multi-AZ | S3 Standard |
| Access pattern unknown, changing, or no time to analyse | S3 Intelligent-Tiering |
| Accessed less than monthly, needs ms access, must survive AZ loss | S3 Standard-IA |
| Same, but data is re-creatable or a secondary copy | S3 One Zone-IA |
| Accessed about once a quarter, ms access needed, kept for months/years | S3 Glacier Instant Retrieval |
| Archive, retrieval in minutes to hours, 1-2 times a year | S3 Glacier Flexible Retrieval |
| Urgent archive retrieval in under 5 minutes | Glacier Flexible Retrieval with Expedited (+ provisioned capacity) |
| Lowest cost, 7-10 year retention, retrieval within 12-48 h | S3 Glacier Deep Archive |
| Lowest latency, very high request rate, compute in one AZ | S3 Express One Zone |
| Many small objects (< 128 KB) rarely accessed | Watch out: IA and Glacier IR bill 128 KB minimum; Glacier Flexible/Deep add 40 KB overhead. Standard or aggregating objects may be cheaper |
| Data kept for only a few days | S3 Standard (IA classes charge 30 days minimum) |

### Access control

| Need | Use |
|------|-----|
| Give an EC2 application access to a bucket | IAM role (instance profile) |
| Give an IAM user in the same account access | IAM policy (or bucket policy) |
| Give another AWS account access | Bucket policy granting that account + IAM policy in that account |
| Anonymous public read for a website | Disable Block Public Access on that bucket + bucket policy allowing `s3:GetObject` to `*` |
| Make sure nothing can ever be public | Block Public Access at account (or organization) level |
| Force HTTPS | Bucket policy deny when `aws:SecureTransport` is false |
| Allow access only from a VPC endpoint | Bucket policy condition `aws:SourceVpce` |
| Restrict to accounts in your organization | Bucket policy condition `aws:PrincipalOrgID` |
| Objects uploaded by other accounts must belong to the bucket owner | Object Ownership: bucket owner enforced (ACLs disabled) |

### Replication

| Need | Use |
|------|-----|
| Copy to another Region for DR/compliance/latency | CRR |
| Aggregate logs or copy prod to test in the same Region | SRR |
| Copy objects that existed before the rule | S3 Batch Replication |
| Predictable replication time with SLA | Replication Time Control (15 minutes) |
| Deletes of specific versions on the source must not propagate | Default behaviour (version deletes are never replicated) |
| Replicate from A to B to C | Configure A→C directly; chaining doesn't work |

## Architecture patterns

### Public static website on S3 (simple)

```
Browser ──HTTP──► bucket website endpoint (public bucket policy, BPA off for this bucket)
```

### Private bucket behind CloudFront (preferred for HTTPS)

```
Browser ──HTTPS──► CloudFront ──OAC (SigV4)──► private S3 bucket (BPA on, bucket policy allows CloudFront service principal)
```

### Cross-account access

```
Account A: IAM role "Analytics" (policy allows s3:GetObject on arn:aws:s3:::data-b/*)
Account B: bucket data-b, bucket policy allows Principal arn:aws:iam::A:role/Analytics
Both must allow; an explicit deny in either wins.
```

### Multi-Region resilience with replication

```
eu-west-1 bucket (versioned) ──CRR + RTC──► us-east-1 bucket (versioned, different account, Glacier IR class)
        │
        └──SRR──► eu-west-1 log-aggregation bucket
```

## Recent changes

- **Maximum object size raised to 50 TB (December 2025)** from 5 TB, in all storage classes. Single PUT is still limited to 5 GB; use multipart upload.
- **Account regional namespace for general purpose buckets (March 2026):** opt-in bucket names reserved per account and Region, with an account-ID-and-Region suffix.
- **Bucket quota:** default 10,000 general purpose buckets per account (Nov 2024), up to 1 million on request. The old limit of 100 is outdated.
- **Amazon Glacier (vault) service closed to new customers** on 15 December 2025; use the S3 Glacier storage classes.
- **S3 Express One Zone:** price cuts of up to 85% (April 2025), minimum storage duration of 1 hour, append support, atomic `RenameObject` (June 2025), lifecycle expiration.
- **Default security settings (April 2023):** new buckets have Block Public Access on and ACLs disabled (Object Ownership bucket owner enforced).
- **Default encryption (January 2023):** SSE-S3 is applied to all new uploads at no cost.
- **Strong consistency (December 2020):** read-after-write consistency for all operations. Old "eventual consistency for overwrites" material is outdated.
- **New bucket types:** S3 Tables (Apache Iceberg tables, Dec 2024) and S3 Vectors (vector storage, GA 2025) exist, but are rarely central to SAA-C03 questions.

## Exam traps

- **Durability ≠ availability.** All classes have 11 nines durability; availability differs (One Zone-IA 99.5%). A question about "survives AZ loss" is about the number of AZs, not durability.
- **One Zone-IA and Express One Zone lose data if their AZ is destroyed.** Don't use them for the only copy of critical data.
- **Minimum storage duration and minimum object size charges** make IA and Glacier classes expensive for short-lived or tiny objects.
- **Glacier Instant Retrieval vs Standard-IA:** both are millisecond access. Glacier IR is cheaper to store but costs more to retrieve and has a 90-day minimum. Quarterly access → Glacier IR; monthly → Standard-IA.
- **Intelligent-Tiering has no retrieval fee** but has a per-object monitoring fee; objects under 128 KB are never moved to cheaper tiers.
- **Replication needs versioning on both buckets** and only copies new objects. "Existing objects" → Batch Replication.
- **Deleting a specific version is never replicated.** Delete markers replicate only if you enable that option.
- **S3 is regional;** bucket names are global by default (account regional namespace is opt-in).
- **Website endpoint is HTTP only.** HTTPS needs CloudFront.
- **403 on a website** = permissions (bucket policy or Block Public Access), not a missing index document (that gives 404).
- **Cross-account needs both sides:** a bucket policy alone isn't enough for a principal in another account if that account's IAM policy doesn't allow it.
- **ACLs are legacy.** "Use object ACLs" is usually the wrong answer for new designs.
- **Suspending versioning doesn't delete old versions** (and you keep paying for them).
- **Single PUT limit is 5 GB**; the 50 TB object limit only applies through multipart upload.

## Key takeaways

- S3 buckets are Regional; names are globally unique unless you opt in to the account regional namespace.
- Key = prefix + object name; no real folders.
- Max object 50 TB; single PUT 5 GB; multipart above 100 MB recommended.
- Up to 10 tags per object; tags drive lifecycle and ABAC.
- Strong read-after-write consistency for everything.
- Access = (IAM allow OR bucket policy allow) AND no explicit deny; cross-account needs both.
- Use IAM roles for EC2; use bucket policies for cross-account and public access.
- Block Public Access and disabled ACLs are the defaults; keep them.
- Static website = HTTP website endpoint + public read policy; add CloudFront for HTTPS.
- Versioning protects from overwrite/delete; delete markers hide objects; suspend keeps old versions.
- CRR/SRR need versioning on both sides, replicate only new objects, no chaining; Batch Replication for existing objects; RTC for 15-minute SLA.
- 11 nines durability everywhere; availability varies by class.
- Standard → Intelligent-Tiering (unknown) → Standard-IA (monthly) → One Zone-IA (recreatable) → Glacier IR (quarterly, ms) → Glacier Flexible (minutes/hours) → Deep Archive (12-48 h).
- Minimum durations: IA 30 days, Glacier IR/Flexible 90 days, Deep Archive 180 days, Express One Zone 1 hour.
- Express One Zone = directory bucket in one AZ, single-digit ms latency, co-locate compute.

## Further reading

- https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/BucketRestrictions.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/gpbucketnamespaces.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingObjects.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-policy-language-overview.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteHosting.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-overview.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html
- https://aws.amazon.com/s3/storage-classes/
- https://aws.amazon.com/s3/faqs/
