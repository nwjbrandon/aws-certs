# Questions: Amazon S3: Security (Encryption, CORS, Object Lock, Access Points)

SAA-C03 · Module 12 · 63 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 1.3 · **Difficulty:** easy

A startup stores application logs in a new Amazon S3 general purpose bucket. Its security policy requires that all data be encrypted at rest. The team does not want to manage keys or pay for additional encryption services. What must the solutions architect do to meet this requirement with the LEAST effort?

- A. Encrypt each log file with the AWS Encryption SDK before uploading.
- B. Enable SSE-C and pass a 256-bit key in the request headers for every upload.
- C. Configure default bucket encryption to use SSE-KMS with the AWS managed key aws/s3.
- D. Nothing extra; S3 applies SSE-S3 encryption to every new object by default.

---

### Q2
**Task:** 1.3 · **Difficulty:** medium

A healthcare company stores patient documents in Amazon S3. Auditors require a record of every time the encryption key is used to decrypt an object, and the security team must be able to immediately disable the key if a breach is suspected. Which encryption option meets these requirements?

- A. SSE-KMS with the AWS managed key aws/s3
- B. SSE-S3 with S3 server access logging enabled
- C. SSE-C with keys stored in AWS Secrets Manager
- D. SSE-KMS with a customer managed KMS key

---

### Q3
**Task:** 1.3 · **Difficulty:** medium

An analytics platform writes about 20,000 small objects per second to an S3 bucket that uses SSE-KMS with a customer managed key. After traffic grew, uploads started failing intermittently with throttling errors returned from AWS KMS. Which solution resolves the issue with the LEAST operational overhead while keeping SSE-KMS?

- A. Enable S3 Bucket Keys on the bucket.
- B. Spread object keys across more prefixes to increase the S3 request rate.
- C. Create a second KMS key and alternate uploads between the two keys in the application.
- D. Change the bucket's default encryption to DSSE-KMS.

---

### Q4
**Task:** 1.3 · **Difficulty:** easy

A defense contractor must comply with a standard that requires two independent layers of encryption at rest for files stored in Amazon S3. The company wants AWS to manage the encryption process server-side. Which option should the solutions architect choose?

- A. SSE-KMS with automatic key rotation enabled
- B. DSSE-KMS (dual-layer server-side encryption with AWS KMS keys)
- C. SSE-S3 combined with S3 Bucket Keys
- D. Client-side encryption followed by SSE-S3

---

### Q5
**Task:** 1.3 · **Difficulty:** medium

A financial firm must keep encryption keys in its on-premises key management system. Keys must never be stored in AWS, but the firm wants Amazon S3 to perform the encryption and decryption to avoid changing its data processing tools. Which approach meets these requirements?

- A. Use SSE-KMS with an AWS KMS custom key store backed by AWS CloudHSM.
- B. Use SSE-C, sending the customer-provided key in request headers over HTTPS on every PUT and GET.
- C. Use SSE-KMS with a customer managed key that has imported key material.
- D. Use the Amazon S3 Encryption Client to encrypt objects before upload.

---

### Q6
**Task:** 1.3 · **Difficulty:** medium

A company is legally required to ensure that AWS never has access to the plaintext of certain research files, even temporarily during processing. The files will be stored in Amazon S3. Which solution meets this requirement?

- A. Use DSSE-KMS so that the data is encrypted twice.
- B. Use SSE-C so that AWS does not store the encryption key.
- C. Encrypt the files on the client with keys held by the company before uploading them to S3.
- D. Use SSE-KMS with a customer managed key and a restrictive key policy.

---

### Q7
**Task:** 1.3 · **Difficulty:** easy

A security engineer must ensure that all requests to an S3 bucket use HTTPS. Any plain HTTP request must be rejected. What should the engineer do?

- A. Enable default encryption with SSE-KMS on the bucket.
- B. Add a bucket policy statement that denies s3:* when the aws:SecureTransport condition key is false.
- C. Enable S3 Transfer Acceleration on the bucket.
- D. Turn on S3 Block Public Access for the bucket.

---

### Q8
**Task:** 1.3 · **Difficulty:** medium

A company requires that every object uploaded to a bucket be encrypted with one specific customer managed KMS key. Developers sometimes upload with SSE-S3 headers or a different KMS key, and those uploads must be rejected. Which solution meets this requirement?

