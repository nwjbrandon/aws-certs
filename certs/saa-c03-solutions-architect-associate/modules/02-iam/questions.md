# Questions: AWS Identity and Access Management (IAM)

SAA-C03 · Module 02 · 50 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 1.1 · **Difficulty:** easy

A small company opened a new AWS account. The founder has been signing in as the root user every day to create resources. A solutions architect is asked to improve security with minimal disruption. What should the architect recommend?

- A. Keep using the root user but change its password every 30 days.
- B. Create root user access keys so the founder can use the AWS CLI instead of the console.
- C. Create an administrative identity for daily work, enable MFA on the root user, and use the root user only for tasks that require it.
- D. Delete the root user after creating an IAM user with the AdministratorAccess policy.

---

### Q2
**Task:** 1.1 · **Difficulty:** easy

A security review of an AWS account lists hardening actions for the root user. Which actions follow AWS best practices? (Choose two.)

- A. Enable multi-factor authentication on the root user.
- B. Create root user access keys for the deployment pipeline.
- C. Apply an IAM password policy with 90-day expiry to the root user.
- D. Delete any existing root user access keys.
- E. Share the root password with the operations team through a team password manager.

---

### Q3
**Task:** 1.1 · **Difficulty:** easy

Fifteen developers need identical permissions to work with Amazon EC2 and Amazon S3. New developers join every month. What is the MOST manageable way to grant these permissions?

- A. Attach the same inline policy to each developer's IAM user.
- B. Create an IAM group with the required policy and add each developer to the group.
- C. Create one shared IAM user for the whole team.
- D. Give each developer the root user credentials with MFA.

---

### Q4
**Task:** 1.1 · **Difficulty:** medium

An administrator wants to create an IAM group named Engineering that contains the existing Developers and Testers groups, so that one policy on Engineering applies to everyone. What should the administrator do?

- A. Add the Developers and Testers groups as members of the Engineering group.
- B. Convert Developers and Testers into IAM roles and add the roles to Engineering.
- C. Attach the Engineering policy to the account so it applies to all groups.
- D. Attach the shared policy to the Developers and Testers groups (or add each user to Engineering), because IAM groups cannot contain other groups.

---

### Q5
**Task:** 1.1 · **Difficulty:** easy

An IAM user is a member of the Developers group, which allows Amazon EC2 actions, and the Auditors group, which allows read-only access to AWS CloudTrail. The user has no other policies. What permissions does the user have?

- A. The combined permissions of both groups.
- B. Only the permissions of the group the user joined first.
- C. Only the permissions of the group with the most statements.
- D. No permissions, because membership in two groups creates a conflict.

---

### Q6
**Task:** 1.1 · **Difficulty:** medium

An IAM user belongs to a group whose policy allows `s3:*` on all buckets. An administrator also attaches an inline policy to the user that denies `s3:DeleteObject` on the `finance-records` bucket. The user tries to delete an object in `finance-records`. What happens?

- A. The delete succeeds, because the group policy allows all S3 actions.
- B. The delete succeeds, because group policies take priority over inline policies.
- C. The delete is denied, because an explicit deny overrides any allow.
- D. The result depends on which policy was attached most recently.

---

### Q7
**Task:** 1.1 · **Difficulty:** easy

An administrator creates a new IAM user with a console password but attaches no policies and adds the user to no groups. The user signs in and tries to list S3 buckets. What is the result?

- A. The request succeeds, because new users get read-only access by default.
- B. The request is denied, because IAM denies all actions that are not explicitly allowed.
- C. The request succeeds, because S3 buckets are public by default.
- D. The request is denied only if a Deny statement exists for `s3:ListAllMyBuckets`.

---

### Q8
**Task:** 1.1 · **Difficulty:** medium

A team writes an S3 bucket policy and an IAM identity-based policy. Which policy element is required in each statement of the bucket policy but is not used in an identity-based policy?

- A. Effect
- B. Action
- C. Condition
- D. Principal

---

### Q9
**Task:** 1.1 · **Difficulty:** medium

