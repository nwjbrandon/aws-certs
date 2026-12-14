# Questions: Security & Encryption: KMS, SSM Parameter Store, Secrets Manager, ACM, CloudHSM, WAF, Shield, GuardDuty, Inspector, Macie

SAA-C03 · Module 24 · 83 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 1.3 · **Difficulty:** easy

A healthcare application must encrypt scanned documents of up to 50 MB each before it writes them to an on-premises archive. The security team requires that all keys be managed in AWS KMS and that every use of a key is auditable. Which approach meets these requirements?

- A. Split each document into 4 KB chunks and call the KMS Encrypt API for each chunk.
- B. Store each document in AWS Systems Manager Parameter Store as a SecureString parameter.
- C. Call the KMS GenerateDataKey API, encrypt the document locally with the plaintext data key, and store the encrypted data key with the document.
- D. Upload the document to the KMS key so that KMS encrypts it with the key material and returns the ciphertext.

---

### Q2
**Task:** 1.3 · **Difficulty:** medium

A company has an Amazon EBS snapshot that is encrypted with the AWS managed key `aws/ebs`. The company needs to share the snapshot with a partner's AWS account so the partner can create volumes from it. What should a solutions architect do?

- A. Copy the snapshot and re-encrypt the copy with a customer managed KMS key, add the partner account to that key's key policy, and share the copied snapshot with the partner account.
- B. Modify the `aws/ebs` key policy to allow the partner account to use the key, and share the original snapshot.
- C. Share the original snapshot and ask the partner to create a grant on the `aws/ebs` key from their own account.
- D. Disable encryption on the snapshot, share it with the partner account, and ask the partner to re-encrypt it.

---

### Q3
**Task:** 1.3 · **Difficulty:** easy

A company stores encrypted EBS snapshots in us-east-1. For disaster recovery, it must keep copies of the snapshots in eu-west-1. The snapshots are encrypted with a single-Region customer managed KMS key. How should the copies be encrypted?

- A. The copy automatically uses the same KMS key from us-east-1, so no action is needed.
- B. Decrypt the snapshot in us-east-1, copy it unencrypted, and enable encryption by default in eu-west-1.
- C. Export the key material from the us-east-1 key and import it into a key in eu-west-1.
- D. During the copy operation, specify a KMS key that exists in eu-west-1 to encrypt the destination snapshot.

---

### Q4
**Task:** 1.3 · **Difficulty:** medium

Account A owns an AMI whose EBS snapshots are encrypted with a customer managed KMS key. A development team in Account B must launch EC2 instances from this AMI. Which combination of actions in Account A will allow this? (Choose two.)

- A. Make the AMI public so that Account B can find it.
- B. Modify the AMI launch permissions to add Account B's account ID.
- C. Copy the AMI to Account B's default VPC.
- D. Create an IAM user in Account A for the Account B team.
- E. Update the KMS key policy to allow Account B to use the key, including Decrypt, DescribeKey, ReEncrypt, and CreateGrant.

---

### Q5
**Task:** 1.3 · **Difficulty:** medium

A financial services company must encrypt data in Amazon S3 and Amazon RDS. Its compliance policy requires that the encryption key material is rotated every 180 days, that the company controls who can use the key through a key policy, and that every use of the key is logged. Which solution meets these requirements with the LEAST operational overhead?

- A. Use the AWS managed keys `aws/s3` and `aws/rds` and rely on their automatic rotation.
- B. Create a customer managed KMS key and enable automatic rotation with a rotation period of 180 days.
- C. Create a customer managed KMS key with imported key material and schedule a Lambda function to re-import new material every 180 days.
- D. Create keys in an AWS CloudHSM cluster and rotate them with a script every 180 days.

---

### Q6
**Task:** 1.3 · **Difficulty:** hard

A company runs an active-active application on Amazon DynamoDB global tables in us-east-1 and ap-northeast-1. The application encrypts a payment card attribute on the client side before writing it. Users in either Region must be able to read and decrypt items written in the other Region, even if the other Region is unavailable, without adding cross-Region latency. Which solution meets these requirements?

- A. Use a single-Region KMS key in us-east-1 and call it from both Regions.
- B. Use the AWS managed key `aws/dynamodb` in each Region.
- C. Use an AWS KMS multi-Region primary key in us-east-1 with a replica key in ap-northeast-1, and use the local key in each Region to encrypt and decrypt.
- D. Create independent single-Region customer managed keys in each Region and store both key IDs in every item.

---

### Q7
**Task:** 1.3 · **Difficulty:** medium

Which statement about AWS KMS multi-Region keys is correct?

- A. A multi-Region key is a single global resource with one key policy that applies in every Region.
- B. Replica keys are created with new key material, so data must be re-encrypted when it moves between Regions.
- C. Multi-Region keys can be shared across accounts, but single-Region keys cannot.
- D. Related multi-Region keys share the same key ID and key material, but each one is managed independently with its own key policy.

---

### Q8
**Task:** 1.3 · **Difficulty:** medium

A company configured S3 Replication from a bucket in us-east-1 to a bucket in us-west-2. Objects encrypted with SSE-S3 replicate correctly, but objects encrypted with SSE-KMS are not replicated. What should a solutions architect do to fix this?

- A. Enable replication of objects encrypted with AWS KMS in the replication rule, specify a KMS key in us-west-2 for the replicas, and give the replication role permission to decrypt with the source key and encrypt with the destination key.
- B. Turn on S3 Object Lock on both buckets so that KMS-encrypted objects become eligible for replication.
- C. Change the destination bucket's default encryption to SSE-S3, because replicas cannot be encrypted with KMS.
- D. Enable S3 Transfer Acceleration on the source bucket so that the replication role can reach the KMS endpoint in us-west-2.

---

### Q9
**Task:** 1.2 · **Difficulty:** easy

A team needs to store database connection strings, feature flags, and a few API keys for an application on EC2. Values must be organized by environment (dev, test, prod), the API keys must be encrypted, and access must be controlled with IAM. Rotation is not required. Which solution is MOST cost-effective?

- A. AWS Secrets Manager with a secret for each value.
- B. AWS Systems Manager Parameter Store standard parameters in a path hierarchy, using SecureString parameters for the API keys.
- C. An Amazon DynamoDB table encrypted with a customer managed KMS key.
- D. An encrypted Amazon S3 bucket with one object per environment.