- A. Add a KMS key policy on the approved key that denies all other principals.
- B. Enable S3 Bucket Keys for the approved key.
- C. Set default bucket encryption to SSE-KMS with the approved key.
- D. Add a bucket policy that denies s3:PutObject unless s3:x-amz-server-side-encryption is aws:kms and s3:x-amz-server-side-encryption-aws-kms-key-id equals the approved key ARN.

---

### Q9
**Task:** 1.3 · **Difficulty:** medium

A bucket that has held unencrypted and SSE-S3 objects for years must now have every object, existing and new, encrypted with SSE-KMS. The bucket contains 400 million objects. Which approach meets this requirement with the LEAST operational effort? (Choose two.)

- A. Run an S3 Batch Operations job that copies each existing object in place with SSE-KMS.
- B. Enable S3 Versioning, which re-writes every object with the bucket's current encryption setting.
- C. Rely on the default encryption change to re-encrypt existing objects automatically within 24 hours.
- D. Change the bucket's default encryption to SSE-KMS with the required key.
- E. Write a script on an EC2 instance that downloads and re-uploads every object.

---

### Q10
**Task:** 1.1 · **Difficulty:** medium

Account A owns an S3 bucket encrypted with SSE-KMS using a customer managed key in Account A. An application role in Account B has been granted s3:GetObject in the bucket policy, but GetObject calls return AccessDenied. What is the MOST likely fix?

- A. Add Account B as a grantee in the object ACLs.
- B. Allow the Account B role to use kms:Decrypt in the key policy of the KMS key, and grant the permission in the role's IAM policy.
- C. Change the bucket's encryption to the AWS managed key aws/s3.
- D. Enable S3 Bucket Keys on the bucket.

---

### Q11
**Task:** 1.2 · **Difficulty:** easy

A web application hosted at https://www.example.com loads images from a separate S3 bucket website endpoint. The browser console shows that requests for the images made by JavaScript are blocked with a cross-origin error. What should the solutions architect do?

- A. Add a CORS configuration to the bucket that hosts the images, allowing GET from https://www.example.com.
- B. Make the image bucket's objects public with a bucket policy.
- C. Add a CORS configuration to the bucket that hosts the HTML pages.
- D. Enable S3 Transfer Acceleration on the images bucket.

---

### Q12
**Task:** 1.2 · **Difficulty:** medium

Which pair of URLs represents DIFFERENT origins from the browser's point of view, so that a request between them is subject to CORS?

- A. http://example.com/a.html and http://example.com:80/b.html
- B. https://example.com/images and https://example.com/scripts
- C. https://app.example.com and https://api.example.com
- D. https://example.com and https://example.com:443

---

### Q13
**Task:** 1.3 · **Difficulty:** easy

A company wants to add protection so that permanently deleting an object version or suspending versioning on a critical bucket requires a one-time code from a hardware device. What should be used?

- A. An IAM policy with the aws:MultiFactorAuthPresent condition on s3:PutObject
- B. S3 MFA Delete
- C. S3 Object Lock in governance mode
- D. S3 Block Public Access

---

### Q14
**Task:** 1.3 · **Difficulty:** medium

An administrator using an IAM user with AdministratorAccess tries to enable MFA Delete on a versioned bucket in the S3 console and cannot find the option. Which statements explain how MFA Delete must be enabled? (Choose two.)

- A. It must be enabled by the bucket owner's root user.
- B. It must be enabled with an AWS Organizations service control policy.
- C. It must be enabled through the AWS CLI, SDK or S3 API, not the S3 console.
- D. The bucket must use SSE-KMS encryption.
- E. Versioning must first be suspended before MFA Delete can be turned on.

---

### Q15
**Task:** 1.3 · **Difficulty:** easy

A company enabled S3 server access logging on bucket A and set bucket A itself as the log destination. Within days the bucket size and cost are growing much faster than expected. What is the cause?

- A. Server access logging automatically enables versioning on the bucket.
- B. Server access logging duplicates every object in the bucket.
- C. Each log file written to the bucket generates more log records, creating a logging loop.
- D. Server access logs are stored in S3 Standard and cannot be transitioned with lifecycle rules.

---

### Q16
**Task:** 1.3 · **Difficulty:** medium

A compliance team needs to identify which IAM principal deleted specific objects from a sensitive S3 bucket last week, and wants these events available within minutes for alerting. Which solution meets these requirements?

