# AWS Identity and Access Management (IAM)

SAA-C03, Module 02

## Exam relevance

- **Task 1.1 Design secure access to AWS resources** is the largest single task on the exam, and IAM is
  its foundation. Expect questions on: protecting the root user, least privilege, roles instead of
  long-term keys, cross-account access, federation, MFA, and choosing the right policy type.
- Typical stems: "an application on EC2 needs to read S3 - MOST secure way", "auditors in another
  account need read-only access", "access keys were committed to a public repository", "find unused
  permissions", "list every user without MFA".
- IAM is **global**: users, groups, roles and policies apply in every Region (Module 01).

## Core concepts

### Principals and identities

| Identity | What it is | Credentials |
|----------|-----------|-------------|
| Root user | Created with the account; unrestricted access; cannot be limited by IAM policies | Email + password (+ MFA), optional access keys (should not exist) |
| IAM user | A person or (legacy) workload in one account | Console password and/or up to 2 access keys, MFA devices |
| IAM group | A collection of users; used only to attach permissions | None, a group cannot sign in |
| IAM role | Identity with permissions that is *assumed* by a trusted principal | Temporary credentials from AWS STS |
| Federated user | Identity from an external IdP (SAML 2.0 / OIDC) or IAM Identity Center | Temporary credentials |

- **Root user**: use only for the few tasks that require it (for example changing account settings like
  the root email, closing the account, some billing and support-plan changes, restoring a locked-out
  IAM policy). Protect with MFA, do not create root access keys, and do not use it day to day.
- **Groups** contain users only. **Groups cannot contain other groups.** A user can belong to several
  groups (up to 10) or to none. Permissions from all of a user's groups and direct policies add up.
- Favour **temporary credentials** (roles, IAM Identity Center, federation) over IAM users with
  long-term keys. AWS now recommends IAM Identity Center (formerly AWS Single Sign-On) for human
  workforce access.

### Policies

JSON documents. Structure:

```json
{
  "Version": "2012-10-17",
  "Id": "optional-id",
  "Statement": [
    {
      "Sid": "AllowReadReports",
      "Effect": "Allow",
      "Principal": {"AWS": "arn:aws:iam::111122223333:root"},
      "Action": ["s3:GetObject"],
      "Resource": "arn:aws:s3:::reports-bucket/*",
      "Condition": {"Bool": {"aws:MultiFactorAuthPresent": "true"}}
    }
  ]
}
```

- **Effect** (Allow/Deny), **Action**, **Resource** and optional **Condition**, **Sid**.
- **Principal** appears only in **resource-based policies** (S3 bucket policy, role trust policy, SQS
  queue policy, KMS key policy). Identity-based policies have no Principal, because they apply to the
  identity they are attached to.
- Wildcards: `"ec2:Describe*"` matches every Describe action. Policy variables such as
  `${aws:username}` let one policy give each user their own S3 prefix.
- Useful condition keys: `aws:MultiFactorAuthPresent`, `aws:SourceIp`, `aws:RequestedRegion`,
  `aws:PrincipalOrgID`, `aws:SecureTransport`, tag keys (`aws:ResourceTag/...`, `aws:PrincipalTag/...`).

**Policy types**

| Type | Notes | Use when |
|------|-------|----------|
| AWS managed | Written and updated by AWS (e.g. `ReadOnlyAccess`, `AdministratorAccess`, job-function policies) | Quick start, common job roles |
| Customer managed | You write it; reusable; versioned (up to 5 versions, roll back) | Reuse across many identities with least privilege |
| Inline | Embedded in one user/group/role; deleted with it | Strict 1:1 relationship |
| Resource-based | Attached to the resource; has a Principal | Cross-account access without assuming a role (S3, SQS, KMS, Lambda) |
| Permissions boundary | Managed policy that caps the max permissions of a user/role | Let developers create roles safely |
| SCP / RCP (Organizations) | Cap permissions for accounts in an organization | Org-wide guardrails (covered in Module 23) |

**Evaluation logic (single account)**
1. By default everything is **implicitly denied**.
2. An **explicit Deny** in any applicable policy always wins.
3. Otherwise an **Allow** in an identity-based or resource-based policy grants access (within any
   boundary/SCP limits).
4. **Cross-account**: the caller's account must allow it (identity policy) **and** the resource's
   account must allow it (resource policy or role trust).

### Password policy
Account-wide settings for IAM user passwords: minimum length, require uppercase / lowercase / numbers /
symbols, allow users to change their own password, password expiration, prevent reuse (last N
passwords), require admin reset after expiry. It does not apply to the root user.

### MFA
MFA = something you know (password) + something you have (device). Options in AWS:

| Device | Notes |
|--------|-------|
| Virtual authenticator app (TOTP) | Phone apps such as Google Authenticator, Microsoft Authenticator, Authy. Cheapest and most common. |
| Passkeys and FIDO2 security keys | Phishing-resistant. Hardware keys such as YubiKey (USB/NFC) or synced passkeys / platform authenticators (Touch ID, Windows Hello, password managers). |
| Hardware TOTP token | Key-fob or display card that shows a 6-digit code (sold by Thales). Has its own versions for AWS GovCloud (US). |

- Up to **8 MFA devices** of any mix per root user or IAM user.
- SMS MFA is no longer supported for IAM.
- Policies can require MFA with the `aws:MultiFactorAuthPresent` condition. For the CLI, the user calls
  `sts get-session-token` with the MFA code to get temporary credentials that satisfy it.

### How users access AWS
1. **Management Console**: password + MFA.
2. **AWS CLI**: open-source command line tool that calls the AWS APIs. Needs credentials: temporary ones
   from `aws sso login` (IAM Identity Center) or a role, or (less preferred) an IAM user's access keys
   via `aws configure`.
3. **AWS SDKs**: language libraries (Python boto3, Java, JavaScript, Go, .NET...) embedded in
   applications. The CLI itself is built on the Python SDK.
4. **AWS CloudShell**: browser-based shell in the console, preloaded with the CLI and using the
   console user's credentials; no keys stored on a laptop.

**Access keys** = access key ID (like a username, e.g. starts with `AKIA`) + secret access key (like a
password, shown only once at creation; cannot be retrieved later). Max **2 access keys per IAM user**,
which allows rotation without downtime: create the second key, update apps, deactivate the old key,
then delete it. Never share keys or commit them to code. Temporary keys from STS start with `ASIA` and
include a session token.

### IAM roles and AWS STS
- A role has a **trust policy** (who can assume it: a service, an account, a federated identity) and
  **permissions policies** (what it can do).
- **AWS STS** issues temporary credentials: `AssumeRole`, `AssumeRoleWithSAML`,
  `AssumeRoleWithWebIdentity`, `GetSessionToken`, `GetFederationToken`.
- Role session duration: default 1 hour, configurable 15 minutes up to the role's maximum (1-12 hours).
  Role chaining (a role assuming another role) is capped at 1 hour.
- **Service roles**: EC2 (via an **instance profile**; the SDK picks the credentials up from instance
  metadata and they rotate automatically), Lambda execution role, ECS task role, CloudFormation service
  role, and so on. **Service-linked roles** are predefined by a service and only that service can assume
  them.
- To hand a role to a service, the user needs **`iam:PassRole`** on that role.
- **Cross-account**: create a role in the target account trusting the source account; users in the
  source account need `sts:AssumeRole`. For a third party, add an **external ID** condition to prevent
  the confused-deputy problem.

### IAM security tools

| Tool | Scope | Answers the question |
|------|-------|---------------------|
| IAM credential report | Account-level CSV | Which users have passwords, MFA, access keys; when keys were last rotated/used |
| IAM access advisor (last accessed) | Per user, group, role or policy | Which services were used and when, so unused permissions can be removed |
| IAM Access Analyzer | Account or organization | Which resources are shared outside the zone of trust; unused access; policy validation and policy generation from CloudTrail |
| AWS CloudTrail | Account / org | Who called which API, when, from where (audit trail) |

### Best practices (exam versions)
- Lock away the root user: MFA, no access keys, use only for root-only tasks.
- One identity per person; never share credentials. Prefer IAM Identity Center / federation.
- Use groups (or permission sets) to assign permissions; grant least privilege.
- Use roles for workloads (EC2, Lambda, ECS); never store access keys on instances or in code.
- Strong password policy and MFA for every human.
- Review with credential reports, access advisor and Access Analyzer; remove unused users, keys,
  permissions.

## Decision tables

| Scenario says | Pick |
|---------------|------|
| App on EC2 needs to call S3/DynamoDB | IAM role attached via instance profile |
| Lambda function needs to call another service | Lambda execution role |
| Same permissions for many people | IAM group (or Identity Center permission set) |
| Workforce already in Active Directory / Okta, many accounts | IAM Identity Center with an external IdP (or SAML 2.0 federation) |
| Users in account B need access in account A | Role in A trusting B, users assume it |
| Third-party vendor needs access to your account | Cross-account role with external ID |
| Another account should read one bucket, no role switching | Bucket policy naming that account + IAM allow in that account |
| List all users and their MFA/key status | Credential report |
| Remove permissions a user/role never uses | Access advisor (last accessed) or Access Analyzer unused access |
| Find resources shared publicly or with other accounts | IAM Access Analyzer |
| Developers may create roles but never exceed X | Permissions boundary |
| Allow a sensitive action only with MFA | Condition `aws:MultiFactorAuthPresent` |
| Restrict actions to certain Regions in one account | Deny with `aws:RequestedRegion` condition |
| Each user gets their own S3 folder from one policy | Policy variable `${aws:username}` |
| Run CLI without keys on a laptop | CloudShell or `aws sso login` |
| Phishing-resistant MFA | Passkey / FIDO2 security key |