---

### Q10
**Task:** 1.2 · **Difficulty:** medium

A company stores a temporary partner password in AWS Systems Manager Parameter Store. The password must be deleted automatically on a fixed date, and the operations team must be notified 15 days before that date. Which solution meets these requirements with the LEAST effort?

- A. Keep the parameter in the standard tier and create an EventBridge scheduled rule that invokes a Lambda function to delete it.
- B. Store the password in AWS Secrets Manager with a rotation schedule of 15 days.
- C. Add a resource tag with the expiration date and use AWS Config to delete the parameter.
- D. Change the parameter to the advanced tier and attach Expiration and ExpirationNotification parameter policies.

---

### Q11
**Task:** 1.2 · **Difficulty:** easy

A company runs a web application that connects to an Amazon RDS for MySQL database. Auditors require that the database master password is rotated automatically every 30 days and that the password is never stored in application code. Which solution requires the LEAST operational overhead?

- A. Store the password in Parameter Store as a SecureString and write a cron job on EC2 to rotate it.
- B. Store the password in an encrypted S3 object and update it with an AWS Lambda function on a schedule.
- C. Let Amazon RDS manage the master user password in AWS Secrets Manager with automatic rotation, and have the application retrieve the secret at runtime.
- D. Pass the password to the application through EC2 user data and rotate it manually every 30 days.

---

### Q12
**Task:** 1.2 · **Difficulty:** medium

A company is building a warm standby in a second AWS Region. Applications in both Regions must read the same database credentials from AWS Secrets Manager, and the credentials in the DR Region must be usable even if the primary Region is unavailable. Which solution requires the LEAST operational overhead?

- A. Replicate the secret to the DR Region as a multi-Region secret and promote the replica to a standalone secret during failover.
- B. Create a second secret in the DR Region and use a Lambda function to copy the value whenever it changes.
- C. Have the DR application call the Secrets Manager endpoint in the primary Region.
- D. Store the credentials in Parameter Store in both Regions and update them manually after each rotation.

---

### Q13
**Task:** 1.2 · **Difficulty:** medium

An application stores a certificate bundle of about 6 KB in a standard-tier Parameter Store parameter, but the PutParameter call fails. The team wants to keep using Parameter Store and its existing path hierarchy with minimal change. What should they do?

- A. Compress the value and keep it in the standard tier.
- B. Change the parameter to the advanced tier, which supports values up to 8 KB.
- C. Encrypt the value with a different KMS key, which raises the size limit.
- D. Store the bundle in an S3 bucket and save only the object URL in a DynamoDB table.

---

### Q14
**Task:** 1.2 · **Difficulty:** easy

A company serves its website through an Amazon CloudFront distribution with an Application Load Balancer origin in eu-west-1. An engineer requested an ACM public certificate for `www.example.com` in eu-west-1, but the certificate does not appear when configuring the distribution's alternate domain name. What should the engineer do?

- A. Import the certificate into IAM and reference it from the distribution.
- B. Wait for the certificate to replicate globally, which can take up to 24 hours.
- C. Attach the certificate to the ALB, and CloudFront will use it automatically.
- D. Request or import the certificate in ACM in the us-east-1 Region and select it on the distribution.

---

### Q15
**Task:** 1.2 · **Difficulty:** medium

A company imported a TLS certificate from a third-party certificate authority into AWS Certificate Manager and attached it to several load balancers. Last year the certificate expired without anyone noticing. Which solution will give the security team advance warning with the LEAST operational overhead?

- A. Enable automatic renewal on the imported certificate in ACM.
- B. Create a CloudTrail trail and search it daily for certificate expiration events.
- C. Create an Amazon EventBridge rule for ACM certificate approaching expiration events that publishes to an SNS topic, and use the AWS Config rule acm-certificate-expiration-check for compliance reporting.
- D. Replace the load balancers with Network Load Balancers, which renew imported certificates automatically.

---

### Q16
**Task:** 1.2 · **Difficulty:** medium

A company exposes an Amazon API Gateway REST API with a Regional endpoint in ap-southeast-2. Most clients are in Australia. The company wants to use the custom domain `api.example.com.au` with an ACM certificate. Where must the certificate be?

- A. In ACM in ap-southeast-2, the same Region as the API.
- B. In ACM in us-east-1, because API Gateway custom domains are global.
- C. In ACM in any Region, because ACM certificates are replicated automatically.
- D. In the API Gateway stage settings, uploaded as a PEM file.

---

### Q17
**Task:** 1.2 · **Difficulty:** easy

A startup runs a web application behind an Application Load Balancer. It wants HTTPS for its public domain with no certificate cost and no manual renewal work. Which solution meets these requirements?

- A. Generate a self-signed certificate on each EC2 instance and configure the ALB for TCP passthrough.
- B. Request a public certificate from ACM using DNS validation and attach it to an HTTPS listener on the ALB.
- C. Buy a certificate from a commercial CA, import it into ACM, and attach it to the ALB.
- D. Create a private CA in AWS Private CA and issue a certificate for the public domain.

---

### Q18
**Task:** 1.3 · **Difficulty:** medium

A government contractor must generate and store encryption keys in dedicated, single-tenant hardware security modules validated at FIPS 140 Level 3. The contractor must have exclusive control of the keys, and AWS must have no ability to access the key material. Which service should be used?

- A. AWS KMS with customer managed keys.
- B. AWS KMS with AWS managed keys.
- C. AWS CloudHSM.
- D. AWS Secrets Manager.

---

### Q19
**Task:** 1.3 · **Difficulty:** hard

A bank wants Amazon S3 and Amazon EBS to keep using their native AWS KMS integration. However, regulators require that the keys used are generated and stored in single-tenant HSMs that the bank controls inside its own VPC. Which solution meets these requirements with the LEAST application change?

- A. Use AWS CloudHSM directly from the application and use client-side encryption for every S3 object and EBS block.
- B. Use KMS customer managed keys with imported key material.
- C. Use KMS multi-Region keys with replicas in the bank's VPC.
- D. Create a KMS custom key store backed by an AWS CloudHSM cluster and create the KMS keys in that key store.

---

### Q20
**Task:** 1.3 · **Difficulty:** medium