- A. Configure S3 Event Notifications for s3:ObjectRemoved:* to Amazon SNS.
- B. Enable S3 Storage Lens advanced metrics.
- C. Enable AWS CloudTrail data events for the bucket and send them to CloudWatch Logs for alerting.
- D. Enable S3 server access logging to a separate bucket.

---

### Q17
**Task:** 1.1 · **Difficulty:** easy

A video platform stores premium videos in a private S3 bucket. Logged-in subscribers must be able to download a video for a limited time without receiving AWS credentials. What is the simplest solution?

- A. Make the video objects public and rely on obscure object names.
- B. Have the application generate an S3 pre-signed URL for the video with a short expiration.
- C. Create an IAM user for each subscriber.
- D. Enable CORS on the bucket for the application's domain.

---

### Q18
**Task:** 1.1 · **Difficulty:** medium

A developer generates S3 pre-signed URLs in an AWS Lambda function with an expiration of 7 days, but customers report the links stop working after a few hours. What is the cause?

- A. S3 Block Public Access invalidates pre-signed URLs after a few hours.
- B. Pre-signed URLs expire when the object is read for the first time.
- C. The maximum expiration for a pre-signed URL is 1 hour.
- D. The URL was signed with the Lambda execution role's temporary credentials, and it stops working when those credentials expire.

---

### Q19
**Task:** 1.1 · **Difficulty:** medium

A mobile app lets users upload profile photos. The company wants the photos to go directly from the device to a private S3 bucket under a key chosen by the backend, without routing the file through its servers and without embedding AWS credentials in the app. Which solution meets these requirements?

- A. Enable S3 Transfer Acceleration and send the file to the accelerate endpoint.
- B. Give the bucket a policy allowing s3:PutObject from Principal "*".
- C. The backend generates a pre-signed URL for a PutObject to the chosen key and returns it to the app, which uploads with HTTP PUT.
- D. Configure CORS on the bucket to allow PUT from any origin.

---

### Q20
**Task:** 1.3 · **Difficulty:** medium

A broker-dealer must retain trade records in Amazon S3 for 7 years in a way that no user, including the root user, can delete or overwrite them during that time. Which configuration meets this requirement?

- A. Enable S3 Object Lock and apply a 7-year retention period in compliance mode.
- B. Use a lifecycle rule to transition objects to S3 Glacier Deep Archive after 1 day.
- C. Enable S3 Object Lock and apply a 7-year retention period in governance mode.
- D. Enable versioning and MFA Delete on the bucket.

---

### Q21
**Task:** 1.3 · **Difficulty:** medium

A company wants to test its S3 Object Lock retention settings for a few weeks. During the test, a small group of administrators must still be able to delete objects early if the configuration is wrong. Which configuration should be used?

- A. Compliance mode retention with a short retention period.
- B. A legal hold placed on every object.
- C. Governance mode retention, with s3:BypassGovernanceRetention granted only to the administrators.
- D. MFA Delete enabled by the root user.

---

### Q22
**Task:** 1.3 · **Difficulty:** medium

A law firm is notified of litigation and must preserve a set of S3 object versions until the case is closed, but the closing date is unknown. Some objects already have Object Lock retention periods that will expire soon. What should the firm do?

- A. Place a legal hold on the affected object versions.
- B. Move the objects to S3 Glacier Flexible Retrieval.
- C. Extend the retention period to 99 years in compliance mode.
- D. Enable MFA Delete.

---

### Q23
**Task:** 1.3 · **Difficulty:** hard

An S3 bucket has Object Lock enabled with a default retention of 1 year in compliance mode. A user issues a DELETE request for an object without specifying a version ID. What happens?

- A. The object version is deleted because default retention applies only to objects uploaded with explicit lock headers.
- B. S3 adds a delete marker as the current version, and the locked object version remains protected and retrievable by version ID.
- C. The object is moved to a hidden trash area for 1 year.
- D. The request is rejected with 403 Access Denied and nothing changes.

---

### Q24
**Task:** 1.3 · **Difficulty:** medium

Which statements about S3 Object Lock are correct? (Choose three.)

- A. Object Lock can be enabled only when the bucket is created.
- B. Object Lock applies to the object key, so all future versions of the key are locked automatically.
- C. A retention period in compliance mode can be extended but not shortened.
- D. A legal hold can be applied to an object version independently of its retention period.
- E. S3 Versioning must be enabled on the bucket.
- F. The root user can delete objects in compliance mode by supplying an MFA code.

---

