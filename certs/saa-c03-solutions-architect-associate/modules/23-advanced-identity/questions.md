# Questions: Advanced Identity: Organizations, SCPs, IAM Identity Center, Directory Service, Control Tower

SAA-C03 · Module 23 · 54 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 1.1 · **Difficulty:** easy

An IAM role in a member account has the AdministratorAccess managed policy attached, yet every call it makes to Amazon Athena returns AccessDenied. The account is in an OU that has an SCP denying athena:*. Which statement explains the behavior?

- A. AdministratorAccess does not include Athena permissions.
- B. The role must be recreated after an SCP is attached.
- C. SCPs set the maximum permissions for principals in member accounts, and an explicit deny in an SCP overrides any allow in IAM policies.
- D. SCPs apply only to IAM users, so the role must be in a group.

---

### Q2
**Task:** 1.1 · **Difficulty:** easy

For data residency, a company must ensure that no one in any member account of its organization can create resources outside the eu-west-1 and eu-central-1 Regions, including account administrators. Which solution meets this requirement with the LEAST operational overhead?

- A. Attach an SCP to the organization root that denies actions when aws:RequestedRegion is not one of the two Regions, exempting required global services.
- B. Add an IAM policy to every user and role in each account that denies other Regions.
- C. Create an AWS Config rule that flags resources in other Regions.
- D. Disable the other Regions in the billing console for each account.

---

### Q3
**Task:** 1.1 · **Difficulty:** medium

A company has 60 accounts in AWS Organizations and adds new accounts every month. An S3 bucket of shared reference data must be readable by any IAM principal in any account in the organization, and by nobody else. The bucket policy must not need updates as accounts are added. What should the bucket policy use?

- A. A Principal element listing all 60 account IDs
- B. A Condition on aws:SourceVpce for each account's VPC endpoint
- C. A Principal of "*" with no condition, combined with S3 Block Public Access
- D. A Principal of "*" with a Condition that aws:PrincipalOrgID equals the organization ID

---

### Q4
**Task:** 1.1 · **Difficulty:** medium

A platform team wants developers to create IAM roles for their own Lambda functions without asking for help. Developers must never be able to create a role that has more permissions than an approved set, and they must not be able to escalate their own privileges. What should a solutions architect implement?

- A. Give developers the IAMFullAccess managed policy and review roles weekly.
- B. Allow iam:CreateRole and iam:PutRolePolicy only when the iam:PermissionsBoundary condition equals an approved boundary policy, and deny changes to or removal of that boundary.
- C. Put developers in an IAM group that has a permissions boundary attached.
- D. Use an AWS Config rule that deletes roles without a boundary.

---

### Q5
**Task:** 1.1 · **Difficulty:** easy

A company with 30 AWS accounts in AWS Organizations already uses Okta as its workforce identity provider. Employees should sign in once with their Okta credentials and access only the accounts and permission levels assigned to their Okta groups. Users and groups should be provisioned automatically. What should a solutions architect recommend?

- A. Create IAM users in each account with the same user names as in Okta.
- B. Deploy AWS Managed Microsoft AD and synchronize Okta users into it.
- C. Enable IAM Identity Center with Okta as an external identity provider using SAML 2.0 and SCIM provisioning, and assign groups to accounts with permission sets.
- D. Create a Cognito user pool federated with Okta and give it IAM roles in each account.

---

### Q6
**Task:** 1.1 · **Difficulty:** medium

A company wants employees to use their existing on-premises Active Directory credentials to access AWS through IAM Identity Center. Security policy forbids storing or synchronizing user identities or password hashes in the cloud. A Site-to-Site VPN to the data center exists. Which solution meets these requirements?

- A. Use AD Connector to proxy authentication requests to the on-premises AD and set it as the Identity Center identity source.
- B. Use Simple AD and recreate the users.
- C. Use the IAM Identity Center directory and import the users with a CSV file.
- D. Deploy AWS Managed Microsoft AD and migrate the users to it.

---

### Q7
**Task:** 1.1 · **Difficulty:** medium

