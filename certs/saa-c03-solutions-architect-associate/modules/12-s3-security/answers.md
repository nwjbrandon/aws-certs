# Answers: Amazon S3: Security (Encryption, CORS, Object Lock, Access Points)

SAA-C03 · Module 12 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** D

**Why D:** Since January 2023 every new object is encrypted at rest with SSE-S3 (AES-256) automatically, at no additional cost and with no key management. No configuration change is needed to satisfy a generic encryption-at-rest requirement.

**Why not the others:**
- A: Client-side encryption adds code and key management that the team explicitly wants to avoid.
- B: SSE-C makes the customer generate, store and send the key on every request, which is the opposite of "no key management".
- C: This works but adds KMS request charges and changes a setting that is not needed; SSE-S3 already meets the requirement with less effort and cost.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-encryption-faq.html

---

### Q2
**Answer:** D

**Why D:** With a customer managed key, every GenerateDataKey and Decrypt call is logged in AWS CloudTrail, and the security team controls the key policy and can disable the key at any time, which makes the objects unreadable.

**Why not the others:**
- A: Usage is logged in CloudTrail, but an AWS managed key cannot be disabled, deleted or have its key policy edited by the customer.
- B: SSE-S3 keys are owned by S3; there is no per-key audit trail and the customer cannot disable the key.
- C: S3 does not log key usage for SSE-C, and "disabling" would rely on application changes rather than a key control.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html

---

### Q3
**Answer:** A

**Why A:** An S3 Bucket Key is a bucket-level key derived from the KMS key that S3 uses to generate data keys locally, reducing KMS requests by up to 99%. It is a one-time bucket setting and keeps SSE-KMS semantics.

**Why not the others:**
- B: Prefix spreading increases S3 per-prefix request capacity, but the throttling here comes from the KMS cryptographic request quota, which is per account and Region.
- C: The KMS request quota is shared across all keys in the account and Region, so splitting keys does not help, and it adds application complexity.
- D: Dual-layer encryption still calls KMS for every object and costs more; it does not reduce KMS request volume.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html

---

### Q4
**Answer:** B

**Why B:** DSSE-KMS applies two layers of AES-256 encryption server-side using KMS keys, designed for standards that mandate multi-layer encryption, with S3 doing the work.

**Why not the others:**
- A: Rotation changes key material over time but still gives only one layer of encryption.
- C: Bucket Keys apply to SSE-KMS and reduce KMS calls; they do not add a second encryption layer, and SSE-S3 is single-layer.
- D: This does produce two layers, but the client-side layer is not managed server-side by AWS, which the company explicitly wants.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingDSSEncryption.html

---

### Q5
**Answer:** B

**Why B:** With SSE-C, S3 encrypts and decrypts using a key supplied with each request and discards the key afterwards, so the key never stays in AWS. HTTPS is mandatory. Note: buckets created before April 2026 accept SSE-C by default; newer buckets block it until the owner allows it with PutBucketEncryption. SSE-C is the right choice either way.

**Why not the others:**
- A: CloudHSM is still an AWS-hosted HSM; the keys live in AWS.
- C: Imported key material is still stored in AWS KMS, which violates "never stored in AWS".
- D: This keeps keys outside AWS but moves encryption to the client, which the firm wants to avoid.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerSideEncryptionCustomerKeys.html

---

### Q6
**Answer:** C

**Why C:** Only client-side encryption guarantees that S3 receives and stores ciphertext; plaintext never reaches AWS.

**Why not the others:**
- A: Two server-side layers still require S3 to receive plaintext.
- B: With SSE-C the plaintext and the key are sent to S3, which performs the encryption, so AWS briefly handles plaintext.
- D: S3 encrypts the plaintext it receives; AWS processes plaintext server-side.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingClientSideEncryption.html

---

### Q7
**Answer:** B

**Why B:** The aws:SecureTransport global condition key is false for HTTP requests, so an explicit Deny rejects all unencrypted requests regardless of other Allow statements.

**Why not the others:**
- A: Default encryption protects data at rest, not in transit.
- C: Transfer Acceleration speeds uploads through edge locations; it does not block HTTP requests.
- D: Block Public Access prevents public grants; it does not inspect the transport protocol.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html