### Q25
**Task:** 1.3 · **Difficulty:** medium

A company has used the vault-based Amazon Glacier service (formerly called Amazon S3 Glacier) for years and wants an immutable, WORM policy on one vault that cannot be changed once committed. Which feature should it use?

- A. Glacier Vault Lock with a vault lock policy that is completed (locked) after testing
- B. S3 Object Lock in compliance mode on the vault
- C. A vault access policy with an explicit Deny on DeleteArchive
- D. MFA Delete on the vault

---

### Q26
**Task:** 1.3 · **Difficulty:** easy

An application writes compliance records to an Amazon S3 bucket through the S3 API, and an S3 Lifecycle rule moves them to S3 Glacier Deep Archive after 30 days. Regulators require WORM protection with a fixed retention period for each record and the ability to place a legal hold on individual records. Which solution meets these requirements?

- A. Enable MFA Delete on the bucket.
- B. Enable S3 Object Lock on the bucket, use compliance mode retention, and apply legal holds to individual objects as needed.
- C. Create Amazon Glacier vaults and apply a Vault Lock policy.
- D. Use Amazon EFS with a lifecycle policy to the Archive storage class.

---

### Q27
**Task:** 1.1 · **Difficulty:** medium

A data lake bucket is shared by dozens of teams. The bucket policy has grown close to the 20 KB size limit because each team needs different permissions on different prefixes. Which solution simplifies permission management with the LEAST operational overhead?

- A. Create an S3 access point for each team, each with its own access point policy scoped to the team's prefix, and delegate access control from the bucket policy to the access points.
- B. Split the data into one bucket per team and use S3 Replication to keep shared data in sync.
- C. Use IAM groups with inline policies for each team and remove the bucket policy.
- D. Enable S3 Object Ownership and grant each team access with ACLs.

---

### Q28
**Task:** 1.1 · **Difficulty:** medium

A company wants an S3 access point that can be used only by applications running inside a specific VPC. Requests from the internet, even with valid credentials, must fail. Which configuration meets this requirement? (Choose two.)

- A. Create the access point with a network origin of VPC and specify the VPC ID.
- B. Attach an internet gateway to the VPC and add a route to the S3 prefix list.
- C. Configure the access point with an Internet network origin and a policy condition on aws:SourceIp.
- D. Enable S3 Transfer Acceleration on the bucket.
- E. Create a VPC endpoint for S3 in the VPC whose endpoint policy allows access to the access point and the bucket.

---

### Q29
**Task:** 1.1 · **Difficulty:** hard

An EC2 instance in a private subnet accesses an S3 bucket through a VPC-origin access point and a gateway VPC endpoint. Requests fail with AccessDenied. The access point policy and bucket policy both allow the instance role. What should be checked next?

- A. Whether S3 Transfer Acceleration is enabled.
- B. The bucket's CORS configuration.
- C. The S3 Object Ownership setting.
- D. The VPC endpoint policy, which must allow the requests to both the access point ARN and the bucket ARN.

---

### Q30
**Task:** 1.2 · **Difficulty:** medium

A global SaaS company stores customer files in S3 buckets in us-east-1, eu-west-1 and ap-southeast-1. It wants applications worldwide to use one endpoint that automatically sends each request to the bucket with the lowest latency, and keeps data in sync across the buckets. Which solution meets these requirements?

- A. Use Amazon CloudFront with the three buckets as an origin group.
- B. Create an S3 Multi-Region Access Point over the three buckets and configure bidirectional S3 Cross-Region Replication between them.
- C. Create an S3 access point in each Region and use Route 53 latency-based routing.
- D. Enable S3 Transfer Acceleration on the us-east-1 bucket.

---

### Q31
**Task:** 1.2 · **Difficulty:** hard

A company uses an S3 Multi-Region Access Point with buckets in us-east-1 and us-west-2 and two-way replication. For data residency reasons, during normal operations all traffic must go to us-east-1, and during a Regional disruption it must move to us-west-2 within minutes. Which approach meets this requirement with the LEAST operational overhead?

- A. Use Route 53 failover records in front of the two Regional bucket endpoints.
- B. Delete the us-east-1 bucket from the Multi-Region Access Point during an outage.
- C. Change application configuration to point to the us-west-2 bucket endpoint during an outage.
- D. Use Multi-Region Access Point failover controls to set us-east-1 as active and us-west-2 as passive, and switch them during a disruption.

---