A company uses AWS CloudHSM for TLS offload. Its CloudHSM cluster currently contains one HSM in a single Availability Zone. How can the company make the cluster highly available?

- A. Add at least one more HSM to the cluster in a different Availability Zone; keys are synchronized across the HSMs in the cluster.
- B. Enable Multi-AZ on the cluster, which creates a hidden standby HSM.
- C. Take daily backups of the HSM and restore them to a new cluster if the AZ fails.
- D. Configure a CloudHSM cross-Region replica for the single HSM.

---

### Q21
**Task:** 1.2 · **Difficulty:** easy

An e-commerce site runs on EC2 instances behind an Application Load Balancer. Security logs show repeated SQL injection and cross-site scripting attempts against the checkout pages. Which solution blocks these attacks with the LEAST operational overhead?

- A. Add network ACL rules that deny traffic containing SQL keywords.
- B. Install an open-source web application firewall on every EC2 instance.
- C. Enable Amazon GuardDuty and configure it to block malicious requests.
- D. Associate an AWS WAF web ACL that uses AWS managed rule groups for SQL injection and the core rule set with the ALB.

---

### Q22
**Task:** 1.2 · **Difficulty:** medium

A company's partners allow outbound traffic from their corporate firewalls only to a small set of fixed IP addresses. The company's HTTP application runs behind an Application Load Balancer and must be protected by AWS WAF. Which solution meets these requirements?

- A. Replace the ALB with a Network Load Balancer with Elastic IP addresses and attach the WAF web ACL to the NLB.
- B. Put AWS Global Accelerator in front of the ALB and attach the WAF web ACL to the ALB.
- C. Assign Elastic IP addresses directly to the ALB and attach the WAF web ACL.
- D. Put an Amazon CloudFront distribution in front of the ALB and give partners the distribution's IP addresses.

---

### Q23
**Task:** 1.2 · **Difficulty:** medium

A login API behind Amazon API Gateway is being flooded with credential-stuffing requests. Each attacking IP address sends thousands of requests per minute, while legitimate users send only a few. Which AWS WAF feature should a solutions architect use to block the attacking IP addresses automatically?

- A. A rate-based rule that blocks source IP addresses that exceed a request threshold within the evaluation window.
- B. A geographic match rule that blocks all countries except the company's home country.
- C. A size constraint rule on the request body.
- D. An IP set rule that the security team updates manually from log analysis each day.

---

### Q24
**Task:** 1.2 · **Difficulty:** easy

A media company distributes licensed video through Amazon CloudFront. It must block viewers from three countries, but must still allow access from a list of partner IP addresses that are located in those countries. Which solution meets these requirements?

- A. Use CloudFront geographic restrictions with a deny list for the three countries.
- B. Use security groups on the origin to deny the three countries.
- C. Create an AWS WAF web ACL on the distribution with an allow rule for the partner IP set, followed by a geo match rule that blocks the three countries.
- D. Use Amazon Route 53 geolocation routing to send users from the three countries to an error page.

---

### Q25
**Task:** 1.2 · **Difficulty:** medium

An online gaming company was hit by a large DDoS attack last year that caused a large bill for scaled-out resources. It wants access to AWS DDoS experts 24/7 during attacks and wants protection against cost spikes caused by DDoS-driven scaling. Which solution meets these requirements?

- A. AWS Shield Standard.
- B. AWS WAF with rate-based rules.
- C. Amazon GuardDuty with automated remediation.
- D. AWS Shield Advanced.

---

### Q26
**Task:** 1.2 · **Difficulty:** easy

A company has just launched a website on Amazon CloudFront with an Amazon S3 origin. It has not configured any security services. What DDoS protection does the website have?

- A. None, until AWS WAF is associated with the distribution.
- B. AWS Shield Advanced, which is included with CloudFront.
- C. AWS Shield Standard, which automatically protects all AWS customers against common network and transport layer attacks at no extra cost.
- D. Protection only after Shield Standard is enabled in the AWS Shield console.

---

### Q27
**Task:** 1.2 · **Difficulty:** medium

A company has 60 AWS accounts in AWS Organizations and creates new accounts every month. The security team requires that a standard set of AWS WAF rules is applied to every Application Load Balancer and CloudFront distribution in every account, including accounts and resources created in the future. Which solution requires the LEAST operational overhead?

- A. Use AWS Firewall Manager with a WAF policy scoped to the organization.
- B. Create a CloudFormation StackSet that deploys a web ACL to every account.
- C. Ask each account owner to create the same web ACL and attach it to their resources.
- D. Use an SCP that denies creating ALBs without WAF.

---

### Q28
**Task:** 1.2 · **Difficulty:** hard

A security team wants to use AWS Firewall Manager to centrally manage security group and AWS WAF policies. Which prerequisites must be in place? (Choose two.)

- A. The accounts must be members of an organization in AWS Organizations with all features enabled, with a Firewall Manager administrator account designated.
- B. Every member account must subscribe to AWS Shield Advanced.
- C. AWS Config must be enabled in the member accounts and Regions where policies are applied.
- D. A WAF web ACL must be created manually in each member account first.
- E. An organization trail in AWS CloudTrail must be configured to send logs to Firewall Manager.

---

### Q29
**Task:** 1.2 · **Difficulty:** hard

A company hosts a public web application on EC2 instances in public subnets. Each instance has an Elastic IP address that is published in DNS. The company wants to make the application more resilient to DDoS attacks. Which combination of steps should a solutions architect recommend? (Choose three.)

- A. Move to larger EC2 instance types so they can absorb more traffic.
- B. Move the instances to private subnets behind an Application Load Balancer in an Auto Scaling group.
- C. Add network ACL rules manually for each attacking IP address during an attack.
- D. Put an Amazon CloudFront distribution in front of the ALB and allow only CloudFront to reach the ALB.
- E. Enable VPC Flow Logs on the public subnets.
- F. Attach an AWS WAF web ACL with rate-based rules to the CloudFront distribution.

---

### Q30
**Task:** 1.2 · **Difficulty:** medium

A company runs a UDP-based multiplayer game behind a Network Load Balancer that uses Elastic IP addresses. It wants enhanced DDoS detection and mitigation and access to the AWS Shield Response Team for this workload. Which solution meets these requirements?

