# Amazon S3: Security (Encryption, CORS, Object Lock, Access Points)

SAA-C03, Module 12 · Builds on Module 10 (bucket policies, Block Public Access, versioning, replication) and Module 11 (lifecycle, events, performance).

## Exam relevance

- **Task 1.3 Determine appropriate data security controls**: choosing the right encryption at rest (SSE-S3, SSE-KMS, DSSE-KMS, SSE-C, client-side), enforcing encryption in transit, key management and rotation, WORM retention (Object Lock, Glacier Vault Lock), protecting against accidental deletion (MFA Delete, versioning).
- **Task 1.1 Design secure access to AWS resources**: pre-signed URLs, access points and their policies, VPC-only access points, the layering of bucket policy + access point policy + VPC endpoint policy + KMS key policy.
- **Task 1.2 Design secure workloads and applications**: CORS for browser apps, Multi-Region Access Points for resilient global access, request transformation (S3 Object Lambda).

Typical exam patterns:
- "Auditable key usage / separate key permissions / control rotation" → SSE-KMS with a customer managed key.
- "Keys must never be stored by AWS / company manages keys on premises" → SSE-C or client-side encryption.
- "Multi-layer encryption mandated by compliance" → DSSE-KMS.
- "Throttling after enabling SSE-KMS at high request rates" → KMS request quota; fix with **S3 Bucket Keys** or a quota increase.
- "Deny any request not using HTTPS" → bucket policy `Deny` with `aws:SecureTransport = false`.
- "No one, not even root, can delete for N years" → Object Lock **compliance mode**.
- "Temporary access to a private object for a user without AWS credentials" → pre-signed URL.
- "Browser JavaScript on site A blocked when calling bucket B" → CORS configuration on bucket B.
- "Many teams with different prefixes, bucket policy is getting too large" → S3 Access Points.

## Core concepts

### Encryption at rest: the five options

| Method | Who manages keys | Header on PUT | Notes |
|---|---|---|---|
| **SSE-S3** | S3 owns and manages keys (AES-256) | `x-amz-server-side-encryption: AES256` | **Default** for every bucket since Jan 2023. No extra cost, no KMS calls, no key-level audit trail. |
| **SSE-KMS** | AWS KMS key (AWS managed `aws/s3` or customer managed) | `x-amz-server-side-encryption: aws:kms` | Key policy controls who can decrypt; every use logged in CloudTrail; you can rotate, disable, schedule deletion. Uses KMS API calls (GenerateDataKey on upload, Decrypt on download). |
| **DSSE-KMS** | KMS key, two independent layers of encryption | `x-amz-server-side-encryption: aws:kms:dsse` | For standards that require two layers (for example CNSSP 15). Costs more than SSE-KMS. |
| **SSE-C** | Customer supplies the key with every request; S3 does not store it | `x-amz-server-side-encryption-customer-*` headers | HTTPS required. If you lose the key, the object is unrecoverable. **Disabled by default on new buckets since April 2026**; must be explicitly allowed with `PutBucketEncryption`. |
| **Client-side encryption** | Customer, entirely | none (S3 just stores ciphertext) | Encrypt before upload, decrypt after download (for example the Amazon S3 Encryption Client, optionally with KMS keys). S3 never sees plaintext. |

Key points:
- **Default encryption** is a bucket setting (SSE-S3, SSE-KMS or DSSE-KMS). It applies to objects uploaded without encryption headers. It does not re-encrypt existing objects. To re-encrypt existing objects use S3 Batch Operations (copy in place) or a copy job.
- To **force a specific type** (for example, must be SSE-KMS with a particular key), set default encryption to that key and/or add a bucket policy that denies `PutObject` when `s3:x-amz-server-side-encryption` is not `aws:kms` or when `s3:x-amz-server-side-encryption-aws-kms-key-id` is not the approved key ARN. Bucket policies are evaluated before default encryption is applied.
- **AWS managed key `aws/s3`** vs **customer managed key**: only a customer managed key lets you edit the key policy, share it cross-account, control rotation period, disable it, or use it for cross-account access to the encrypted objects. Cross-account readers of SSE-KMS objects need permission on both the bucket and the KMS key.
- **KMS request quota**: SSE-KMS (and DSSE-KMS) uploads and downloads count against the account's per-Region KMS cryptographic request quota (shared across services; typically 5,500, 10,000 or higher requests per second depending on Region; adjustable through Service Quotas). Symptom: `ThrottlingException` / 503 slow down at high request rates.
- **S3 Bucket Keys**: S3 generates a short-lived bucket-level key from KMS and uses it to create data keys, cutting KMS requests (and KMS cost) by up to 99%. Enable on the bucket or per object. CloudTrail then shows the bucket ARN (not object ARN) as the encryption context.
- Replicating SSE-KMS objects requires opting in to replicate KMS-encrypted objects and giving the replication role use of the destination key.