Operations engineers can terminate EC2 instances. The security team wants termination to be allowed only when the engineer has signed in with MFA. Other EC2 actions must keep working without MFA. What should be added to the policy that allows `ec2:TerminateInstances`?

- A. A Condition that requires `aws:MultiFactorAuthPresent` to be true.
- B. A Principal element listing the engineers' MFA device ARNs.
- C. A separate policy that denies all EC2 actions when MFA is absent.
- D. A Resource element that targets only instances tagged `mfa=true`.

---

### Q10
**Task:** 1.1 · **Difficulty:** easy

A company's compliance standard requires IAM user passwords to have at least 14 characters, include numbers and symbols, expire every 90 days, and not reuse the previous five passwords. How can a solutions architect enforce this?

- A. Create an AWS Config rule that resets non-compliant passwords.
- B. Attach an inline policy with password conditions to every IAM user.
- C. Configure the IAM account password policy with these settings.
- D. Require every user to enable MFA, which replaces password rules.

---

### Q11
**Task:** 1.1 · **Difficulty:** medium

After a phishing incident, a company wants MFA for its cloud administrators, who sign in through AWS IAM Identity Center, that resists phishing attacks. Which MFA options supported by AWS meet this requirement? (Choose two.)

- A. A virtual authenticator app that generates six-digit TOTP codes.
- B. A FIDO2 hardware security key such as a USB/NFC key.
- C. A hardware TOTP token that displays a code on a small screen.
- D. One-time codes sent by SMS text message.
- E. A built-in authenticator such as Touch ID or Windows Hello, registered through WebAuthn.

---

### Q12
**Task:** 1.1 · **Difficulty:** easy

A company with 300 IAM users wants to add MFA at the lowest cost. All users have company smartphones. Which MFA option should it choose?

- A. Hardware TOTP tokens shipped to each user.
- B. FIDO2 security keys for every user.
- C. SMS-based codes to each smartphone.
- D. A virtual authenticator app installed on each smartphone.

---

### Q13
**Task:** 1.1 · **Difficulty:** medium

Operators in a secure facility sign in to the AWS console from shared workstations that have USB ports physically disabled. Personal phones are not allowed in the facility. The operators still need MFA. Which MFA device type fits these constraints?

- A. A hardware TOTP token that displays a code the operator types in.
- B. A FIDO2 security key plugged into the workstation.
- C. A virtual authenticator app on the operator's phone.
- D. A passkey synced to the operator's personal phone.

---

### Q14
**Task:** 1.1 · **Difficulty:** medium

Developers need to run AWS CLI commands from their laptops against several AWS accounts. The security team wants to avoid long-lived credentials stored on laptops. What is the MOST secure approach?

- A. Create an IAM user with access keys per developer per account and store them in `~/.aws/credentials`.
- B. Create one IAM user with access keys and share it through an encrypted file.
- C. Use IAM Identity Center so developers sign in with `aws sso login` and receive temporary credentials.
- D. Generate root user access keys and rotate them every week.

---

### Q15
**Task:** 1.1 · **Difficulty:** easy

An application on Amazon EC2 needs to upload files to an S3 bucket. What is the MOST secure way to give the application permissions?

- A. Store an IAM user's access keys in the application's configuration file.
- B. Attach an IAM role with the required S3 permissions to the instance through an instance profile.
- C. Make the bucket public for writes and restrict it with a hard-to-guess name.
- D. Pass the access keys to the instance in user data at launch.

---

### Q16
**Task:** 1.1 · **Difficulty:** easy

A Lambda function must write items to an Amazon DynamoDB table. How should permissions be granted?

- A. Embed an IAM user's access keys in environment variables of the function.
- B. Add a resource-based policy on the DynamoDB table that allows all principals.
- C. Add the function to an IAM group with DynamoDB permissions.
- D. Grant DynamoDB write permissions in the function's execution role.

---

### Q17
**Task:** 1.1 · **Difficulty:** medium

A developer accidentally pushed an IAM user's access key ID and secret access key to a public Git repository. What should the security team do immediately? (Choose two.)

