# Answers: AWS Identity and Access Management (IAM)

SAA-C03 · Module 02 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** The root user has unrestricted access and cannot be limited by IAM policies. Best practice is to do daily work with a separate administrative identity (IAM Identity Center user or IAM user), protect the root user with MFA, and use it only for root-only tasks.

**Why not the others:**
- A: Frequent password changes do not fix the risk of using an all-powerful identity every day.
- B: Root access keys are the riskiest credential in an account; AWS recommends having none.
- D: The root user cannot be deleted; it is needed for some account tasks.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html

---

### Q2
**Answer:** A, D

**Why A, D:** AWS recommends MFA on the root user and no root access keys. (AWS now also enforces root MFA for console sign-in, which reinforces A.)

**Why not the others:**
- B: Pipelines should use roles; root keys give unrestricted, long-lived access.
- C: The IAM account password policy applies to IAM users, not the root user.
- E: Root credentials should not be shared for routine operations; each person needs their own identity.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html

---

### Q3
**Answer:** B

**Why B:** Groups let you attach permissions once and manage access by membership. New developers just join the group.

**Why not the others:**
- A: Duplicate inline policies are hard to keep consistent and update.
- C: Shared users remove individual accountability; CloudTrail cannot tell who did what.
- D: Root credentials must never be used for daily work or shared.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups.html

---

### Q4
**Answer:** D

**Why D:** IAM groups contain only users; they cannot contain other groups. The shared permissions must be attached to each group, or users added directly to Engineering (users can be in several groups).

**Why not the others:**
- A: Nesting groups is not supported.
- B: Roles cannot be group members either.
- C: There is no account-wide attachment point for an identity policy in IAM (organization-wide guardrails are SCPs, and they do not grant permissions).

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups.html

---

### Q5
**Answer:** A

**Why A:** A user's effective identity permissions are the union of the policies attached directly and through every group the user belongs to (subject to any explicit deny).

**Why not the others:**
- B: Order of joining groups is irrelevant.
- C: Policy size has no effect on evaluation.
- D: Multiple group membership is normal; allows simply add up.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html

---

### Q6
**Answer:** C

**Why C:** In IAM evaluation an explicit Deny in any applicable policy overrides every Allow, so the delete fails even though the group allows `s3:*`.

**Why not the others:**
- A: The allow is overridden by the explicit deny.
- B: There is no priority between group and inline policies; all are evaluated together.
- D: Attachment order does not matter.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html

---

### Q7
**Answer:** B

**Why B:** All requests are implicitly denied unless a policy explicitly allows them. A user with no policies can sign in but cannot do anything.

**Why not the others:**
- A: New users receive no permissions by default.
- C: S3 buckets are private by default, and Block Public Access is on for new buckets.
- D: No explicit deny is needed; the absence of an allow is enough to deny.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html

---

### Q8
**Answer:** D

**Why D:** Resource-based policies such as bucket policies must say who the statement applies to, so they need a Principal. Identity-based policies apply to the identity they are attached to and do not use Principal.

**Why not the others:**
- A: Effect is required in both policy types.
- B: Action (or NotAction) is used in both.
- C: Condition is optional in both.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html

---

### Q9
**Answer:** A

**Why A:** The global condition key `aws:MultiFactorAuthPresent` is true when the request was made with credentials from an MFA-authenticated session. Adding it to the statement that allows `ec2:TerminateInstances` restricts only that action.

**Why not the others:**
- B: Principal is not used in identity policies, and MFA devices are not principals.
- C: Denying all EC2 actions without MFA breaks the requirement that other actions keep working.
- D: Instance tags say nothing about how the caller authenticated.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-multifactorauthpresent

---

### Q10
**Answer:** C

**Why C:** The IAM account password policy sets minimum length, character type requirements, expiration and password reuse prevention for all IAM users.

**Why not the others:**
- A: Config can report on the policy but does not reset user passwords.
- B: Identity policies control API permissions, not password complexity.
- D: MFA adds a factor but does not replace the compliance rules for passwords.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_account-policy.html

---

### Q11
**Answer:** B, E

**Why B, E:** FIDO2 security keys and built-in (platform) authenticators use public-key cryptography bound to the sign-in site, so a phishing page cannot capture a reusable code. IAM Identity Center has supported both security keys and built-in authenticators through WebAuthn since 2020. IAM users also gained passkey support in June 2024, so the answer is the same before and after that change.