### Encryption in transit
- S3 offers HTTP and HTTPS endpoints; SDKs and the console use HTTPS by default. SSE-C requires HTTPS.
- Force TLS with a bucket policy: `Deny` `s3:*` when `"Bool": {"aws:SecureTransport": "false"}`. Optionally require a minimum TLS version with `s3:TlsVersion`.

### CORS (Cross-Origin Resource Sharing)
- An **origin** = scheme + host + port. `https://www.example.com` and `https://api.example.com` are different origins.
- Browsers send a **preflight** `OPTIONS` request for non-simple cross-origin calls; the target must answer with `Access-Control-Allow-Origin`, `-Methods`, `-Headers`.
- In S3 you add a **CORS configuration (JSON/XML) to the bucket being called** (the cross-origin target), listing allowed origins (specific or `*`), methods, headers, `MaxAgeSeconds`, exposed headers.
- CORS is a browser control, not an authorization mechanism. It does not replace bucket policies.
- When CloudFront sits in front of S3, forward the `Origin` (and related) headers via an origin request policy or use a response headers policy so CORS headers are returned and cached correctly.

### MFA Delete
- Requires an MFA code to **permanently delete an object version** or **change the versioning state** (suspend versioning). Not needed to enable versioning or list versions.
- Versioning must be enabled. Only the **bucket owner's root user** can enable or disable MFA Delete, and only through the AWS CLI/SDK/API (not the console).
- Not compatible with lifecycle configurations on the same bucket.

### Server access logging
- Records every request (authorized or denied, any account) in detail. Best-effort delivery, typically within hours.
- Destination S3 bucket must be in the **same Region and same account**; logs to S3 are SSE-S3 only. Analyse with Athena.
- **Never log a bucket into itself**: each log write creates another log record, an endless loop and growing cost.
- Since 2026 logs can also be delivered to **CloudWatch Logs** (structured, can be cross-account/cross-Region, KMS encryption).
- Compare with **CloudTrail data events** for S3: API-level audit with IAM identity, near-real-time, delivered to S3/CloudWatch, extra cost. For "who called DeleteObject with which IAM principal" pick CloudTrail data events.

### Pre-signed URLs
- A URL signed with the creator's credentials granting time-limited GET or PUT on a specific object. Whoever holds the URL acts with the **signer's permissions**.
- Expiry: console 1 minute to 12 hours; CLI/SDK up to **7 days (604,800 s)** with IAM user long-term credentials (default 3,600 s). If signed with temporary credentials (an IAM role, STS), the URL stops working when those credentials expire, even if the URL's expiry is later.
- Use cases: premium downloads for logged-in users, direct browser uploads to a precise key without exposing credentials, ever-changing user lists.
- Restrict further with bucket policy conditions (for example `aws:SourceIp`, `s3:signatureAge`).
- For many files or a whole site path behind CloudFront, use **CloudFront signed URLs or signed cookies** instead.

### WORM retention
**S3 Object Lock** (on S3 buckets, requires versioning, which is enabled automatically; can be enabled on existing buckets):
- Protects **object versions**, not keys. A simple DELETE still adds a delete marker; the locked version stays.
- **Compliance mode**: no user, including root, can delete or overwrite the version or shorten retention until it expires. Only way out is closing the account.
- **Governance mode**: users with `s3:BypassGovernanceRetention` and the header `x-amz-bypass-governance-retention:true` can delete or shorten. Good for testing retention or "protect from most users".
- **Retention period**: a retain-until date; can be extended, never shortened in compliance mode. A **default retention** can be set on the bucket.
- **Legal hold**: on/off flag, no expiry, independent of retention; anyone with `s3:PutObjectLegalHold` can set or remove it.
- Works with replication (Object Lock settings replicate when configured) and with S3 Batch Operations to apply retention to existing objects.

**Amazon Glacier Vault Lock** (the original vault-based service, formerly "Amazon S3 Glacier"): attach a vault lock policy, confirm within 24 hours, then the policy is immutable (WORM). The vault-based service stopped accepting **new** customers on 15 Dec 2025; for new archives use S3 Glacier storage classes with S3 Object Lock.