- A. Deactivate and then delete the exposed access key, and issue a new key if one is still needed.
- B. Change the IAM user's console password and leave the key active.
- C. Review AWS CloudTrail for API activity made with the exposed key.
- D. Remove the commit from the repository and take no further action.
- E. Enable versioning on all S3 buckets in the account.

---

### Q18
**Task:** 1.1 · **Difficulty:** medium

An application uses an IAM user's access key. Company policy requires rotating the key every 90 days without application downtime. Which process meets the requirement?

- A. Delete the old key, create a new key, then update the application.
- B. Create a second access key, update the application to use it, deactivate the old key, confirm nothing breaks, then delete it.
- C. Change the IAM user's password, which rotates the access key automatically.
- D. Ask AWS Support to extend the old key's validity while a new one is created.

---

### Q19
**Task:** 1.1 · **Difficulty:** easy

An auditor needs a single report listing every IAM user in the account with whether a password is enabled, whether MFA is active, and when each access key was last rotated and used. Which tool provides this?

- A. IAM access advisor
- B. AWS Trusted Advisor
- C. IAM credential report
- D. IAM Access Analyzer

---

### Q20
**Task:** 1.1 · **Difficulty:** medium

A developer's IAM user has broad permissions granted two years ago. The security team wants to see which AWS services the user has actually accessed, and when, so unused service permissions can be removed. Which feature should they use?

- A. IAM access advisor (last accessed information) for the user
- B. IAM credential report
- C. The IAM account password policy
- D. AWS Organizations service control policies

---

### Q21
**Task:** 1.1 · **Difficulty:** medium

A company wants to find any S3 buckets, KMS keys or IAM roles in its account that grant access to principals outside the company's AWS account. Which service identifies this with the LEAST effort?

- A. IAM credential report
- B. IAM access advisor
- C. Amazon Inspector
- D. IAM Access Analyzer

---

### Q22
**Task:** 1.1 · **Difficulty:** medium

External auditors work in a separate AWS account (account B). They need read-only access to resources in the production account (account A) for one month. The company does not want to create IAM users in account A. What should the solutions architect do?

- A. Share the production account's root credentials with the auditors for the month.
- B. Create a role in account A with read-only permissions and a trust policy that trusts account B; auditors assume the role.
- C. Create an IAM group in account A and add the auditors' account B users to it.
- D. Copy the production resources into account B for the audit.

---

### Q23
**Task:** 1.1 · **Difficulty:** hard

A third-party monitoring vendor needs to read CloudWatch metrics in a customer's AWS account. The vendor serves many customers from its own AWS account. The customer wants to prevent other vendor customers from tricking the vendor into using the customer's role (the confused deputy problem). What should the customer configure?

- A. An IAM user for the vendor with long-term access keys.
- B. A role trusting the vendor account, with permissions restricted by a `aws:SourceIp` condition.
- C. A role trusting the vendor account, with a trust policy condition that requires a unique external ID.
- D. A resource-based policy on CloudWatch metrics that allows `Principal: "*"`.

---

### Q24
**Task:** 1.1 · **Difficulty:** easy

What does a successful AWS STS `AssumeRole` call return to the caller?

- A. Temporary security credentials: an access key ID, a secret access key and a session token, with an expiration time.
- B. A permanent access key pair for the role.
- C. The role's console password.
- D. A copy of the role's permissions policy for the caller to attach to itself.

---

### Q25
**Task:** 1.1 · **Difficulty:** hard

A data processing job runs on an on-premises server, assumes an IAM role through the AWS CLI, and then runs for about 6 hours. The job fails after one hour with expired-credential errors. What is the MOST secure fix?

- A. Create an IAM user with access keys for the job instead of using the role.
- B. Have the job assume a second role from the first role to extend the session.
- C. Attach the AdministratorAccess policy to the role.
- D. Raise the role's maximum session duration to at least 6 hours and request that duration when assuming the role.

---

### Q26
**Task:** 1.1 · **Difficulty:** medium

