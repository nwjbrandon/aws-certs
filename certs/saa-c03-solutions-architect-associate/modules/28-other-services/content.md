# Other Services: CloudFormation, SES, Pinpoint, Systems Manager, Cost Explorer, Outposts, Batch, AppFlow, Amplify

SAA-C03 · Module 28 · questions in [questions.md](questions.md)

## Exam relevance

This module groups services that tend to appear in one or two questions each, usually as the
"purpose-built service" in a scenario or as a distractor. Task statements served:

- **2.2 Highly available / fault-tolerant architectures**: "determining automation strategies to
  ensure infrastructure integrity" (CloudFormation, Systems Manager Automation, Patch Manager),
  and "using purpose-built AWS services for workloads" (SES, AppFlow, Amplify).
- **3.2 High-performing and elastic compute**: AWS Batch is named in the exam guide as an example
  compute service; Batch vs Lambda vs ECS/Fargate is a classic decision.
- **4.1 / 4.2 Cost-optimized storage and compute**: Cost Explorer, Cost Anomaly Detection,
  Savings Plans recommendations, Instance Scheduler, Spot in Batch, AWS Outposts (named as a
  hybrid compute option in 4.2).

What the exam tests: recognising the keyword that maps to each service ("declarative template,
repeatable environments" = CloudFormation; "shell access without SSH or bastion" = Session
Manager; "SaaS such as Salesforce into S3" = AppFlow; "AWS services in our own data center with
the same APIs" = Outposts; "long-running containerised jobs measured in hours, Spot" = Batch;
"detect unusual spend without setting thresholds" = Cost Anomaly Detection).

## Core concepts

### AWS CloudFormation

- Declarative infrastructure as code (IaC). You describe resources in a JSON or YAML **template**;
  CloudFormation works out dependency order and creates a **stack**. Deleting the stack deletes
  everything it created (unless a resource has `DeletionPolicy: Retain` or `Snapshot`).
- Template sections to recognise: `Parameters`, `Mappings` (for example AMI per Region),
  `Conditions`, `Resources` (the only mandatory section), `Outputs` (can be exported and
  imported by other stacks with `Fn::ImportValue`).
- **Change sets** preview what an update will add, modify or replace before you execute it.
- **Drift detection** finds resources that were changed outside CloudFormation.
- **Stack policies** protect critical resources from updates; **termination protection** stops
  accidental stack deletion.
- **StackSets** deploy the same stack to many accounts and Regions (with AWS Organizations,
  automatically to new accounts in an OU).
- **Custom resources** (backed by Lambda or SNS) cover anything CloudFormation does not support
  natively or run custom logic during stack operations.
- **Bootstrapping EC2**: `cfn-init` reads `AWS::CloudFormation::Init` metadata; `cfn-signal`
  plus a `CreationPolicy` (or `WaitCondition`) makes the stack wait until the instance reports
  it is configured.
- **Service role**: an IAM role CloudFormation assumes to create, update and delete stack
  resources. The user only needs `cloudformation:*` on the stack and `iam:PassRole` for the role,
  not permissions on every underlying resource. This is a least-privilege pattern.
- **Cost**: resources in a stack are tagged with the stack identity (`aws:cloudformation:stack-name`),
  so you can attribute spend per stack. Dev/test stacks can be deleted at night and recreated in
  the morning.
- **Infrastructure Composer** (formerly AWS Application Composer) is the visual designer: it
  shows a template as a diagram of resources and their connections, and can edit templates by
  drag and drop. The **IaC generator** (2024) creates a template from resources that already
  exist in your account.

### Amazon Simple Email Service (Amazon SES)

- Managed service to **send and receive email** at scale: transactional (receipts, password
  resets), marketing and bulk email. Send with the API/SDK, the SMTP interface, or the console.
- Authentication and deliverability: **DKIM** (Easy DKIM), **SPF**, **DMARC**, custom MAIL FROM
  domain. Reputation dashboard, bounce and complaint tracking, **Virtual Deliverability
  Manager** (deliverability insights and advice).
- **Configuration sets** publish sending events (sends, deliveries, bounces, complaints, opens,
  clicks) to CloudWatch, Amazon Data Firehose (Kinesis Data Firehose), SNS or EventBridge.