### Access Points
- A named network endpoint attached to a bucket, each with its own DNS name/ARN and **access point policy**. Lets you split a huge bucket policy into per-team policies (for example a `finance` access point limited to `finance/*`).
- Bucket policy must delegate to access points (common pattern: allow all actions where `s3:DataAccessPointAccount` is your account) or explicitly allow them.
- **Network origin**: Internet or **VPC**. A VPC-origin access point only accepts requests from that VPC through a **VPC endpoint** (gateway or interface). Three policies then apply: VPC endpoint policy (must allow the access point and bucket), access point policy, bucket policy.
- Default quota: 10,000 access points per account per Region (adjustable). Block Public Access can be set per access point.
- Access points also exist for directory buckets and can be attached to Amazon FSx for OpenZFS and FSx for NetApp ONTAP volumes so S3-API tools can read file data in place.

### Multi-Region Access Points (MRAP)
- One global endpoint (global ARN/hostname) fronting buckets in multiple Regions. Uses AWS Global Accelerator-style anycast routing to send each request to the **lowest-latency** bucket over the AWS backbone.
- Pair with **S3 Cross-Region Replication** (often bidirectional, with Replication Time Control) to keep buckets in sync. MRAP itself does not copy data.
- **Failover controls**: set Regions to active/passive and shift traffic within minutes during a Regional disruption (active-active or active-passive).
- Requests must be signed with SigV4A.

### S3 Object Lambda
- An Object Lambda Access Point (on top of a supporting standard access point) invokes a Lambda function on GET/HEAD/LIST to transform data on the fly: redact PII, convert formats, resize images, enrich from a database. One copy of the data serves many consumers.
- **Availability change**: closed to new customers since 7 Nov 2025 (existing customers can continue). For new designs, AWS recommends putting transformation logic in Lambda behind CloudFront/API Gateway or Lambda function URLs, or in the client. Exam items may still describe the feature.

## Decision tables

### Which encryption?

| Scenario says | Pick |
|---|---|
| Simplest, no cost, no key management | SSE-S3 (already the default) |
| Audit who used the key, separate decrypt permission, control rotation, cross-account | SSE-KMS with customer managed key |
| KMS throttling or KMS cost at high object volume | SSE-KMS + S3 Bucket Keys |
| Two layers of encryption mandated | DSSE-KMS |
| Company keeps its own keys outside AWS, S3 does the crypto | SSE-C (enable it on the bucket first, HTTPS) |
| Data must be encrypted before leaving the client / AWS must never see plaintext | Client-side encryption |
| Keys in a single-tenant HSM under customer control | SSE-KMS with a KMS custom key store (AWS CloudHSM) |

### Sharing and access

| Requirement | Pick |
|---|---|
| Time-limited access to one object for someone with no AWS identity | Pre-signed URL |
| Restrict many files / a site path for paying users via CDN | CloudFront signed cookies or signed URLs |
| Per-team permissions on shared data lake bucket | Access points (one per team/app) |
| Only reachable from a VPC | VPC-origin access point + VPC endpoint, or bucket policy `aws:SourceVpce` |
| Single global endpoint, lowest latency, Regional failover | Multi-Region Access Point + CRR |
| Different views of same data (redacted vs full) | Object Lambda (existing customers) or Lambda behind CloudFront |
| Browser app on another origin needs to call the bucket | CORS on the called bucket |

### Delete protection

| Requirement | Pick |
|---|---|
| Recover from accidental overwrite/delete | Versioning |
| Extra factor before permanent version delete | MFA Delete (root, CLI) |
| Immutable for N years, nobody can override | Object Lock compliance mode |
| Immutable but admins can override / testing | Object Lock governance mode |
| Hold indefinitely for litigation | Legal hold |

## Architecture patterns

**Enforce encryption and TLS with a bucket policy**

```
Bucket policy
 ├─ Deny s3:*         if aws:SecureTransport = false
 ├─ Deny s3:PutObject if s3:x-amz-server-side-encryption != aws:kms
 └─ Deny s3:PutObject if s3:x-amz-server-side-encryption-aws-kms-key-id != <approved key ARN>
Default encryption: SSE-KMS (approved key) + Bucket Key enabled
```

**VPC-only access point**

```
EC2 (private subnet) ─► VPC endpoint (policy) ─► Access point (VPC origin, policy) ─► Bucket (policy)
```

**Browser direct upload**

```
Browser ─► API (Lambda) returns pre-signed PUT URL ─► Browser PUTs file directly to S3
                      (bucket has CORS allowing PUT from https://app.example.com)
```

**Global active-active object storage**

