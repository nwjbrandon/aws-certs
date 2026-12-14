# Advanced Identity: Organizations, SCPs, IAM Identity Center, Directory Service, Control Tower

SAA-C03 · Module 23 · questions in [questions.md](questions.md)

## Exam relevance

All of this module serves **Task 1.1 Design secure access to AWS resources**: multi-account strategy, access controls across accounts, federation with a corporate directory, guardrails, and how policies combine. Typical exam wording:

- "Restrict all accounts to two Regions / prevent anyone from leaving the organization or disabling CloudTrail" → SCP.
- "Allow only principals from our organization to access this bucket" → bucket policy with `aws:PrincipalOrgID` (or an RCP for every bucket).
- "Developers can create roles but must not escalate privileges" → permissions boundary.
- "Employees sign in once with corporate credentials to many accounts" → IAM Identity Center with an external IdP or Active Directory.
- "Set up a new multi-account environment with best-practice guardrails quickly" → AWS Control Tower.
- "Use on-premises AD users for AWS without syncing or storing them in the cloud" → AD Connector.

Module 02 covered IAM users, groups, roles and policy basics. This module builds on that with multi-account and federation features.

## Core concepts

### AWS Organizations

- Global service. One **management account** (pays the bill, creates the organization) and **member accounts**. An account belongs to only one organization at a time.
- Accounts are grouped into **organizational units (OUs)** under a single **root**; OUs can nest up to **5 levels**. Common designs: by environment (Prod, Dev, Test), by business unit, or by project, often combined with foundational OUs (Security, Infrastructure, Sandbox, Suspended).
- **Consolidated billing**: one payment method, combined usage for volume pricing tiers, and Reserved Instance and Savings Plans discounts shared across accounts (sharing can be turned off per account).
- **All features** mode (needed for policies) vs consolidated-billing-only mode.
- Create accounts by API (`CreateAccount`); default quota 10 accounts, adjustable.
- **Delegated administrator**: let a member account (for example Security) manage an integrated service (GuardDuty, Security Hub, Config, IAM Identity Center, CloudFormation StackSets) so the management account is used as little as possible.
- **Centralized root access management** (2024): from the management account, remove root user credentials from member accounts and perform the few root-only tasks (such as unlocking a misconfigured bucket policy) through short-lived privileged sessions.
- Benefits of multi-account over one account with many VPCs: hard isolation of blast radius, separate quotas, clear billing, per-account guardrails. Typical additions: an organization CloudTrail trail to a Log Archive account, central CloudWatch logs, cross-account admin roles.

### Organization policies

| Type | Category | What it does |
| --- | --- | --- |
| **Service control policy (SCP)** | Authorization | Maximum permissions for **IAM users and roles** (and the root user) in member accounts. Never grants. |
| **Resource control policy (RCP)** | Authorization | Maximum permissions on **resources** in member accounts (S3, STS, KMS, SQS, Secrets Manager and a growing list), whoever calls. Used for data perimeters. |
| **Declarative policy** | Management | Enforces a desired configuration of a service in the control plane, such as blocking public AMI or snapshot sharing, requiring IMDSv2 defaults, or VPC Block Public Access. Stays in force as APIs change. |
| **Tag policy** | Management | Standard tag keys, capitalization and allowed values; can **prevent non-compliant tagging** for specified resource types, report compliance, and (since November 2025) require tags in CloudFormation/Terraform/Pulumi deployments. |
| **Backup policy** | Management | Deploys AWS Backup plans across accounts. |
| **AI services opt-out policy** | Management | Opts accounts out of AI service data usage. |
| Chat applications and Security Hub policies | Management | Control Amazon Q Developer in chat apps channels and Security Hub configuration centrally. |

### Service control policies in detail

