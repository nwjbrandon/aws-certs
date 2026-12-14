# Answers: Advanced Identity: Organizations, SCPs, IAM Identity Center, Directory Service, Control Tower

SAA-C03 · Module 23 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** An SCP defines the maximum available permissions for IAM users and roles in member accounts. The identity policy allows Athena, but the SCP's explicit deny wins, so the effective permission is deny.

**Why not the others:**
- A: AdministratorAccess allows all actions, including Athena.
- B: SCPs take effect immediately; no recreation is needed.
- D: SCPs apply to IAM users, roles and the root user of member accounts.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html

---

### Q2
**Answer:** A

**Why A:** A single SCP at the root applies to every member account, including administrators and root users, and the aws:RequestedRegion condition denies requests to other Regions. Global services such as IAM, Organizations and Route 53 are usually exempted with NotAction.

**Why not the others:**
- B: Account administrators could remove or bypass the IAM policies, and maintaining them everywhere is heavy.
- C: Config only detects resources after creation.
- D: Opt-in Regions can be disabled, but default Regions can't, and it would have to be done per account.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples_general.html

---

### Q3
**Answer:** D

**Why D:** aws:PrincipalOrgID checks the organization of the calling principal. A bucket policy that allows "*" only when this key equals the organization ID covers all current and future accounts and nobody outside the organization.

**Why not the others:**
- A: Listing account IDs needs an update for every new account.
- B: VPC endpoint conditions restrict the network path, not organization membership, and need per-endpoint updates.
- C: Without a condition, the policy would make the bucket public (and Block Public Access would then block it).

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-principalorgid

---

### Q4
**Answer:** B

**Why B:** Permissions boundaries cap what a role can do. Requiring the iam:PermissionsBoundary condition on role creation and policy changes, and denying deletion or replacement of the boundary, lets developers self-serve without escalating privileges.

**Why not the others:**
- A: IAMFullAccess lets developers grant themselves anything; weekly reviews are after the fact.
- C: Permissions boundaries can't be attached to groups.
- D: Detecting and deleting roles is reactive and doesn't stop privilege use in the meantime.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html

---

### Q5
**Answer:** C

**Why C:** IAM Identity Center supports external SAML 2.0 identity providers such as Okta, with SCIM to provision users and groups automatically. Group assignments with permission sets give each group the right access in each account.

**Why not the others:**
- A: IAM users in 30 accounts mean long-term credentials, no SSO and heavy management.
- B: Managed AD is a directory, not a sync target for Okta, and adds cost.
- D: Cognito user pools are for customer (application) identities, not workforce access to AWS accounts.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-idp.html

---

### Q6
**Answer:** A

**Why A:** AD Connector is a directory gateway that forwards authentication requests to the on-premises AD without caching or storing users in AWS. It can be the identity source for IAM Identity Center and needs network connectivity, here the VPN.

**Why not the others:**
- B: Simple AD would store separate copies of the users in AWS and can't connect to on-premises AD.
- C: Importing users stores identities in the cloud.
- D: Migrating users moves identities into AWS, which the policy forbids.

**Ref:** https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_ad_connector.html

---

### Q7
**Answer:** D

**Why D:** AWS Managed Microsoft AD is real Microsoft AD with AWS-managed domain controllers in two AZs. It supports EC2 domain join, RDS for SQL Server Windows authentication, and forest trusts with on-premises AD.

**Why not the others:**
- A: Simple AD doesn't support trusts or RDS for SQL Server integration.
- B: AD Connector proxies to on-premises AD; it's not a domain in AWS that RDS for SQL Server can join, and every authentication depends on the link.
- C: Self-managed AD on EC2 works but the company would manage the domain controllers.

**Ref:** https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_microsoft_ad.html

---

### Q8
**Answer:** B

**Why B:** Simple AD is a low-cost, Samba-based AD-compatible directory that supports domain join and LDAP for basic needs. It fits small environments with no trust requirements.

**Why not the others:**
- A: Enterprise Edition is the most expensive option and far beyond the need.
- C: AD Connector needs an existing AD to proxy to.
- D: Running domain controllers on EC2 is more cost and work.

**Ref:** https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_simple_ad.html

---

### Q9
**Answer:** C

**Why C:** Control Tower sets up a landing zone on Organizations with Log Archive and Audit accounts, enables preventive and detective controls, offers a compliance dashboard and vends accounts through Account Factory.