- IP options: shared IPs (default), dedicated IPs (standard or managed), and BYOIP.
- **Inbound email**: receipt rules can store messages in S3, invoke Lambda, publish to SNS.
  **Mail Manager** (2024) adds email gateway features (ingress endpoints, rule sets, archiving,
  relays) for governance and compliance.
- New accounts start in the **sandbox**: you can only send to verified identities and have low
  quotas until you request production access.

### Amazon Pinpoint (and AWS End User Messaging)

- Was a multichannel **customer engagement** service: segments, templates, campaigns and journeys
  across email, SMS, push, voice and in-app messages, with two-way SMS and event streams to
  Firehose.
- Compared with SNS/SES, where you manage each message's audience, content and schedule yourself,
  Pinpoint managed segments, scheduling and full campaigns.
- **Status (Dec 2026):** closed to new customers since 20 May 2025, and support for Pinpoint's
  engagement features (endpoints, segments, campaigns, journeys, analytics) ended on
  **30 October 2026**. The SMS, MMS, voice, push and OTP APIs continue as **AWS End User
  Messaging**. Email sending belongs to SES. AWS points engagement/campaign workloads to Amazon
  Connect (outbound campaigns) or partner tools.

### AWS Systems Manager (SSM)

Agent-based operations hub for EC2, on-premises servers and VMs (hybrid activations), and edge
devices. The **SSM Agent** must be running and the node needs IAM permissions (an instance
profile with `AmazonSSMManagedInstanceCore`, or **Default Host Management Configuration**, which
supplies the permissions account-wide) and network access to the Systems Manager endpoints
(internet/NAT, or interface VPC endpoints `ssm`, `ssmmessages`, `ec2messages`).

| Capability | What it does |
|---|---|
| **Session Manager** | Browser/CLI shell or port forwarding to instances with **no SSH keys, no bastion, no inbound port 22**. Access controlled by IAM; sessions logged to S3 and CloudWatch Logs; API calls in CloudTrail. Linux, macOS, Windows. |
| **Just-in-time node access** (2025) | Time-bound, approval-based access to nodes instead of standing permissions. |
| **Run Command** | Run an SSM document (script) or command across many instances by tag or resource group, with rate and error controls. Output to console, S3 or CloudWatch Logs; status notifications to SNS; can be triggered by EventBridge. |
| **Patch Manager** | Automates OS (and some application) patching with **patch baselines** and patch groups; scan for compliance or scan-and-install; Linux, macOS, Windows; EC2 and on-prem. |
| **Maintenance Windows** | Schedule + duration + registered targets + registered tasks (Run Command, Automation, Lambda, Step Functions). |
| **Automation** | **Runbooks** (Automation documents) for common tasks: restart an instance, create an AMI, take EBS snapshots. Triggered manually, by EventBridge, by Maintenance Windows, or as **AWS Config rule remediation**. |
| **Parameter Store, State Manager, Inventory, Fleet Manager, OpsCenter** | Configuration data, desired-state enforcement, software inventory, remote node management, operational issue tracking. |

### AWS Cost Explorer

- Visualise and analyse cost and usage over time, filtered or grouped by service, account, Region,
  tag, cost category and more. Saved custom reports.
- Granularity: monthly, daily, and **hourly and resource-level** data (opt-in, extra charge,
  covers the last 14 days).
- **Savings Plans and Reserved Instance recommendations**, plus utilization and coverage reports.
  **Rightsizing recommendations** for EC2.
- **Forecasting**: since November 2025 forecasts extend up to **18 months** (previously 12),
  using up to 36 months of history.
- API access (`GetCostAndUsage`, `GetCostForecast`) is charged per request.

### AWS Cost Anomaly Detection

- Uses **machine learning** on your historical spend to detect unusual cost spikes and gradual
  increases. You do **not** set static thresholds to detect anomalies (you can set an impact
  threshold for alerts).
- **Cost monitors** by AWS service, linked account, cost allocation tag, or cost category. Since
  November 2025 AWS managed monitors can cover accounts, tags and cost categories automatically,
  picking up new values as they appear.
- **Alert subscriptions**: individual alerts (via SNS) or daily/weekly summaries (email).
- Each anomaly includes **root-cause analysis** (service, account, Region, usage type).
- No additional charge.

### AWS Outposts

- AWS-managed infrastructure installed in **your** data center or co-location facility, running
  the same AWS APIs, console and tools: a hybrid extension of a Region.