### Q32
**Task:** 1.2 · **Difficulty:** medium

An existing S3 Object Lambda customer stores customer records in one bucket. The analytics team must receive records with personal data redacted, while the billing team must receive full records. The company does not want to maintain two copies of the data. Which solution meets these requirements?

- A. Use S3 Replication to copy the bucket to a second bucket and run a redaction job nightly.
- B. Create an S3 Object Lambda Access Point with a Lambda function that redacts personal data, and give the analytics team access through it while billing uses a standard access point.
- C. Use S3 Batch Operations to redact the data in place.
- D. Use S3 Select to filter out personal data columns.

---

### Q33
**Task:** 1.2 · **Difficulty:** medium

A global media site stores original images in Amazon S3 and wants to serve resized variants that are generated on the fly. Resized variants must be cached close to viewers worldwide so that repeated requests do not run the resizing again. Which solution meets these requirements?

- A. Use S3 Event Notifications to invoke Lambda on every GetObject request.
- B. Put an Amazon CloudFront distribution in front of the bucket and resize images with a Lambda@Edge function on origin requests, so CloudFront caches each variant.
- C. Use S3 Batch Operations to resize images on each download.
- D. Have clients call an S3 Object Lambda access point that resizes each image on every GetObject request.

---

### Q34
**Task:** 1.3 · **Difficulty:** hard

A company wants to use SSE-KMS for an S3 bucket that receives very high request rates. It must keep the ability to audit key usage in AWS CloudTrail and to reduce KMS costs. A security engineer notices that after enabling S3 Bucket Keys, CloudTrail KMS events no longer show individual object ARNs. Which statement is correct?

- A. This is expected; with Bucket Keys, the encryption context and CloudTrail events reference the bucket ARN instead of each object ARN.
- B. The KMS key policy must be changed to log object-level events.
- C. Bucket Keys switch the bucket to SSE-S3, so no KMS events are generated.
- D. Bucket Keys disable CloudTrail logging for KMS.

---

### Q35
**Task:** 1.3 · **Difficulty:** medium

A developer tests uploads that use SSE-C from an internal tool. Uploads sent to the bucket's HTTPS endpoint succeed, but the same uploads sent to the HTTP endpoint fail. The SSE-C headers are identical in both cases. What is the cause?

- A. Amazon S3 rejects any SSE-C request made over plain HTTP because the encryption key would travel unencrypted.
- B. The bucket must have S3 Bucket Keys enabled before SSE-C works over HTTP.
- C. The bucket policy has default encryption set to SSE-S3, which overrides SSE-C on HTTP.
- D. SSE-C requires the key to be stored in AWS KMS when HTTP is used.

---

### Q36
**Task:** 1.3 · **Difficulty:** medium

A company replicates objects from a source bucket to a destination bucket in another Region using S3 Cross-Region Replication. Objects encrypted with SSE-S3 replicate, but objects encrypted with SSE-KMS do not. What should the solutions architect do? (Choose two.)

- A. Enable the replication rule option to replicate objects encrypted with AWS KMS keys and specify a destination KMS key.
- B. Enable S3 Bucket Keys on the destination bucket only.
- C. Disable SSE-KMS on the source bucket and use SSE-S3 instead.
- D. Enable MFA Delete on both buckets.
- E. Grant the replication IAM role kms:Decrypt on the source key and kms:Encrypt on the destination key.

---

### Q37
**Task:** 1.3 · **Difficulty:** easy

Which HTTP request header value tells Amazon S3 to encrypt an uploaded object with SSE-KMS?

- A. x-amz-server-side-encryption: aws:kms
- B. x-amz-server-side-encryption-customer-algorithm: AES256
- C. x-amz-server-side-encryption: AES256
- D. x-amz-server-side-encryption: aws:kms:dsse

---

### Q38
**Task:** 1.1 · **Difficulty:** medium

A company serves private downloads to authenticated users. It currently generates S3 pre-signed URLs but wants to restrict the URLs so they work only from the company's corporate network range, even if a URL is shared externally. What should be done?

- A. Enable S3 Object Lock on the objects.
- B. Reduce the URL expiry to 1 minute.
- C. Add a bucket policy that denies s3:GetObject unless aws:SourceIp is within the corporate CIDR range.
- D. Enable CORS for the corporate domain only.

---

### Q39
**Task:** 1.3 · **Difficulty:** medium