- Attached to the root, OUs or accounts. Every entity must have at least one SCP; AWS attaches **FullAWSAccess** by default.
- **Effective permissions** = intersection of what the SCPs allow at **every level** from the root down to the account, minus any explicit deny anywhere in the path. A deny inherited from a parent OU cannot be overridden lower down.
- **Do not affect**: the **management account**, **service-linked roles**, and principals from outside the organization (for example a cross-account role from another company accessing your bucket is governed by your bucket policy and, if used, an RCP).
- **Do affect** member-account root users and all IAM users and roles in member accounts, including administrators.
- **Blocklist** strategy: keep FullAWSAccess and add Deny statements (most common). **Allowlist** strategy: remove FullAWSAccess and attach Allow statements for approved services only (must be present at every level).
- Since September 2025 SCPs support the **full IAM policy language** (conditions and resource ARNs in Allow statements, `NotResource`, `NotAction` with Allow). Quotas as of 2026: up to **10 SCPs** attached per root, OU or account and **10,240 characters** per SCP.
- Classic SCP uses: restrict Regions with `aws:RequestedRegion` (exempting global services with `NotAction`), deny leaving the organization (`organizations:LeaveOrganization`), deny disabling CloudTrail, GuardDuty or Config, require tags at creation, require encryption, deny root user actions, protect a security role from modification with an `aws:PrincipalArn` exception.

### IAM conditions and policy details worth knowing

| Condition key | Typical use |
| --- | --- |
| `aws:SourceIp` | Allow API calls only from corporate public IP ranges (not for calls made by AWS services on your behalf) |
| `aws:RequestedRegion` | Limit actions to approved Regions (SCPs and IAM) |
| `aws:PrincipalOrgID` | In resource-based policies, allow any principal in your organization without listing accounts |
| `aws:PrincipalOrgPaths` | Allow principals from a specific OU path |
| `aws:ResourceOrgID` | In identity/endpoint policies, restrict to resources owned by your organization |
| `aws:SourceVpce` / `aws:SourceVpc` | Allow access only through a VPC endpoint / VPC |
| `aws:MultiFactorAuthPresent` | Require MFA for sensitive actions |
| `aws:PrincipalTag`, `aws:ResourceTag`, `aws:RequestTag` | Attribute-based access control (ABAC) |
| `aws:SecureTransport` | Deny non-TLS requests |
| `aws:CalledVia` | Allow an action only when made through a specific service (for example through CloudFormation) |

- **S3 resource levels**: `s3:ListBucket` applies to the **bucket ARN** (`arn:aws:s3:::bucket`); `s3:GetObject`, `s3:PutObject`, `s3:DeleteObject` apply to **object ARNs** (`arn:aws:s3:::bucket/*`). Mixing these up is a classic bug.

### Cross-account access: roles vs resource-based policies

- **Assume a role** in the other account: the principal temporarily **gives up its original permissions** and acts only with the role's permissions. Required for services without resource-based policies (for example DynamoDB scans in older designs, EC2 APIs).
- **Resource-based policy** (S3 bucket, SQS queue, SNS topic, KMS key, Lambda function, EventBridge bus, Secrets Manager secret, ECR repository and more): the principal **keeps its own permissions** while accessing the resource. Best when a principal must read from Account A and write to Account B in one operation, for example copy objects between buckets.
- Cross-account access requires **both sides**: the identity policy in the caller's account and the resource policy (or role trust policy) in the owner's account.
- **EventBridge targets**: Lambda, SNS, SQS, S3, CloudWatch Logs and API Gateway use **resource-based policies**; EC2 Auto Scaling, Systems Manager Run Command, ECS tasks, Kinesis, Step Functions use an **IAM role** that EventBridge assumes.

### Permissions boundaries

- A **managed policy** set as the boundary of an **IAM user or role** (not groups). It sets the **maximum** permissions; it never grants anything.
- Effective permissions = identity-based policy **∩** permissions boundary (**∩** SCP and RCP, minus explicit denies).
- Main use case: **safe delegation**. Let developers create roles and policies only if they attach a specific boundary (condition `iam:PermissionsBoundary`) and forbid them from changing or removing the boundary. This prevents privilege escalation.
- Resource-based policies that name a specific IAM user can grant access outside the boundary within the same account; this is a known nuance of the evaluation logic.

### Policy evaluation logic (single account, simplified)