- A. Associate an AWS WAF web ACL with the Network Load Balancer.
- B. Subscribe to AWS Shield Advanced and add protection for the Elastic IP addresses attached to the Network Load Balancer.
- C. Rely on AWS Shield Standard and open a support case during an attack to engage the Shield Response Team.
- D. Enable Amazon GuardDuty Runtime Monitoring on the game servers.

---

### Q31
**Task:** 1.2 · **Difficulty:** easy

A company's AWS bill suddenly increased. The security team suspects that a compromised EC2 instance is mining cryptocurrency. Which AWS service is designed to detect this activity automatically by analyzing VPC Flow Logs, DNS logs, and CloudTrail events?

- A. Amazon GuardDuty.
- B. Amazon Inspector.
- C. Amazon Macie.
- D. AWS Config.

---

### Q32
**Task:** 1.2 · **Difficulty:** medium

A company uses Amazon GuardDuty. For high-severity findings about EC2 instances, it wants to automatically change the instance's security group to an isolation security group and notify the security team. Which solution meets these requirements?

- A. Configure GuardDuty to call an AWS Systems Manager Automation runbook directly when it creates a finding.
- B. Export findings to Amazon S3 and have analysts review them daily.
- C. Use AWS Config remediation actions that are triggered by GuardDuty finding types.
- D. Create an Amazon EventBridge rule that matches high-severity GuardDuty findings and targets an AWS Lambda function that changes the security group and publishes to an Amazon SNS topic.

---

### Q33
**Task:** 1.2 · **Difficulty:** easy

A security engineer is enabling Amazon GuardDuty in a new account. A colleague says that VPC Flow Logs, Route 53 Resolver query logging, and a CloudTrail trail must be created first. What is correct?

- A. All three logs must be enabled and delivered to an S3 bucket that GuardDuty can read.
- B. Only a CloudTrail trail is required; GuardDuty cannot use DNS logs.
- C. None of them is required; GuardDuty independently pulls these foundational data sources once it is enabled.
- D. VPC Flow Logs are required, but GuardDuty reads DNS logs and CloudTrail events automatically.

---

### Q34
**Task:** 1.2 · **Difficulty:** medium

A company with 120 accounts in AWS Organizations wants Amazon GuardDuty enabled in all existing and future accounts, with all findings visible in a central security account. Which solution requires the LEAST operational overhead?

- A. Enable GuardDuty in each account and forward findings to the security account with EventBridge rules.
- B. Designate the security account as the GuardDuty delegated administrator and configure auto-enable for all organization member accounts.
- C. Use an SCP to require that GuardDuty is enabled in every account.
- D. Use AWS Config conformance packs to enable GuardDuty in each account.

---

### Q35
**Task:** 1.2 · **Difficulty:** easy

A company wants continuous, automated scanning of its EC2 instances and Amazon ECR container images for known software vulnerabilities (CVEs), with findings prioritized by risk. Which service should it use?

- A. Amazon Inspector.
- B. Amazon GuardDuty.
- C. Amazon Macie.
- D. AWS Shield Advanced.

---

### Q36
**Task:** 1.2 · **Difficulty:** medium

A development team deploys hundreds of AWS Lambda functions that use third-party Python and Node.js libraries. The security team wants to be alerted automatically when a newly published CVE affects a package used by any function, without adding scanning steps to each pipeline. Which solution meets this requirement?

- A. Enable Amazon GuardDuty Lambda Protection.
- B. Enable AWS Config with a managed rule for Lambda runtimes.
- C. Activate Amazon Inspector Lambda scanning, which continuously rescans functions when new vulnerabilities are published.
- D. Use Amazon Macie to scan the deployment packages in Amazon S3.

---

### Q37
**Task:** 1.3 · **Difficulty:** easy

A retailer stores customer exports in hundreds of S3 buckets. The compliance team must find which buckets contain personally identifiable information such as names, addresses, and credit card numbers. Which service meets this requirement with the LEAST effort?

- A. Amazon Inspector.
- B. Amazon GuardDuty S3 Protection.
- C. AWS Config.
- D. Amazon Macie.

---

### Q38
**Task:** 1.3 · **Difficulty:** medium

A company has a data lake with 500 S3 buckets and several petabytes of data. The security team wants ongoing visibility into which buckets are likely to contain sensitive data, but scanning every object regularly would be too expensive. Which approach is MOST cost-effective?

- A. Run a Macie sensitive data discovery job on all buckets every day.
- B. Enable Amazon Macie automated sensitive data discovery, which samples objects across buckets continuously.
- C. Use Amazon Athena queries with regular expressions over all objects every week.
- D. Enable GuardDuty Malware Protection for S3 on all buckets.

---

### Q39
**Task:** 1.2 · **Difficulty:** medium

A company lets external customers upload files to an S3 bucket through presigned URLs. Before files are processed, each new object must be scanned for malware, and infected objects must be tagged so that processing skips them. Compliance requires the scan to apply the company's own custom malware signatures as well as standard ones. The company does not want to manage scanning servers. Which solution meets these requirements?

- A. Amazon Inspector with ECR scanning enabled.
- B. Amazon Macie custom data identifiers.
- C. Amazon GuardDuty Malware Protection for S3 on the upload bucket with object tagging enabled.
- D. An S3 event notification that invokes an AWS Lambda function, packaged as a container image with an open-source antivirus engine and the company's signatures, which scans each new object and tags it with the result.

---

### Q40
**Task:** 1.3 · **Difficulty:** hard

An IAM role in a company's account has an IAM policy that allows `kms:Decrypt` on a specific customer managed key in the same account. Calls from the role still fail with AccessDenied. The key was created with a custom key policy that names only a key administrator user. What is the cause?

- A. KMS requires an SCP that allows kms:Decrypt before IAM policies take effect.
- B. Customer managed keys can only be used by the IAM user that created them.
- C. The key policy does not allow the account (or the role) to use the key, so IAM policies cannot grant access to it.
- D. The role must also have the AWS managed policy AWSKeyManagementServicePowerUser.

---

### Q41
**Task:** 1.3 · **Difficulty:** medium

An analytics application writes and reads millions of small objects per hour in an S3 bucket that uses SSE-KMS with a customer managed key. The team sees KMS throttling errors and high KMS request charges. Which change will reduce KMS requests with the LEAST effort while keeping SSE-KMS?