- Form factors: **Outposts racks** (42U, second generation GA April 2025, single-rack second-gen
  option GA September 2026) and **Outposts servers** (1U/2U for space-constrained sites).
- Services that run locally include EC2, EBS, **S3 on Outposts**, ECS, EKS, RDS, EMR and
  ElastiCache. It is anchored to a parent Region through a **service link**; the **local gateway**
  connects the Outpost to your on-premises network.
- Use cases: **low-latency access to on-premises systems, local data processing, data residency**,
  and staged migration.
- Shared responsibility: AWS installs, monitors, patches and replaces hardware; **you** provide
  power, network, space and the **physical security** of the site. Capacity is fixed by what you
  ordered, so plan for failures (N+1 capacity) and keep the service link healthy.

### AWS Batch

- Fully managed **batch computing**: you submit jobs (containers) to **job queues**; Batch
  provisions the right compute in **compute environments** and runs them.
- Compute: **managed EC2 (On-Demand or Spot)**, **Fargate**, or **Amazon EKS** clusters.
  Spot with allocation strategies cuts cost sharply for interruption-tolerant jobs.
- Job types: single jobs, **array jobs** (many similar tasks), **multi-node parallel** jobs (MPI /
  tightly coupled HPC), job dependencies, fair-share scheduling policies.
- No extra charge for Batch itself; you pay for the underlying compute.

| | AWS Lambda | AWS Batch |
|---|---|---|
| Max duration | 15 minutes (on-demand functions; 30 minutes since Nov 2026) | No service time limit (optional job timeout) |
| Runtime | Supported runtimes or container image up to 10 GB | Any Docker image |
| Memory / disk | Up to 10,240 MB memory, up to 10 GB `/tmp` | Instance memory, EBS or instance store |
| Infrastructure | Serverless | EC2/Spot/Fargate/EKS managed by Batch |
| Best for | Short event-driven functions | Long, heavy, scheduled or queued jobs |

### Amazon AppFlow

- Fully managed, no-code **SaaS integration**: securely move data between SaaS applications
  (Salesforce, SAP, ServiceNow, Zendesk, Slack, Google Analytics, Marketo...) and AWS (S3,
  Redshift, and others), and back to some SaaS targets (for example Salesforce, Snowflake).
- Flows run **on demand, on a schedule, or on events** (for example a Salesforce change event).
- Built-in transformations: mapping, filtering, masking, validation, partitioning, Parquet output.
- Encryption in transit and at rest (KMS). Data can travel **privately over AWS PrivateLink** for
  supported SaaS providers instead of the public internet.

### AWS Amplify

- Tools and services to build and deploy **full-stack web and mobile apps**: front-end libraries,
  backend (authentication with Cognito, data with AppSync/DynamoDB, storage with S3, functions
  with Lambda), and **Amplify Hosting** (managed CI/CD and hosting via CloudFront, with SSR
  support for frameworks such as Next.js).
- Connect a Git repository (GitHub, GitLab, Bitbucket, AWS CodeCommit) or upload directly;
  per-branch deployments and preview environments for pull requests.
- **Amplify Gen 2** uses a TypeScript, code-first backend definition (backed by CDK under the
  hood). Think of Amplify as "Elastic Beanstalk for web and mobile apps".

### Instance Scheduler on AWS

- An **AWS Solution** (not a managed service) deployed with a CloudFormation template.
- Stops and starts **EC2 instances, EC2 Auto Scaling groups and RDS instances** on schedules (for
  example, office hours only), using **resource tags** and **Lambda**; schedules are stored in
  **DynamoDB**. Supports cross-account and cross-Region scheduling.
- Typical saving for dev/test resources that only need to run during business hours is large
  (a 50-hour work week versus 168 hours is about 70% fewer running hours).

## Decision tables