---

### Q8
**Answer:** D

**Why D:** A bucket policy is evaluated before the object is stored, so an explicit Deny on mismatching encryption headers rejects non-compliant uploads. Default encryption alone would not override an explicit SSE-S3 or different-key header.

**Why not the others:**
- A: The key policy controls who can use that key; it cannot stop uploads that use a different key or SSE-S3.
- B: Bucket Keys reduce KMS calls; they do not restrict which key a request may use.
- C: Default encryption applies only when no encryption header is sent; requests that specify SSE-S3 or another key are accepted as sent.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html

---

### Q9
**Answer:** A, D

**Why A, D:**
- A: Changing default encryption does not touch existing objects. Batch Operations can copy objects in place with new encryption settings at scale, with tracking and a completion report.
- D: Default encryption ensures new objects uploaded without headers are encrypted with SSE-KMS going forward.

**Why not the others:**
- B: Versioning keeps prior versions; it does not rewrite or re-encrypt objects.
- C: S3 never re-encrypts existing objects when default encryption changes.
- E: This works but is slow and operationally heavy for 400 million objects compared with Batch Operations.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-copy-object.html

---

### Q10
**Answer:** B

**Why B:** Reading SSE-KMS objects requires permission on both the object and the KMS key. For cross-account access, the key policy must allow the external account and the role's IAM policy must allow kms:Decrypt on the key.

**Why not the others:**
- A: ACLs are disabled by default and do not grant KMS permissions; the missing permission is on the key.
- C: The AWS managed key's policy cannot be edited to allow other accounts, so cross-account decryption would still fail.
- D: Bucket Keys reduce KMS calls but do not grant any permissions.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html

---

### Q11
**Answer:** A

**Why A:** The browser enforces CORS on the cross-origin target. The images bucket must return Access-Control-Allow-Origin for the web site's origin, which S3 does when a CORS rule allows it.

**Why not the others:**
- B: Public access does not add CORS headers; the browser still blocks the script request.
- C: CORS must be configured on the bucket receiving the cross-origin request, not on the page origin.
- D: Transfer Acceleration changes the network path, not response headers.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors.html

---

### Q12
**Answer:** C

**Why C:** Origin is scheme + host + port; different subdomains are different hosts, so these are different origins.

**Why not the others:**
- A: Port 80 is the default for HTTP, so these are the same origin.
- B: Same scheme, host and port; only the path differs, so it is the same origin.
- D: Port 443 is the default for HTTPS, so these are the same origin.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors.html

---

### Q13
**Answer:** B

**Why B:** MFA Delete requires an MFA code to permanently delete an object version or change the bucket versioning state.

**Why not the others:**
- A: This would affect uploads, not version deletes, and it is evaluated on the session rather than requiring a code per request.
- C: Governance mode blocks deletes for users without bypass permissions; it does not require an MFA code and is unrelated to suspending versioning.
- D: Block Public Access prevents public grants and has nothing to do with deletes.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html

---

### Q14
**Answer:** A, C

**Why A, C:**
- A: Only the root user of the account that owns the bucket can enable or disable MFA Delete, regardless of IAM permissions.
- C: The console does not support configuring MFA Delete; you call PutBucketVersioning with the MFA parameter.

**Why not the others:**
- B: SCPs restrict permissions; they cannot turn on a bucket feature.
- D: MFA Delete is unrelated to the encryption type.
- E: MFA Delete requires versioning to be enabled, not suspended.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html

---

### Q15
**Answer:** C

**Why C:** When the source and destination are the same, writing log objects is itself logged, producing an endless and growing loop. Logs should go to a separate bucket.

**Why not the others:**
- A: Logging does not change versioning settings.
- B: Logging writes request records, not copies of data objects.
- D: Log objects can be managed by lifecycle rules; storage class is not the cause of exponential growth.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html

---

### Q16
**Answer:** C

**Why C:** CloudTrail data events capture object-level API calls such as DeleteObject with the IAM identity, and can be delivered to CloudWatch Logs for metric filters and alarms within minutes.

**Why not the others:**
- A: Event notifications tell you an object was removed, but do not include the full IAM principal details needed for auditing and do not record past events.
- B: Storage Lens provides aggregated usage and activity metrics, not per-request identity records.
- D: Access logs are best-effort and typically delivered within hours, and are not designed for near real-time alerting.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-s3-info.html