A company with 4,000 employees manages identities in Microsoft Active Directory. Employees need console and CLI access to 25 AWS accounts based on their AD group membership. The company does not want to create IAM users. Which solution meets these requirements with the LEAST operational overhead?

- A. Create IAM users in each account with the same user names as in AD and sync passwords with a script.
- B. Use IAM Identity Center connected to Active Directory and assign permission sets to AD groups for each account.
- C. Create one IAM user per AD group and share the credentials with group members.
- D. Create cross-account roles in every account and give employees root access to a central account.

---

### Q27
**Task:** 1.1 · **Difficulty:** easy

A reporting tool needs to read objects in one S3 bucket named `sales-reports`. Which policy follows the principle of least privilege?

- A. Allow `s3:GetObject` (and `s3:ListBucket` if needed) on the `sales-reports` bucket and its objects only.
- B. Attach the AWS managed `AmazonS3FullAccess` policy.
- C. Allow `s3:*` on `arn:aws:s3:::sales-reports/*`.
- D. Allow `s3:GetObject` on `*`.

---

### Q28
**Task:** 1.1 · **Difficulty:** medium

A platform team wrote a set of least-privilege permissions for application roles. The same permissions must be attached to 40 roles, changes must apply to all of them at once, and the team wants to roll back a bad change quickly. Which policy type should they use?

- A. An inline policy copied into each role.
- B. The AWS managed `PowerUserAccess` policy.
- C. A resource-based policy on each resource the roles use.
- D. A customer managed policy attached to all 40 roles.

---

### Q29
**Task:** 1.1 · **Difficulty:** medium

A security engineer creates a break-glass role whose special permissions must never be accidentally attached to another identity. The permissions should be deleted automatically if the role is deleted. Which policy type fits best?

- A. An AWS managed policy.
- B. A customer managed policy shared with other roles.
- C. An inline policy embedded in the role.
- D. A service control policy.

---

### Q30
**Task:** 1.1 · **Difficulty:** hard

A company lets its developers create IAM roles for their Lambda functions. The security team must ensure that no role a developer creates can ever have more permissions than a defined set (for example, no IAM or billing access), even if the developer attaches `AdministratorAccess`. What should the security team implement?

- A. A permissions boundary, and a developer policy that only allows creating roles when that boundary is attached.
- B. An IAM group for developers with a deny on `iam:CreateRole`.
- C. A password policy that requires MFA for developers.
- D. IAM access advisor reviews of every new role each month.

---

### Q31
**Task:** 1.1 · **Difficulty:** medium

A developer has a policy that allows `ec2:RunInstances`. When the developer tries to launch an instance with an existing IAM role attached, the request fails with an authorization error. Launching without a role works. What permission is missing?

- A. `sts:AssumeRole` on the role.
- B. `iam:PassRole` on the role.
- C. `iam:CreateRole`.
- D. `ec2:AssociateAddress`.

---

### Q32
**Task:** 1.1 · **Difficulty:** easy

Five operations engineers share one IAM user called `ops` with a single password. After a production change causes an outage, the company cannot tell who made it. What should a solutions architect recommend?

- A. Rotate the `ops` password weekly.
- B. Enable MFA on the `ops` user and share the device.
- C. Turn on S3 server access logging.
- D. Give each engineer an individual identity (for example through IAM Identity Center) and stop sharing credentials.

---

### Q33
**Task:** 1.1 · **Difficulty:** hard

An analytics team in account B needs to read objects from an S3 bucket in account A. The company does not want the team to switch roles. Which steps are required? (Choose two.)

- A. Add the team's IAM users to a group in account A.
- B. Add a bucket policy in account A that allows `s3:GetObject` for account B (or its specific role) as the Principal.
- C. Create an IAM user in account A for each team member.
- D. Enable S3 Cross-Region Replication from account A to account B.
- E. Attach an IAM policy in account B that allows the team's identities `s3:GetObject` on the account A bucket.

---

### Q34
**Task:** 1.1 · **Difficulty:** easy

An administrator on a locked-down corporate laptop cannot install software but needs to run a few AWS CLI commands. The administrator is already signed in to the AWS Management Console. What is the quickest secure option?