**Why not the others:**
- A: A TOTP code typed into a fake page can be relayed by an attacker in real time.
- C: Hardware TOTP tokens also produce typed codes that can be phished.
- D: SMS codes can be phished or intercepted, and AWS does not offer SMS MFA for IAM users or IAM Identity Center.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-mfa.html

---

### Q12
**Answer:** D

**Why D:** Virtual authenticator apps are free to install and run on the smartphones users already have, making them the lowest-cost MFA option.

**Why not the others:**
- A: Hardware tokens must be bought and shipped per user.
- B: Security keys are stronger but cost money per user.
- C: SMS MFA is not supported for IAM users.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_virtual.html

---

### Q13
**Answer:** A

**Why A:** A hardware TOTP token is a standalone device that shows a code; it needs no USB port and no phone, which matches both constraints.

**Why not the others:**
- B: A USB security key cannot be used with disabled USB ports (and NFC is not mentioned as available).
- C: Phones are not allowed in the facility.
- D: The passkey depends on the operator's personal phone, which is not allowed.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_physical.html

---

### Q14
**Answer:** C

**Why C:** IAM Identity Center gives users a single sign-in for many accounts and the CLI gets short-lived credentials through `aws sso login`, so nothing long-lived stays on the laptop.

**Why not the others:**
- A: It works but leaves long-term keys on every laptop, which the team wants to avoid.
- B: Shared credentials remove accountability and are still long-lived.
- D: Root access keys should never exist, let alone be used by developers.

**Ref:** https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html

---

### Q15
**Answer:** B

**Why B:** An IAM role attached through an instance profile gives the application temporary credentials that the SDK fetches from instance metadata and that rotate automatically. No secrets are stored on the instance.

**Why not the others:**
- A: Keys in configuration files can leak and must be rotated manually.
- C: Public write access is a serious security risk; an obscure name is not access control.
- D: User data is readable from the instance metadata and console; keys there are exposed.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html

---

### Q16
**Answer:** D

**Why D:** Every Lambda function runs with an execution role. Lambda assumes it and gives the function temporary credentials, so adding DynamoDB permissions to that role is the secure method.

**Why not the others:**
- A: Long-term keys in environment variables are unnecessary and can leak.
- B: Allowing all principals on the table is far too broad (and DynamoDB resource policies are meant to name specific principals).
- C: Groups hold users only; a function cannot be a group member.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html

---

### Q17
**Answer:** A, C

**Why A, C:** The exposed key must be made unusable right away (deactivate, then delete, replace if needed). CloudTrail then shows whether anyone used the key, so the team can find and undo any unauthorized changes.

**Why not the others:**
- B: The console password is a different credential; the key stays valid and exploitable.
- D: Git history and forks may keep the key, and automated scanners find exposed keys within minutes.
- E: Versioning does not stop an attacker using the key.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html

---

### Q18
**Answer:** B

**Why B:** An IAM user can have two access keys. Creating the new key first, switching the app, and deactivating before deleting the old one allows rotation with no downtime and a quick rollback.

**Why not the others:**
- A: Deleting first breaks the application until it is updated.
- C: Password changes do not affect access keys.
- D: Access keys do not have an AWS-managed validity period to extend.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id-credentials-access-keys-update.html

---

### Q19
**Answer:** C

**Why C:** The credential report is an account-level CSV of all IAM users and the status of their credentials: password, MFA, access keys (rotation and last used dates).

**Why not the others:**
- A: Access advisor shows services last accessed by an identity, not credential status for all users.
- B: Trusted Advisor checks some security items (for example root MFA) but does not produce this per-user credential detail.
- D: Access Analyzer finds external and unused access, not password and key age for every user.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html

---

### Q20
**Answer:** A

**Why A:** Last accessed information (access advisor) lists the services an identity is allowed to use and when each was last accessed, which identifies permissions to remove.

**Why not the others:**
- B: The credential report covers credentials, not service usage.
- C: The password policy only controls password rules.
- D: SCPs set guardrails; they do not report usage.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html

---

### Q21
**Answer:** D