---

### Q17
**Answer:** B

**Why B:** A pre-signed URL grants temporary GET access to one object using the signer's permissions, without giving the viewer any AWS credentials.

**Why not the others:**
- A: Public objects can be shared and downloaded by anyone, which defeats access control.
- C: Managing IAM users for customers does not scale and is not a recommended pattern.
- D: CORS controls browser cross-origin behavior; it does not grant access to private objects.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html

---

### Q18
**Answer:** D

**Why D:** A pre-signed URL is valid only while the credentials used to sign it are valid. Role credentials are temporary, so the URL expires with the session even if a longer expiry was requested.

**Why not the others:**
- A: Pre-signed URLs are authenticated requests and are not affected by Block Public Access in this way.
- B: A pre-signed URL can be used repeatedly until it expires.
- C: With long-term IAM user credentials, pre-signed URLs can last up to 7 days.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html

---

### Q19
**Answer:** C

**Why C:** A pre-signed PUT URL authorizes a single upload to a specific key for a limited time, letting the client upload directly with no embedded credentials.

**Why not the others:**
- A: Transfer Acceleration improves speed but still requires an authorized request.
- B: This makes the bucket world-writable, which is insecure.
- D: CORS does not grant write permission to a private bucket.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/PresignedUrlUploadObject.html

---

### Q20
**Answer:** A

**Why A:** Compliance mode prevents any user, including root, from deleting or overwriting the locked object version or shortening its retention until it expires.

**Why not the others:**
- B: Lifecycle transitions change storage class; they do not prevent deletion.
- C: Users with s3:BypassGovernanceRetention can delete or shorten retention in governance mode.
- D: The root user with an MFA device can still permanently delete versions.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

---

### Q21
**Answer:** C

**Why C:** Governance mode protects objects from most users while letting principals with the bypass permission (and the bypass header) delete objects or shorten retention.

**Why not the others:**
- A: In compliance mode nobody can delete early, even with a short period, so a wrong configuration cannot be fixed until it expires.
- B: Legal holds have no expiry and anyone with s3:PutObjectLegalHold can remove them, so they don't match "retention testing" and give no fixed period.
- D: MFA Delete does not provide time-based retention.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

---

### Q22
**Answer:** A

**Why A:** A legal hold prevents deletion and overwrite with no expiry date, independent of any retention period, and stays until explicitly removed.

**Why not the others:**
- B: Storage class changes do not prevent deletion.
- C: This would lock data for decades even after the case closes, with no way to shorten it.
- D: MFA Delete still allows a root user with MFA to delete versions.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

---

### Q23
**Answer:** B

**Why B:** Object Lock protects object versions. A simple DELETE succeeds by creating a delete marker; the locked version is not removed and can still be read by version ID.

**Why not the others:**
- A: Default retention applies to every new object version placed in the bucket.
- C: S3 has no trash area; versioning and delete markers provide this behavior.
- D: That is what happens for a DELETE that specifies the locked version ID, not for a simple DELETE.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

---

### Q24
**Answer:** C, D, E

**Why C, D, E:**
- C: Retention can always be extended by an authorized user, but compliance mode prevents shortening.
- D: Legal holds and retention periods are independent; an object can have both.
- E: Object Lock works only on versioned buckets; enabling Object Lock turns on versioning.

**Why not the others:**
- A: Since late 2023 Object Lock can be enabled on existing buckets.
- B: Locks apply to specific object versions; new versions get their own settings (from explicit headers or the bucket default).
- F: No user, including root, can delete compliance-mode versions before retention expires.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

---

### Q25
**Answer:** A

**Why A:** Vault Lock attaches a policy to a vault; after initiating, you have 24 hours to test and complete the lock, after which the policy is immutable.

**Why not the others:**
- B: Object Lock is a feature of S3 buckets, not of Glacier vaults.
- C: A vault access policy can be edited or removed later, so it is not immutable.
- D: MFA Delete is an S3 bucket versioning feature.

**Ref:** https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-lock.html

---

### Q26
**Answer:** B