1. Explicit **Deny** in any policy → **Deny**.
2. **SCPs** (and **RCPs** for supported resources) must allow → otherwise implicit deny.
3. **Resource-based policy** allows → may allow (same account).
4. **Permissions boundary** must allow (if set).
5. **Session policy** must allow (if used).
6. **Identity-based policy** allows → **Allow**. Otherwise implicit deny.

For cross-account requests, both the caller's account (identity policy, SCPs, boundaries) and the resource account (resource policy, RCPs) must allow.

### AWS IAM Identity Center (successor to AWS Single Sign-On)

- One sign-in (the **AWS access portal**) to **all accounts in AWS Organizations**, to **SAML 2.0 business applications** (Salesforce, Microsoft 365, Box) and to AWS managed applications (for example Amazon Q, QuickSight, SageMaker Studio). The CLI v2 also gets temporary credentials through it.
- **Identity source** (choose one): the **Identity Center directory** (built-in users and groups), **Active Directory** (AWS Managed Microsoft AD, or self-managed AD through **AD Connector** or a **trust** with AWS Managed Microsoft AD), or an **external IdP** such as Okta or Microsoft Entra ID through **SAML 2.0**, with **SCIM** for automatic user and group provisioning.
- **Permission sets**: collections of AWS managed, customer managed and inline policies (plus an optional permissions boundary). Assigning a group + permission set + account creates an IAM role (`AWSReservedSSO_...`) in that account.
- **ABAC**: pass user attributes (cost center, department) as session tags and write policies once with `aws:PrincipalTag`.
- **Organization instance** (recommended; in the management account or with a delegated administrator) vs **account instance** (for an application in a standalone account; no multi-account permissions).
- Since 2026, an organization instance can be **replicated to additional Regions** (requires a multi-Region customer managed KMS key), improving resilience of the access portal.
- AWS recommends Identity Center federation over long-term IAM users for workforce access.

### Microsoft Active Directory and AWS Directory Service

- AD: database of users, computers, groups and policies managed by domain controllers; objects are in **trees**, and trees form a **forest**. Uses Kerberos, LDAP, Group Policy.

| Option | What it is | Pick it when |
| --- | --- | --- |
| **AWS Managed Microsoft AD** | Real Microsoft AD managed by AWS, domain controllers in 2 AZs, Standard or Enterprise edition; supports **trusts** with on-premises AD, MFA via RADIUS, seamless EC2 domain join, RDS for SQL Server Windows auth, FSx for Windows, multi-Region replication (Enterprise) | You need AD in AWS, with users managed in AWS, or a trust with on-premises AD that keeps working if the link is down for AWS-side auth |
| **AWS Managed Microsoft AD (Hybrid Edition)** (2025) | Extends an existing self-managed AD domain into AWS with AWS-managed domain controllers, no trust needed | You want AWS-managed DCs as part of your existing domain |
| **AD Connector** | Directory **gateway (proxy)** that forwards authentication to **on-premises AD**; stores no users, no caching; needs VPN or Direct Connect | Users stay only on premises; IAM Identity Center, WorkSpaces, console sign-in with existing AD credentials |
| **Simple AD** | Low-cost, Samba-based, AD-compatible directory managed by AWS | Small, basic needs (domain join, LDAP) with **no on-premises trust** and no advanced AD features |

- **Identity Center + AD**: connect an AWS Managed Microsoft AD directly (out of the box), or reach a self-managed AD through a **two-way trust** with AWS Managed Microsoft AD or through **AD Connector**.

### AWS Control Tower

- Sets up and governs a secure multi-account **landing zone** based on best practices, on top of AWS Organizations, IAM Identity Center, CloudTrail and Config.
- Creates foundational OUs and shared accounts: **Log Archive** (central CloudTrail and Config logs) and **Audit** (security tooling, cross-account access). **Account Factory** provisions new accounts with standard settings (also Account Factory for Terraform, AFT).
- **Controls** (formerly called **guardrails**):
  - **Preventive**: implemented with **SCPs**, **RCPs** and **declarative policies** (for example disallow changes to CloudTrail, deny Regions). Status: enforced or not enabled.
  - **Detective**: implemented with **AWS Config rules** (for example detect unencrypted EBS volumes, public S3 buckets). Results on the dashboard; notifications can trigger remediation.
  - **Proactive**: **CloudFormation hooks** that check resources before provisioning.
  - Guidance levels: **mandatory**, **strongly recommended**, **elective**. Control Catalog holds 750+ managed controls.