| Scenario keyword | Pick |
|---|---|
| Repeatable environments, IaC, same stack in many Regions/accounts | CloudFormation (StackSets for multi-account/Region) |
| Preview the impact of a stack update | CloudFormation change set |
| Find manual changes to stack resources | CloudFormation drift detection |
| Let developers deploy stacks without broad IAM permissions | CloudFormation service role + `iam:PassRole` |
| Resource not supported by CloudFormation | Custom resource (Lambda) |
| Send transactional or bulk email from an application | Amazon SES |
| Receive email and process attachments automatically | SES receipt rule to S3 + Lambda |
| Simple fan-out notifications (email/SMS/HTTP/SQS) | Amazon SNS |
| Two-way SMS, voice, push at scale (2026) | AWS End User Messaging (former Pinpoint SMS/voice/push) |
| Shell access with no SSH, no bastion, no open ports, auditable | SSM Session Manager |
| Run a script on 500 instances at once | SSM Run Command |
| Patch fleets on a schedule, report compliance | SSM Patch Manager + Maintenance Windows |
| Auto-remediate a non-compliant resource | AWS Config rule + SSM Automation runbook |
| See which service drove last month's bill | Cost Explorer |
| Recommendation for Savings Plans commitment | Cost Explorer Savings Plans recommendations |
| Alert when spend crosses a fixed amount | AWS Budgets (module 30) |
| Alert on unusual spend without defining thresholds | Cost Anomaly Detection |
| AWS APIs/services on premises, low latency to local systems, data residency | AWS Outposts |
| Single-digit ms latency to 5G mobile devices | AWS Wavelength (module 30) |
| Long-running containerised batch jobs, Spot, queues | AWS Batch |
| Short event-driven code (minutes, not hours) | AWS Lambda |
| Tightly coupled MPI job across nodes, managed scheduling | AWS Batch multi-node parallel (or ParallelCluster) |
| Pull Salesforce/ServiceNow data into S3 or Redshift with no code | Amazon AppFlow |
| Host a React/Next.js app with CI/CD per branch | AWS Amplify Hosting |
| Stop dev EC2/RDS outside office hours | Instance Scheduler on AWS |

## Architecture patterns

**Least-privilege stack deployment**

```
Developer (cloudformation:* on stack, iam:PassRole on CFN-Deploy-Role)
      |
      v
CloudFormation  --assumes-->  CFN-Deploy-Role (s3:*, ec2:*, ...)  -->  stack resources
```

**Fleet patching and remediation**

```
Maintenance Window (Sun 02:00, 3h) --> Run Command AWS-RunPatchBaseline --> EC2 + on-prem (SSM Agent)
AWS Config rule (non-compliant) --> SSM Automation runbook --> fix resource
Session Manager --> logs to S3 / CloudWatch Logs; no port 22, private subnet via VPC endpoints
```

**Event-driven batch processing**

```
S3 upload --> EventBridge rule --> AWS Batch job queue --> Spot/On-Demand compute env
          --> container processes object --> results to S3 / DynamoDB
```

**SaaS ingestion into the analytics lake**

```
Salesforce --(AppFlow, PrivateLink, scheduled/event)--> S3 (Parquet) --> Glue catalog --> Athena / Redshift
```

## Recent changes

- **Amazon Pinpoint**: closed to new customers (20 May 2025); engagement features reached end of
  support on 30 Oct 2026. SMS/voice/push live on as **AWS End User Messaging**. The slides
  present Pinpoint as an active service; treat it as legacy for new designs.
- **AWS Infrastructure Composer** is the current name of AWS Application Composer (2024); it also
  works inside the CloudFormation console. CloudFormation **IaC generator** (2024) builds templates
  from existing resources.
- **Cost Explorer forecasts** extended from 12 to **18 months** (Nov 2025).
- **Cost Anomaly Detection**: AWS managed monitors extended to linked accounts, cost allocation
  tags and cost categories (Nov 2025); multiple root causes per anomaly.
- **Systems Manager**: unified console across accounts/Regions (Nov 2024), **just-in-time node
  access** (Apr 2025), Default Host Management Configuration.
- **AWS Outposts**: second-generation racks GA (Apr 2025), second-generation single-rack option
  (Sep 2026).
- **Amazon SES**: Mail Manager (2024), Virtual Deliverability Manager inbox placement and blocklist
  monitoring (May 2026).
- **AWS CodeCommit** (an Amplify source option) was closed to new customers in July 2024 and
  returned to full general availability in November 2025.
- **Amplify Gen 2** (code-first TypeScript backends) is the current Amplify developer experience.
- **AWS Lambda timeout** for on-demand functions rose from 15 to 30 minutes (19 Nov 2026), after
  the current exam guide. Exam items may still say 15 minutes; questions here use job lengths
  (hours) where Batch is right under either limit.