- A. Switch the bucket to SSE-C.
- B. Enable S3 Bucket Keys for the bucket's SSE-KMS encryption.
- C. Create a separate KMS key for each prefix.
- D. Move the KMS key to a CloudHSM custom key store.

---

### Q42
**Task:** 1.3 · **Difficulty:** easy

A company wants to stop a customer managed KMS key from being used immediately because a project is paused, but it might need to decrypt old data with the key next year. What should the company do?

- A. Schedule the key for deletion with a 30-day waiting period.
- B. Delete the key's alias.
- C. Turn off automatic key rotation.
- D. Disable the key, and enable it again if it is needed later.

---

### Q43
**Task:** 1.3 · **Difficulty:** medium

A company has an unencrypted Amazon RDS for PostgreSQL DB instance in production. A new policy requires that the database is encrypted at rest with a customer managed KMS key. How can the company meet this requirement?

- A. Take a snapshot, copy the snapshot with encryption enabled using the customer managed key, and restore a new DB instance from the encrypted copy.
- B. Modify the DB instance and enable encryption in place.
- C. Create an encrypted read replica from the unencrypted instance and promote it.
- D. Enable EBS encryption by default in the Region, and the existing DB storage will be encrypted.

---

### Q44
**Task:** 1.3 · **Difficulty:** medium

A company is adding a secondary Region to an Amazon Aurora global database whose primary cluster is encrypted with a customer managed KMS key in us-east-1. What must the company provide for the secondary cluster in eu-central-1?

- A. Nothing; the secondary cluster uses the us-east-1 key through cross-Region calls.
- B. An unencrypted secondary cluster, because global databases cannot be encrypted in multiple Regions.
- C. A KMS key in eu-central-1 to encrypt the secondary cluster.
- D. A CloudHSM cluster in eu-central-1.

---

### Q45
**Task:** 1.3 · **Difficulty:** hard

A software vendor signs firmware files before shipping them to customers. Customers' devices must verify the signatures offline, without access to AWS. The private signing key must never leave a managed HSM, and the vendor wants a fully managed service. Which solution meets these requirements?

- A. Use a symmetric KMS key with the GenerateMac operation and give customers the key ID.
- B. Store an RSA private key in Secrets Manager and sign files on an EC2 instance.
- C. Use a KMS customer managed key with imported symmetric key material.
- D. Create an asymmetric KMS key for signing, sign with the KMS Sign API, and distribute the downloadable public key to devices for verification.

---

### Q46
**Task:** 1.3 · **Difficulty:** medium

A company's policy requires that encryption keys are generated in its on-premises HSM and that the company can make all data encrypted under a key unreadable immediately by deleting the key material in AWS, without a waiting period. The company also wants to use native S3 and EBS encryption. Which solution meets these requirements?

- A. Create a KMS key with no key material, import key material generated on premises, and delete the imported material when needed.
- B. Use an AWS managed key and request deletion through AWS Support.
- C. Use a KMS multi-Region key and delete the replica.
- D. Use SSE-S3 and delete the bucket.

---

### Q47
**Task:** 1.2 · **Difficulty:** easy

A Lambda function needs credentials for a third-party payment API. The security team does not allow secrets in code or in plaintext environment variables. Which solution follows AWS best practices?

- A. Encode the credentials in Base64 and store them in an environment variable.
- B. Store the credentials in the deployment package in an encrypted ZIP file.
- C. Store the credentials in AWS Secrets Manager, grant the function's execution role permission to read the secret, and retrieve it at runtime with caching.
- D. Hard-code the credentials and restrict access to the Lambda console.

---

### Q48
**Task:** 1.2 · **Difficulty:** medium

A team's CloudFormation templates hard-code Amazon Linux AMI IDs, which go stale and differ between Regions. The team wants templates to always launch the latest Amazon Linux AMI in any Region with no custom code. Which solution meets this requirement?

- A. Use a Lambda-backed custom resource that calls DescribeImages.
- B. Use a template parameter of type `AWS::SSM::Parameter::Value<AWS::EC2::Image::Id>` that points to the public Systems Manager parameter for the latest Amazon Linux AMI.
- C. Store the AMI IDs in a Mappings section and update them monthly.
- D. Copy the AMI into each Region with AWS Backup and reference the copy.

---

### Q49
**Task:** 1.2 · **Difficulty:** medium

An application in Account B must read a database credential that is owned and rotated by a central team in Account A. Which solution meets this requirement?

- A. Store the credential in Parameter Store in Account A and share it with Account B using AWS RAM.
- B. Copy the secret into Account B manually after each rotation.
- C. Store the secret in Secrets Manager encrypted with the AWS managed key `aws/secretsmanager` and add a resource policy for Account B.
- D. Store the secret in Secrets Manager encrypted with a customer managed KMS key, attach a resource policy that allows Account B's role to read it, and allow that role to decrypt with the key in the key policy.

---

### Q50
**Task:** 1.2 · **Difficulty:** medium

An operations team stores a service password as an advanced-tier Parameter Store parameter. Security policy says that the password must be changed at least every 90 days, and the team wants an alert if it has not been changed in that time. Which solution meets this requirement with the LEAST effort?

- A. Attach a NoChangeNotification parameter policy and create an EventBridge rule that sends the event to an SNS topic.
- B. Create a CloudWatch alarm on the parameter's version number.
- C. Use AWS Trusted Advisor to report stale parameters.
- D. Move the password to the standard tier and enable the change notification setting.

---

### Q51
**Task:** 1.2 · **Difficulty:** easy

A company is building an internal REST API with Amazon API Gateway. The API must be reachable only from applications in the company's VPCs and never from the internet. Which endpoint type should be used?

- A. Edge-optimized endpoint with an AWS WAF rule that allows only private IP addresses.
- B. Regional endpoint with a resource policy that denies all traffic.
- C. Private endpoint accessed through an interface VPC endpoint for API Gateway, with a resource policy that allows the VPC endpoint.
- D. Regional endpoint behind a Network Load Balancer in a public subnet.

---

### Q52
**Task:** 1.2 · **Difficulty:** medium

