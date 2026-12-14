# Answers: Other Services: CloudFormation, SES, Pinpoint, Systems Manager, Cost Explorer, Outposts, Batch, AppFlow, Amplify

SAA-C03 · Module 28 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** CloudFormation templates are declarative infrastructure as code. Keeping them in version control means every change is reviewed, and deploying the same template (with parameters) as one stack per environment gives identical, repeatable environments.

**Why not the others:**
- A: A golden AMI standardises the instance image only. It does not define the VPC, load balancers, databases, or other resources, and nothing is code-reviewed.
- C: Imperative CLI scripts run on instances are fragile and do not manage resource dependencies, updates, or deletion. Run Command is for running commands inside the OS, not provisioning infrastructure.
- D: Copying console settings by hand is exactly the manual process that causes drift, and Beanstalk covers only the application platform.

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html

---

### Q2
**Answer:** A

**Why A:** StackSets deploy one template to many accounts and Regions. With service-managed permissions (AWS Organizations integration) and automatic deployment turned on for an OU, StackSets deploys the stack to new accounts when they join the OU, with no custom code.

**Why not the others:**
- B: It works, but you must build and maintain the event rule, Lambda code, cross-account roles, and Region loops yourself. That is more overhead than a built-in feature.
- C: Service Catalog lets users self-serve approved products, but relies on each account owner to launch the baseline, so it is not enforced or automatic.
- D: A nightly Automation run is a custom scheduler, does not track the resources as stacks, and leaves new accounts unprotected until the next run.

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html

---

### Q3
**Answer:** C

**Why C:** A CloudFormation service role holds the permissions to create the stack's resources. Developers only need permissions on CloudFormation and `iam:PassRole` for that specific role. CloudFormation uses the role for all stack operations, so developers cannot create the resources outside CloudFormation.

**Why not the others:**
- A: AdministratorAccess is the opposite of least privilege. Termination protection only stops stack deletion.
- B: Developers would still hold direct permissions to create the resources. A stack policy controls updates to stack resources, not IAM permissions.
- D: Root user credentials must never be used for routine work, whether or not they are stored in Secrets Manager.

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html

---

### Q4
**Answer:** D

**Why D:** A change set compares the new template with the running stack and lists every add, modify, and remove action. For modifications it shows whether replacement is True, False, or Conditional, so the team sees whether the DB instance would be replaced before anything runs.

**Why not the others:**
- A: Drift detection compares live resources with the current template. It says nothing about what a new template would do.
- B: Termination protection only blocks deleting the whole stack. It does not preview or prevent replacements during updates.
- C: A second stack creates duplicate (and costly) resources, and comparing outputs does not reveal replacement behaviour in the existing stack.

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets.html

---

### Q5
**Answer:** A

**Why A:** Drift detection compares each supported stack resource's actual configuration with the expected template configuration and reports resources as IN_SYNC, MODIFIED, or DELETED, with property-level differences.

**Why not the others:**
- B: Change sets preview the effect of a template update. They do not detect out-of-band console edits.
- C: Stack policies restrict which resources a stack update may change. They do not detect manual changes, which bypass CloudFormation entirely.
- D: StackSets deploy stacks to multiple accounts and Regions. They are not a comparison tool (although each stack instance can be checked for drift).

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html

---

### Q6
**Answer:** B

**Why B:** `DeletionPolicy: Snapshot` tells CloudFormation to take a final snapshot of the DB instance before deleting it. The instance stops costing money, and the data can be restored later.

**Why not the others:**
- A: Retain keeps the DB instance running after the stack is deleted, which fails the "without keeping the DB instance running" requirement and keeps incurring cost.
- C: Termination protection would block the weekly deletion that the process depends on.
- D: Automated backups are deleted with the DB instance by default, and the retention period does not create a final snapshot on stack deletion.

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-deletionpolicy.html

---

### Q7
**Answer:** D

**Why D:** A CreationPolicy makes CloudFormation wait for a number of success signals within a timeout. The instance runs `cfn-signal` with the exit code of its configuration step (often after `cfn-init`). A failure signal or timeout fails the resource, and the stack rolls back.