**Why D:** IAM Access Analyzer uses automated reasoning on resource policies to report resources (S3 buckets, KMS keys, IAM role trust policies and more) that are shared with principals outside the zone of trust.

**Why not the others:**
- A: The credential report lists user credentials, not resource sharing.
- B: Access advisor shows service usage by identities.
- C: Inspector scans workloads for software vulnerabilities and network exposure, not IAM policy sharing.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html

---

### Q22
**Answer:** B

**Why B:** A cross-account role in account A trusts account B. Auditors (allowed `sts:AssumeRole` by account B) get temporary read-only credentials, and the role can be deleted after the audit.

**Why not the others:**
- A: Sharing root credentials gives unrestricted access and is never acceptable.
- C: A group cannot contain users from another account.
- D: Copying production data increases exposure and does not audit the real environment.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.html

---

### Q23
**Answer:** C

**Why C:** An external ID that is unique per customer, required in the role trust policy, ensures the vendor only assumes this role when acting for this customer, which prevents the confused deputy problem.

**Why not the others:**
- A: Long-term keys handed to a third party are hard to rotate and audit.
- B: A source IP condition does not tell which of the vendor's customers the request is for, since all requests come from the vendor.
- D: Allowing every principal would expose the data to anyone.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/confused-deputy.html

---

### Q24
**Answer:** A

**Why A:** STS returns temporary credentials (access key ID, secret access key and session token) that expire after the requested duration.

**Why not the others:**
- B: Roles never have long-term access keys.
- C: Roles have no password.
- D: The caller acts with the role's permissions through the credentials; policies are not copied.

**Ref:** https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html

---

### Q25
**Answer:** D

**Why D:** Role sessions default to one hour. A role's maximum session duration can be set from 1 to 12 hours, and the CLI can request up to that value with `--duration-seconds`.

**Why not the others:**
- A: It works, but adds long-term credentials, which is less secure than a longer role session.
- B: Role chaining limits the session to one hour, so it cannot extend it.
- C: More permissions do not change session length.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_update-role-settings.html

---

### Q26
**Answer:** B

**Why B:** IAM Identity Center connects to Active Directory (through AWS Managed Microsoft AD or AD Connector, or an external IdP) and maps AD groups to permission sets in each account. Users get temporary credentials for console and CLI, and no IAM users are needed.

**Why not the others:**
- A: Creating and syncing 4,000 users in 25 accounts is large overhead and creates long-term credentials.
- C: Shared credentials remove accountability and are insecure.
- D: Root access for employees is never acceptable.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html

---

### Q27
**Answer:** A

**Why A:** Least privilege means only the actions needed (reading and, if required, listing) on only the resource needed (the one bucket).

**Why not the others:**
- B: Full access to all buckets includes writes and deletes.
- C: `s3:*` includes delete and write actions.
- D: `*` grants reads on every bucket the account owns.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#grant-least-privilege

---

### Q28
**Answer:** D

**Why D:** A customer managed policy is a standalone policy attached to many identities. Editing it updates every attachment, and it keeps up to five versions, so a bad change can be rolled back by setting an earlier default version.

**Why not the others:**
- A: Forty inline copies must be edited one by one and have no versioning.
- B: PowerUserAccess is broad, not least privilege.
- C: Resource policies on every resource are scattered and do not attach to roles.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html

---

### Q29
**Answer:** C

**Why C:** An inline policy exists only inside one identity. It cannot be attached elsewhere by mistake, and it is deleted with the role, which suits a strict one-to-one relationship.

**Why not the others:**
- A: AWS managed policies are shared by many accounts and cannot hold custom break-glass permissions.
- B: A shared managed policy can be attached to other identities, the risk to avoid.
- D: SCPs set limits on accounts; they do not grant permissions to a role.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#inline-policies

---

### Q30
**Answer:** A

**Why A:** A permissions boundary sets the maximum permissions an identity can have. Requiring the boundary (with a condition on `iam:PermissionsBoundary`) for any role developers create means even AdministratorAccess cannot exceed it.

**Why not the others:**
- B: Denying role creation stops the developers from doing the task they need.
- C: Password and MFA rules do not limit role permissions.
- D: Monthly reviews detect problems after the fact; they do not prevent them.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html

---

### Q31
**Answer:** B