A company moves Windows workloads to AWS: EC2 instances must join a domain, Amazon RDS for SQL Server needs Windows authentication, and users from the on-premises AD forest must be able to access these resources through a trust. The company wants AWS to manage the domain controllers. What should a solutions architect use?

- A. Simple AD
- B. AD Connector
- C. Self-managed AD on EC2 instances
- D. AWS Managed Microsoft AD with a trust relationship to the on-premises domain

---

### Q8
**Task:** 1.1 · **Difficulty:** easy

A small startup with no on-premises infrastructure needs a low-cost managed directory so that 20 Linux and Windows EC2 instances can join a domain and use basic LDAP. It doesn't need trusts or advanced AD features. Which option is MOST cost-effective?

- A. AWS Managed Microsoft AD Enterprise Edition
- B. Simple AD
- C. AD Connector
- D. Microsoft AD on EC2 instances with Windows licenses

---

### Q9
**Task:** 1.1 · **Difficulty:** medium

A company is starting a cloud program and wants a multi-account environment in a few clicks that follows AWS best practices: a central log archive account, an audit account, pre-configured preventive and detective guardrails, a dashboard of compliance, and a standard way to vend new accounts. Which service should it use?

- A. AWS Organizations alone with manually written SCPs
- B. AWS Config conformance packs
- C. AWS Control Tower
- D. AWS Service Catalog

---

### Q10
**Task:** 1.1 · **Difficulty:** medium

An AWS Control Tower administrator enables a control that detects whether Amazon EBS volumes attached to EC2 instances are unencrypted. Which AWS service implements this type of control?

- A. AWS Config rules
- B. Service control policies
- C. AWS CloudFormation hooks
- D. Amazon GuardDuty

---

### Q11
**Task:** 1.1 · **Difficulty:** hard

In an organization, the root has the FullAWSAccess SCP. The Prod OU has FullAWSAccess detached and instead has one SCP that allows only ec2:* and cloudwatch:*. Account P in the Prod OU has FullAWSAccess attached directly. A role in Account P has AdministratorAccess. What can the role do?

- A. Everything, because the account-level FullAWSAccess overrides the OU policy.
- B. Nothing, because FullAWSAccess was detached from the OU.
- C. Everything except EC2 and CloudWatch.
- D. Only EC2 and CloudWatch actions.

---

### Q12
**Task:** 1.1 · **Difficulty:** medium

An SCP that denies cloudtrail:DeleteTrail is attached to the organization root. An administrator in the management account is still able to delete a trail in the management account. Why?

- A. The SCP must also be attached to each OU.
- B. SCPs do not affect users or roles in the management account.
- C. DeleteTrail is a data event and SCPs ignore data events.
- D. The administrator used the console, and SCPs apply only to API calls.

---

### Q13
**Task:** 1.1 · **Difficulty:** hard

A batch job running as an IAM role in Account A must copy objects from a bucket in Account B into a bucket in Account A in a single CopyObject operation. Which approach allows this with the fewest moving parts?

- A. Have the job assume a role in Account B and copy the objects.
- B. Enable S3 Cross-Region Replication from Account B to Account A.
- C. Add a bucket policy on the Account B bucket that grants the Account A role s3:GetObject, and give the role permissions in Account A for both buckets.
- D. Create an SCP that allows Account A to read Account B's bucket.

---

### Q14
**Task:** 1.1 · **Difficulty:** medium

A security team wants to make sure that no member account can leave the organization and that no one in member accounts can stop or delete CloudTrail trails. Which combination of steps meets these requirements? (Choose two.)

- A. Attach an SCP that denies organizations:LeaveOrganization.
- B. Create an IAM policy in each member account that denies the actions, attached to all administrators.
- C. Enable an AWS Config rule that detects stopped trails.
- D. Attach an SCP that denies cloudtrail:StopLogging and cloudtrail:DeleteTrail, with an exception for the organization's trusted automation role if needed.
- E. Set a permissions boundary on the root user of each member account.

---

### Q15
**Task:** 1.1 · **Difficulty:** medium

A company uses IAM Identity Center. Database administrators in the DBAdmins group need identical permissions to manage Aurora clusters in four development accounts and two production accounts. The administrators want to define the permissions once. What should they do?