**Why not the others:**
- A: DependsOn only controls creation order between resources. It does not wait for software inside an instance.
- B: Status checks report hardware and OS reachability, not application installation, and an alarm does not hold up stack creation.
- C: A stack timeout limits how long creation may take. It does not make CloudFormation wait for the instance to report success.

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-creationpolicy.html

---

### Q8
**Answer:** C

**Why C:** A Lambda-backed custom resource receives Create, Update, and Delete events from CloudFormation. The function can empty the bucket on Delete and call the third-party API on Create, then signal success or failure back to the stack.

**Why not the others:**
- A: Stack policies only control updates to stack resources. They cannot change S3's rule that a bucket must be empty before deletion.
- B: Outputs and ImportValue share values between stacks. They do not run logic.
- D: Delete is already the default policy. It is the reason deletion is attempted, and it still fails on a non-empty bucket.

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-custom-resources.html

---

### Q9
**Answer:** B

**Why B:** AWS Infrastructure Composer (formerly AWS Application Composer) shows CloudFormation templates as a visual canvas of resources and connections and lets you build or edit templates by drag and drop. It is also available inside the CloudFormation console.

**Why not the others:**
- A: AWS Config records relationships between deployed resources for compliance. It does not edit templates.
- C: Application Signals monitors application performance. It does not model infrastructure.
- D: Trusted Advisor checks accounts against best practices. It does not visualise templates.

**Ref:** https://docs.aws.amazon.com/infrastructure-composer/latest/dg/what-is-composer.html

---

### Q10
**Answer:** D

**Why D:** Because the whole environment is in one template and the data is reseeded each morning, deleting the stack at night and recreating it removes every hourly charge (ALB, NAT gateways, EC2, database) for about 70% of the week. Infrastructure as code makes this safe and repeatable.

**Why not the others:**
- A: A Savings Plan lowers the hourly rate but still charges the commitment 24/7, and it does nothing for the ALB or NAT gateway charges.
- B: Instance Scheduler stops EC2 (and RDS) but the ALB and NAT gateways keep charging every hour. It saves less than removing everything.
- C: Burstable instances may cut compute cost slightly but still run 168 hours a week, and the other resources are unchanged.

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html

---

### Q11
**Answer:** A

**Why A:** Amazon SES is built for application email at scale: transactional and marketing email in HTML, sending from your own verified domain, and tracking of deliveries, bounces, and complaints.

**Why not the others:**
- B: SNS email subscriptions send plain notification messages to subscribed endpoints that must confirm the subscription. They are not suitable for personalised customer email from your own domain.
- C: WorkMail is a business mailbox and calendar service for employees, not a high-volume sending service.
- D: SQS is a message queue. It does not deliver email.

**Ref:** https://docs.aws.amazon.com/ses/latest/dg/Welcome.html

---

### Q12
**Answer:** B, D

**Why B and D:** DKIM adds a cryptographic signature that proves the domain authorised the message and that it was not altered. Easy DKIM publishes the keys through CNAME records. SPF (with a custom MAIL FROM domain) tells receivers which servers may send for the domain. Together, and with DMARC, they are the standard way to improve inbox placement.

**Why not the others:**
- A: Encrypting template storage at rest has no effect on how receiving servers judge messages.
- C: Sending from a self-managed EC2 server loses SES's reputation management, and EC2 restricts outbound port 25 by default. It makes deliverability worse.
- E: An ACM certificate on an ALB secures web traffic to the application, not email authentication.

**Ref:** https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim.html

---

### Q13
**Answer:** C

**Why C:** SES configuration sets publish detailed sending events (send, delivery, bounce, complaint, open, click, and more) to event destinations. A Firehose destination streams them into S3 with no code, ready for Athena.

**Why not the others:**
- A: GetSendStatistics returns aggregated counts, not per-message events, and polling adds code and delay.
- B: CloudTrail records SES API calls such as SendEmail, not delivery outcomes, opens, or clicks.
- D: SES does not publish to SQS directly as an event destination, and an EC2 consumer adds servers to manage.