**Why B:** S3 Object Lock provides WORM protection per object version, with retention periods (compliance mode cannot be shortened by anyone) and per-object legal holds. It keeps working when lifecycle moves objects into S3 Glacier storage classes.

**Why not the others:**
- A: MFA Delete does not provide retention periods or WORM guarantees.
- C: Vault Lock applies to vaults in the separate vault-based Glacier service, not to objects in an S3 bucket's Glacier storage classes, and it has no per-object legal holds. The vault-based service also stopped accepting new customers on 15 December 2025.
- D: EFS lifecycle does not provide WORM retention.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

---

### Q27
**Answer:** A

**Why A:** Access points provide separate endpoints with independent policies, so each team's rules live in its own policy instead of one huge bucket policy.

**Why not the others:**
- B: This duplicates data and adds replication management.
- C: Possible for same-account principals, but it does not help cross-account teams and spreads permissions across many identities; access points are the designed solution.
- D: ACLs are legacy, disabled by default, and cannot express prefix-scoped rules well.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html

---

### Q28
**Answer:** A, E

**Why A, E:**
- A: A VPC network origin makes the access point reject any request that does not originate from the specified VPC.
- E: Traffic must reach S3 through a VPC endpoint, and its policy must permit the access point and the underlying bucket.

**Why not the others:**
- B: An internet gateway path would not originate through a VPC endpoint, and is not required.
- C: Private VPC traffic through an endpoint does not carry public source IPs; the VPC origin setting is the correct control.
- D: Transfer Acceleration is a public edge feature unrelated to VPC restriction.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-vpc.html

---

### Q29
**Answer:** D

**Why D:** With a VPC-origin access point, three policies apply: the VPC endpoint policy, the access point policy and the bucket policy. A restrictive endpoint policy that does not list the access point will deny the request.

**Why not the others:**
- A: Acceleration is unrelated and does not work through VPC endpoints.
- B: CORS affects browsers, not SDK calls from EC2.
- C: Ownership affects ACLs and object ownership, not access through endpoints.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-vpc.html

---

### Q30
**Answer:** B

**Why B:** A Multi-Region Access Point provides one global endpoint that routes requests over the AWS network to the closest bucket. Replication rules keep the buckets synchronized.

**Why not the others:**
- A: Origin groups provide failover for reads, not latency routing for writes and reads to the nearest bucket.
- C: Single-Region access points have Region-specific hostnames and S3 requires correct signing; this is complex and does not provide a managed global endpoint.
- D: Acceleration speeds transfers to one bucket; it does not route to multiple Regional buckets.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html

---

### Q31
**Answer:** D

**Why D:** Failover controls let you mark Regions active or passive; changing the routing status shifts traffic within minutes without application changes.

**Why not the others:**
- A: S3 bucket endpoints with custom DNS names and signing make this complex, and it does not use the existing global endpoint.
- B: The set of buckets in a Multi-Region Access Point cannot be changed after creation.
- C: This requires code or config changes in every application, which is more overhead than failover controls.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/MrapFailover.html

---

### Q32
**Answer:** B

**Why B:** Object Lambda transforms data as it is retrieved, so one stored copy serves both full and redacted views.

**Why not the others:**
- A: This maintains a second copy and introduces delay.
- C: Redacting in place would remove data the billing team needs.
- D: S3 Select is closed to new customers and requires each consumer to write SQL queries; it cannot transparently present a redacted view through the normal GET API the way Object Lambda does.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/transforming-objects.html

---

### Q33
**Answer:** B

**Why B:** CloudFront caches responses at edge locations worldwide. A Lambda@Edge function on the origin request (or response) produces the resized variant only on a cache miss, and CloudFront serves later requests from cache. This pattern is long established and still recommended.

**Why not the others:**
- A: S3 Event Notifications do not fire on GET requests.
- C: Batch Operations runs bulk jobs; it is not invoked per download.
- D: S3 Object Lambda transforms each GET in the bucket's Region and does not cache at the edge, so every request reruns the resize. It has also been closed to new customers since 7 November 2025.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-at-the-edge.html

---

### Q34
**Answer:** A

**Why A:** S3 Bucket Keys use a bucket-level key, so KMS calls are made far less often and the encryption context is the bucket ARN. Key usage is still audited, but at bucket granularity.