**Why not the others:**
- A: Organizations is the foundation, but building everything manually is not "a few clicks".
- B: Conformance packs deploy Config rules only.
- D: Service Catalog distributes approved products; Control Tower uses it for Account Factory but doesn't replace the landing zone.

**Ref:** https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html

---

### Q10
**Answer:** A

**Why A:** Detective controls in Control Tower are implemented with AWS Config rules, which find non-compliant resources and report them on the dashboard.

**Why not the others:**
- B: SCPs (with RCPs and declarative policies) implement preventive controls.
- C: CloudFormation hooks implement proactive controls.
- D: GuardDuty is a threat detection service, not a Control Tower control mechanism.

**Ref:** https://docs.aws.amazon.com/controltower/latest/controlreference/controls.html

---

### Q11
**Answer:** D

**Why D:** For an action to be allowed, SCPs at every level from the root to the account must allow it. The Prod OU allows only EC2 and CloudWatch, so even though the root and account have FullAWSAccess, the role can only use EC2 and CloudWatch (within its IAM permissions).

**Why not the others:**
- A: A lower-level allow can't add permissions that a parent filtered out.
- B: The OU still has an SCP that allows EC2 and CloudWatch.
- C: This reverses the logic; the OU SCP is an allow list, not a deny list.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html

---

### Q12
**Answer:** B

**Why B:** SCPs never restrict users or roles in the management account. That is a key reason to keep workloads out of the management account and to limit who can use it.

**Why not the others:**
- A: Policies attached to the root are inherited by all OUs and accounts.
- C: DeleteTrail is a management event, and SCPs aren't about event types anyway.
- D: The console calls the same APIs, and SCPs apply to them.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html

---

### Q13
**Answer:** C

**Why C:** With a resource-based bucket policy, the role keeps its own permissions in Account A while it reads from Account B, so one CopyObject call can read the source and write the destination.

**Why not the others:**
- A: After assuming a role in Account B, the job loses its Account A permissions, so it can't write to Account A's bucket in the same call unless that bucket also trusts the Account B role.
- B: Replication copies new objects continuously; it's a different feature and needs more setup.
- D: SCPs never grant permissions.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_compare-resource-policies.html

---

### Q14
**Answer:** A, D

**Why A, D:** SCPs apply to all principals in member accounts, including administrators and root users, and can't be removed from inside the account. Denying LeaveOrganization keeps accounts in the organization; denying StopLogging and DeleteTrail protects trails. An aws:PrincipalArn exception can allow a trusted automation role.

**Why not the others:**
- B: Account administrators could detach or edit their own IAM policies.
- C: Config detects after the fact; it doesn't prevent.
- E: You can't attach a permissions boundary to the root user.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples.html

---

### Q15
**Answer:** B

**Why B:** A permission set is defined once in Identity Center. Assigning a group to accounts with that permission set creates matching IAM roles in each account, and changes to the permission set propagate to all of them.

**Why not the others:**
- A: Manual roles in six accounts must be kept in sync by hand.
- C: IAM groups per account still need users per account and don't give SSO.
- D: SCPs don't grant permissions.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetsconcept.html

---

### Q16
**Answer:** A

**Why A:** Attributes for access control pass IdP attributes as session tags. A single permission set policy comparing aws:ResourceTag/CostCenter with aws:PrincipalTag/CostCenter works for every cost center, and changes in the IdP take effect at the next sign-in.

**Why not the others:**
- B: One permission set per cost center is the overhead the company wants to avoid.
- C: IAM users per account abandon SSO and must be updated manually.
- D: Tag policies standardize tags; they don't grant access.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/abac.html

---

### Q17
**Answer:** D

**Why D:** Consolidated billing gives a single bill and payment method, aggregates usage for volume pricing tiers and shares RI and Savings Plans discounts across accounts (unless sharing is turned off).

**Why not the others:**
- A: There is one payment method in the management account.
- B: Service quotas remain per account.
- C: SCPs need all features mode and must be enabled; they aren't part of consolidated billing.

**Ref:** https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/consolidated-billing.html

---

### Q18
**Answer:** C

**Why C:** Tag policies define a tag key with its capitalization and allowed values, report non-compliant resources across the organization, and can enforce compliance (prevent non-compliant tagging operations) for specified resource types.