**Ref:** https://docs.aws.amazon.com/ses/latest/dg/monitor-using-event-publishing.html

---

### Q14
**Answer:** B

**Why B:** SES email receiving accepts mail for your verified domain. A receipt rule action writes the full raw message, including attachments, to S3, and an S3 event (or a Lambda action in the rule) triggers serverless processing.

**Why not the others:**
- A: A self-managed mail server needs patching, scaling, and spam handling, and cron processing is not immediate.
- C: SNS email subscriptions send messages out to addresses. They cannot receive inbound email or attachments.
- D: Manual downloading is not automated, and WorkMail plus FSx adds cost and human effort.

**Ref:** https://docs.aws.amazon.com/ses/latest/dg/receiving-email.html

---

### Q15
**Answer:** D

**Why D:** New SES accounts start in the sandbox in each Region. In the sandbox you can send only to verified identities (or the mailbox simulator), with low daily quotas. Requesting production access removes the restriction.

**Why not the others:**
- A: The verified address already receives mail, so the sending channel works. Port blocking would affect all recipients.
- B: Missing DKIM affects deliverability and spam placement, not whether SES accepts the recipient.
- C: Shared IPs are the default and are fine for most senders. A dedicated IP does not lift sandbox limits.

**Ref:** https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html

---

### Q16
**Answer:** C

**Why C:** Two-way SMS on a dedicated origination number delivers customer replies to a destination such as an SNS topic, where the application processes them. It also sends transactional OTP messages. This capability has existed for years as the Amazon Pinpoint SMS channel. In 2024, AWS renamed Pinpoint's SMS, voice and push features to AWS End User Messaging. The capability is the same under either name. Pinpoint closed to new customers in May 2025, and its engagement features ended on 30 Oct 2026, so new designs use the End User Messaging name.

**Why not the others:**
- A: Campaigns and journeys are marketing engagement tools, not an OTP and reply channel, and they are no longer offered.
- B: SNS can send one-way SMS, but it cannot receive customer replies by itself.
- D: SES handles email, not SMS. There is no SMS receipt rule.

**Ref:** https://docs.aws.amazon.com/sms-voice/latest/userguide/two-way-sms.html

---

### Q17
**Answer:** A

**Why A:** Session Manager opens shell sessions through the SSM Agent over outbound HTTPS. There are no inbound ports, no bastion, and no SSH keys. Access is controlled with IAM, and session activity can be logged to S3 or CloudWatch Logs, with API calls recorded in CloudTrail.

**Why not the others:**
- B: EC2 Instance Connect still uses SSH on port 22 and, as described, needs public IPs. It removes key management but not the open port.
- C: Client VPN still relies on SSH, port 22, and keys inside the VPN, and it does not log commands.
- D: Forwarding port 22 through an NLB keeps SSH exposed and keeps key management.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html

---

### Q18
**Answer:** C, E

**Why C and E:** A managed node needs a network path to the Systems Manager endpoints. Without NAT or internet access, that means interface VPC endpoints for `ssm`, `ssmmessages`, and `ec2messages`, with an endpoint security group allowing HTTPS from the instances. The node also needs IAM permissions, such as AmazonSSMManagedInstanceCore through an instance profile or the account-wide Default Host Management Configuration.

**Why not the others:**
- A: A DynamoDB gateway endpoint does not reach the Systems Manager APIs. (An S3 gateway endpoint can help with patching and logs, but it is not what registers the node.)
- B: Session Manager does not use inbound port 22, and opening it to the internet weakens security without fixing anything.
- D: Elastic IPs do nothing in a subnet with no internet gateway route.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/setup-create-vpc.html

---

### Q19
**Answer:** B

**Why B:** Run Command runs an SSM document (such as AWS-RunShellScript) on targets selected by tag. Its concurrency control (number or percentage) and error threshold settings stop the run when too many instances fail, and output can be written to S3. No SSH is needed.