A company wants to apply a minimum retention of 30 days to every new object in a bucket automatically, without changing upload code. Which configuration achieves this?

- A. Add a lifecycle rule that expires objects after 30 days.
- B. Enable MFA Delete on the bucket.
- C. Enable Object Lock on the bucket and configure a default retention period of 30 days.
- D. Configure S3 Versioning with a noncurrent version expiration of 30 days.

---

### Q40
**Task:** 1.3 · **Difficulty:** hard

A ransomware incident deleted and overwrote objects in a company's S3 buckets using compromised administrator credentials. The company wants to prevent this in future while still allowing objects to be cleaned up automatically after 90 days. Which combination of steps provides the strongest protection? (Choose two.)

- A. Enable Object Lock in governance mode and grant administrators s3:BypassGovernanceRetention.
- B. Enable S3 Bucket Keys.
- C. Enable MFA Delete and keep the MFA device in a safe.
- D. Add a lifecycle rule that permanently removes noncurrent versions after their retention has expired.
- E. Enable S3 Object Lock in compliance mode with a default retention of 90 days.

---

### Q41
**Task:** 1.1 · **Difficulty:** easy

What is the main benefit of using Amazon S3 Access Points?

- A. Each access point has its own hostname and policy, simplifying access management for shared datasets at scale.
- B. They cache objects at edge locations for lower latency.
- C. They encrypt objects with a separate KMS key per access point.
- D. They replicate data to multiple Regions automatically.

---

### Q42
**Task:** 1.3 · **Difficulty:** medium

A company wants SSE-KMS keys whose key material is generated and held in a single-tenant hardware security module that the company controls, while still letting Amazon S3 perform server-side encryption. Which solution meets this requirement?

- A. Use the AWS managed key aws/s3.
- B. Use DSSE-KMS with the default KMS key store.
- C. Create a KMS key in an AWS KMS custom key store backed by an AWS CloudHSM cluster and use it for SSE-KMS.
- D. Use SSE-C with keys exported from an on-premises HSM.

---

### Q43
**Task:** 1.2 · **Difficulty:** medium

A single-page application at https://portal.example.com uploads files directly to an S3 bucket by sending PUT requests from the browser using pre-signed URLs. The PUT requests fail in the browser with a CORS error on the preflight OPTIONS request. Which CORS rule should be added to the bucket?

- A. No CORS rule; add a bucket policy that allows s3:PutObject from Principal "*"
- B. AllowedOrigins https://my-bucket.s3.amazonaws.com, AllowedMethods PUT
- C. AllowedOrigins https://portal.example.com, AllowedMethods GET only
- D. AllowedOrigins https://portal.example.com, AllowedMethods PUT, AllowedHeaders including the headers the browser sends (for example Content-Type)

---

### Q44
**Task:** 1.3 · **Difficulty:** medium

An S3 bucket uses SSE-KMS with a customer managed key. A user has s3:GetObject permission on the bucket but receives AccessDenied when downloading objects. Other users with the same S3 permissions can download successfully. What is the MOST likely reason?

- A. The bucket must have S3 Bucket Keys disabled for individual users to decrypt.
- B. SSE-KMS objects can be downloaded only through a pre-signed URL.
- C. The user must provide the encryption key in the request headers.
- D. The user lacks kms:Decrypt permission on the KMS key.

---

### Q45
**Task:** 1.3 · **Difficulty:** easy

Which statement about S3 default bucket encryption is correct?

- A. It overrides encryption headers sent in PutObject requests.
- B. It must be turned on manually for every new bucket.
- C. It applies to new objects uploaded without encryption headers; existing objects are not re-encrypted when the setting changes.
- D. It can be set to SSE-C so that S3 uses a stored customer key.

---

### Q46
**Task:** 1.1 · **Difficulty:** medium

A company generates pre-signed URLs from the S3 console to share reports with partners. Partners need links that remain valid for 5 days. What should the company do?

- A. Generate the URLs in the console with a 5-day expiry setting.
- B. Generate the pre-signed URLs with the AWS CLI or SDK using IAM user credentials and an expiry of 5 days.
- C. Generate the URLs with an IAM role session that lasts 12 hours and set the expiry to 5 days.
- D. Make the report objects public for 5 days and then remove the policy.

---

### Q47
**Task:** 1.2 · **Difficulty:** medium

A company enabled a Multi-Region Access Point but notices that objects written through it in one Region are not available when later reads are routed to another Region. What is missing?