**Why not the others:**
- B: Key policies control permissions, not log granularity.
- C: Objects remain encrypted under the KMS key.
- D: KMS calls are still logged; there are just fewer of them.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html

---

### Q35
**Answer:** A

**Why A:** SSE-C requires HTTPS: S3 refuses SSE-C requests over HTTP, so the customer key is never exposed in transit. This holds regardless of whether the bucket's SSE-C setting is allowed or blocked.

**Why not the others:**
- B: Bucket Keys apply only to SSE-KMS and have nothing to do with the transport protocol.
- C: Default encryption applies only when no encryption headers are sent and does not depend on the protocol.
- D: SSE-C keys are never stored in KMS, and HTTP is not allowed at all.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerSideEncryptionCustomerKeys.html

---

### Q36
**Answer:** A, E

**Why A, E:**
- A: SSE-KMS replication is opt-in; the rule must include source selection criteria for KMS-encrypted objects and a replica KMS key in the destination Region.
- E: The replication role must be able to decrypt with the source key and encrypt with the destination key.

**Why not the others:**
- B: Bucket Keys reduce KMS calls; they do not enable replication of KMS-encrypted objects.
- C: This changes the security posture instead of fixing replication.
- D: MFA Delete is unrelated to replication of encrypted objects.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-config-for-kms-objects.html

---

### Q37
**Answer:** A

**Why A:** The aws:kms value requests SSE-KMS; an optional key ID header selects a specific key.

**Why not the others:**
- B: This header is used with SSE-C.
- C: AES256 requests SSE-S3.
- D: This value requests dual-layer DSSE-KMS.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/specifying-kms-encryption.html

---

### Q38
**Answer:** C

**Why C:** A pre-signed request is still evaluated against the bucket policy, so an explicit Deny based on source IP blocks use of the URL from other networks.

**Why not the others:**
- A: Object Lock prevents deletion; it does not restrict who can read.
- B: A short expiry reduces risk but does not restrict network location.
- D: CORS is enforced by browsers for cross-origin scripts; tools like curl ignore it.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies.html

---

### Q39
**Answer:** C

**Why C:** A bucket default retention automatically applies the mode and period to every new object version placed in the bucket, with no application changes.

**Why not the others:**
- A: Expiration deletes objects; it does not protect them.
- B: MFA Delete adds a factor to permanent deletes but has no time-based retention.
- D: This deletes older versions after 30 days, which is the opposite of retention.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-configure.html

---

### Q40
**Answer:** D, E

**Why D, E:**
- D: Lifecycle rules can expire versions once retention ends, keeping costs controlled without manual action.
- E: Compliance mode prevents any principal, even a compromised administrator or root, from deleting or overwriting protected versions during the retention period.

**Why not the others:**
- A: Compromised administrators with the bypass permission could still delete data.
- B: Bucket Keys are about KMS cost, not deletion protection.
- C: MFA Delete is incompatible with lifecycle configurations and does not stop overwrites that create new versions.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

---

### Q41
**Answer:** A

**Why A:** Access points let you manage permissions per application or team without editing one large bucket policy.

**Why not the others:**
- B: That describes Amazon CloudFront.
- C: Encryption is configured per bucket or object, not per access point.
- D: Replication is a separate feature; access points do not copy data.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html

---

### Q42
**Answer:** C

**Why C:** A CloudHSM-backed custom key store keeps key material in the company's single-tenant HSM cluster while KMS and S3 integrate normally for SSE-KMS.

**Why not the others:**
- A: AWS managed keys are in multi-tenant KMS HSMs and are not controlled by the customer.
- B: The default key store is not a single-tenant HSM the customer controls.
- D: SSE-C does not use KMS or a managed HSM; the application must send the key with every request.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/keystore-cloudhsm.html

---

### Q43
**Answer:** D

**Why D:** For a preflighted PUT, S3 must allow the calling origin, the PUT method and the request headers used, so the browser receives the required Access-Control-Allow-* headers.

**Why not the others:**
- A: A permissive bucket policy does not produce CORS headers and opens the bucket to public writes.
- B: The allowed origin must be the calling page origin, not the bucket's own hostname.
- C: PUT is not allowed, so the preflight still fails.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManageCorsUsing.html