**Why not the others:**
- A: Session Manager gives interactive sessions one at a time. It is not a fleet execution tool with rate controls.
- C: User data runs only at first boot (by default), so already running instances will not execute the script.
- D: Lambda over SSH breaks the no-SSH rule and requires custom concurrency and error handling.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html

---

### Q20
**Answer:** D

**Why D:** Patch Manager applies patch baselines to Windows, Linux, and macOS nodes on EC2 and on premises. A Maintenance Window gives the fixed Sunday schedule and duration, and patch compliance data shows which nodes are missing patches.

**Why not the others:**
- A: Replacing AMIs every month does not work for on-premises servers and adds a lot of effort.
- B: AWS Config evaluates compliance. Its managed rules do not install patches on their own.
- C: Amazon Inspector finds vulnerabilities but does not install patches.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html

---

### Q21
**Answer:** C

**Why C:** The AWS Config managed rule for restricted SSH (incoming SSH disabled) flags security groups that allow 0.0.0.0/0 on port 22. Automatic remediation then runs a Systems Manager Automation runbook, such as one that removes the offending rule, within minutes and with no servers.

**Why not the others:**
- A: Flow logs only show traffic after it happens, and an alert is not a fix.
- B: Inspector findings plus a ticket depend on a person, so they are not automatic correction.
- D: A weekly manual review is neither automatic nor fast.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/remediation.html

---

### Q22
**Answer:** A

**Why A:** Systems Manager Automation runbooks chain AWS API steps (for example `aws:changeInstanceState`, `aws:createImage`, `aws:executeAwsApi`) with built-in waits and error handling. An EventBridge rule can start the runbook directly, so very little custom code is needed.

**Why not the others:**
- B: Run Command runs inside the instance OS. A script that stops its own instance cannot then continue to create the image and restart it.
- C: A polling cron server is custom infrastructure to maintain and a single point of failure.
- D: Batch is for compute jobs. Using a container to call the CLI adds a compute environment and code for no benefit over Automation.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-automation.html

---

### Q23
**Answer:** B

**Why B:** Non-EC2 machines are registered through a hybrid activation. Installing the SSM Agent with the activation code and ID registers each VM as a managed node (with an `mi-` ID) that can use Patch Manager, Run Command, and Session Manager.

**Why not the others:**
- A: Migration is not required. Systems Manager supports on-premises servers directly.
- C: The CloudWatch agent collects metrics and logs. It does not register nodes with Systems Manager, and instance profiles apply only to EC2.
- D: Systems Manager needs outbound HTTPS from the agent, not inbound SSH. A VPN is optional, and port 22 is irrelevant.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/activations.html

---

### Q24
**Answer:** C

**Why C:** Cost Explorer shows cost and usage by service, linked account, tag, and other dimensions at monthly or daily granularity for past periods, and it includes a built-in forecast, all in the console with no pipeline.

**Why not the others:**
- A: Compute Optimizer gives rightsizing recommendations, not cost history or forecasts.
- B: Pricing Calculator estimates the cost of planned architectures, not actual historical spend.
- D: Billing alarms notify on estimated charges crossing a threshold. They do not provide breakdowns or forecasts.

**Ref:** https://docs.aws.amazon.com/cost-management/latest/userguide/ce-what-is.html

---

### Q25
**Answer:** D

**Why D:** Cost Explorer analyses past usage and recommends a Savings Plans hourly commitment and term. A Compute Savings Plan applies across EC2 (any family, size, Region, OS), Fargate, and Lambda, which matches the expected changes.

**Why not the others:**
- A: Compute Optimizer does not recommend purchases, and Standard RIs lock in an instance family and Region and do not cover Fargate or Lambda.
- B: A coverage budget alerts when coverage drops. It does not recommend a commitment amount.
- C: Rightsizing helps but does not size a commitment, and Spot is for interruption-tolerant work, not a steady baseline.

**Ref:** https://docs.aws.amazon.com/savingsplans/latest/userguide/sp-recommendations.html