- A. A VPC endpoint in each Region
- B. S3 Transfer Acceleration on each bucket
- C. Replication rules between the buckets behind the Multi-Region Access Point
- D. Versioning suspended on the buckets

---

### Q48
**Task:** 1.3 · **Difficulty:** medium

A security team wants to audit access requests to an S3 bucket at the lowest cost, including denied requests from unknown accounts. Near real-time delivery is not required, and the logs will be analysed weekly with Amazon Athena. Which solution is MOST cost-effective?

- A. Enable S3 server access logging to a separate bucket in the same Region and account.
- B. Enable CloudTrail data events for all S3 objects.
- C. Enable Amazon Macie on the bucket.
- D. Configure S3 Event Notifications to send all events to Amazon SQS.

---

### Q49
**Task:** 1.3 · **Difficulty:** medium

A company must ensure that objects in a bucket can never be read by anyone if the company revokes access, even by AWS operators with access to S3 storage. It also wants S3 to perform encryption and to keep a CloudTrail audit of key usage. Which choice BEST meets these needs?

- A. Client-side encryption with a locally stored key
- B. SSE-KMS with a customer managed key whose key policy the company controls and can disable
- C. SSE-S3
- D. SSE-C

---

### Q50
**Task:** 1.1 · **Difficulty:** hard

A company's bucket policy delegates access control to access points using a condition on s3:DataAccessPointAccount. A team creates an access point named sales-ap with a policy that allows s3:GetObject on sales/*. A user with an IAM policy allowing s3:GetObject on the access point ARN calls GetObject on a finance/ object through sales-ap. What happens?