## Exam traps

- **CloudFormation service role** fails without `iam:PassRole` for the user. Giving the user admin
  rights "works" but is not least privilege.
- **Cost Explorer vs Budgets vs Cost Anomaly Detection**: Explorer analyses and forecasts,
  Budgets alerts on thresholds you set (and can take actions), Anomaly Detection uses ML with no
  threshold to define. "Unexpected" or "unusual" spend points to Anomaly Detection.
- **Session Manager** still needs the SSM Agent, an IAM role and a network path to the SSM
  endpoints. For instances in private subnets with no NAT, add interface VPC endpoints.
- **Run Command vs Automation**: Run Command runs commands inside the OS; Automation orchestrates
  AWS API actions (AMI creation, snapshots, restarts) and is what AWS Config remediation calls.
- **Outposts physical security** is the customer's responsibility. Outposts is not "AWS in a
  metro" (that is Local Zones) or "AWS in a 5G network" (Wavelength).
- **Batch vs Lambda**: anything longer than the Lambda timeout (15 minutes; 30 minutes since Nov 2026), needing GPUs, large disk, or custom runtimes in
  long jobs is Batch (or ECS/Fargate), not Lambda.
- **AppFlow vs DataSync vs Glue**: AppFlow is SaaS APIs; DataSync is file/object storage
  (NFS/SMB/HDFS/S3); Glue is ETL over data already in AWS (or JDBC sources).
- **SES vs SNS**: SNS email is plain notifications to subscribed endpoints, no custom HTML
  marketing email, no DKIM domain sending. Use SES for application email.
- **Instance Scheduler** is a solution you deploy (CloudFormation), not a toggle in the EC2 console.
- **Amplify vs Elastic Beanstalk**: Amplify is for front-end/full-stack web and mobile apps; Beanstalk
  is for server-side application platforms (Java, .NET, Node, Python, Docker) on EC2.

## Key takeaways

- CloudFormation = declarative IaC; StackSets = many accounts/Regions; change sets = preview;
  drift detection = find manual changes.
- `DeletionPolicy: Retain/Snapshot` keeps data when a stack is deleted.
- CloudFormation service role + `iam:PassRole` = least-privilege deployments.
- `cfn-signal` + CreationPolicy makes stacks wait for instance bootstrap.
- Infrastructure Composer visualises and edits templates.
- SES sends and receives email; supports DKIM, SPF, DMARC, dedicated IPs, configuration-set events.
- Pinpoint engagement features ended Oct 2026; SMS/voice/push continue in AWS End User Messaging.
- Session Manager: no SSH keys, no bastion, no port 22, IAM-controlled, logged to S3/CloudWatch.
- Run Command = commands at scale; Patch Manager = patch baselines + compliance; Maintenance
  Windows = schedule; Automation = runbooks, also used by AWS Config remediation.
- Cost Explorer: analyse, 18-month forecast, hourly/resource granularity, Savings Plans and
  rightsizing recommendations.
- Cost Anomaly Detection: ML, no thresholds, monitors by service/account/tag/cost category, SNS alerts, root cause.
- Outposts: AWS racks/servers on premises; low latency, local processing, data residency; you own physical security.
- AWS Batch: queued container jobs on EC2/Spot/Fargate/EKS; no time limit; array and multi-node parallel jobs.
- AppFlow: SaaS to AWS (and back) with no code, scheduled or event-driven, PrivateLink option.
- Amplify: full-stack web/mobile apps with managed hosting and CI/CD.
- Instance Scheduler on AWS: CloudFormation-deployed solution using tags, Lambda and DynamoDB to start/stop EC2, ASGs and RDS.

## Further reading

- https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html
- https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html
- https://docs.aws.amazon.com/ses/latest/dg/Welcome.html
- https://docs.aws.amazon.com/pinpoint/latest/userguide/migrate.html
- https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html
- https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html
- https://docs.aws.amazon.com/cost-management/latest/userguide/ce-what-is.html
- https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html
- https://docs.aws.amazon.com/outposts/latest/userguide/what-is-outposts.html
- https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html
- https://docs.aws.amazon.com/appflow/latest/userguide/what-is-appflow.html
- https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html
- https://docs.aws.amazon.com/solutions/latest/instance-scheduler-on-aws/solution-overview.html