## Architecture patterns

```
Cross-account access
 Account B (users/roles)                        Account A (resources)
 +----------------------+    sts:AssumeRole    +---------------------------+
 | Auditor role/user    | -------------------> | Role "AuditReadOnly"      |
 | policy: sts:AssumeRole on A's role   |      | trust: account B          |
 +----------------------+  temp credentials <--| permissions: ReadOnly     |
                                               +---------------------------+

EC2 workload
 EC2 instance --(instance profile)--> IAM role --> S3 / DynamoDB
   SDK fetches rotating temp creds from instance metadata (IMDS)
```

## Recent changes

- **AWS Single Sign-On is now IAM Identity Center** (renamed 2022); it is the recommended way to give
  people access to multiple accounts.
- **Passkeys as MFA (2024)**: synced passkeys and FIDO2 security keys for root and IAM users.
  **Up to 8 MFA devices** per user (2022).
- **Root MFA enforcement (2024-2025)**: AWS now requires MFA for root user console sign-in across account
  types, with a grace period to register. The exam answer "enable MFA on the root user" holds either way.
- **Centralized root access management (Nov 2024)**: in AWS Organizations, the management account can
  remove root credentials from member accounts and run privileged root tasks centrally.
- **Access-denied messages (Jan 2026)** now include the ARN of the denying policy (same account/org),
  which speeds troubleshooting.
- **Higher IAM quotas (May 2026)**: maximum roles and customer managed policies per account rose to
  10,000, managed policies per role to 25 (default still 20), role trust policy length to 8,192
  characters, OIDC providers to 700. *Exam lag:* no question in this bank depends on these numbers.
- **Role creation inside service workflows (Mar 2026), IAM role manager and Identity Center account
  access manager (Aug 2026), outbound identity federation / trusted identity propagation to IAM
  federation and Roles Anywhere (Nov 2026)**: these simplify setup but do not change the core model of
  roles + trust policies + temporary credentials. *Exam lag:* answers here do not rely on them.

## Exam traps

- **Groups cannot be nested**, and a group is not a principal you can put in a trust or bucket policy.
- **Explicit deny wins** over any allow, wherever it appears.
- **Principal** belongs in resource-based policies, not in identity-based ones.
- **Instance profile** is the container that attaches a role to EC2; "attach access keys to the
  instance" is always wrong.
- **Credential report vs access advisor**: report = all users, credentials status; advisor = services
  used by one identity.
- **Access Analyzer** finds external sharing; it is not the same as access advisor.
- **Secret access key cannot be recovered**: create a new key.
- **Cross-account needs both sides** to allow (trust policy + caller permission, or resource policy +
  caller permission).
- **iam:PassRole** errors when launching EC2 with a role, even though `ec2:RunInstances` is allowed.
- **Password policy does not apply to root**; root is protected with MFA.
- Using the root user for anything routine is always the wrong answer.

## Key takeaways

- IAM is global and free; it controls who can do what to which resource under which conditions.
- Root: MFA, no access keys, root-only tasks only.
- Users go in groups; groups hold policies; groups cannot hold groups.
- Default deny -> explicit allow -> explicit deny overrides everything.
- Identity-based policies have no Principal; resource-based policies do.
- Prefer customer managed policies for reuse; inline only for strict 1:1.
- Roles + STS = temporary credentials; use them for EC2, Lambda, cross-account and federation.
- Third-party access = cross-account role + external ID.
- Max 2 access keys per user for zero-downtime rotation; secret shown once.
- MFA options: authenticator app, passkey/FIDO2 key, hardware TOTP token; up to 8 per user.
- Credential report (account-wide credentials) vs access advisor (last accessed services).
- Access Analyzer finds external access and unused permissions and can generate least-privilege policies.
- Permissions boundaries cap what delegated admins can grant.
- CloudShell gives a CLI in the browser without local keys.
- Leaked keys: deactivate/delete, rotate, check CloudTrail for misuse.

## Further reading

- https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html
- https://docs.aws.amazon.com/STS/latest/APIReference/welcome.html
- https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html