- A. Create access keys and run the commands from a public computer.
- B. Ask a colleague to run the commands with their credentials.
- C. Use AWS CloudShell from the console.
- D. Launch an EC2 instance and store the administrator's access keys on it.

---

### Q35
**Task:** 1.1 · **Difficulty:** medium

A Python application using the AWS SDK (boto3) runs on an EC2 instance that has an IAM role attached. The application code does not contain any credentials. How does the SDK get credentials?

- A. The SDK's default credential provider chain retrieves temporary role credentials from the instance metadata service, and they are refreshed automatically.
- B. The SDK reads the root user's access keys from the instance.
- C. The SDK prompts for a username and password at startup.
- D. The SDK cannot call AWS without access keys in the code, so the calls fail.

---

### Q36
**Task:** 1.1 · **Difficulty:** medium

During a review, a solutions architect finds that an administrator ran `aws configure` on several production EC2 instances with the administrator's personal access keys so scripts could call AWS. What is the MOST secure fix?

- A. Encrypt the `~/.aws/credentials` files on each instance.
- B. Replace the personal keys with a shared IAM user's keys.
- C. Move the keys into environment variables in the scripts.
- D. Attach an IAM role with only the needed permissions to the instances, remove the stored keys, and deactivate them.

---

### Q37
**Task:** 1.1 · **Difficulty:** medium

A company is writing an IAM standard for new AWS accounts. Which practices should be included? (Choose three.)

- A. Use the root user for billing tasks each month to keep IAM users limited.
- B. Require MFA for all human users.
- C. Grant least-privilege permissions and refine them over time.
- D. Store application access keys in source code so they are version controlled.
- E. Use IAM roles to give workloads temporary credentials.
- F. Create one administrator IAM user and share it with the cloud team.

---

### Q38
**Task:** 1.1 · **Difficulty:** easy

A policy statement contains `"Action": "ec2:Describe*"` with `"Effect": "Allow"` and `"Resource": "*"`. What does it allow?

- A. All EC2 actions on all resources.
- B. Every EC2 API action whose name begins with `Describe`, such as `DescribeInstances`.
- C. Only the `DescribeInstances` action.
- D. Describe actions for every AWS service.

---

### Q39
**Task:** 1.1 · **Difficulty:** hard

A company stores user files in one S3 bucket under prefixes named after each IAM user (for example `home/alice/`). The administrator wants one policy, attached to a group, that lets each user access only their own prefix. Which approach meets this requirement?

- A. Write a separate inline policy for every user.
- B. Create a bucket per user and grant access with bucket policies.
- C. Use the `${aws:username}` policy variable in the Resource element of the group policy.
- D. Use a `Principal` element listing all users in the group policy.

---

### Q40
**Task:** 1.1 · **Difficulty:** hard

A company uses a single AWS account without AWS Organizations. Data protection rules say developers may create resources only in eu-west-1 and eu-central-1. Global services such as IAM must keep working. What should the solutions architect do?

- A. Attach a policy to the developers' group that denies actions when `aws:RequestedRegion` is not one of the two approved Regions, excluding global services.
- B. Disable all other Regions by deleting their default VPCs.
- C. Create a separate IAM user per Region.
- D. Configure the IAM password policy to block sign-in from other Regions.

---

### Q41
**Task:** 1.1 · **Difficulty:** hard

An IAM policy allows sensitive actions only when `aws:MultiFactorAuthPresent` is true. A user with an MFA device configured runs AWS CLI commands using their long-term access keys and receives access denied errors. What should the user do?

- A. Add the MFA device ARN to `~/.aws/config` and run the commands again with the same keys.
- B. Sign in to the console with MFA, which also authorizes CLI calls made with access keys.
- C. Ask an administrator to remove the condition for CLI access.
- D. Call `aws sts get-session-token` with the MFA serial number and code, then use the returned temporary credentials.

---

### Q42
**Task:** 1.1 · **Difficulty:** medium