A company deploys an edge-optimized Amazon API Gateway API in eu-west-2 and wants to use the custom domain `api.example.com`. In which Region must the ACM certificate for the custom domain be?

- A. eu-west-2, the Region where the API is deployed.
- B. us-east-1.
- C. Any Region, as long as DNS validation is used.
- D. Every Region where clients are located.

---

### Q53
**Task:** 1.2 · **Difficulty:** medium

A company has a public REST API in Amazon API Gateway deployed in one Region. Its clients are spread across many continents, and the company wants to reduce connection latency for distant clients with the LEAST effort. Which endpoint type should it use?

- A. Private endpoint.
- B. Regional endpoint without a CloudFront distribution.
- C. Regional endpoints deployed separately in every Region.
- D. Edge-optimized endpoint.

---

### Q54
**Task:** 1.3 · **Difficulty:** hard

A solutions architect is comparing AWS KMS and AWS CloudHSM for a new workload. Which statements are correct? (Choose two.)

- A. If all CloudHSM crypto officer credentials are lost, AWS Support can recover the keys.
- B. KMS integrates natively with most AWS services, while CloudHSM integrates with them mainly through a KMS custom key store.
- C. CloudHSM provides single-tenant HSMs, while KMS is a multi-tenant managed service.
- D. To make KMS highly available, you must create KMS keys in multiple Availability Zones.
- E. CloudHSM uses IAM policies to authorize each cryptographic operation on a key.

---

### Q55
**Task:** 1.2 · **Difficulty:** medium

For compliance, a company must terminate TLS on its EC2 instances, not on the load balancer, so that traffic stays encrypted end to end between clients and the instances. The instances sit behind a Network Load Balancer. Which load balancer configuration meets this requirement?

- A. Create a TCP listener on port 443 on the NLB that forwards to a TCP target group on port 443, and install the TLS certificate and private key on the instances.
- B. Create a TLS listener on the NLB with an ACM certificate and forward to a TLS target group.
- C. Replace the NLB with an Application Load Balancer that has an HTTPS listener and an HTTPS target group.
- D. Request a standard ACM public certificate and attach it directly to each EC2 instance.

---

### Q56
**Task:** 1.2 · **Difficulty:** medium

A company requests many ACM public certificates and wants renewals to happen without any human action. Which validation method should it use?

- A. Email validation, because ACM resends validation emails automatically at renewal.
- B. HTTP validation through a file in the web server's root.
- C. DNS validation, keeping the CNAME records that ACM provides in the domain's DNS zone.
- D. No validation is required if the domain is registered with Route 53.

---

### Q57
**Task:** 1.2 · **Difficulty:** easy

A company subscribed to AWS Shield Advanced and protects its CloudFront distributions and ALBs with AWS WAF web ACLs. It wants Shield Advanced to respond to application-layer (layer 7) DDoS attacks automatically, without the security team writing rules during an attack. Which feature meets this requirement?

- A. Shield Standard automatic inline mitigation.
- B. Shield Advanced automatic application layer DDoS mitigation, which creates and deploys WAF rules in the protected resource's web ACL.
- C. GuardDuty Extended Threat Detection.
- D. Firewall Manager security group policies.

---

### Q58
**Task:** 1.2 · **Difficulty:** medium

A security team finds that developers in several member accounts of an organization have created security groups that allow inbound SSH from 0.0.0.0/0. The team wants to detect and automatically remediate such security groups across all accounts. Which solution requires the LEAST operational overhead?

- A. Enable GuardDuty and create suppression rules for SSH findings.
- B. Enable Amazon Inspector network reachability findings and email developers weekly.
- C. Write an SCP that denies AuthorizeSecurityGroupIngress for all users.
- D. Create an AWS Firewall Manager content audit security group policy with automatic remediation.

---

### Q59
**Task:** 1.2 · **Difficulty:** hard

A company is designing its security monitoring. It needs to (1) detect API calls from IAM credentials that are being used from an unusual location, (2) find EC2 instances that run software with known vulnerabilities, and (3) find S3 objects that contain passport numbers. Which combination of services meets these requirements? (Choose three.)

- A. Amazon GuardDuty for the unusual API activity.
- B. Amazon Inspector for the unusual API activity.
- C. Amazon Inspector for the vulnerable software.
- D. Amazon Macie for the vulnerable software.
- E. Amazon Macie for the passport numbers.
- F. AWS Shield Advanced for the passport numbers.

---

### Q60
**Task:** 1.3 · **Difficulty:** medium

After a security incident, auditors ask which IAM principals decrypted data with a particular customer managed KMS key over the past month, and when. Where can the company find this information?

- A. AWS CloudTrail, which records KMS API calls such as Decrypt with the key ARN, the caller, and the time.
- B. The KMS key policy, which stores a history of callers.
- C. Amazon CloudWatch Logs, which KMS writes to automatically for every call.
- D. AWS Config, which records every use of a KMS key as a configuration change.

---

### Q61
**Task:** 1.2 · **Difficulty:** medium

A company has attached an ACM certificate to an HTTPS listener on its Application Load Balancer. Some users still reach the site over plain HTTP. The company wants all HTTP requests sent to HTTPS without changing application code. What should a solutions architect do?

- A. Remove the HTTP listener and have the security group drop port 80 traffic.
- B. Add a WAF rule that blocks requests on port 80.
- C. Configure the HTTP listener on port 80 with a redirect action to HTTPS on port 443.
- D. Install the ACM certificate on the target EC2 instances and redirect in the web server.

---

### Q62
**Task:** 1.2 · **Difficulty:** medium

A company stores parameters in Parameter Store under paths such as `/payments/prod/` and `/payments/dev/`. The production payments application must be able to read every parameter under `/payments/prod/` but nothing else. Which solution follows least privilege?

- A. Attach an IAM policy to the application's role that allows `ssm:GetParametersByPath` and `ssm:GetParameter*` on `arn:aws:ssm:<region>:<account>:parameter/payments/prod/*`, plus `kms:Decrypt` on the key used for SecureString values.
- B. Attach the AmazonSSMReadOnlyAccess managed policy to the application's role.
- C. Store production parameters in a separate KMS key and give the role `kms:*` on that key.
- D. Tag the parameters with `env=prod` and rely on Parameter Store to hide parameters that do not have the tag.

---

### Q63
**Task:** 1.2 · **Difficulty:** hard