- **Dashboard** shows compliance across accounts and **drift detection** flags changes made outside Control Tower.
- **Region deny** control restricts accounts to selected Regions.
- **Controls-dedicated experience** (November 2025): apply Control Tower managed controls to an existing Organizations setup without deploying a full landing zone.

## Decision tables

### Which control?

| Requirement | Use |
| --- | --- |
| Limit what principals in member accounts can do (even admins) | SCP |
| Limit who can access resources in member accounts (even external principals) | RCP |
| Enforce a service configuration baseline (IMDSv2 default, no public AMIs) | Declarative policy |
| Grant a specific user or role permissions | Identity-based IAM policy |
| Cap what a delegated admin's created roles can do | Permissions boundary |
| Allow another account or the whole org to use one resource | Resource-based policy (with `aws:PrincipalOrgID`) |
| Detect non-compliant resources | AWS Config rule / Control Tower detective control |
| Standardize tags | Tag policy (+ SCP `aws:RequestTag` to require tags) |
| Apply a best-practice multi-account setup fast | AWS Control Tower |

### Which directory option?

| Scenario | Answer |
| --- | --- |
| Users must remain only in on-premises AD; proxy authentication | AD Connector |
| Need AD in AWS for Windows workloads and a trust to on-premises AD | AWS Managed Microsoft AD |
| Small company, cheap basic directory, no on-premises AD | Simple AD |
| Already using Okta / Entra ID for workforce | IAM Identity Center with external IdP (SAML + SCIM) |
| No existing IdP, small team, want SSO to accounts | Identity Center directory |

### Role vs resource-based policy

| Need | Choose |
| --- | --- |
| Caller must keep its own permissions (read here, write there) | Resource-based policy |
| Service has no resource-based policies | Role in the target account |
| Allow every account in the org without listing IDs | Resource policy + `aws:PrincipalOrgID` |

## Architecture patterns

### Typical organization layout

```
Root (SCP: FullAWSAccess + deny leave org + deny disable CloudTrail/Config)
├── Security OU          ── Log Archive acct, Audit/Security tooling acct (delegated admin)
├── Infrastructure OU    ── Network (Transit Gateway, shared VPCs), Shared services
├── Workloads OU
│   ├── Prod OU  (SCP: deny Regions outside eu-west-1/eu-central-1)
│   └── Dev OU
├── Sandbox OU (SCP: deny expensive instance types, budget alerts)
└── Suspended OU (SCP: deny all)
Management account: billing, Organizations, Identity Center (or delegated), minimal workloads
```

### SCP evaluation example

```
Root:      FullAWSAccess
  OU A:    FullAWSAccess + Deny s3:*         → accounts below can never use S3
    Acct 1: FullAWSAccess + Deny ec2:*       → Acct 1: everything except S3 and EC2
  OU B:    (FullAWSAccess removed) Allow ec2:*  → accounts below: EC2 only, even if
    Acct 2: FullAWSAccess                         the account has FullAWSAccess
Management account: not affected by any SCP
```

### Workforce access with Identity Center

```
Okta / Entra ID ──SAML 2.0 + SCIM──► IAM Identity Center (org instance, delegated admin)
                                           │ group "DBAdmins" + permission set "DBAdmin"
                                           ├─► Dev account  (role AWSReservedSSO_DBAdmin)
                                           └─► Prod account (role AWSReservedSSO_DBAdmin)
Users sign in at the AWS access portal; temporary credentials only.
```

### On-premises AD to AWS

```
On-prem AD ◄──VPN/DX──► AD Connector (proxy)  ──► Identity Center / WorkSpaces / console
On-prem AD ◄──two-way trust──► AWS Managed Microsoft AD ──► EC2 domain join, RDS SQL Server, FSx
```

## Recent changes