---

### Q26
**Answer:** A

**Why A:** Cost Explorer can show hourly and resource-level data, such as individual EC2 instance IDs, for the last 14 days once it is enabled in Cost Explorer preferences (at a small extra charge). This answers "which instance, which hour" in the console with the least setup.

**Why not the others:**
- B: A Cost and Usage Report has hourly, resource-level detail, but loading and querying it in Redshift is far more setup. It also covers only data from after the report is created.
- C: Billing alarms alert on estimated total charges. They do not break costs down by resource or hour.
- D: Budgets track against a target and alert. They do not provide hourly, per-resource analysis.

**Ref:** https://docs.aws.amazon.com/cost-management/latest/userguide/ce-granular-data.html

---

### Q27
**Answer:** B, E

**Why B and E:** To see costs by team, each bucket needs a tag with the team name, and the tag key must be activated as a user-defined cost allocation tag in the Billing and Cost Management console. After activation (allow up to about 24 hours), Cost Explorer can group and filter by the tag.

**Why not the others:**
- A: Storage Lens gives usage and activity metrics, not cost allocation in Cost Explorer.
- C: Requester Pays moves request and transfer charges to the requester's account. It does not split costs by team inside one account.
- D: Server access logs record requests. They are not a cost allocation mechanism.

**Ref:** https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html

---

### Q28
**Answer:** B

**Why B:** Cost Explorer forecasting uses machine learning on historical usage to project future spend. Since November 2025 the horizon is up to 18 months (it was 12 months before), so a 12-month period is covered under either limit.

**Why not the others:**
- A: Pricing Calculator estimates costs for architectures you enter by hand. It does not project from your actual history.
- C: Compute Optimizer recommends resource sizes. It does not forecast total spend.
- D: Trusted Advisor flags savings opportunities. It does not forecast spend.

**Ref:** https://docs.aws.amazon.com/cost-management/latest/userguide/ce-forecast.html

---

### Q29
**Answer:** D

**Why D:** Cost Anomaly Detection learns each account's normal spend patterns with machine learning and flags unusual spikes, with no static thresholds to define. It sends alerts through email or SNS and gives a root-cause analysis (service, account, Region, usage type).

**Why not the others:**
- A: Budgets alert on thresholds you define. With volatile spend, a fixed threshold is either noisy or too late.
- B: Trusted Advisor finds idle or underused resources but does not detect sudden spend anomalies.
- C: Saved reports need someone to look at them. They do not detect or alert.

**Ref:** https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html

---

### Q30
**Answer:** C

**Why C:** Cost Anomaly Detection uses machine learning to learn each tag value's normal spending pattern, so nobody sets thresholds. A cost allocation tag monitor evaluates the tag values separately, and alert subscriptions through SNS can route alerts to owners. This has worked since the service launched. In November 2025, AWS managed monitors were extended to tags, and they also pick up new tag values automatically.

**Why not the others:**
- A: Budgets need a threshold for every cost center, created and maintained by hand. They alert on thresholds rather than unusual patterns.
- B: CloudWatch billing alarms work on total estimated charges (optionally by service) with fixed thresholds. They cannot be split by cost allocation tag.
- D: A daily report puts the work of finding anomalies on people, and it is not an alert.

**Ref:** https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html

---

### Q31
**Answer:** C, E

**Why C and E:** A fixed dollar limit on actual spend is the job of an AWS Budgets cost budget with an alert threshold. Unexpected daily jumps in a single service, even when the total is low, are what a Cost Anomaly Detection service monitor finds.

**Why not the others:**
- A: Compute Optimizer recommends rightsizing. It does not send spend alerts.
- B: A forecast projects spend but does not notify anyone when a limit is passed.
- D: Service limits checks monitor quota usage, not cost.

**Ref:** https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html

---

### Q32
**Answer:** A

**Why A:** AWS Outposts puts AWS-managed racks running EC2, EBS, ECS, and other services in the customer's own facility, with the same APIs and tools as the Region. That gives very low latency to local systems and keeps data on premises.