---

### Q44
**Answer:** D

**Why D:** Downloading an SSE-KMS object requires permission to call Decrypt on the key, in addition to s3:GetObject.

**Why not the others:**
- A: Bucket Keys do not affect per-user permissions.
- B: Any authorized request can read them.
- C: Customer-provided keys in headers are only for SSE-C.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html

---

### Q45
**Answer:** C

**Why C:** Default encryption sets the encryption used when a request does not specify one. Changing it does not modify objects already in the bucket.

**Why not the others:**
- A: Explicit headers in the request take precedence over the default.
- B: All buckets have SSE-S3 default encryption automatically.
- D: SSE-C cannot be a default because S3 never stores the customer key.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html

---

### Q46
**Answer:** B

**Why B:** The console limits pre-signed URL expiry to 12 hours. With the CLI or SDK and long-term IAM user credentials, the expiry can be up to 7 days.

**Why not the others:**
- A: The console maximum is 12 hours.
- C: Role-signed URLs stop working when the role session expires.
- D: This exposes reports to everyone and depends on manual cleanup.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/ShareObjectPreSignedURL.html

---

### Q47
**Answer:** C

**Why C:** A Multi-Region Access Point only routes requests; it does not copy data. Replication (usually bidirectional CRR) keeps the buckets in sync.

**Why not the others:**
- A: Endpoints affect network paths, not data synchronization.
- B: Acceleration does not copy data between buckets.
- D: Replication actually requires versioning to be enabled.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html

---

### Q48
**Answer:** A

**Why A:** Server access logs record all requests, including denied and anonymous ones. Delivery to S3 is free; you pay only for log storage, and Athena can query them.

**Why not the others:**
- B: Data events cost per event recorded, which is more expensive at high volume when near real-time is not needed.
- C: Macie discovers sensitive data; it does not produce request logs.
- D: Event notifications do not cover denied requests or reads.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html

---

### Q49
**Answer:** B

**Why B:** The company can disable or schedule deletion of the key to make data unreadable, and all key use is logged in CloudTrail, while S3 performs encryption server-side.

**Why not the others:**
- A: S3 does not perform encryption and there is no KMS audit trail.
- C: SSE-S3 offers no customer control over the key or audit of its use.
- D: SSE-C provides no CloudTrail audit of key usage because the key is not in KMS.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/overview.html

---

### Q50
**Answer:** C

**Why C:** Access through an access point must be allowed by the access point policy (and by the bucket policy and identity policy). The finance/ object is outside the access point's allowed resources.

**Why not the others:**
- A: S3 does not redirect between access points.
- B: Identity policies alone are not enough when the access point policy does not grant access.
- D: Delegation means the bucket defers to access point policies, not that all requests through access points are allowed.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-policies.html

---

### Q51
**Answer:** C, E

**Why C, E:**
- C: Deleting a version by version ID is protected by MFA Delete.
- E: Changing the versioning state requires MFA when MFA Delete is enabled.

**Why not the others:**
- A: Enabling versioning does not require MFA.
- B: Uploads are not affected by MFA Delete.
- D: Read operations such as listing versions do not require MFA.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html

---

### Q52
**Answer:** D

**Why D:** If CloudFront does not include the Origin header in the cache key, it may serve a cached response without the right Access-Control-Allow-Origin header. Forwarding the CORS headers makes S3 return correct headers and CloudFront cache variants appropriately.

**Why not the others:**
- A: Without CORS rules S3 never returns the required headers.
- B: Acceleration does not affect CORS headers.
- C: Public access does not add CORS headers.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/header-caching.html

---

### Q53
**Answer:** C

**Why C:** With SSE-C, S3 keeps only a salted HMAC of the key for validation and discards the key. Losing the key means losing access to the data.

**Why not the others:**
- A: S3 does not store the key.
- B: There is no automatic re-encryption.
- D: SSE-C objects are not encrypted with a KMS key.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerSideEncryptionCustomerKeys.html

---

### Q54
**Answer:** A

**Why A:** A dedicated access point isolates the partner's permissions in its own policy, without editing rules that other consumers depend on, and supports cross-account principals.