A company runs a self-managed PostgreSQL database on EC2 instances. The security team wants the application user's password rotated automatically every 14 days, with the application always getting the current password. Which solution meets these requirements with the LEAST custom work?

- A. Store the password in Parameter Store and enable automatic rotation on the parameter.
- B. Use the RDS-managed master user password feature for the EC2-hosted database.
- C. Store the password in Secrets Manager and rotate it with a script that a developer runs every two weeks.
- D. Store the password in Secrets Manager as an "other database" secret and configure rotation with a Lambda rotation function built from the AWS-provided PostgreSQL rotation template, on a 14-day schedule.

---

### Q64
**Task:** 1.2 · **Difficulty:** medium

A company's applications use API credentials for several third-party SaaS products, including Salesforce and Snowflake. The security team wants these credentials stored centrally, encrypted with AWS KMS, rotated automatically on a schedule, and every retrieval recorded in AWS CloudTrail. Which solution meets these requirements?

- A. Store the credentials as SecureString parameters in Parameter Store with Expiration policies.
- B. Store the credentials in AWS Secrets Manager and turn on automatic rotation on a schedule.
- C. Store the credentials in AWS Certificate Manager as imported certificates.
- D. Store the credentials in KMS as imported key material.

---

### Q65
**Task:** 1.3 · **Difficulty:** medium

A legal firm stores case files in Amazon S3. Its policy says that files must be encrypted before they leave the application servers, so that AWS storage services never receive plaintext. The firm wants keys managed in AWS KMS. Which solution meets these requirements?

- A. Enable default encryption on the bucket with SSE-KMS.
- B. Use SSE-S3 and enforce HTTPS with a bucket policy.
- C. Use client-side encryption with the Amazon S3 Encryption Client and a KMS key, and upload only ciphertext.
- D. Use SSE-KMS with an S3 Bucket Key.

---

### Q66
**Task:** 1.3 · **Difficulty:** easy

A company must ensure that all connections from applications to its Amazon RDS for PostgreSQL database are encrypted in transit. Which solution enforces this on the database side?

- A. Set the `rds.force_ssl` parameter to 1 in the DB parameter group so that unencrypted connections are rejected.
- B. Enable encryption at rest with a KMS key.
- C. Place the database in a private subnet.
- D. Enable IAM database authentication.

---

### Q67
**Task:** 1.3 · **Difficulty:** medium

An application role in Account B must decrypt data with a customer managed KMS key that belongs to Account A. Which combination of configurations is required? (Choose two.)

- A. An SCP in Account A that allows Account B to call KMS.
- B. A statement in the key policy in Account A that allows Account B (or the specific role) to use the key.
- C. An alias in Account B that points to the key in Account A.
- D. An IAM policy in Account B attached to the role that allows kms:Decrypt on the key's ARN.
- E. Conversion of the key to a multi-Region key.

---

### Q68
**Task:** 1.2 · **Difficulty:** medium

A mobile app uses an Amazon Cognito user pool for sign-up and sign-in. Bots are creating thousands of fake accounts and trying leaked passwords against the sign-in endpoint. Which solution protects the user pool with the LEAST effort?

- A. Subscribe to AWS Shield Advanced and protect the user pool.
- B. Restrict the user pool with a security group.
- C. Enable GuardDuty to block the bots.
- D. Associate an AWS WAF web ACL with the user pool, using the Bot Control and account takeover prevention managed rule groups and rate-based rules.

---

### Q69
**Task:** 1.2 · **Difficulty:** medium

A security team maintains its own list of about 15,000 malicious IPv4 addresses and must block them from reaching an ALB through AWS WAF. A single IP set can hold up to 10,000 addresses. How should the team implement this?

- A. Split the list into two IP sets and reference both from block rules in the web ACL (or from one rule with an OR statement).
- B. Use network ACLs, which support unlimited deny entries.
- C. Ask AWS Support to raise the IP set size to 15,000 addresses.
- D. Use a geo match rule instead.

---

### Q70
**Task:** 1.2 · **Difficulty:** hard

A company has subscribed to AWS Shield Advanced for its organization. It wants every CloudFront distribution and ALB in every member account to be protected by Shield Advanced automatically, including resources created in the future. Which solution meets this requirement with the LEAST operational overhead?

- A. Ask each team to add Shield Advanced protection when it creates a resource.
- B. Create an EventBridge rule in each account that calls the CreateProtection API on new resources.
- C. Create an AWS Firewall Manager Shield Advanced policy that covers those resource types across the organization.
- D. Enable Shield Standard in each account, which upgrades to Shield Advanced automatically.

---

### Q71
**Task:** 1.2 · **Difficulty:** medium

An Application Load Balancer is the origin for a CloudFront distribution that has AWS WAF. Attackers are bypassing CloudFront and sending traffic directly to the ALB's DNS name. What is the MOST effective way to allow only CloudFront to reach the ALB at the network layer?

- A. Attach a second WAF web ACL to the ALB that blocks all requests.
- B. Allow inbound traffic in the ALB security group only from the AWS-managed prefix list for CloudFront origin-facing servers.
- C. Move the ALB to a private subnet with no route to CloudFront.
- D. Add network ACL entries for each CloudFront edge location IP address manually.

---

### Q72
**Task:** 1.2 · **Difficulty:** easy

A company wants to be alerted about potentially malicious login activity against its Amazon Aurora databases, such as successful logins from unusual sources after many failed attempts. The company already uses GuardDuty. What should it enable?

- A. GuardDuty RDS Protection.
- B. Amazon Inspector database scanning.
- C. Amazon Macie for Aurora.
- D. AWS Shield Advanced for Aurora endpoints.

---

### Q73
**Task:** 1.3 · **Difficulty:** medium

A company runs Oracle Database Enterprise Edition on EC2 instances and uses Transparent Data Encryption (TDE). Its auditors require that the TDE master encryption key is stored in a dedicated HSM that only the company controls. Which solution meets this requirement?

- A. Store the TDE master key in AWS Secrets Manager.
- B. Use a KMS AWS managed key for the EBS volumes.
- C. Store the TDE wallet in an encrypted S3 bucket.
- D. Use AWS CloudHSM as the external key store for Oracle TDE.

---