- A. The request is redirected to a finance access point automatically.
- B. The request succeeds because the IAM policy allows GetObject on the access point ARN.
- C. The request is denied because the access point policy only allows sales/*.
- D. The request succeeds because the bucket policy delegates to access points.

---

### Q51
**Task:** 1.3 · **Difficulty:** medium

Which actions require an MFA code when MFA Delete is enabled on an S3 bucket? (Choose two.)

- A. Enabling versioning on the bucket
- B. Uploading a new version of an object
- C. Permanently deleting a specific object version
- D. Listing deleted object versions
- E. Suspending versioning on the bucket

---

### Q52
**Task:** 1.2 · **Difficulty:** hard

A company uses Amazon CloudFront in front of an S3 bucket. A web app on https://shop.example.com fetches font files through the CloudFront domain, and some users get CORS errors after other origins have requested the same files. What is the MOST likely fix?

- A. Remove the CORS configuration from the bucket.
- B. Enable S3 Transfer Acceleration.
- C. Make the font objects public.
- D. Configure the CloudFront cache behavior to forward the Origin header (for example with an origin request policy or the CORS-S3Origin policy) so responses are cached per origin.

---

### Q53
**Task:** 1.3 · **Difficulty:** easy

A team stores encryption keys for SSE-C in a spreadsheet and loses the key for a set of objects. What is the impact?

- A. AWS Support can retrieve the key from the S3 metadata.
- B. The objects are automatically re-encrypted with SSE-S3 after 30 days.
- C. The objects cannot be decrypted; Amazon S3 does not store SSE-C keys and cannot recover them.
- D. The objects can be read with the AWS managed key aws/s3.

---

### Q54
**Task:** 1.1 · **Difficulty:** medium

A partner company in another AWS account needs to read objects in a specific prefix of a bucket. The bucket owner wants to manage this access separately from the many other internal consumers and allow the partner to use its own IAM roles. Which solution meets these requirements with the LEAST effect on existing access?

- A. Create a dedicated access point for the partner with an access point policy that grants the partner account's role access to that prefix.
- B. Make the prefix public with a bucket policy.
- C. Replicate the prefix to a new bucket owned by the partner using SRR.
- D. Generate pre-signed URLs for every object daily and email them to the partner.

---

### Q55
**Task:** 1.3 · **Difficulty:** medium

A company stores backups in S3 and must meet these requirements: protect against accidental deletion, allow a few senior engineers to remove backups early when necessary, and keep an audit trail of key use. Which combination should the solutions architect recommend? (Choose three.)

- A. Use S3 Object Lock in governance mode and grant s3:BypassGovernanceRetention to the senior engineers.
- B. Enable S3 Versioning.
- C. Use SSE-S3 for encryption.
- D. Configure server access logging into the same bucket.
- E. Use S3 Object Lock in compliance mode.
- F. Encrypt backups with SSE-KMS using a customer managed key.

---

### Q56
**Task:** 1.2 · **Difficulty:** medium

A company has many applications that each need different access settings to the same shared bucket: some public-facing via the internet with read-only access, some only from a private VPC with read/write access. Which design meets these requirements with clear separation?

- A. Create one bucket policy with conditions for every application.
- B. Create separate access points: an Internet-origin access point with a read-only policy and a VPC-origin access point with a read/write policy for the VPC applications.
- C. Create two buckets and replicate between them.
- D. Use S3 Object Lambda to enforce read or write access.

---

### Q57
**Task:** 1.3 · **Difficulty:** hard

A media company stores 2 PB of video in S3 with SSE-KMS. The monthly bill shows high AWS KMS request charges driven by frequent reads from a transcoding fleet. Security requires that a customer managed key remain in use. Which change reduces cost the MOST without weakening the security requirement?

- A. Request a KMS quota increase.
- B. Switch the bucket to SSE-S3.
- C. Switch to DSSE-KMS.
- D. Enable S3 Bucket Keys for the bucket and re-encrypt existing objects with a Batch Operations copy so they use the bucket key.

---

### Q58
**Task:** 1.3 · **Difficulty:** easy

Which statement correctly describes SSE-S3?

- A. Objects are encrypted twice with different keys.
- B. The customer sends a key with each request over HTTPS.
- C. The customer manages keys in AWS KMS and can audit each use.
- D. Amazon S3 manages and owns the keys and encrypts objects with AES-256.

---

### Q59
**Task:** 1.1 · **Difficulty:** hard

An organization wants to ensure that its S3 buckets can only be accessed from its own VPCs through VPC endpoints, never from the internet, while still allowing administrators in the corporate network to manage bucket configuration through the console. Which approach meets the data access requirement with the LEAST risk of locking out administration?

- A. Create a VPC-origin access point and delete the bucket policy.
- B. Enable S3 Block Public Access.
- C. Add a bucket policy that denies s3:* unless aws:SourceVpce matches the approved endpoints.
- D. Add a bucket policy that denies data actions such as s3:GetObject and s3:PutObject unless aws:SourceVpce matches the approved endpoints, leaving bucket configuration actions unaffected.

---

### Q60
**Task:** 1.3 · **Difficulty:** medium

A company encrypts S3 objects with SSE-KMS and wants the KMS key's cryptographic material to rotate every 180 days automatically, with old objects remaining decryptable. Which solution meets this requirement?

- A. Use a customer managed key with automatic rotation enabled and a rotation period of 180 days.
- B. Create a new key every 180 days and delete the old key.
- C. Use SSE-S3, which rotates keys every 180 days.
- D. Use the AWS managed key aws/s3 and set its rotation period to 180 days.

---

### Q61
**Task:** 1.3 · **Difficulty:** easy

A solutions architect is reviewing encryption options for Amazon S3. Which options keep the encryption keys entirely under the customer's control outside of AWS? (Choose two.)

- A. DSSE-KMS
- B. Client-side encryption with keys held on premises
- C. SSE-S3
- D. SSE-C
- E. SSE-KMS with a customer managed key

---

### Q62
**Task:** 1.3 · **Difficulty:** medium

A company standardizes on SSE-KMS and wants to make sure that no one can upload objects with customer-provided keys (SSE-C) to its existing buckets. Which approach achieves this?

- A. Add a bucket policy statement that denies s3:PutObject when the s3:x-amz-server-side-encryption-customer-algorithm condition key is present (Null condition set to false).
- B. Enable S3 Object Lock on each bucket.
- C. Set default encryption to SSE-KMS, which rejects requests that specify other encryption types.
- D. Enable S3 Bucket Keys on each bucket.

---

### Q63
**Task:** 1.1 · **Difficulty:** medium

A company wants the team that manages a shared bucket to stop editing the bucket policy every time a new application is onboarded. Each new application should get a unique hostname and permissions that apply only to it, and the bucket should not be reachable through those hostnames from outside the company's VPCs. Which approach meets these requirements?

- A. Create a new IAM role per application and list each role in the bucket policy.
- B. Give each application a pre-signed URL generator with administrator credentials.
- C. Create a Multi-Region Access Point per application.
- D. Delegate access control from the bucket policy to access points, then create a VPC-origin access point with its own policy for each new application.

---