**Why not the others:**
- B: Public access is not appropriate for a partner-only dataset.
- C: Replication adds data copies and cost; it is not needed to grant read access.
- D: Operationally heavy and not scalable.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html

---

### Q55
**Answer:** A, B, F

**Why A, B, F:**
- A: Governance mode protects objects from most users while letting authorized engineers delete early.
- B: Versioning preserves prior versions after overwrites or simple deletes and is required for Object Lock.
- F: KMS key usage is logged in CloudTrail, providing the audit trail.

**Why not the others:**
- C: SSE-S3 provides no key usage audit trail.
- D: This creates a logging loop and does not audit key usage.
- E: No one could remove backups early in compliance mode.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

---

### Q56
**Answer:** B

**Why B:** Each access point can have its own network origin and policy, giving clean separation for the same bucket.

**Why not the others:**
- A: Possible but becomes large and hard to manage; access points are designed for this.
- C: Duplicates data and costs; not necessary.
- D: Object Lambda transforms reads; it is not an access control mechanism for writes.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-access-points.html

---

### Q57
**Answer:** D

**Why D:** Bucket Keys reduce KMS requests by up to 99%. Existing objects only benefit after they are copied with the Bucket Key setting, which Batch Operations can do at scale.

**Why not the others:**
- A: A quota increase prevents throttling but does not reduce cost.
- B: This removes the customer managed key, violating the security requirement.
- C: Dual-layer encryption is more expensive and still calls KMS per object.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html

---

### Q58
**Answer:** D

**Why D:** SSE-S3 uses S3-owned keys and AES-256, with no customer key management.

**Why not the others:**
- A: That describes DSSE-KMS.
- B: That describes SSE-C.
- C: That describes SSE-KMS.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingServerSideEncryption.html

---

### Q59
**Answer:** D

**Why D:** Limiting the Deny to object data actions enforces VPC-only data access while console users can still manage bucket settings. A blanket deny on s3:* would also block administrative calls from outside the VPC.

**Why not the others:**
- A: Without a policy the bucket can still be accessed directly through its regular endpoint by authorized principals from anywhere.
- B: Block Public Access stops public grants but authenticated internet requests from any network are still allowed.
- C: This also blocks console and admin API calls from the corporate network, risking lockout.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html

---

### Q60
**Answer:** A

**Why A:** Customer managed keys support automatic rotation with a configurable period (90 to 2,560 days). KMS keeps prior key material so existing objects still decrypt.

**Why not the others:**
- B: Deleting the old key would make older objects unreadable.
- C: SSE-S3 rotation is managed by AWS and not configurable.
- D: AWS managed keys rotate on an AWS-defined schedule; customers cannot change it.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html

---

### Q61
**Answer:** B, D

**Why B, D:**
- B: The customer encrypts before upload with its own keys; AWS never holds them.
- D: With SSE-C the customer supplies the key on each request and S3 does not store it.

**Why not the others:**
- A: Both layers use keys managed in AWS (KMS and S3).
- C: Keys are owned and managed by Amazon S3.
- E: The key is customer controlled but stored in AWS KMS.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html

---

### Q62
**Answer:** A

**Why A:** SSE-C uploads carry the customer-algorithm header, so an explicit Deny on its presence rejects them. This works on any bucket. Since 2026 S3 also lets you block SSE-C directly in the bucket encryption configuration, and new buckets block it by default, but the bucket policy approach is valid either way.

**Why not the others:**
- B: Object Lock controls retention, not encryption types.
- C: Default encryption applies only when a request has no encryption headers; explicit SSE-C headers are not overridden or rejected by it.
- D: Bucket Keys only optimize SSE-KMS and do not block other encryption types.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerSideEncryptionCustomerKeys.html

---

### Q63
**Answer:** D

**Why D:** After a one-time delegation statement in the bucket policy, each application gets its own access point (unique hostname and policy) restricted to a VPC, without further bucket policy edits.

**Why not the others:**
- A: Still requires editing the bucket policy for every application.
- B: Pre-signed URLs are for temporary object access, not application onboarding, and administrator credentials are insecure.
- C: Multi-Region Access Points route requests across buckets in several Regions; they are not a per-application access control mechanism and have a low per-account quota.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-policies.html

---
