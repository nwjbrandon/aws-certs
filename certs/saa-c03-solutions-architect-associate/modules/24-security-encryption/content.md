# Security & Encryption: KMS, SSM Parameter Store, Secrets Manager, ACM, CloudHSM, WAF, Shield, GuardDuty, Inspector, Macie

SAA-C03 · Module 24 · facts checked against AWS docs and What's New, December 2026

## Exam relevance

- **Task 1.3 Determine appropriate data security controls**: encryption at rest and in transit, key
  management (KMS, CloudHSM), key rotation, certificate management (ACM), data classification
  (Macie), protecting data across Regions and accounts (multi-Region keys, snapshot and AMI sharing).
- **Task 1.2 Design secure workloads and applications**: application configuration and credentials
  (Parameter Store, Secrets Manager), external threat vectors (DDoS, SQL injection, XSS: WAF and
  Shield), threat detection (GuardDuty), vulnerability management (Inspector), central policy
  management across accounts (Firewall Manager).

What the exam tends to test:

- Choosing the right key type (AWS managed vs customer managed vs CloudHSM / custom key store) for a
  stated control requirement ("we must control rotation", "keys must be in a single-tenant HSM", "audit
  every key use").
- Moving encrypted things between Regions and accounts: snapshots, AMIs, S3 replication, DynamoDB
  global tables, Aurora Global Database.
- Secrets Manager vs Parameter Store (rotation, cost, size, cross-Region replication).
- ACM certificate placement (us-east-1 for CloudFront and edge-optimized API Gateway) and renewal of
  imported certificates.
- "Which service" questions: WAF vs Shield vs Firewall Manager vs GuardDuty vs Inspector vs Macie.

## Core concepts

### Encryption basics

| Type | Where it happens | Typical AWS mechanism |
|---|---|---|
| In transit (in flight) | Between client and server | TLS/HTTPS, ACM certificates on ALB/NLB/CloudFront/API Gateway |
| Server-side at rest | The AWS service encrypts after it receives data | KMS integration (EBS, S3 SSE-KMS, RDS, DynamoDB, etc.) |
| Client-side | The application encrypts before sending | AWS Encryption SDK, DynamoDB/S3 encryption clients, often with KMS keys |

The server never sees plaintext with client-side encryption. Use it when the requirement says
data must be encrypted "before it leaves the application" or "the storage service must never see
plaintext".

### AWS KMS (Key Management Service)

- Managed, multi-tenant service; keys are protected by FIPS 140-3 validated HSMs operated by AWS.
  Key material never leaves KMS unencrypted (unless you use imported material, which you also hold).
- Fully integrated with IAM for authorization and **CloudTrail logs every API call** that uses a key.
- **Key types by owner**
  - *AWS owned keys*: used by some services by default (for example SSE-S3, DynamoDB default). Free,
    invisible in your account, no key policy control, no CloudTrail of usage in your account.
  - *AWS managed keys* (`aws/service-name`, e.g. `aws/ebs`, `aws/rds`): free to store, created
    per service, rotated automatically every year, key policy cannot be edited, **cannot be shared
    cross-account**.
  - *Customer managed keys*: you create them, $1/month each (plus API requests). You control the key
    policy, grants, rotation and deletion. Required for cross-account sharing.
  - *Imported key material (BYOK)*: you supply the material, you can set an expiry and delete it;
    you are responsible for durability of the original copy.
- **Key specs**: symmetric (AES-256-GCM, a single key for encrypt/decrypt, you never see it, all
  AWS service integrations use symmetric keys); asymmetric (RSA, ECC, plus ML-DSA post-quantum
  signing keys) for encrypt/decrypt or sign/verify where the public key can be downloaded and
  used outside AWS; HMAC keys for generating and verifying MACs.
- **Encrypt API limit is 4 KB** of data. For larger data use **envelope encryption**:
  `GenerateDataKey` returns a plaintext data key and the same key encrypted under the KMS key; encrypt
  locally with the plaintext key, store the encrypted data key with the data.
- **Rotation**: customer managed symmetric keys support automatic rotation with a configurable
  period of **90 to 2,560 days (default 365)** and on-demand rotation (`RotateKeyOnDemand`). The key
  ID and ARN stay the same; old material is retained so old ciphertext still decrypts. AWS managed
  keys rotate yearly. Asymmetric, HMAC and custom key store keys are rotated manually (create a new
  key and repoint an alias).
- **Deletion**: scheduled with a 7 to 30 day waiting period (default 30). Disable the key first if
  you are unsure; use CloudWatch/CloudTrail alarms on use of a key pending deletion.
- **Key policies**: every KMS key has exactly one key policy. Without a statement that grants the
  account access, IAM policies alone cannot grant access. The *default key policy* gives the account
  root principal full access so IAM policies can then delegate. Custom key policies name specific
  users/roles/accounts, and are how you grant **cross-account** use.
- **Grants** give temporary, scoped permissions (services such as EBS and RDS use grants under the hood).
- **Quotas**: cryptographic request rates are per account per Region (for example 5,500 to 100,000+
  requests/second depending on Region and operation; shared across keys). Heavy SSE-KMS use on S3
  can hit them; mitigate with **S3 Bucket Keys**, data key caching, or a quota increase.
- **Custom key stores**: back a KMS key with your own **CloudHSM cluster** (CloudHSM key store) or an
  HSM outside AWS (**external key store, XKS**). Use when keys must live in an HSM you control while
  still using the KMS API and service integrations.

#### Multi-Region keys

- A primary key plus replica keys in other Regions with **the same key ID and key material**, so
  ciphertext encrypted in one Region can be decrypted in another without a cross-Region call or
  re-encryption.
- They are not global: each replica is a separate resource with its own key policy, managed
  independently. Rotation of the primary propagates material to the replicas.
- Use cases: global client-side encryption, DynamoDB global tables and Aurora Global Database where
  the application encrypts specific attributes/fields client-side and must decrypt in any Region,
  active-active apps, DR. AWS advises single-Region keys unless you have a real need.

#### Moving encrypted data

| Scenario | What to do |
|---|---|
| Copy an encrypted EBS snapshot to another Region | Copy the snapshot and specify a KMS key in the destination Region (KMS keys are Regional). |
| Share an encrypted snapshot with another account | Encrypt with a **customer managed key** (not `aws/ebs`), share the snapshot, add the target account to the key policy. Target account copies it, ideally re-encrypting with its own key. |
| Share an AMI backed by encrypted snapshots | Modify the AMI launch permission for the target account, share the customer managed key via key policy (the target needs `DescribeKey`, `ReEncrypt*`, `CreateGrant`, `Decrypt`). Target launches or copies the AMI, optionally re-encrypting with its own key. |
| RDS encrypted snapshot to another account | Same rules: customer managed key, share snapshot + key. You cannot share a snapshot encrypted with the default `aws/rds` key. |
| Encrypt an existing unencrypted EBS volume or RDS DB | Snapshot, copy the snapshot with encryption enabled, restore from the encrypted copy. |
| S3 replication of SSE-KMS objects | Must be enabled explicitly in the replication configuration, specify the destination KMS key, and give the replication role `kms:Decrypt` on the source key and `kms:Encrypt` on the destination key. SSE-S3 objects replicate without extra steps. |

### AWS Systems Manager Parameter Store

- Secure, serverless, hierarchical store for configuration and secrets. Optional encryption with
  KMS (`SecureString`). Versioned. IAM controls access, including by path
  (e.g. `/my-app/prod/*`). EventBridge notifications on changes. Works with CloudFormation.
- Hierarchy example: `/my-department/my-app/dev/db-url`. `GetParametersByPath` reads a whole branch.
- Can reference Secrets Manager secrets (`/aws/reference/secretsmanager/...`) and read public AWS
  parameters such as the latest Amazon Linux AMI ID
  (`/aws/service/ami-amazon-linux-latest/...`).

| | Standard tier | Advanced tier |
|---|---|---|
| Parameters per account per Region | 10,000 | 100,000 |
| Max value size | 4 KB | 8 KB |
| Parameter policies | No | Yes |
| Storage cost | Free | $0.05 per parameter per month |
| Throughput | Standard free; higher throughput is charged per API interaction (both tiers) | |

- **Parameter policies** (advanced tier only): `Expiration` (delete at a time, e.g. force rotation of a
  password), `ExpirationNotification` (EventBridge event before expiry), `NoChangeNotification`
  (EventBridge event if not changed for N days).
- No built-in rotation. If the requirement says "automatic rotation", that points to Secrets Manager.

### AWS Secrets Manager

- Stores secrets, encrypted with KMS, and **rotates them automatically** on a schedule (as often as
  every 4 hours). Rotation uses a Lambda function or **managed rotation** (no Lambda to maintain) for
  supported services.
- Native integration with Amazon RDS, Aurora, Redshift, DocumentDB: RDS and Aurora can **manage the
  master user password in Secrets Manager** for you, with rotation.
- **Managed external secrets** (Nov 2025): store and auto-rotate third-party SaaS credentials (for
  example Salesforce, Snowflake, Datadog, GitLab) with partner-defined rotation and no Lambda.
- **Multi-Region secrets**: replicate a secret to other Regions; Secrets Manager keeps replicas in sync
  with the primary. A replica can be **promoted** to a standalone secret during a Regional failure.
  Use for multi-Region apps, DR, and multi-Region databases.
- Resource-based policies allow cross-account access (the secret must then use a customer managed KMS key).
- Pricing per secret per month plus API calls. More expensive than Parameter Store standard tier.
- ECS, EKS, Lambda (via the Parameters and Secrets Lambda extension) and CloudFormation dynamic
  references can inject secrets at runtime.

### AWS Certificate Manager (ACM)

- Provision, manage and deploy public and private TLS certificates. **Public certificates issued by
  ACM are free** when used with integrated services (ELB, CloudFront, API Gateway, App Runner,
  Amplify, etc.) and **renew automatically**.
- **Validity**: since early 2026, new and renewed ACM public certificates are valid for **198 days**
  (previously 395 days) to meet the CA/Browser Forum 200-day limit; ACM starts renewal
  automatically before expiry (45 days before for 198-day certificates). Private certificates
  (AWS Private CA) are unaffected.
- **Exportable public certificates** (June 2025): you can mark a public certificate exportable at
  request time and export the certificate and private key for use on EC2, containers or on-premises.
  This costs a per-FQDN fee, and you deploy each renewal yourself.
- **Validation**: DNS validation (a CNAME record, recommended, needed for auto-renewal to be hands-off
  and supported by Route 53 one-click) or email validation.
- **Importing certificates**: you can import third-party certificates. **No automatic renewal** for
  imported certificates; you must re-import before expiry. ACM sends daily **EventBridge** expiry
  events starting 45 days before expiry (the number of days is configurable), and the AWS Config
  managed rule `acm-certificate-expiration-check` can flag them.
- **Regional**: a certificate is used only in its own Region. **CloudFront and edge-optimized API
  Gateway endpoints need the certificate in us-east-1.** ALB, NLB and Regional API Gateway endpoints
  need the certificate in the same Region as the resource.
- Integration with ALB: listener on 443 with an ACM certificate; a redirect rule from HTTP 80 to
  HTTPS 443 is a common pattern.
- **API Gateway endpoint types**: *Edge-optimized* (default, routed through CloudFront edge locations,
  API still lives in one Region, cert in us-east-1); *Regional* (clients in the same Region, you can
  front it with your own CloudFront distribution, cert in the API's Region); *Private* (only
  reachable from a VPC through an interface VPC endpoint, governed by a resource policy).

### AWS CloudHSM

- **Dedicated, single-tenant HSM** hardware in your VPC (ENIs in your subnets). AWS manages the
  hardware, patching and availability of the appliance; **you manage the keys and the users** (crypto
  officers, crypto users). AWS cannot recover your keys if you lose credentials.
- FIPS 140-2 / 140-3 Level 3 validated (depending on HSM type). Supports symmetric and asymmetric
  keys, standard APIs: PKCS#11, JCE, OpenSSL dynamic engine, Microsoft CNG/KSP.
- **High availability**: create a cluster with HSMs in **multiple AZs**; keys sync across the cluster.
- Integrations: SSL/TLS offload on web servers, Oracle TDE, Microsoft SQL Server TDE and other
  databases on EC2, Windows Server CA private keys, and as a **KMS custom key store** (so S3, EBS, RDS
  can use KMS keys backed by your CloudHSM cluster).
- Pricing: per HSM per hour; no free tier. More cost and operational effort than KMS.

| | AWS KMS | AWS CloudHSM |
|---|---|---|
| Tenancy | Multi-tenant | Single-tenant, dedicated HSM |
| Who controls keys | AWS manages the HSMs; you control key policy and use | You alone (AWS has no access to keys) |
| Standards | FIPS 140-3 Level 3 (HSMs) | FIPS 140-2/140-3 Level 3 |
| APIs | AWS KMS API, SDK, service integrations | PKCS#11, JCE, CNG/KSP, OpenSSL |
| Integration with AWS services | Native for almost all services | Through a KMS custom key store, or apps on EC2 |
| HA | Managed by AWS | You deploy HSMs in multiple AZs |
| Access control | IAM + key policy | HSM users managed by you (IAM only for cluster management) |
| Cost | $1/key/month + requests | Per HSM hour (expensive) |
| Free tier | Yes (requests) | No |

### AWS WAF (Web Application Firewall)

- Layer 7 protection for **CloudFront, ALB, API Gateway (REST), AppSync GraphQL, Cognito user pools,
  App Runner, and Verified Access**. **Not for NLB** (layer 4) or EC2 directly.
- **Web ACLs** contain rules: IP sets (up to 10,000 addresses per IP set; use several sets for more),
  HTTP header/body/URI string match, SQL injection and cross-site scripting (XSS) match, size
  constraints, geo match (allow/block countries), **rate-based rules** (count requests per IP or other
  key and block floods). Managed rule groups from AWS and Marketplace sellers (core rule set, known bad
  inputs, IP reputation, Bot Control, Account Takeover Prevention, Fraud Control).
- Web ACLs are Regional, except CloudFront web ACLs, which are global (created in us-east-1).
- **Fixed IP with WAF and a load balancer**: WAF does not support NLB, so for a static IP in front of
  WAF-protected HTTP apps use **AWS Global Accelerator** (fixed anycast IPs) in front of an ALB that
  has WAF attached.
- AWS WAF Classic reached end of support on 30 September 2025; use the current AWS WAF (v2).

### AWS Shield

- **Shield Standard**: free, automatic for every customer. Protects against common layer 3/4 attacks
  (SYN/UDP floods, reflection attacks).
- **Shield Advanced**: about **$3,000 per month per organization** with a 1-year commitment.
  Enhanced detection and mitigation for EC2 (Elastic IPs), ELB, CloudFront, Global Accelerator and
  Route 53 hosted zones. 24/7 access to the **Shield Response Team (SRT)**, **cost protection**
  (credits for scaling charges caused by a DDoS attack), automatic application-layer (L7) DDoS
  mitigation by creating WAF rules, health-based detection, and AWS WAF usage included for protected
  resources.
- Shield network security director (preview, 2025) helps find network configuration gaps; not an exam
  focus.

### AWS Firewall Manager

- Centrally configure and enforce security rules **across all accounts in AWS Organizations**:
  WAF rules, Shield Advanced protections, security groups (EC2, ENI), AWS Network Firewall, Route 53
  Resolver DNS Firewall, third-party firewalls, and network ACLs.
- Policies are Regional and **apply automatically to new accounts and new resources** as they are
  created. Requires AWS Organizations and AWS Config.

| Need | Choose |
|---|---|
| One-off protection of a single ALB/CloudFront against SQLi/XSS/rate floods | AWS WAF |
| Same WAF rules enforced on all current and future accounts/resources in the org | Firewall Manager |
| Advanced DDoS protection, SRT, cost protection | Shield Advanced (manage across the org with Firewall Manager) |

### AWS best practices for DDoS resiliency

- **Edge mitigation**: CloudFront and Global Accelerator absorb traffic at the edge (BP1, BP2);
  Route 53 with Shield protects DNS (BP3).
- **Application layer**: WAF on CloudFront/ALB with rate-based rules, geo blocking, managed IP
  reputation lists (BP1, BP2).
- **Attack surface reduction**: hide origins (CloudFront origin access control, security groups that
  allow only CloudFront's managed prefix list or the ALB), use private subnets, ELB in front of EC2
  (BP6), API Gateway with throttling (BP4), security groups and NACLs (BP5).
- **Scale to absorb**: Auto Scaling, ELB, CloudFront (BP6, BP7).

### Amazon GuardDuty

- Managed **intelligent threat detection** using machine learning, anomaly detection and threat
  intelligence. One click to enable, 30-day free trial, no agents needed for foundational sources.
- **Foundational data sources** (analysed automatically, you do not have to enable the logs):
  CloudTrail management events, VPC Flow Logs, DNS query logs.
- **Protection plans** (optional): S3 Protection (CloudTrail S3 data events), EKS Protection (audit
  logs), Runtime Monitoring (EKS, ECS including Fargate, EC2, using an agent), Malware Protection for
  EC2 (agentless EBS scans) and **Malware Protection for S3** (scans newly uploaded objects in chosen
  buckets), RDS Protection (Aurora and RDS login activity), Lambda Protection (network activity).
- **Extended Threat Detection** (Dec 2024, expanded 2025) correlates signals into multi-stage
  "attack sequence" findings.
- Findings go to the console, **EventBridge** (trigger Lambda or SNS for automated response) and Security
  Hub. Delegated administrator in Organizations manages all member accounts.
- Classic exam point: detects **cryptocurrency mining** (finding category CryptoCurrency).

### Amazon Inspector

- Automated, continuous **vulnerability management**:
  - **EC2 instances**: OS package CVEs and network reachability, using the SSM Agent, or agentless
    scanning of EBS snapshots for instances without the agent.
  - **Container images in Amazon ECR**: scanned on push and continuously.
  - **Lambda functions**: package dependencies and, with code scanning, the function code.
  - **Code security** (2025): SAST, dependency (SCA) and IaC scanning of GitHub/GitLab repositories.
- Produces a risk score, sends findings to Security Hub and EventBridge.
- Inspector evaluates **running workloads and their software**, not "is my account configuration
  compliant" (AWS Config) and not "is someone attacking me" (GuardDuty).

### Amazon Macie

- Fully managed data security service that uses **machine learning and pattern matching to discover
  and protect sensitive data in Amazon S3**, such as PII, financial data and credentials.
- Automated sensitive data discovery samples buckets continuously; sensitive data discovery jobs
  give targeted, full scans. Also evaluates bucket security posture (public, unencrypted, shared).
- Findings go to EventBridge and Security Hub. Custom data identifiers (regex + keywords) for your
  own data patterns.

## Decision tables

### Secrets and configuration

| Scenario says | Choose |
|---|---|
| "Automatically rotate database credentials every 30 days" | Secrets Manager (RDS/Aurora managed master password or rotation) |
| "Store config values and a few secrets, cheapest, no rotation" | Parameter Store standard tier (SecureString) |
| "Parameter must expire / notify if not changed for 30 days" | Parameter Store advanced tier with parameter policies |
| "Value larger than 4 KB" | Parameter Store advanced (8 KB) or Secrets Manager (64 KB) |
| "Secret must be available in a DR Region with minimal effort" | Secrets Manager multi-Region secret (replica, promote) |
| "Rotate a third-party SaaS API key without writing Lambda" | Secrets Manager managed external secrets |
| "Get the latest Amazon Linux AMI ID in CloudFormation" | Public Parameter Store parameter |

### Keys

| Scenario says | Choose |
|---|---|
| "Encrypt at rest, minimal effort, no key management" | Service default / AWS managed key |
| "Control the key policy, audit key use, share with another account, choose rotation period" | KMS customer managed key |
| "Dedicated single-tenant HSM, we manage keys exclusively, FIPS Level 3 with no AWS access" | CloudHSM |
| "Use S3/EBS KMS integration but keys must be in our own HSM cluster" | KMS custom key store backed by CloudHSM |
| "Keys must stay outside AWS entirely" | KMS external key store (XKS) |
| "Decrypt in a second Region without cross-Region calls" | KMS multi-Region keys |
| "Encrypt files larger than 4 KB with KMS" | Envelope encryption with GenerateDataKey |
| "S3 SSE-KMS throttling / KMS cost at high request rates" | S3 Bucket Keys |

### Threat and vulnerability services

| Scenario says | Choose |
|---|---|
| SQL injection, XSS, block IPs/countries, rate limiting at L7 | AWS WAF |
| Large-scale DDoS, 24/7 response team, cost protection | Shield Advanced |
| Basic L3/L4 DDoS protection at no cost | Shield Standard (automatic) |
| Enforce WAF/SG/Shield policies across all accounts, including new ones | Firewall Manager |
| Detect compromised instances, crypto mining, unusual API calls, malicious IPs | GuardDuty |
| Scan EC2, ECR images, Lambda for CVEs | Inspector |
| Find PII in S3 buckets | Macie |
| Malware scan of newly uploaded S3 objects | GuardDuty Malware Protection for S3 |
| Resource configuration compliance and history | AWS Config (Module 22) |

## Architecture patterns

### Envelope encryption

```
App --GenerateDataKey--> KMS
    <-- plaintext data key + encrypted data key
App encrypts file locally with plaintext key, discards plaintext key,
stores [encrypted file + encrypted data key]
Decrypt: App --Decrypt(encrypted data key)--> KMS --> plaintext key --> decrypt file
```

### Sharing an encrypted AMI across accounts

```
Account A: AMI (snapshots encrypted with CMK-A)
  1. Modify AMI launch permissions -> add Account B
  2. Key policy of CMK-A -> allow Account B: DescribeKey, Decrypt, ReEncrypt*, CreateGrant
Account B: launch EC2 from AMI (or copy AMI and re-encrypt with CMK-B)
```

### Multi-Region secrets and keys for DR

```
us-east-1 (primary)                     eu-west-1 (DR)
Secret (primary)  --replication-->      Secret (replica)  -> promote on failover
MRK primary key   --replica-->          MRK replica key  (same key ID, same material)
Aurora Global DB  --storage replication-> secondary cluster
```

### WAF with a static IP

```
Clients -> Global Accelerator (2 static anycast IPs) -> ALB (+ WAF web ACL) -> targets
```

### Automated response to GuardDuty findings

```
GuardDuty finding -> EventBridge rule (severity >= 7) -> Lambda (isolate instance SG) + SNS (notify)
```

## Recent changes

Exam items lag AWS launches by months. Treat changes from roughly mid-2026 onwards (for example the
198-day ACM validity and SSE-C off by default) as background: the practice questions here are written
so their answers hold under both the old and the new behaviour.

- **KMS rotation** (Apr 2024): customer managed key rotation period is configurable from 90 to 2,560
  days, plus on-demand rotation. Older material saying "rotation is every 1 year only" is outdated
  for customer managed keys.
- **ACM validity** (2026): public certificates are now issued and renewed with a 198-day validity
  (was 395 days); renewal begins 45 days before expiry. The slides' "renews 60 days before expiry"
  applies only to older 395-day certificates.
- **ACM exportable public certificates** (June 2025): public certificates can now be exported for use
  on EC2 or on-premises (paid). The rule "ACM public certificates cannot be used on EC2" is no
  longer absolute, but they still cannot be exported unless marked exportable at request.
- **Secrets Manager managed external secrets** (Nov 2025) for third-party SaaS credentials.
- **GuardDuty**: Extended Threat Detection (Dec 2024), Malware Protection for S3 (June 2024),
  Runtime Monitoring for EC2/ECS/EKS.
- **Inspector**: agentless EC2 scanning, Lambda code scanning, and code security for repositories
  (June 2025).
- **AWS WAF Classic** support ended on 30 September 2025.
- **Amazon S3 SSE-C** is disabled by default on new buckets (April 2026); enable it explicitly if you
  need customer-provided keys.

## Exam traps

- AWS managed keys (`aws/ebs`, `aws/rds`) cannot be shared with other accounts. Cross-account sharing
  of encrypted snapshots/AMIs needs a customer managed key.
- KMS keys are Regional (unless multi-Region). Copying an encrypted snapshot to another Region needs a
  key in the destination Region.
- Multi-Region keys are not "global keys": they are independent resources with the same material.
- Parameter Store has no native rotation; Secrets Manager does. Parameter policies need the advanced tier.
- ACM certificate for CloudFront or an edge-optimized API must be in **us-east-1**, regardless of where
  the origin is.
- Imported certificates in ACM do **not** auto-renew.
- WAF does **not** attach to an NLB. Use Global Accelerator + ALB for static IP plus WAF.
- Shield Standard is already on; you do not "enable" it. "Cost protection" or "DDoS response team"
  means Shield Advanced.
- GuardDuty analyses VPC Flow Logs, DNS logs and CloudTrail **without** you turning those logs on.
- Inspector = vulnerabilities (CVEs); GuardDuty = threats; Macie = sensitive data in S3;
  Config = configuration compliance; Security Hub = aggregation of findings.
- CloudHSM: if you lose the HSM credentials, AWS cannot recover the keys.
- KMS `Encrypt` handles up to 4 KB; large payloads need envelope encryption.

## Key takeaways

- KMS = managed keys, IAM + key policy, CloudTrail audit of every use, Regional.
- Customer managed key = $1/month, your key policy, configurable rotation 90-2,560 days, shareable.
- Envelope encryption with GenerateDataKey for anything over 4 KB.
- Encrypted snapshot to another Region: copy and re-encrypt with a destination-Region key.
- Encrypted snapshot/AMI to another account: customer managed key + key policy + share resource.
- Multi-Region keys: same key ID and material, decrypt anywhere, use for client-side encryption with
  DynamoDB global tables / Aurora Global Database.
- Parameter Store: free standard tier, 4 KB, hierarchy, no rotation; advanced tier 8 KB + policies.
- Secrets Manager: rotation (Lambda or managed), RDS integration, multi-Region replicas, paid.
- ACM: free auto-renewing public certs on integrated services; 198-day validity now; imported certs
  don't renew; us-east-1 for CloudFront.
- CloudHSM: single-tenant, you own keys, multi-AZ cluster for HA, KMS custom key store integration.
- WAF = L7 on CloudFront/ALB/API Gateway/AppSync/Cognito, not NLB.
- Shield Advanced = $3,000/month/org, SRT, cost protection.
- Firewall Manager = org-wide enforcement of WAF/SG/Shield/Network Firewall policies.
- GuardDuty = threat detection from CloudTrail, VPC Flow Logs, DNS logs; EventBridge for automation.
- Inspector = CVE scanning of EC2, ECR, Lambda.
- Macie = PII discovery in S3.

## Further reading

- https://docs.aws.amazon.com/kms/latest/developerguide/overview.html
- https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html
- https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html
- https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html
- https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html
- https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html
- https://docs.aws.amazon.com/cloudhsm/latest/userguide/introduction.html
- https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html
- https://docs.aws.amazon.com/waf/latest/developerguide/shield-chapter.html
- https://docs.aws.amazon.com/waf/latest/developerguide/fms-chapter.html
- https://docs.aws.amazon.com/whitepapers/latest/aws-best-practices-ddos-resiliency/aws-best-practices-ddos-resiliency.html
- https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html
- https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html
- https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html