**Why B:** To give a role to an AWS service (here, an EC2 instance), the user must have `iam:PassRole` for that role. This stops users from granting an instance more power than they have.

**Why not the others:**
- A: The user does not assume the role; EC2 does.
- C: The role already exists.
- D: Elastic IP association is unrelated to the role.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html

---

### Q32
**Answer:** D

**Why D:** Each person needs their own identity so CloudTrail records who did what. IAM Identity Center or individual IAM users give accountability and per-person MFA.

**Why not the others:**
- A: Rotation does not fix shared use; the outage still cannot be traced to a person.
- B: A shared MFA device keeps the same shared identity problem.
- C: S3 access logs do not record EC2 or other service changes, and still show only `ops`.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html

---

### Q33
**Answer:** B, E

**Why B, E:** Cross-account access needs both sides to allow it. The bucket policy in account A grants account B (or a specific principal in it) access, and account B must give its own identities permission through an IAM policy.

**Why not the others:**
- A: Groups cannot contain users from another account.
- C: Extra IAM users in account A defeat the goal and add credentials to manage.
- D: Replication copies data; it is not needed to grant read access and adds cost.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access-example2.html

---

### Q34
**Answer:** C

**Why C:** CloudShell is a browser-based shell in the console with the AWS CLI preinstalled. It uses the signed-in user's credentials, so nothing needs to be installed or stored.

**Why not the others:**
- A: Creating keys and using a public computer risks credential theft.
- B: Using someone else's credentials breaks accountability.
- D: Storing personal keys on an instance is insecure and slow to set up.

**Ref:** https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html

---

### Q35
**Answer:** A

**Why A:** AWS SDKs search a default credential chain (environment variables, shared files, then container or instance metadata). On EC2 with an instance profile, they get temporary credentials from IMDS and refresh them before expiry.

**Why not the others:**
- B: Root keys should never be on an instance, and the SDK does not look for them specially.
- C: SDKs are for non-interactive programmatic access.
- D: Roles exist precisely so code does not need embedded keys.

**Ref:** https://docs.aws.amazon.com/sdkref/latest/guide/standardized-credentials.html

---

### Q36
**Answer:** D

**Why D:** An instance role gives scoped, automatically rotated temporary credentials. The personal keys must be removed and deactivated because they are already exposed on the servers.

**Why not the others:**
- A: Encrypted files still hold long-term personal keys that scripts must decrypt.
- B: Shared keys are still long-term and remove accountability.
- C: Environment variables are just another place to store the same keys.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html

---

### Q37
**Answer:** B, C, E

**Why B, C, E:** MFA for humans, least privilege refined over time, and roles with temporary credentials for workloads are core AWS IAM best practices.

**Why not the others:**
- A: Billing can be delegated to IAM identities; the root user should be used only for root-only tasks.
- D: Keys in source code leak easily and are a common cause of compromise.
- F: Shared administrator users remove accountability.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html

---

### Q38
**Answer:** B

**Why B:** The wildcard matches any EC2 action that starts with `Describe` (DescribeInstances, DescribeVolumes and so on), which together give read-only views of EC2.

**Why not the others:**
- A: That would be `ec2:*`.
- C: The wildcard includes all Describe actions, not just one.
- D: The `ec2:` service prefix limits it to EC2.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_action.html

---

### Q39
**Answer:** C

**Why C:** Policy variables are replaced at request time with values from the request context. `arn:aws:s3:::bucket/home/${aws:username}/*` gives each user only their own prefix with one shared policy.

**Why not the others:**
- A: It works but creates one policy per user to maintain.
- B: A bucket per user is heavy to manage and bucket quotas apply.
- D: Identity-based policies do not use a Principal element.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_variables.html

---

### Q40
**Answer:** A

**Why A:** The `aws:RequestedRegion` condition key holds the Region a request is sent to. A Deny with `StringNotEquals` on the two Regions, using `NotAction` to exclude global services such as IAM, enforces the rule within a single account.

**Why not the others:**
- B: Deleting default VPCs does not stop resource creation in those Regions.
- C: IAM users are global; creating one per Region restricts nothing.
- D: The password policy controls passwords, not Regions.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-requested-region.html

---

### Q41
**Answer:** D

**Why D:** Long-term access keys alone are not MFA-authenticated. `GetSessionToken` with the MFA serial and code returns temporary credentials whose context includes MFA, satisfying the condition.