A company uses AWS Organizations with 200 member accounts. The security team wants a preventive control, applied centrally from the management account, that stops the root user of any member account from performing actions, even if that root user's credentials are compromised. What should the team use?

- A. An IAM password policy applied from the management account.
- B. A service control policy (SCP) attached to the member accounts' OUs that denies all actions when the principal is the account's root user.
- C. A separate IAM user in each member account with the AdministratorAccess policy.
- D. IAM access advisor on each member account.

---

### Q43
**Task:** 1.1 · **Difficulty:** easy

In Amazon EC2, what is used to pass an IAM role to an instance so applications on it can use the role's credentials?

- A. A key pair
- B. A security group
- C. An instance profile
- D. An Elastic IP address

---

### Q44
**Task:** 1.1 · **Difficulty:** hard

An IAM user in account B has a policy that allows `sts:AssumeRole` on `arn:aws:iam::111122223333:role/DataReader` in account A. When the user tries to assume the role, the call fails with "not authorized to perform sts:AssumeRole". What is the MOST likely cause?

- A. The role's trust policy in account A does not list account B (or the user) as a trusted principal.
- B. The user is missing the `iam:PassRole` permission.
- C. The role has no permissions policy attached.
- D. Cross-account roles only work in the same Region as the user.

---

### Q45
**Task:** 1.1 · **Difficulty:** easy

A developer created an access key last month, saved only the access key ID, and has now lost the secret access key. How can the developer get working credentials?

- A. Download the secret again from the IAM console.
- B. Ask AWS Support to recover the secret access key.
- C. Use the access key ID alone, which is enough for the AWS CLI.
- D. Create a new access key, then deactivate and delete the old one.

---

### Q46
**Task:** 1.1 · **Difficulty:** easy

An internal audit team needs read access to the configuration of most AWS services in an account. The administrator wants to grant this quickly with permissions that AWS keeps up to date as services add new actions. What should the administrator attach to the auditors' group?

- A. The AWS managed `AdministratorAccess` policy.
- B. A customer managed policy written from scratch listing every Describe action.
- C. An AWS managed job function policy such as `SecurityAudit` or `ViewOnlyAccess`.
- D. An inline policy on each auditor's user that allows `*:*` with a Deny on write actions.

---

### Q47
**Task:** 1.1 · **Difficulty:** medium

A team notices a role named `AWSServiceRoleForElasticLoadBalancing` in its account that it did not create, and cannot edit its permissions. What is this role?

- A. A role created by an attacker that must be deleted immediately.
- B. A service-linked role predefined by the service, which only that service can assume.
- C. A cross-account role for AWS Support staff.
- D. The root user's default role.

---

### Q48
**Task:** 1.1 · **Difficulty:** medium

An application role has had the `AdministratorAccess` policy for six months. The security team wants a least-privilege policy based on the API actions the role actually called, with the LEAST manual effort. CloudTrail is enabled. What should the team do?

- A. Read the credential report and write a new policy by hand.
- B. Remove all permissions and add them back one at a time when errors appear.
- C. Attach the `ReadOnlyAccess` policy instead.
- D. Use IAM Access Analyzer policy generation to create a policy from the role's CloudTrail activity.

---

### Q49
**Task:** 1.1 · **Difficulty:** medium

A user's identity policy allows `s3:GetObject` on a bucket. The bucket policy contains a statement that denies all S3 actions when `aws:SecureTransport` is false. The user downloads an object using plain HTTP. What happens?

- A. The request succeeds because the identity policy allows it.
- B. The request succeeds because bucket policies apply only to other accounts.
- C. The request is denied because the explicit deny in the bucket policy applies.
- D. The request is redirected to HTTPS automatically.

---

### Q50
**Task:** 1.1 · **Difficulty:** medium

Which statements about IAM roles are correct? (Choose two.)

- A. A role has a long-term password that users enter to switch to it.
- B. A role's trust policy defines which principals can assume it.
- C. Roles can be added to IAM groups to share permissions.
- D. A role can be assumed by AWS services, by users in the same or another account, and by federated identities.
- E. Credentials obtained from a role never expire.

---