**Why not the others:**
- B: Local Zones are AWS facilities in metro areas. Data would leave the company's premises, and latency to the factory floor is higher.
- C: Wavelength Zones sit in carrier 5G networks for mobile-device latency, not in the customer's facility.
- D: Snowball Edge is for edge compute and data transfer in disconnected sites. It does not offer the full EC2/EBS/ECS experience as permanent infrastructure.

**Ref:** https://docs.aws.amazon.com/outposts/latest/userguide/what-is-outposts.html

---

### Q33
**Answer:** B, E

**Why B and E:** With Outposts, the customer is responsible for the facility: physical security and access control, power, cooling, and network connectivity, including a reliable service link to the parent Region.

**Why not the others:**
- A: AWS replaces failed hardware components as part of the managed service.
- C: AWS maintains and updates the Outposts infrastructure software.
- D: AWS monitors the health of the Outposts hardware remotely.

**Ref:** https://docs.aws.amazon.com/outposts/latest/userguide/what-is-outposts.html

---

### Q34
**Answer:** D

**Why D:** S3 on Outposts provides S3 object storage on the Outpost itself, accessed through the S3 API with access points. Data stays on premises, which meets the residency requirement.

**Why not the others:**
- A: A Regional bucket stores the data in AWS data centers outside the facility. Object Lock is about immutability, not location.
- B: S3 File Gateway stores data in S3 in the Region, and it exposes file protocols rather than the S3 API to the application.
- C: EBS volumes are block storage. The application would have to change from the S3 API to a file system.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/s3-outposts/S3onOutposts.html

---

### Q35
**Answer:** B

**Why B:** An Outpost has only the capacity you ordered, so resilience must be planned: order spare (N+1) capacity and use a spread placement group so that instances sit on different hosts (or racks). Losing one host then leaves enough capacity locally.

**Why not the others:**
- A: Auto Scaling can only launch into free capacity. Without planned spare capacity on the Outpost, replacements cannot launch.
- C: Launching in the Region would break the latency requirement that put the workload on premises.
- D: Dedicated Hosts in the Region do not run the application locally.

**Ref:** https://docs.aws.amazon.com/outposts/latest/userguide/what-is-outposts.html

---

### Q36
**Answer:** C

**Why C:** AWS Batch queues the jobs, provisions and scales compute automatically, and can use Spot Instances in a managed compute environment, which gives the lowest cost for flexible, restartable jobs. There is no service-imposed limit on job duration.

**Why not the others:**
- A: A Lambda invocation is limited to 15 minutes (30 minutes for on-demand functions since November 2026). Jobs of 10 to 12 hours do not fit either limit.
- B: An ECS service keeps a fixed number of tasks running all the time. It is designed for long-running services, not queued jobs, and it uses On-Demand Fargate pricing.
- D: A fixed On-Demand fleet with cron is more expensive and must be managed and scaled by hand.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html

---

### Q37
**Answer:** A

**Why A:** Batch multi-node parallel jobs launch several EC2 instances as one job, with a main node and child nodes that can talk to each other. This is designed for tightly coupled HPC workloads such as MPI.

**Why not the others:**
- B: Array jobs run many independent copies. The children do not communicate with each other.
- C: Lambda cannot run tightly coupled MPI across nodes, and its timeout is far too short.
- D: ECS services keep long-running tasks up. They do not schedule all the nodes of an MPI job together, and spreading across AZs adds latency between nodes.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/multi-node-parallel-jobs.html

---

### Q38
**Answer:** D

**Why D:** An array job is submitted once and fans out into up to 10,000 child jobs. Each child gets the environment variable `AWS_BATCH_JOB_ARRAY_INDEX`, which it can use to pick its item from the manifest. For 50,000 images you would submit a few array jobs (or batch several images per child), still tracked as a handful of parents.