> Exam lag: changes from 2026 on (raised SCP quotas, Identity Center multi-Region replication) may not be reflected in exam items yet. No answer key in this module depends on them; know both the old values (5 SCPs per entity, 5,120 characters) and the new ones.

- **SCPs support the full IAM policy language** (September 2025): conditions and resource ARNs in Allow statements, NotResource, NotAction with Allow. Slides describe the older restricted syntax.
- **SCP quotas raised** (2026): up to 10 SCPs per root, OU or account (was 5) and 10,240 characters per policy (was 5,120).
- **Resource control policies** (November 2024) and **declarative policies** (December 2024) added to Organizations; Security Hub and chat applications policies added later.
- **Centralized root access management** for member accounts (November 2024).
- **Tag policies can require tags in IaC deployments** (CloudFormation, Terraform, Pulumi) since November 2025.
- **Control Tower "guardrails" are now called "controls"**, with a third type, **proactive** controls (CloudFormation hooks); preventive controls can use SCPs, RCPs and declarative policies. **Controls-dedicated experience** (November 2025) works without a full landing zone.
- **IAM Identity Center multi-Region replication** (February 2026 for external IdP, July 2026 for the Identity Center directory).
- **AWS Managed Microsoft AD Hybrid Edition** (August 2025) extends an existing self-managed domain into AWS.
- IAM Identity Center is the successor to **AWS Single Sign-On**; Microsoft Entra ID was formerly Azure AD.

## Exam traps

- SCPs **never grant** permissions; the identity still needs an IAM policy.
- SCPs **don't apply to the management account**. Don't run workloads there.
- SCPs don't restrict **service-linked roles** or principals **outside** the organization.
- An allowlist SCP must allow the service **at every level** from the root down.
- Permissions boundaries apply to **users and roles, not groups**.
- Assuming a role **drops** your original permissions; resource-based policies don't.
- `s3:ListBucket` on the bucket ARN vs object actions on `bucket/*`.
- `aws:PrincipalOrgID` belongs in **resource-based** policies; it is simpler than listing accounts and covers new accounts automatically.
- AD Connector **does not cache** and doesn't store users; if the VPN/DX link is down, sign-in fails. Simple AD **cannot trust** on-premises AD.
- Control Tower **detective** = Config; **preventive** = SCP/RCP/declarative policies; **proactive** = CloudFormation hooks.
- Tag policies standardize tags; to **require** a tag on every creation path (console, CLI, SDK) you add an SCP condition on `aws:RequestTag`. Tag policy "required tags" checks cover IaC deployments only.
- Identity Center **permission sets** become **IAM roles** in each assigned account, not IAM users.

## Key takeaways

- Organizations = management account + member accounts in OUs; consolidated billing shares volume discounts, RIs and Savings Plans.
- SCP = maximum permissions for principals in member accounts; deny wins; management account exempt.
- RCP = maximum permissions on resources; data perimeter for S3, KMS, STS, SQS, Secrets Manager and more.
- Declarative policies enforce service configuration baselines (EC2/VPC).
- Tag policies standardize tag keys and values; report and can prevent non-compliant tagging.
- `aws:PrincipalOrgID` in resource policies = "anyone in my organization".
- Permissions boundary = cap for users/roles; key to safe delegation.
- Evaluation: explicit deny → SCP/RCP → resource policy → boundary → session policy → identity policy.
- IAM Identity Center = workforce SSO to all accounts and SAML apps; permission sets → roles; ABAC with attributes.
- Identity sources: built-in directory, AD (Managed AD / AD Connector), external SAML IdP with SCIM.
- AWS Managed Microsoft AD = real AD in AWS + trusts; AD Connector = proxy to on-prem; Simple AD = cheap, standalone.
- Control Tower = landing zone + Account Factory + controls (preventive, detective, proactive) + dashboard.

## Further reading

- https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html
- https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html
- https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html
- https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html
- https://docs.aws.amazon.com/organizations/latest/userguide/orgs_reference_limits.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html
- https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html
- https://docs.aws.amazon.com/directoryservice/latest/admin-guide/what_is.html
- https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html
- https://docs.aws.amazon.com/controltower/latest/controlreference/controls.html