**Why not the others:**
- A: Adding an `mfa_serial` alone does not change requests signed directly with long-term keys (it is used when assuming a role through a profile).
- B: Console sessions and CLI keys are separate; signing in to the console does not affect CLI calls.
- C: Removing the control lowers security instead of meeting it.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_configure-api-require.html

---

### Q42
**Answer:** B

**Why B:** SCPs apply to every principal in a member account, including its root user (they never apply to the management account). A deny-all statement with a condition such as aws:PrincipalArn matching arn:aws:iam::*:root blocks root actions in every member account under the OU. This has been the standard control for years. Since November 2024, centralized root access management can also delete member account root credentials and run root-only tasks through short-lived sessions; it complements the SCP but does not change this answer.

**Why not the others:**
- A: The password policy does not apply to the root user and is set per account.
- C: Admin IAM users do not restrict what the root user can do.
- D: Access advisor reports usage; it does not block actions.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples_general.html

---

### Q43
**Answer:** C

**Why C:** An instance profile is the container that holds one IAM role and attaches it to an EC2 instance. The console creates it automatically when you create a role for EC2.

**Why not the others:**
- A: Key pairs are for SSH login, not AWS API permissions.
- B: Security groups control network traffic.
- D: Elastic IPs are static public addresses.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html

---

### Q44
**Answer:** A

**Why A:** Assuming a role across accounts needs permission on both sides: the caller's policy must allow `sts:AssumeRole`, and the role's trust policy must trust the caller's account or principal. The caller side is in place, so the trust policy is the likely gap.

**Why not the others:**
- B: PassRole is for handing a role to a service, not for assuming it yourself.
- C: A role with no permissions can still be assumed; later API calls would fail instead.
- D: IAM and STS roles are not limited to a Region.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html

---

### Q45
**Answer:** D

**Why D:** The secret access key is only shown (or downloadable) when the key is created. If it is lost, create a new key and remove the old one.

**Why not the others:**
- A: The console cannot show the secret again.
- B: AWS does not store a retrievable copy for support to share.
- C: Requests must be signed with the secret; the ID alone is not enough.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html

---

### Q46
**Answer:** C

**Why C:** AWS managed job function policies are written and maintained by AWS. `SecurityAudit` and `ViewOnlyAccess` give read access to configuration and are updated as services add actions.

**Why not the others:**
- A: Full admin access is far more than auditors need.
- B: A hand-written list takes effort and goes stale as new actions appear.
- D: Allow-all with denies is error prone and inline policies per user are hard to manage.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_job-functions.html

---

### Q47
**Answer:** B

**Why B:** Service-linked roles are created by (or for) a service, have permissions the service defines, and can only be assumed by that service. Elastic Load Balancing creates this one when you first use it.

**Why not the others:**
- A: The `AWSServiceRoleFor...` naming marks it as service-linked, not malicious.
- C: Support access uses a different role that you create (for example with `AWSSupportAccess`).
- D: The root user is not a role.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/using-service-linked-roles.html

---

### Q48
**Answer:** D

**Why D:** IAM Access Analyzer policy generation reviews CloudTrail logs for a role over a chosen period and produces a policy listing the actions actually used, which you can refine and attach.

**Why not the others:**
- A: The credential report covers user credentials, not actions called by a role.
- B: Trial and error causes outages and takes far more effort.
- C: ReadOnlyAccess may block needed writes and still allows far more reads than needed.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html

---

### Q49
**Answer:** C

**Why C:** Policies are evaluated together and an explicit Deny anywhere wins. HTTP requests have `aws:SecureTransport` false, so the bucket policy's deny applies.

**Why not the others:**
- A: The allow is overridden by the explicit deny.
- B: Bucket policies apply to same-account principals as well.
- D: S3 does not redirect API requests to HTTPS; it rejects them under this policy.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html

---

### Q50
**Answer:** B, D

**Why B, D:** A role has a trust policy that names who can assume it, and it can be assumed by services, IAM principals in the same or other accounts, and federated users.

**Why not the others:**
- A: Roles have no password or long-term credentials.
- C: Groups contain users only.
- E: Role credentials are temporary and expire (15 minutes to 12 hours, depending on settings).

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html

---