**Why not the others:**
- A: Multi-node parallel jobs are for tightly coupled work, are limited to a small number of nodes, and are not meant for independent tasks.
- B: Tens of thousands of separate jobs with chained dependencies would run in sequence and be hard to track.
- C: One job processing everything in sequence wastes parallelism and would take months.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/array_jobs.html

---

### Q39
**Answer:** B, D

**Why B and D:** SPOT_PRICE_CAPACITY_OPTIMIZED chooses Spot pools that are least likely to be interrupted, at a low price. Allowing many instance types and families gives it more pools to choose from, which reduces both interruptions and waiting. A retry strategy (attempts, optionally with evaluateOnExit rules) automatically reruns jobs that a Spot reclaim interrupts.

**Why not the others:**
- A: The timeout is not the cause. Jobs fail because Spot capacity is reclaimed.
- C: Limiting the environment to one AZ reduces the available Spot pools and makes interruptions and waiting worse.
- E: On-Demand would improve reliability but drops the Spot savings the company wants to keep.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/allocation-strategies.html

---

### Q40
**Answer:** B

**Why B:** An EventBridge rule can submit an AWS Batch job directly when an object is created. A Fargate compute environment runs the container with no servers or clusters to manage, has no job duration limit, and supports up to 120 GB of memory per job, so 30 GB fits.

**Why not the others:**
- A: Lambda memory tops out at 10,240 MB, below the 30 GB needed. Two to three hours is also longer than the Lambda timeout, whether you count the old 15-minute or the November 2026 30-minute limit for on-demand functions.
- C: A polling EC2 fleet means managing instances, AMIs, and scaling.
- D: A continuously running EMR cluster costs money when idle and is built for distributed data processing, not single containers.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/batch-cwe-target.html

---

### Q41
**Answer:** C

**Why C:** Lambda caps each invocation with a short timeout (15 minutes for years, raised to 30 minutes for on-demand functions in November 2026), and runs supported runtimes or container images. Batch runs any Docker image, and AWS Batch imposes no maximum duration (you can set an optional job timeout).

**Why not the others:**
- A: Lambda cannot run anywhere near 24 hours per invocation, and Batch jobs are not limited to 1 hour.
- B: Batch runs any container image, so it is not limited to Lambda runtimes.
- D: Batch can use EC2 On-Demand, EC2 Spot, Fargate, or EKS. It is not serverless only.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html

---

### Q42
**Answer:** A

**Why A:** Amazon AppFlow is a no-code service with built-in connectors for SaaS applications such as Salesforce. A scheduled flow can copy records into S3 every night, with mapping and filtering, and no API code.

**Why not the others:**
- B: DataSync moves files and objects between storage systems (NFS, SMB, HDFS, S3, and so on). It does not call SaaS APIs.
- C: Transfer Family provides SFTP, FTPS, FTP, and AS2 endpoints. Salesforce would need someone to export and upload files.
- D: DMS migrates databases. It cannot read Salesforce objects through the Salesforce API.

**Ref:** https://docs.aws.amazon.com/appflow/latest/userguide/what-is-appflow.html

---

### Q43
**Answer:** D

**Why D:** For SaaS providers that support it, AppFlow private flows use AWS PrivateLink, so data moves over the AWS network instead of the public internet.

**Why not the others:**
- A: A NAT gateway still sends traffic over the public internet.
- B: SSE-KMS encrypts data at rest in S3. It does not change the network path.
- C: SaaS providers do not normally offer customer VPN tunnels, and AppFlow does not route flows through your VPN.

**Ref:** https://docs.aws.amazon.com/appflow/latest/userguide/private-flows.html

---

### Q44
**Answer:** D, E

**Why D and E:** AppFlow has a ServiceNow connector for moving SaaS records into S3 with no code. DataSync is designed for moving large amounts of file data from NFS (or SMB) shares to S3, with scheduled incremental transfers, so it fits a 40 TB share that changes daily.

**Why not the others:**
- A: Transfer Family accepts file uploads over SFTP, FTPS, FTP, or AS2. It cannot pull records from ServiceNow's API.
- B: Kinesis Data Streams is for streaming records. Moving files from NFS would need custom producers, and it is not suited to bulk file transfer.
- C: AppFlow connects to SaaS applications, not to NFS file shares.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html