### Q74
**Task:** 1.3 · **Difficulty:** medium

A team wants S3 objects encrypted with AWS KMS so that each use of the key appears in CloudTrail in their account. They do not want to create, pay a monthly fee for, or manage a key policy for their own key. Which option meets these requirements?

- A. SSE-S3 with an S3-managed key.
- B. SSE-KMS with a customer managed key.
- C. SSE-KMS with the AWS managed key `aws/s3`.
- D. Client-side encryption with a key stored in Parameter Store.

---

### Q75
**Task:** 1.2 · **Difficulty:** medium

A company enabled Amazon Inspector, but about 30% of its EC2 instances do not have the SSM Agent installed and cannot be changed. The company still wants vulnerability findings for those instances. What should it do?

- A. Install the Amazon Inspector Classic agent on those instances.
- B. Turn on Amazon Inspector hybrid scan mode so that instances without the SSM Agent are scanned agentlessly through EBS snapshots.
- C. Enable GuardDuty Runtime Monitoring for those instances.
- D. Use AWS Config to collect the software inventory of those instances.

---

### Q76
**Task:** 1.3 · **Difficulty:** hard

A company needs to make sure that every new Amazon EBS volume created in any account of its organization is encrypted, even if developers forget to select encryption. Which combination of steps meets this requirement? (Choose two.)

- A. Enable EBS encryption by default in every account and Region that is in use.
- B. Enable default encryption on all S3 buckets.
- C. Create an AWS Config rule that encrypts existing unencrypted volumes in place.
- D. Use EC2 instance store volumes instead of EBS.
- E. Attach an SCP that denies `ec2:CreateVolume` and `ec2:RunInstances` when the `ec2:Encrypted` condition key is false.

---

### Q77
**Task:** 1.2 · **Difficulty:** medium

A legacy application can read configuration only through the Systems Manager Parameter Store GetParameter API. A new database password is stored and rotated in AWS Secrets Manager. How can the application read the password with the LEAST change?

- A. Copy the password from Secrets Manager into a SecureString parameter after each rotation.
- B. Rewrite the application to call the Secrets Manager API.
- C. Use a CloudFormation dynamic reference to inject the password into the application at deploy time.
- D. Call GetParameter with the name `/aws/reference/secretsmanager/<secret-name>` and decryption enabled.

---

### Q78
**Task:** 1.3 · **Difficulty:** easy

An engineer accidentally scheduled a customer managed KMS key for deletion with a 30-day waiting period. The mistake was found 5 days later. Data encrypted with the key is still needed. What should the team do?

- A. Nothing; data encrypted with the key can still be decrypted after the key is deleted.
- B. Create a new key with the same alias, which restores the old key material.
- C. Cancel the key deletion, then enable the key again.
- D. Open a support case to have AWS recover the key after deletion.

---

### Q79
**Task:** 1.3 · **Difficulty:** hard

A company must move an encrypted Amazon RDS snapshot from its production account in us-east-1 to a separate audit account, where it must be stored in eu-west-1 and encrypted with a key that the audit account owns. The snapshot is currently encrypted with the default `aws/rds` key. Which combination of steps meets these requirements? (Choose two.)

- A. Share the existing snapshot directly with the audit account.
- B. In the production account, copy the snapshot and re-encrypt it with a customer managed key, allow the audit account in that key's policy, and share the copy with the audit account.
- C. In the audit account, copy the shared snapshot to eu-west-1 and specify a KMS key that the audit account owns in eu-west-1.
- D. Convert the production DB instance to Multi-AZ before taking the snapshot.
- E. Export the snapshot to Amazon S3 without encryption and replicate the bucket to the audit account.

---

### Q80
**Task:** 1.2 · **Difficulty:** hard

A company serves `www.example.com` through Amazon CloudFront with an Application Load Balancer origin in ap-south-1. The company requires HTTPS from viewers to CloudFront and from CloudFront to the ALB, using ACM certificates that renew automatically. Which combination of steps meets these requirements? (Choose two.)

- A. Request an ACM public certificate in us-east-1 and attach it to the CloudFront distribution.
- B. Request an ACM public certificate in ap-south-1 and attach it to the ALB's HTTPS listener, with CloudFront configured to use HTTPS to the origin.
- C. Use a single certificate in us-east-1 for both the distribution and the ALB.
- D. Upload a certificate to the IAM certificate store and attach it to the ALB.
- E. Use a self-signed certificate on the ALB and configure CloudFront to skip certificate validation.

---

### Q81
**Task:** 1.2 · **Difficulty:** hard

A solutions architect is planning where to attach AWS WAF web ACLs. Which resources can be associated with an AWS WAF web ACL directly? (Choose three.)

- A. Application Load Balancer.
- B. Network Load Balancer.
- C. Amazon API Gateway REST API stage.
- D. AWS AppSync GraphQL API.
- E. Amazon EC2 instance.
- F. Amazon RDS DB instance.

---

### Q82
**Task:** 1.3 · **Difficulty:** hard

A security team is writing its key management standard for AWS KMS customer managed symmetric keys with KMS-generated key material. Which statements about key rotation are correct? (Choose two.)

- A. After rotation, the key ID and ARN stay the same, and KMS keeps earlier key material so that data encrypted before rotation can still be decrypted.
- B. Rotation automatically re-encrypts all existing data that was encrypted with the key.
- C. Asymmetric KMS keys support the same automatic rotation as symmetric keys.
- D. On-demand rotation can be performed whether or not automatic rotation is enabled.
- E. Customers can disable the yearly rotation of AWS managed keys.

---

### Q83
**Task:** 1.2 · **Difficulty:** hard

A small company is launching a public web application on EC2 behind an Application Load Balancer. Its main concerns are SQL injection attacks and network-layer DDoS floods. It has a limited budget and little security staff. Which combination of steps meets these requirements MOST cost-effectively? (Choose two.)

- A. Attach an AWS WAF web ACL with the AWS managed SQL injection rule group to the internet-facing entry point.
- B. Serve the application through Amazon CloudFront so that AWS Shield Standard mitigates network and transport layer attacks at the edge.
- C. Subscribe to AWS Shield Advanced for the ALB.
- D. Enable Amazon GuardDuty to block SQL injection requests.
- E. Enable Amazon Macie on the application's S3 buckets.

---