- A. Create IAM roles manually in each of the six accounts with the same policy.
- B. Create one permission set with the required policies and assign the DBAdmins group to the six accounts with that permission set.
- C. Create an IAM group named DBAdmins in each account.
- D. Create an SCP that grants the database permissions and attach it to the six accounts.

---

### Q16
**Task:** 1.1 · **Difficulty:** hard

Employees should only be able to start and stop EC2 instances that have a CostCenter tag equal to their own cost center. Employee cost centers are stored in the corporate IdP and change often. The company uses IAM Identity Center and wants to avoid a separate permission set per cost center. What should a solutions architect do?

- A. Enable attributes for access control in IAM Identity Center to pass CostCenter as a session tag, and use a permission set policy that allows the actions when aws:ResourceTag/CostCenter equals aws:PrincipalTag/CostCenter.
- B. Create one permission set per cost center and reassign users when they move.
- C. Create IAM users with a CostCenter tag in each account.
- D. Use a tag policy that maps users to instances.

---

### Q17
**Task:** 1.1 · **Difficulty:** easy

Which benefit does consolidated billing in AWS Organizations provide?

- A. Each member account gets its own separate payment method.
- B. Service quotas are pooled across all accounts.
- C. SCPs are automatically enabled.
- D. Usage is combined for volume pricing, and Reserved Instance and Savings Plans discounts can be shared across accounts.

---

### Q18
**Task:** 1.1 · **Difficulty:** medium

Finance complains that cost allocation reports are inaccurate because teams use different tag keys such as costcenter, CostCentre and cost-center, with free-form values. The company wants one standard key and an allowed list of values across all accounts, a compliance report, and the option to block non-compliant tag changes for selected resource types. What should a solutions architect use?

- A. AWS Config required-tags rule in each account
- B. An SCP that denies all tagging actions
- C. AWS Organizations tag policies
- D. IAM Identity Center attributes for access control

---

### Q19
**Task:** 1.1 · **Difficulty:** hard