---

### Q45
**Answer:** B

**Why B:** AWS Amplify provides authentication (Amazon Cognito), a GraphQL API (AWS AppSync), and storage (S3) for web and mobile front ends. Amplify Hosting builds and deploys each connected Git branch automatically. All of this is managed, so it suits a small team.

**Why not the others:**
- A: Elastic Beanstalk hosts server-side applications on EC2 and does not provide auth, GraphQL, or mobile backends.
- C: ECS with an ALB means building containers, pipelines, and the backend services yourself.
- D: S3 with CloudFront hosts static files only. Auth, API, and CI/CD would all be extra work.

**Ref:** https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html

---

### Q46
**Answer:** C

**Why C:** Amplify Hosting supports Next.js server-side rendering, builds and deploys on every commit, and can create a temporary web preview for each pull request, all fully managed.

**Why not the others:**
- A: S3 static hosting cannot run server-side rendering, and there is no built-in CI/CD or PR previews.
- B: Beanstalk can run Node.js, but you must build the pipeline and per-PR environments yourself.
- D: EC2 with Auto Scaling and an ALB is the most operational work and has no preview environments.

**Ref:** https://docs.aws.amazon.com/amplify/latest/userguide/pr-previews.html

---

### Q47
**Answer:** A

**Why A:** Instance Scheduler on AWS is a ready-made AWS solution deployed from a CloudFormation template. It uses tags and Lambda to stop and start EC2 instances, Auto Scaling groups, and RDS instances on schedules stored in DynamoDB, across accounts and Regions.

**Why not the others:**
- B: Reserved Instances discount running instances but still charge for every hour. They do not stop anything, and part-time use wastes the reservation.
- C: Scheduled actions apply only to Auto Scaling groups, not to standalone instances or RDS, and would have to be set up in each account.
- D: Custom Lambda functions in 20 accounts is exactly the code the company wants to avoid writing and maintaining.

**Ref:** https://docs.aws.amazon.com/solutions/latest/instance-scheduler-on-aws/solution-overview.html

---

### Q48
**Answer:** D

**Why D:** AWS Batch managed EC2 compute environments can include GPU instance types (for example the G and P families). Batch assigns GPUs to jobs that request them and scales the environment down to zero vCPUs when the queue is empty, so no GPU instances sit idle.

**Why not the others:**
- A: Fargate compute environments in AWS Batch do not support GPU jobs.
- B: Lambda does not offer GPUs, and a two-hour job is longer than the Lambda timeout (15 minutes, or 30 minutes for on-demand functions since November 2026).
- C: A long-running EMR cluster keeps GPU nodes running between jobs, and EMR is built for big data frameworks, not general container jobs.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/fargate.html

---

### Q49
**Answer:** B

**Why B:** Stack outputs can be exported with a name unique in the Region and imported by other stacks with `Fn::ImportValue`. CloudFormation will not let you delete the exporting stack, or change the exported value, while another stack imports it, which protects the VPC.

**Why not the others:**
- A: An S3 file and a custom resource are custom plumbing, and nothing stops the VPC from being deleted.
- C: Hard-coded Mappings go out of date and are exactly what the teams want to avoid.
- D: Nested stacks would create a separate VPC inside each application stack instead of sharing the network team's VPC.

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-exports.html

---

### Q50
**Answer:** C

**Why C:** A stack policy is a JSON document that sets which update actions are allowed on which stack resources. Denying `Update:Replace` and `Update:Delete` for the DB instance's logical ID blocks those actions during any stack update, while other resources can still be updated.

**Why not the others:**
- A: Termination protection prevents deleting the whole stack. It does not stop an update from replacing a resource.
- B: DeletionPolicy Retain controls what happens when a resource is removed from the stack or the stack is deleted. A replacement during an update would still create a new database.
- D: Drift detection reports manual changes. It does not prevent anything.

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/protect-stack-resources.html

---