**Why not the others:**
- A: required-tags only checks presence and listed values per account and doesn't prevent changes or fix key capitalization across the organization.
- B: Denying all tagging would stop teams from tagging at all.
- D: Attributes for access control are for ABAC sign-in sessions, not resource tag standards.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html

---

### Q19
**Answer:** B

**Why B:** s3:ListBucket is a bucket-level action and must be granted on the bucket ARN. Object actions such as GetObject apply to object ARNs (bucket/*). The policy needs both resources.

**Why not the others:**
- A: ListAllMyBuckets lists bucket names and uses resource "*", not object ARNs; it doesn't list objects.
- C: Removing GetObject breaks downloads.
- D: Block Public Access doesn't affect authorized IAM principals.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-policies-s3.html

---

### Q20
**Answer:** C, D

**Why C, D:** EventBridge needs an IAM role to run ECS tasks and to send Systems Manager Run Command, because those services don't use resource-based policies for invocation.

**Why not the others:**
- A: Lambda uses a resource-based (function) policy that allows events.amazonaws.com.
- B: SQS uses a queue policy.
- E: SNS uses a topic policy.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-use-identity-based.html

---

### Q21
**Answer:** C

**Why C:** A bucket policy that denies any caller whose aws:PrincipalOrgID is not the organization blocks outside principals, and an exception for AWS service principals (for example with aws:PrincipalIsAWSService) keeps log delivery working. StackSets roll the policy out to every account, and the SCP stops developers from replacing or deleting it, so a permissive policy can't be written later. Since November 2024, a resource control policy (RCP) can enforce the same perimeter centrally with less effort, but that is not offered here, and this design works with or without RCPs.

**Why not the others:**
- A: SCPs limit the organization's own principals. They have no effect on principals in other accounts calling your buckets.
- B: Config detects and fixes after the fact, which is not a guarantee, and it looks only for public access rather than access by specific outside accounts.
- D: Block Public Access stops public access but does not stop a bucket policy that grants access to a specific external account.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples.html

---

### Q22
**Answer:** A

**Why A:** SCPs set the maximum permissions for every principal in member accounts, including administrators, who cannot remove them. Denying the attribute changes used to share AMIs and snapshots stops sharing, and the ec2:MetadataHttpTokens condition key makes RunInstances fail unless IMDSv2 is required. Since December 2024, declarative policies can enforce such EC2 settings directly in the service, but they are not offered here, and the SCP approach works under both older and current Organizations.

**Why not the others:**
- B: The block public access settings for AMIs and snapshots are per account, so account administrators can turn them off, and they don't address IMDSv2.
- C: Config rules detect and remediate after a change, so they don't prevent it.
- D: Permissions boundaries are set inside each account, so administrators who manage IAM could change or remove them.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples.html

---

### Q23
**Answer:** B

**Why B:** Permissions boundaries are supported for IAM users and roles.

**Why not the others:**
- A: Groups can't have permissions boundaries.
- C: Groups are not supported.
- D: Accounts and OUs are governed by SCPs and RCPs, not boundaries.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html

---

### Q24
**Answer:** D

**Why D:** Effective permissions are the intersection of the identity-based policy and the permissions boundary. Only GetObject and ListBucket on the analytics bucket are allowed by both.

**Why not the others:**
- A: The boundary limits the identity policy.
- B: The boundary only allows two actions, not all S3 actions.
- C: There is no conflict; intersection gives the overlap.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html

---

### Q25
**Answer:** C

**Why C:** Session policies limit the permissions of the session to the intersection of the role's identity policies and the session policy. The session can only call s3:GetObject on the exports bucket.

**Why not the others:**
- A: Session policies apply to all roles.
- B: Session policies never add permissions.
- D: Session policies can contain Allow statements; they define the intersection.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session

---

### Q26
**Answer:** A

**Why A:** IAM Identity Center can use AWS Managed Microsoft AD directly as its identity source (sharing the directory if it's in another account), so users sign in with their existing AD credentials.

**Why not the others:**
- B: Simple AD can't sync with or trust Managed AD and adds a second directory.
- C: Re-creating users duplicates identities and passwords.
- D: Per-account SAML providers don't give centralized multi-account assignments.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-ad.html

---

### Q27
**Answer:** A, C

**Why A, C:** Identity Center can reach a self-managed AD either through AD Connector, which proxies authentication to the on-premises domain controllers, or through AWS Managed Microsoft AD that has a two-way trust with the on-premises domain.

**Why not the others:**
- B: Simple AD doesn't support trusts.
- D: IAM SAML providers federate with a SAML IdP, not with domain controllers, and don't plug into Identity Center.
- E: Cognito identity pools are for application users, not Identity Center.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/connectonpremad.html

---

### Q28
**Answer:** D

**Why D:** Preventive controls are enforced with SCPs (and, for some controls, RCPs and declarative policies), which block the API calls that would cause the violation.

**Why not the others:**
- A: Config rules implement detective controls.
- B: EventBridge is used for notifications, not prevention.
- C: CloudFormation hooks implement proactive controls for resources provisioned through CloudFormation.

**Ref:** https://docs.aws.amazon.com/controltower/latest/controlreference/preventive-controls.html

---

### Q29
**Answer:** B

**Why B:** The Region deny control (a landing zone setting) uses an SCP to deny access to services in Regions not selected, across all governed OUs, with exemptions for global services.

**Why not the others:**
- A: Deleting resources after creation is reactive and risky.
- C: Per-account IAM policies are heavy to maintain and can be removed by account admins.
- D: Governed Regions decide where Control Tower deploys its controls; on its own it doesn't block use of other Regions.

**Ref:** https://docs.aws.amazon.com/controltower/latest/userguide/region-deny.html

---

### Q30
**Answer:** C

**Why C:** Account Factory provisions accounts into Control Tower OUs with configured baselines, network settings and controls, and can be offered as self-service (also through Service Catalog or AFT).

**Why not the others:**
- A: A script would have to rebuild the baseline that Account Factory provides.
- B: StackSets deploy resources but don't create and enroll accounts.
- D: Account instances of Identity Center are for single-account applications, not account creation.

**Ref:** https://docs.aws.amazon.com/controltower/latest/userguide/account-factory.html

---

### Q31
**Answer:** A

**Why A:** Proactive controls use CloudFormation hooks to check resources before CloudFormation provisions them, failing the stack operation if a bucket lacks required versioning or encryption.

**Why not the others:**
- B: Detective controls find problems only after the resource exists.
- C: SCP conditions on CreateBucket can't inspect versioning, which is configured in a separate call after creation.
- D: Tag policies standardize tags and don't check versioning.

**Ref:** https://docs.aws.amazon.com/controltower/latest/controlreference/proactive-controls.html

---

### Q32
**Answer:** D

**Why D:** Many services integrated with Organizations support a delegated administrator member account that can manage the service for all accounts. This keeps day-to-day work out of the management account.

**Why not the others:**
- A: Sharing root credentials is a serious security risk.
- B: This increases use of the management account, the opposite of the goal.
- C: Moving an account in the OU tree doesn't grant service administration.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services_list.html

---

### Q33
**Answer:** B

**Why B:** SCPs apply to the root user of member accounts, so a deny-all statement for the root principal blocks root actions centrally, even with stolen credentials. Moving an account into an exception OU for a short, approved window lets the team perform the rare root-only task. This has been the standard control for years. Since November 2024, centralized root access management can also remove member root credentials and run privileged root sessions, but it isn't offered here, and the SCP control is valid either way.

**Why not the others:**
- A: The email address is needed for account recovery and contacts, and removing it does not block a signed-in root user.
- C: Root-only tasks, such as deleting a bucket policy that denies everyone, can't be done by an IAM role.
- D: MFA makes sign-in harder but is not a central preventive control, and it does nothing once a session exists.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples_general.html

---

### Q34
**Answer:** C

**Why C:** aws:PrincipalOrgPaths matches the OU path of the calling principal's account (for example o-xxxx/r-xxxx/ou-prod/*), so all current and future accounts under the Prod OU are included and others are not.

**Why not the others:**
- A: Account lists need updates for each new Prod account.
- B: PrincipalOrgID would allow every account in the organization, not just Prod.
- D: KMS calls come from AWS endpoints, and source IP doesn't identify the OU.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-principalorgpaths

---

### Q35
**Answer:** A

**Why A:** An account can belong to only one organization at a time.

**Why not the others:**
- B: Only the management account (or a delegated administrator for policies) manages policies, and SCPs don't affect the management account.
- C: An organization has exactly one root.
- D: OUs can be nested up to five levels under the root.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html

---

### Q36
**Answer:** D

**Why D:** SCPs don't affect service-linked roles, which AWS services use to act on your behalf. Those services can keep performing their actions.

**Why not the others:**
- A: SCPs take effect quickly, not after 24 hours.
- B: SCPs do apply to the root user of member accounts.
- C: Deny-all SCPs are supported and commonly used for suspended OUs.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html

---

### Q37
**Answer:** A, B

**Why A, B:** An SCP with aws:ResourceOrgID limits what your identities can reach (only your organization's resources). Resource-based policies with aws:PrincipalOrgID limit who can reach your resources (only your organization's identities). Together they form the identity and resource sides of a data perimeter. Since November 2024, resource control policies (RCPs) can apply the resource-side condition centrally across accounts, but the condition and the perimeter design are the same.

**Why not the others:**
- C: Tag policies standardize tags and do not restrict access.
- D: Permissions boundaries are per role and do not stop outside principals from reaching your resources.
- E: Config reports cross-account access but does not prevent it.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-principalorgid

---

### Q38
**Answer:** B

**Why B:** SNS delivers to SQS using the queue's resource-based policy. The policy must allow the SNS service principal to call sqs:SendMessage, scoped with aws:SourceArn to the topic, and the queue must be subscribed (and the subscription confirmed).

**Why not the others:**
- A: SNS doesn't assume a role to deliver to SQS.
- C: SCPs never grant permissions.
- D: Permissions boundaries apply to IAM users and roles, not topics.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/sns-send-message-to-sqs-cross-account.html

---

### Q39
**Answer:** C

**Why C:** Identity Center provisions an IAM role (named AWSReservedSSO_<permission set>_...) in each assigned account. Users get temporary credentials for that role through the access portal or CLI.

**Why not the others:**
- A: Identity Center doesn't create IAM users.
- B: No IAM groups are created.
- D: SCPs come from Organizations policies, not from assignments.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetsconcept.html

---

### Q40
**Answer:** D

**Why D:** An explicit Deny with BoolIfExists aws:MultiFactorAuthPresent false blocks the two destructive actions for any session without MFA (including when the key is absent, such as long-term access keys), while all other permissions stay unchanged.

**Why not the others:**
- A: Source IP doesn't prove MFA, and an Allow doesn't remove the existing AdministratorAccess allow.
- B: Removing admin rights affects all other actions.
- C: A boundary that allows everything restricts nothing.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_mfa-dates.html

---

### Q41
**Answer:** B

**Why B:** IAM Identity Center provides one sign-in to the AWS accounts a user is assigned to in the organization, to SAML 2.0 business applications, and to AWS managed applications.

**Why not the others:**
- A: Access covers all assigned accounts, not only the management account.
- C: Access isn't limited to EC2-hosted applications.
- D: Access requires assignments; organization instances manage accounts in their own organization.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html

---

### Q42
**Answer:** D

**Why D:** AD Connector is a proxy that forwards sign-in requests to on-premises AD and doesn't cache or store user data in AWS.

**Why not the others:**
- A: That describes AWS Managed Microsoft AD.
- B: That describes Simple AD.
- C: AD Connector does no replication.

**Ref:** https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_ad_connector.html

---

### Q43
**Answer:** A

**Why A:** A deny list keeps FullAWSAccess, so everything is allowed by default, and adds explicit Deny statements for what to block. It needs less maintenance as AWS adds services.

**Why not the others:**
- B: An allow list removes FullAWSAccess and allows only listed services.
- C: Boundaries are IAM features for users and roles.
- D: ABAC uses tags in conditions; it's not an SCP strategy.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html

---

### Q44
**Answer:** A, E

**Why A, E:** Cross-account role use requires both sides: the role's trust policy in Account B must trust the caller, and the caller's identity policy in Account A must allow sts:AssumeRole on that role ARN.

**Why not the others:**
- B: SCPs never grant permissions.
- C: A boundary limits the role's permissions; it doesn't control who can assume it.
- D: A bucket policy is unrelated to assuming a role.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.html

---

### Q45
**Answer:** C

**Why C:** Tag policies standardize keys and values, and since November 2025 they can require tags only for infrastructure-as-code deployments (CloudFormation, Terraform, Pulumi), not for every console or API launch. An SCP that denies RunInstances when aws:RequestTag/Project is null makes untagged launches fail in every member account.

**Why not the others:**
- A: Config detects missing tags after the launch.
- B: Alarms don't block launches.
- D: Activating cost allocation tags affects billing reports, not launches.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples.html

---

### Q46
**Answer:** A

**Why A:** A Deny can't be overridden by an Allow, so the exception must be inside the Deny statement itself. A condition with ArnNotLike on aws:PrincipalArn excludes the automation role from the deny.

**Why not the others:**
- B: An Allow in another SCP doesn't override an explicit Deny.
- C: Boundaries can't override SCP denies.
- D: The role must work in each member account, and the management account isn't where the SecurityAudit roles live.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples_general.html

---

### Q47
**Answer:** C

**Why C:** A full Control Tower landing zone creates a Security OU with a Log Archive account (central CloudTrail and Config logs) and an Audit account (security team cross-account access and notifications).

**Why not the others:**
- A: Network and shared services accounts are common, but you create them yourself.
- B: Sandbox and workload accounts are created later, for example with Account Factory.
- D: These aren't default Control Tower accounts.

**Ref:** https://docs.aws.amazon.com/controltower/latest/userguide/accounts.html

---

### Q48
**Answer:** D

**Why D:** IAM Identity Center supports a delegated administrator member account. Administrators there can manage permission sets and assignments for member accounts without signing in to the management account. (Permission sets provisioned in the management account itself still have to be managed from the management account.)

**Why not the others:**
- A: An organization can have only one organization instance.
- B: This increases access to the management account, the opposite of the goal.
- C: Account instances are for applications in a single account and can't assign permission sets across the organization's accounts.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/delegated-admin.html

---

### Q49
**Answer:** B, C

**Why B, C:** AWS recommends keeping the management account for billing and organization administration with tightly controlled access, and delegating service administration (GuardDuty, Security Hub, Config and others) to member accounts.

**Why not the others:**
- A: SCPs don't protect the management account, so workloads there are less controlled.
- D: SCPs don't apply to the management account.
- E: Root credentials must be tightly protected, not shared.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices_mgmt-acct.html

---

### Q50
**Answer:** B

**Why B:** For cross-account requests, the caller's account must allow the action too, and SCPs on the caller's account apply. The SCP's deny on sqs:* blocks the request even though both the identity policy and the queue policy allow it.

**Why not the others:**
- A: The resource policy can't override a deny that applies to the caller.
- C: SCPs apply to principals in member accounts, whatever resource they access.
- D: Cross-account SQS access through queue policies is supported.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic-cross-account.html

---

### Q51
**Answer:** D

**Why D:** An account can belong to one organization at a time. It must leave the old organization (which requires standalone billing information) and then accept an invitation from the new organization.

**Why not the others:**
- A: MoveAccount moves accounts between OUs within the same organization.
- B: Account IDs can't be recreated.
- C: The new organization has no control over the account until it joins.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_account_migration.html

---

### Q52
**Answer:** A, C, D

**Why A, C, D:** SCPs restrict all IAM users and roles and the root user in member accounts, they don't affect the management account, and they don't restrict service-linked roles.

**Why not the others:**
- B: SCPs never grant permissions.
- E: SCPs only affect principals in your organization's member accounts; RCPs or resource policies control outsiders.
- F: SCPs attach to the root, OUs or accounts, not IAM groups.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html

---

### Q53
**Answer:** C

**Why C:** Domain controllers on EC2 that are promoted into the existing domain receive directory data through normal AD replication. AWS workloads authenticate against them locally, so sign-in keeps working when the link to the data center fails. Two AZs give resilience. Since 2025, AWS Managed Microsoft AD Hybrid Edition can also extend an existing domain with AWS-managed controllers, but self-managed controllers on EC2 meet the requirement under both older and current options.

**Why not the others:**
- A: AD Connector is only a proxy. Every authentication still goes to on-premises domain controllers over the link.
- B: Simple AD is a separate Samba-based directory, not part of the existing domain, and it can't hold the on-premises accounts.
- D: A new domain with a trust still sends authentication of on-premises accounts to on-premises domain controllers, so it fails when the link is down.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/active-directory-domain-services/active-directory-domain-services.html

---

### Q54
**Answer:** B

**Why B:** An IAM Identity Center instance uses one identity source at a time: the Identity Center directory, Active Directory, or an external IdP. To use Entra ID, contractors would need to be in Entra ID (for example as guest users) before the source changes.

**Why not the others:**
- A: Multiple simultaneous identity sources aren't supported.
- C: Identity Center supports its own directory and AD as well as external IdPs.
- D: AD Connector connects to Active Directory, not to Entra ID or the Identity Center directory.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source.html

---