An IAM policy grants s3:ListBucket and s3:GetObject on the resource arn:aws:s3:::reports-bucket/*. Users can download objects when they know the key but get AccessDenied when listing the bucket. What is the fix?

- A. Add s3:ListAllMyBuckets on arn:aws:s3:::*/*.
- B. Grant s3:ListBucket on arn:aws:s3:::reports-bucket (the bucket ARN), keeping s3:GetObject on arn:aws:s3:::reports-bucket/*.
- C. Remove s3:GetObject from the policy.
- D. Enable S3 Block Public Access on the bucket.

---

### Q20
**Task:** 1.1 · **Difficulty:** medium

An architect is creating Amazon EventBridge rules in a single account. For which targets must the architect provide an IAM role that EventBridge assumes, rather than relying on a resource-based policy on the target? (Choose two.)

- A. An AWS Lambda function
- B. An Amazon SQS queue
- C. An Amazon ECS task
- D. An AWS Systems Manager Run Command
- E. An Amazon SNS topic

---

### Q21
**Task:** 1.1 · **Difficulty:** medium

A company wants a guarantee that S3 buckets in all member accounts can never be accessed by principals outside its organization, even if a developer later tries to write an overly permissive bucket policy. AWS services that deliver logs to the buckets must keep working. Which solution meets this requirement?

- A. Attach an SCP that denies s3:* for principals outside the organization.
- B. Run an AWS Config rule that detects public buckets and remediates them.
- C. Use CloudFormation StackSets to apply a bucket policy to every bucket that denies access when aws:PrincipalOrgID does not match the organization ID (with an exception for AWS service principals), and attach an SCP that denies s3:PutBucketPolicy and s3:DeleteBucketPolicy to everyone except the security team's role.
- D. Enable S3 Block Public Access in each account.

---

### Q22
**Task:** 1.1 · **Difficulty:** hard

A security team wants every account in the organization to be unable to share AMIs and EBS snapshots, and every new EC2 instance to require IMDSv2. Account administrators must not be able to override these controls. What should a solutions architect use?

- A. An SCP attached to the root that denies ec2:ModifyImageAttribute and ec2:ModifySnapshotAttribute, and denies ec2:RunInstances unless the ec2:MetadataHttpTokens condition key is "required"
- B. The account-level block public access settings for AMIs and EBS snapshots, turned on in each account
- C. AWS Config managed rules with automatic remediation
- D. An IAM permissions boundary on every administrator role

---

### Q23
**Task:** 1.1 · **Difficulty:** easy

To which IAM identities can a permissions boundary be applied?

- A. IAM groups only
- B. IAM users and IAM roles
- C. IAM users, groups and roles
- D. AWS accounts and OUs

---

### Q24
**Task:** 1.1 · **Difficulty:** medium

An IAM user has an identity-based policy that allows s3:* on all resources. The user's permissions boundary allows only s3:GetObject and s3:ListBucket on the bucket named analytics. No SCP or resource policy restricts the user. What can the user do?

- A. All S3 actions on all buckets
- B. All S3 actions on the analytics bucket only
- C. Nothing, because the policies conflict
- D. Only s3:GetObject and s3:ListBucket on the analytics bucket

---

### Q25
**Task:** 1.1 · **Difficulty:** hard

A role has the AdministratorAccess policy. An application calls AssumeRole for this role and passes a session policy that allows only s3:GetObject on arn:aws:s3:::exports/*. What permissions does the resulting session have?

- A. AdministratorAccess, because session policies are ignored when the role is an administrator
- B. AdministratorAccess plus s3:GetObject on the exports bucket
- C. Only s3:GetObject on objects in the exports bucket
- D. No permissions, because session policies can only deny

---

### Q26
**Task:** 1.1 · **Difficulty:** medium

A company already runs AWS Managed Microsoft AD in its shared-services account for Windows workloads, and all employees have accounts in it. The company now wants single sign-on to its AWS accounts with these identities and minimal additional components. What should be the identity source for IAM Identity Center?

- A. The existing AWS Managed Microsoft AD directory, connected directly as the Active Directory identity source
- B. A new Simple AD directory synchronized with the managed AD
- C. The Identity Center directory, with users re-created manually
- D. An IAM SAML identity provider in each account

---

### Q27
**Task:** 1.1 · **Difficulty:** medium

A company keeps its users in a self-managed Active Directory in its data center and wants IAM Identity Center to use those identities. Which are valid ways to connect Identity Center to the self-managed directory? (Choose two.)

- A. Create an AD Connector that points at the on-premises domain controllers and use it as the identity source.
- B. Create a Simple AD and establish a trust with the on-premises domain.
- C. Create an AWS Managed Microsoft AD, establish a two-way forest trust with the on-premises domain, and use the managed directory as the identity source.
- D. Create an IAM SAML identity provider in the management account that points at the domain controllers.
- E. Create an Amazon Cognito identity pool connected to the domain.

---

### Q28
**Task:** 1.1 · **Difficulty:** easy

In AWS Control Tower, a control that disallows changes to the CloudTrail configuration in member accounts is a preventive control. Which mechanism primarily enforces it?

- A. AWS Config rules
- B. Amazon EventBridge rules
- C. CloudFormation hooks
- D. Service control policies

---

### Q29
**Task:** 1.1 · **Difficulty:** medium

A company uses AWS Control Tower. Regulators require that no workloads run outside two approved Regions in any governed account. What is the MOST efficient way to enforce this?

- A. Write an AWS Config custom rule that deletes resources created in other Regions.
- B. Configure the Control Tower Region deny control for the landing zone with the two approved Regions.
- C. Create IAM policies in each account that deny other Regions.
- D. Remove the other Regions from the Control Tower governed Regions list only.

---

### Q30
**Task:** 1.1 · **Difficulty:** medium

A company governed by AWS Control Tower needs a standard, self-service way for teams to request new AWS accounts that are automatically placed in the right OU with baseline networking, logging and controls. What should a solutions architect use?

- A. AWS Organizations CreateAccount API called from a script
- B. AWS CloudFormation StackSets only
- C. Control Tower Account Factory
- D. IAM Identity Center account instances

---

### Q31
**Task:** 1.1 · **Difficulty:** hard

A company governed by AWS Control Tower deploys infrastructure through AWS CloudFormation. It wants CloudFormation to refuse to create S3 buckets that don't have versioning and encryption configured, before any resource is provisioned. Which type of control meets this requirement?

- A. A proactive control, implemented with CloudFormation hooks
- B. A detective control, implemented with AWS Config rules
- C. A preventive control, implemented with an SCP on s3:CreateBucket
- D. An elective tag policy

---

### Q32
**Task:** 1.1 · **Difficulty:** medium

A company's security team works in a dedicated security account. It wants to manage Amazon GuardDuty, AWS Security Hub and AWS Config aggregators for the whole organization from that account and to keep use of the management account to a minimum. What should a solutions architect do?

- A. Share the management account's root credentials with the security team.
- B. Create an IAM user in the management account for each security engineer.
- C. Move the security account into the root OU.
- D. Register the security account as the delegated administrator for those services in AWS Organizations.

---

### Q33
**Task:** 1.1 · **Difficulty:** medium

A company has 200 member accounts in AWS Organizations. The security team wants a preventive control, applied centrally, that stops the root user of any member account from performing actions, even if its credentials are stolen. On the rare occasions when a root-only task is needed, such as deleting a bucket policy that accidentally denies everyone, the team accepts a short, controlled exception. Which solution meets these requirements?

- A. Delete the member accounts' email addresses so root sign-in is impossible.
- B. Attach an SCP to the member accounts' OUs that denies all actions when the principal is the root user, and for a root-only task move the account temporarily into an exception OU without that SCP.
- C. Create an IAM role with AdministratorAccess in each account and use it for root-only tasks.
- D. Enable MFA on each root user and give the devices to the security team.

---

### Q34
**Task:** 1.1 · **Difficulty:** hard

A KMS key in a central account must be usable only by principals in accounts that sit under the Prod OU of the organization, including Prod accounts created in the future. What should the key policy include?

- A. The account IDs of all Prod accounts in the Principal element
- B. A condition on aws:PrincipalOrgID equal to the organization ID
- C. A condition on aws:PrincipalOrgPaths that matches the organization path of the Prod OU
- D. A condition on aws:SourceIp for the Prod VPC CIDR ranges

---

### Q35
**Task:** 1.1 · **Difficulty:** easy

Which statement about AWS Organizations is correct?

- A. An AWS account can be a member of only one organization at a time.
- B. Member accounts can attach SCPs to the management account.
- C. An organization can have multiple roots.
- D. OUs can be nested without limit.

---

### Q36
**Task:** 1.1 · **Difficulty:** medium

A company moves compromised accounts into a Suspended OU that has an SCP denying all actions. Afterwards, the team notices that some AWS services still perform actions in those accounts, for example an AWS service managing its own resources. Why?

- A. The SCP takes 24 hours to take effect.
- B. SCPs do not apply to the root user of member accounts.
- C. Deny-all SCPs are not supported.
- D. SCPs do not restrict service-linked roles.

---

### Q37
**Task:** 1.1 · **Difficulty:** medium

A company is building a data perimeter. Its identities must access only resources that belong to its organization, and its resources must be accessed only by identities that belong to its organization. Which combination of controls meets these requirements? (Choose two.)

- A. An SCP that denies access when aws:ResourceOrgID does not equal the organization ID (with exceptions for required AWS-owned resources)
- B. Resource-based policies on the company's buckets, keys and other resources that deny access when aws:PrincipalOrgID does not equal the organization ID (with exceptions for AWS service principals)
- C. A tag policy that requires an Owner tag on all resources
- D. A permissions boundary on every IAM role
- E. An AWS Config rule that lists cross-account access

---

### Q38
**Task:** 1.1 · **Difficulty:** medium

An SNS topic in Account A must deliver messages to an SQS queue in Account B. Which configuration allows delivery?

- A. An IAM role in Account B that SNS assumes
- B. An SQS queue policy in Account B that allows sns.amazonaws.com to send messages with aws:SourceArn equal to the topic ARN, plus a subscription of the queue to the topic
- C. An SCP that allows sqs:SendMessage between the accounts
- D. A permissions boundary on the SNS topic

---

### Q39
**Task:** 1.1 · **Difficulty:** easy

When an IAM Identity Center administrator assigns a group to an AWS account with a permission set, what is created in the target account?

- A. An IAM user for each group member
- B. An IAM group with the permission set's policies
- C. An IAM role whose policies come from the permission set, which users assume after signing in
- D. An SCP attached to the account

---

### Q40
**Task:** 1.1 · **Difficulty:** hard

Administrators must not be able to terminate EC2 instances or delete RDS databases unless they signed in with MFA. Their other administrative actions must not be affected. Which policy approach meets this requirement?

- A. Attach a policy that allows ec2:TerminateInstances and rds:DeleteDBInstance only when aws:SourceIp is the office range.
- B. Remove AdministratorAccess and grant only read permissions.
- C. Use a permissions boundary that allows all actions.
- D. Attach a policy with an explicit Deny on ec2:TerminateInstances and rds:DeleteDBInstance when aws:MultiFactorAuthPresent is false (using BoolIfExists).

---

### Q41
**Task:** 1.1 · **Difficulty:** easy

Which can users reach with a single sign-in through the IAM Identity Center access portal?

- A. Only the management account of the organization
- B. AWS accounts in the organization they are assigned to, and SAML 2.0 business applications such as Microsoft 365 or Salesforce
- C. Only applications hosted on Amazon EC2
- D. Any AWS account, including accounts outside the organization, without assignments

---

### Q42
**Task:** 1.1 · **Difficulty:** easy

Which statement describes AD Connector?

- A. It is a fully managed Microsoft AD that stores users in AWS.
- B. It is a Samba-based directory for small environments.
- C. It replicates on-premises users and password hashes into AWS.
- D. It is a directory gateway that redirects authentication requests to an on-premises Active Directory without caching user information in AWS.

---

### Q43
**Task:** 1.1 · **Difficulty:** easy

An organization keeps the FullAWSAccess SCP attached everywhere and adds SCPs that contain only Deny statements for specific actions. What is this strategy called?

- A. A deny list (blocklist) strategy
- B. An allow list strategy
- C. A permissions boundary strategy
- D. Attribute-based access control

---

### Q44
**Task:** 1.1 · **Difficulty:** medium

A CI/CD role in Account A must deploy resources in Account B by assuming a role there named Deployer. Which configurations are required? (Choose two.)

- A. The Deployer role's trust policy in Account B allows the CI/CD role in Account A to call sts:AssumeRole.
- B. An SCP in Account B that grants sts:AssumeRole to Account A.
- C. A permissions boundary on the Deployer role that names Account A.
- D. A bucket policy in Account B that allows Account A.
- E. The CI/CD role's identity-based policy in Account A allows sts:AssumeRole on the Deployer role ARN.

---

### Q45
**Task:** 1.1 · **Difficulty:** medium

A company has a tag policy that standardizes the Project tag key and its allowed values. Finance now requires that every new EC2 instance must have a Project tag when it is launched; launches without the tag must fail. What should a solutions architect add?

- A. An AWS Config required-tags rule
- B. A CloudWatch alarm on untagged instances
- C. An SCP that denies ec2:RunInstances on instance resources when aws:RequestTag/Project is null
- D. Cost allocation tag activation in the Billing console

---

### Q46
**Task:** 1.1 · **Difficulty:** hard

An SCP denies iam:DeleteRole and iam:UpdateAssumeRolePolicy on the SecurityAudit role in all member accounts so that nobody can tamper with it. The central security automation role, OrgSecurityAdmin, which exists in each account, must still be able to update it. How should the SCP be written?

- A. Add a condition to the Deny statement so that it applies only when aws:PrincipalArn is not like arn:aws:iam::*:role/OrgSecurityAdmin.
- B. Attach a second SCP that allows the actions for OrgSecurityAdmin.
- C. Give OrgSecurityAdmin a permissions boundary that allows the actions.
- D. Move OrgSecurityAdmin to the management account.

---

### Q47
**Task:** 1.1 · **Difficulty:** easy

When AWS Control Tower sets up a full landing zone, which shared accounts does it create in the Security OU by default?

- A. A Network account and a Shared Services account
- B. A Sandbox account and a Production account
- C. A Log Archive account and an Audit account
- D. A Billing account and a Backup account

---

### Q48
**Task:** 1.1 · **Difficulty:** medium

A company enabled IAM Identity Center in its organization's management account. The security team wants day-to-day administration of Identity Center (permission sets and account assignments for member accounts) to happen from a separate identity account, so that as few people as possible need access to the management account. What should a solutions architect do?

- A. Create a second organization instance of Identity Center in the identity account.
- B. Create IAM users for the administrators in the management account with restricted policies.
- C. Use an account instance of Identity Center in the identity account.
- D. Register the identity account as the delegated administrator for IAM Identity Center in AWS Organizations.

---

### Q49
**Task:** 1.1 · **Difficulty:** medium

Which practices for the AWS Organizations management account follow AWS recommendations? (Choose two.)

- A. Run production workloads in the management account to simplify billing.
- B. Restrict access to the management account and use it mainly for billing and organization-wide administration.
- C. Register member accounts as delegated administrators for supported security services.
- D. Attach a restrictive SCP to the management account to protect it.
- E. Share the management account root credentials with all administrators for emergencies.

---

### Q50
**Task:** 1.1 · **Difficulty:** hard

A user in Account A has an identity-based policy allowing sqs:SendMessage on a queue in Account B. The queue policy in Account B allows sqs:SendMessage for principals of Account A. Account A is in an OU whose SCP denies sqs:*. What happens when the user sends a message?

- A. Allowed, because the queue policy in Account B allows it.
- B. Denied, because the SCP that applies to the user's account denies the action.
- C. Allowed, because SCPs don't apply to cross-account requests.
- D. Denied, because cross-account SQS access is not supported.

---

### Q51
**Task:** 1.1 · **Difficulty:** medium

After an acquisition, a company wants to move an account from the acquired company's organization into its own organization. What is the correct process?

- A. Use the MoveAccount API to move the account between the two organizations.
- B. Delete the account and recreate it in the new organization with the same ID.
- C. Have the new organization's management account attach an SCP to the account.
- D. Remove the account from the old organization (making it standalone with its own payment method), then invite it from the new organization and accept the invitation.

---

### Q52
**Task:** 1.1 · **Difficulty:** medium

Which statements about service control policies are correct? (Choose three.)

- A. They apply to the root user of member accounts.
- B. They grant permissions to IAM users and roles in member accounts.
- C. They do not affect users or roles in the management account.
- D. They do not restrict service-linked roles.
- E. They restrict principals from other organizations accessing resources in your accounts.
- F. They can be attached directly to IAM groups.

---

### Q53
**Task:** 1.1 · **Difficulty:** hard

Domain-joined Windows EC2 instances authenticate against the on-premises AD through AD Connector. When the Direct Connect link failed last month, users couldn't sign in to the instances. The company wants domain controllers in AWS that are part of the existing domain, so authentication in AWS keeps working during link outages. What should a solutions architect do?

- A. Deploy a second AD Connector in another Availability Zone.
- B. Create Simple AD and point the instances at it.
- C. Deploy additional domain controllers for the existing domain on EC2 instances in two Availability Zones, and point the AWS workloads at them.
- D. Create AWS Managed Microsoft AD as a new domain with a one-way trust to the on-premises domain.

---

### Q54
**Task:** 1.1 · **Difficulty:** medium

A company uses the Identity Center directory for contractors and wants to add Microsoft Entra ID for employees, keeping both sets of users signing in to the same IAM Identity Center organization instance. What should a solutions architect tell the company?

- A. Identity Center supports both at once; add Entra ID as a second identity source.
- B. An Identity Center instance has one identity source at a time, so contractors should be moved into Entra ID (or another single source) before switching.
- C. Contractors must use IAM users, because Identity Center supports only external IdPs.
- D. Use AD Connector to combine both sources.

---