```
            Multi-Region Access Point (global endpoint)
             /                 |                    \
   bucket us-east-1 <── CRR (bidirectional) ──> bucket eu-west-1
                      failover controls: active/passive
```

## Recent changes

- **Jan 2023**: SSE-S3 applied by default to all new objects in all buckets.
- **Apr 2023**: new buckets have Block Public Access on and ACLs disabled (Object Ownership: bucket owner enforced) by default.
- **Jun 2023**: DSSE-KMS launched.
- **Nov 2023**: Object Lock can be enabled on existing buckets without contacting Support.
- **Jul 2024**: default KMS cryptographic request quotas doubled in many Regions.
- **Nov 2025**: S3 Object Lambda closed to new customers (existing customers continue). Slides present it as generally available.
- **Dec 2025**: the vault-based Amazon Glacier service (with Vault Lock) closed to new customers; use S3 Glacier storage classes + Object Lock. The original name "S3 Glacier" for the vault service is now "Amazon Glacier".
- **Apr 2026**: SSE-C disabled by default for new general purpose buckets (and existing buckets in accounts with no SSE-C objects). Requests with SSE-C get 403 until enabled via `PutBucketEncryption` (`BlockedEncryptionTypes`). Slides do not mention this.
- **2026**: server access logs can be delivered to CloudWatch Logs; Object Lock adds variable retention (event holds).
- **Exam lag**: the 2026 items above (SSE-C blocked by default, BlockedEncryptionTypes, CloudWatch Logs delivery for access logs, variable retention) are newer than most exam items. No answer in this bank depends on them: SSE-C is still the answer for "keys outside AWS, S3 does the crypto" (just allow it on newer buckets), and a bucket policy Deny on the SSE-C headers blocks SSE-C under both old and new behaviour.

## Exam traps

- "Encrypt with keys the company manages" is ambiguous: if keys stay **outside AWS**, it is SSE-C or client-side; if the company wants to **control** keys inside AWS, it is SSE-KMS with a customer managed key.
- SSE-S3 is already on by default. An answer that says "enable default encryption to meet an encryption-at-rest requirement" adds nothing if SSE-S3 is acceptable; look for the qualifier (audit, rotation control).
- Changing default encryption does not re-encrypt existing objects.
- KMS throttling is solved by **Bucket Keys**, not by S3 prefixes (prefix spread helps S3 request rates, not KMS rates).
- CORS is configured on the bucket **receiving** the cross-origin request, not the bucket serving the HTML.
- MFA Delete: root user only, CLI only, versioning required. IAM users cannot enable it.
- Logging into the same bucket creates a loop.
- A pre-signed URL inherits the **signer's** permissions; if the signer lacks access, the URL fails. Role-signed URLs expire with the session.
- Object Lock protects versions; a plain DELETE still "works" by adding a delete marker.
- Compliance mode cannot be shortened or removed by root; governance mode can with a bypass permission.
- Glacier Vault Lock is for the vault-based Amazon Glacier service, not for S3 buckets.
- An access point with VPC origin needs a VPC endpoint whose policy permits the access point.
- Multi-Region Access Points route; replication copies. You need both.

## Key takeaways

- SSE-S3 is default and free; SSE-KMS adds key control and CloudTrail audit; DSSE-KMS = two layers; SSE-C = you send the key each request over HTTPS; client-side = S3 never sees plaintext.
- SSE-C is now blocked by default on new buckets; enable it explicitly if required.
- SSE-KMS uses KMS quota; enable S3 Bucket Keys to cut KMS calls by up to 99%.
- Force TLS with `aws:SecureTransport`; force SSE-KMS with `s3:x-amz-server-side-encryption` conditions.
- CORS: allow the calling origin on the called bucket.
- MFA Delete: versioning on, root user, CLI, protects permanent deletes and versioning changes.
- Access logs go to another bucket in the same Region and account.
- Pre-signed URLs: up to 7 days with IAM user credentials, 12 hours in the console, signer's permissions.
- Object Lock: compliance (nobody) vs governance (bypass permission); legal hold has no expiry.
- Access points simplify per-team permissions; VPC-origin access points need a VPC endpoint.
- Multi-Region Access Points: one global endpoint, lowest-latency routing, failover controls, plus CRR.
- Object Lambda transforms on read, but is closed to new customers.

## Further reading

- https://docs.aws.amazon.com/AmazonS3/latest/userguide/serv-side-encryption.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-s3-c-encryption-setting-faq.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/amazons3-ol-change.html
- https://docs.aws.amazon.com/kms/latest/developerguide/requests-per-second.html
