# Monitoring, Audit & Performance: CloudWatch, EventBridge, CloudTrail, Config

SAA-C03 · Module 22 · questions in [questions.md](questions.md)

## Exam relevance

| Task | What the exam tests here |
| --- | --- |
| 2.2 Highly available / fault-tolerant | CloudWatch alarms that drive EC2 recovery, Auto Scaling actions and SNS; composite alarms; monitoring hybrid links; EventBridge for event-driven automatic remediation |
| 1.3 Data security controls | CloudTrail for auditing, log file integrity validation, long-term log retention in S3; AWS Config rules and automatic remediation for compliance; KMS encryption of logs |
| 3.2 High-performing, elastic compute | Custom and high-resolution metrics (memory, disk) through the CloudWatch agent, Container/Lambda Insights, metrics that drive scaling |
| 1.1 Secure access | Who did what (CloudTrail), alerting on root sign-in or IAM changes with EventBridge, cross-account event buses and log destinations |

The exam rarely asks for API names. It asks you to pick the right tool for a sentence such as "who deleted the table" (CloudTrail), "was this security group ever open to 0.0.0.0/0" (Config), "alert when memory exceeds 80%" (CloudWatch agent + alarm), or "run a Lambda function every night" (EventBridge Scheduler or a scheduled rule).

## Core concepts

### CloudWatch metrics

- A **metric** is a time-ordered set of data points. Metrics live in a **namespace** (for example `AWS/EC2`) and are identified by **dimensions** (name/value pairs such as `InstanceId`). Up to 30 dimensions per metric.
- **Default EC2 metrics** come from the hypervisor: CPU, network, disk for instance store, status checks. **Memory, disk space used and process counts are not visible to the hypervisor**: you need the CloudWatch agent or a custom metric.
- **Basic monitoring** publishes every 5 minutes; **detailed monitoring** (paid) every 1 minute. **Custom metrics** use `PutMetricData`; standard resolution is 1 minute, **high resolution** is down to 1 second (alarms on high-resolution metrics can use 10 s or 30 s periods).
- Retention is automatic and rolls up: 1-second data for 3 hours, 60-second for 15 days, 5-minute for 63 days, 1-hour for 15 months. There is no setting to keep metrics longer: stream or export them.
- **Dashboards** are global, can show metrics from multiple Regions and accounts, and can be shared.
- **Metric Streams** push metrics continuously, near real time, to Amazon Data Firehose (Kinesis Data Firehose) and from there to S3, OpenSearch, Redshift or a partner (Datadog, Splunk, New Relic, Dynatrace and others). You can include or exclude namespaces and metrics. Use it when a third-party tool or data lake needs metrics without polling `GetMetricData`.
- **Cross-account observability** (Observability Access Manager): link source accounts to a monitoring account in the same Region to view metrics, logs and traces centrally.

### CloudWatch Logs

- **Log group** (usually one per application) contains **log streams** (one per instance, container or file). Retention is set per log group: never expire (default) or 1 day to 10 years.
- Log data is encrypted at rest by default; you can associate a **KMS customer managed key** with a log group.
- **Sources**: SDK and agent, Elastic Beanstalk, ECS/EKS containers, Lambda, VPC Flow Logs, API Gateway access logs, CloudTrail (trail delivery), Route 53 Resolver/DNS query logs, and many more vended logs.
- **Log classes**: **Standard** (full features) and **Essentials** (renamed from Infrequent Access; lower ingestion price, supports Logs Insights, KMS and S3 export, but **no subscription filters, metric filters, Live Tail or anomaly detection**). The class cannot be changed after creation.
- **Metric filters** turn log patterns into CloudWatch metrics (for example count of `ERROR` or of failed console logins), which you can alarm on. They only apply to data ingested after the filter is created.
- **Logs Insights** is an interactive query engine (purpose-built query language, also OpenSearch PPL and SQL). It auto-discovers fields, can query many log groups and, with cross-account observability, many accounts. Saved queries can go on dashboards. It is a query tool, not a streaming tool.
- **Export to S3** (`CreateExportTask`): batch, data can take **up to 12 hours** to be exportable. Supports SSE-S3/SSE-KMS buckets and buckets in other accounts. AWS recommends subscriptions, not repeated exports, for continuous archiving.
- **Subscription filters** deliver matching events in near real time to **Kinesis Data Streams, Amazon Data Firehose, Lambda** (and OpenSearch Service via a managed Lambda). Up to **5 per log group** plus one **account-level** subscription filter per Region. For **cross-account** delivery, the recipient account creates a **destination** (with a destination access policy) in front of a Kinesis stream or Firehose stream.
- **Log centralization** (2025): rules in the Organizations management account or delegated admin copy new log data from many accounts and Regions into one destination account, with optional backup Region. The first copy is free.
- **Live Tail** streams log events interactively for troubleshooting; **anomaly detection** and **data protection policies** (mask PII such as emails or card numbers) also exist on Standard log groups.

### CloudWatch agent (unified agent)

- Runs on EC2 and **on-premises** servers (Linux and Windows). Needs an IAM role on EC2 (or IAM credentials on premises) with `CloudWatchAgentServerPolicy`.
- Collects **logs** and **system-level metrics**: memory, disk used/free, disk I/O, swap, netstat, processes, CPU detail. Also StatsD and collectd.
- Configuration can be stored centrally in **SSM Parameter Store** and pushed with Systems Manager.
- The older "CloudWatch Logs agent" (logs only) is deprecated. Exam answer: "the unified CloudWatch agent".

### CloudWatch alarms

- States: `OK`, `ALARM`, `INSUFFICIENT_DATA`. Settings: period, evaluation periods, datapoints to alarm ("M out of N"), statistic or percentile, missing data treatment.
- Targets/actions: **EC2 actions** (stop, terminate, reboot, recover), **EC2 Auto Scaling** policies, **SNS** notifications, Systems Manager OpsItems/incidents, and Lambda functions directly.
- **Composite alarms** combine other alarms with `AND`, `OR`, `NOT` to reduce alert noise, for example notify only when high CPU **and** high latency are both in ALARM.
- Alarms can be based on **metric filters**, **metric math**, **anomaly detection** bands and **Metrics Insights** queries.
- Testing: `aws cloudwatch set-alarm-state --state-value ALARM` forces a state to test notifications.

### EC2 status checks and recovery

- **System status check** (`StatusCheckFailed_System`): AWS host, power, network. **Instance status check**: OS-level (bad kernel, exhausted memory, network config). **Attached EBS status check**.
- **Recover action** on a system status check alarm (or **simplified automatic recovery**, on by default for supported instance types) moves the instance to new hardware keeping instance ID, private IPs, Elastic IPs, metadata and placement group. Instance-store data is lost; the instance must be EBS-backed and of a supported type.
- A failed instance status check needs a reboot or fix inside the OS; recovery does not help.

### CloudWatch Network Synthetic Monitor and Internet Monitor

- **Network Synthetic Monitor**: AWS-managed probes (no agents) send ICMP or TCP traffic from your VPC subnets to on-premises IPv4/IPv6 destinations over **Direct Connect or Site-to-Site VPN**, publishing round-trip time and packet loss to CloudWatch, plus a network health indicator that separates AWS-side issues.
- **Internet Monitor**: visibility into internet performance and availability between your users and your AWS-hosted application (by city and ASN).
- **Synthetics canaries**: scripted checks of endpoints and user flows (HTTP, browser).

### CloudWatch "Insights" features

| Feature | What it does |
| --- | --- |
| Container Insights | Metrics and logs for ECS, EKS, Kubernetes on EC2, and Fargate; uses the CloudWatch agent (or ADOT) as a DaemonSet on EKS/Kubernetes |
| Lambda Insights | System-level Lambda metrics (memory, CPU time, cold starts) via a Lambda extension added as a **layer** |
| Contributor Insights | Top-N contributors from log data: top talkers in VPC Flow Logs, IPs generating most errors, heaviest DynamoDB partition keys |
| Application Insights | Automated dashboards and problem detection for applications (for example .NET, SQL Server, Java) on EC2 and related resources; findings go to EventBridge and Systems Manager OpsCenter |
| Application Signals | APM: service maps, SLOs, latency/error metrics for instrumented apps |
| Database Insights | Fleet-level and per-instance performance monitoring for RDS and Aurora |

### Amazon EventBridge (formerly CloudWatch Events)

- **Event buses**: the **default** bus receives AWS service events; **partner** buses receive SaaS events (Zendesk, Datadog and others); **custom** buses for your apps.
- **Rules** match an **event pattern** (JSON) or, on the default bus, run on a **schedule**. For new schedules AWS recommends **EventBridge Scheduler** (one-time or recurring, time zones, flexible windows, millions of schedules).
- **Targets**: Lambda, SQS, SNS, Kinesis, Firehose, Step Functions, ECS tasks, CodePipeline/CodeBuild, Systems Manager Run Command and Automation, API destinations (HTTP endpoints), another event bus, and more. Up to 5 targets per rule.
- **Archive and replay**: archive all or filtered events (indefinitely or for a retention period) and replay them later, for example after fixing a bug in a consumer.
- **Schema registry**: discovers event schemas on a bus, versions them and generates code bindings.
- **Resource-based policy on an event bus** lets other accounts or the whole Organization (`aws:PrincipalOrgID`) put events, which is the standard way to centralize events. Since January 2025 rules can also deliver **directly to targets in another account** (SQS, SNS, Lambda, Kinesis, API Gateway) using an execution role plus the target's resource policy.
- **Permissions for targets**: Lambda, SNS, SQS, S3, CloudWatch Logs use **resource-based policies** granting `events.amazonaws.com`; ECS tasks, Systems Manager Run Command, Kinesis, Step Functions and cross-account buses use an **IAM role** that EventBridge assumes.
- **EventBridge Pipes** connect one source (SQS, Kinesis, DynamoDB Streams, MSK) to one target with filtering and enrichment.

### AWS CloudTrail

- Records API activity (console, CLI, SDK, other AWS services) for governance, compliance and audit. Enabled by default: **Event history** shows the last **90 days** of management events per Region at no cost.
- **Trails** deliver events to **S3** (long-term retention, analyze with Athena) and optionally **CloudWatch Logs** (metric filters, alarms). A trail can apply to **all Regions** (recommended, default in console) or one Region. An **organization trail** created in the management account (or delegated admin) logs all member accounts; members cannot stop it.
- **Event types**:
  - **Management events** (control plane, for example `CreateSubnet`, `AttachRolePolicy`): logged by default; you can split read and write events.
  - **Data events** (data plane, high volume: S3 object `GetObject`/`PutObject`, Lambda `Invoke`, DynamoDB item operations, and others): **off by default**, extra cost, selected with advanced event selectors.
  - **Network activity events** (2025): API calls made through VPC endpoints, useful for detecting access from outside your organization through your endpoints.
  - **Insights events**: anomalies in API call rate or error rate (burst of IAM actions, hitting limits, gaps in periodic jobs). Baseline built from normal activity; Insights for **data events** added November 2025.
- **Log file integrity validation**: SHA-256 hashed digest files signed with RSA prove whether log files were modified or deleted after delivery. Protect the bucket further with **S3 Object Lock**, MFA delete and a restrictive bucket policy, and encrypt with **SSE-KMS**.
- **CloudTrail Lake** (managed event data store with SQL) is **closed to new customers from 31 May 2026**; AWS points new users to CloudWatch for log analytics. Trails, Insights and aggregated events are unaffected.
- CloudTrail is not real time: events arrive within about 5 minutes on average. For reacting to API calls, CloudTrail management events also flow to **EventBridge** (default bus), so a rule can match `DeleteTable`, `ConsoleLogin` by root, `AuthorizeSecurityGroupIngress` and so on.

### AWS Config

- Records **configuration items** for supported resources, keeps a **configuration timeline** and relationships, and evaluates compliance with **rules**. Per Region (enable in each Region), with **aggregators** to see many accounts and Regions together.
- **Recording frequency**: continuous (default) or **daily periodic** (cheaper for frequently changing resources).
- **Rules**: hundreds of **AWS managed rules** (for example `restricted-ssh`, `s3-bucket-public-read-prohibited`, `encrypted-volumes`, `required-tags`); **custom rules** written as **Lambda** functions or as **Guard** policies (custom policy rules). Triggered **on configuration change** and/or **periodically**. **Proactive** evaluation can check a resource before it is created.
- Config **does not prevent** changes. It detects and reports. Prevention is SCPs, IAM, or CloudFormation hooks.
- **Remediation**: attach **Systems Manager Automation documents** (AWS-managed such as `AWS-DisablePublicAccessForSecurityGroup` or custom, which can call Lambda); manual or **automatic** with retries.
- **Notifications**: Config sends configuration and compliance change notifications to **SNS**, and events to **EventBridge** (filter for `NON_COMPLIANT` and route to Lambda/SQS/SNS).
- **Conformance packs**: collections of rules and remediations deployed as one unit, organization-wide.
- Snapshots and history can be delivered to **S3** and queried (Config advanced query uses SQL directly; Athena on S3 for deep analysis).

## Decision tables

### Which service answers the question?

| Question in the scenario | Service |
| --- | --- |
| "Who deleted / changed X, and from which IP?" | CloudTrail |
| "What did this resource look like last Tuesday?" / "Is it compliant?" | AWS Config |
| "Is CPU / latency / error rate too high?" / "Alert me" | CloudWatch metrics + alarms |
| "React within seconds when API call X happens" | EventBridge rule on CloudTrail events |
| "Run a job every night at 02:00" | EventBridge Scheduler (or scheduled rule) |
| "Automatically fix a non-compliant resource" | Config rule + SSM Automation remediation |
| "Prevent the change in the first place" | SCP / IAM policy (not Config) |
| "Memory or disk utilization of EC2" | CloudWatch agent |
| "Top 10 IPs hitting my app" | Contributor Insights |
| "Unusual burst of API calls" | CloudTrail Insights |
| "Monitor latency/packet loss to on-premises over DX/VPN" | Network Synthetic Monitor |

### Getting logs somewhere else

| Requirement | Choose |
| --- | --- |
| Near-real-time stream to S3 / OpenSearch / Splunk | Subscription filter → Data Firehose |
| Custom real-time processing | Subscription filter → Lambda or Kinesis Data Streams |
| One-off or occasional archive to S3 | `CreateExportTask` (up to 12 h delay) |
| Many accounts and Regions to one account | Log centralization rules, or cross-account subscription destination → Kinesis/Firehose |
| Ad hoc search/aggregation | Logs Insights |
| Cheapest ingestion for rarely queried logs | Essentials log class (no subscriptions/metric filters) |

### For an Application Load Balancer

| Need | Tool |
| --- | --- |
| Request count, 5xx rate, target response time dashboards and alarms | CloudWatch |
| Track listener, certificate and security group configuration over time; flag ALB without HTTPS | AWS Config |
| Who modified the listener rules | CloudTrail |

## Architecture patterns

### Alert on root sign-in or risky API calls

```
API call / console sign-in ──► CloudTrail ──► EventBridge (default bus)
                                               │ rule: detail.userIdentity.type = "Root"
                                               ▼
                                        SNS topic ──► email / chat
```

Note: console sign-in events for global services are recorded in us-east-1, so create the rule there.

### Centralized, tamper-evident audit logging

```
Org trail (all Regions, all accounts) ──► S3 bucket in Log Archive account
   + log file validation                   (SSE-KMS, Object Lock, bucket policy deny delete,
   + CloudWatch Logs for alarms             lifecycle to Glacier) ──► Athena for queries
```

### Detect and fix drift

```
Security group change ──► AWS Config rule restricted-ssh ──► NON_COMPLIANT
                                    │
                                    ├─► Auto remediation: SSM Automation (revoke 0.0.0.0/0:22)
                                    └─► EventBridge ──► SNS to security team
```

### Self-healing EC2 instance

```
CloudWatch alarm StatusCheckFailed_System ≥ 1 for 2 periods
      └─► EC2 action: Recover (same ID, IPs, EIP)  +  SNS notification
```

### Central log analytics

```
Accounts A..N (any Region) ──subscription filter──► destination (Acct Logging)
                                                     └► Kinesis Data Streams ─► Firehose ─► S3 / OpenSearch
```

## Recent changes

> Exam lag: changes from mid-2026 on (Essentials rename, CloudTrail Lake closure to new customers, 2026 centralization updates) may not be reflected in exam items yet. No answer key in this module depends on them; know both the old and new behaviour.

- **CloudWatch Logs Infrequent Access renamed to Essentials** (2026). Same features and price; `INFREQUENT_ACCESS` is still accepted by the API. Slides predate the class entirely.
- **CloudTrail Lake closed to new customers** from 31 May 2026; existing customers keep it. Trails, Insights and aggregated events continue.
- **CloudTrail Insights for data events** and **aggregated data events** (November 2025).
- **CloudTrail network activity events** for VPC endpoints (2025).
- **CloudWatch cross-account cross-Region log centralization** (September 2025), with data-source based rules added in 2026.
- **EventBridge direct delivery to cross-account targets** (January 2025): no need to forward through a bus in the target account for SQS, SNS, Lambda, Kinesis and API Gateway targets.
- **EventBridge Scheduler** (2022) is the recommended way to create schedules instead of scheduled rules.
- **AWS Config periodic (daily) recording** (2023) and **custom policy rules in Guard** alongside Lambda custom rules; managed rules now number in the hundreds (slides say "over 75").
- **Logs Insights** supports OpenSearch PPL and SQL (2024); Live Tail, log anomaly detection, log transformation and data protection masking are now available.
- **CloudWatch Application Signals** and **Database Insights** (2024) add APM and database fleet monitoring.
- The **legacy CloudWatch Logs agent** is deprecated; use the unified CloudWatch agent.
- Amazon Data Firehose is the current name for Kinesis Data Firehose.

## Exam traps

- CloudWatch does **not** show EC2 memory or disk space used without the agent. "Detailed monitoring" only increases frequency.
- **Config detects, it does not prevent.** If the requirement says "prevent", choose an SCP or IAM policy.
- **CloudTrail data events are off by default.** "Who read this S3 object" needs S3 data events enabled (or S3 server access logs).
- CloudTrail Event history is **90 days**; longer retention needs a trail to S3.
- **Export to S3 is not real time.** "Near real time to S3" means subscription filter + Firehose.
- Subscription filters and metric filters do **not** work on Essentials (Infrequent Access) log groups.
- Metric filters are **not retroactive**.
- **Recover** an instance is for **system** status check failures; it preserves IPs and instance ID but not instance-store data.
- Alarms evaluate **one metric** (or a math expression); combining alarm states is a **composite alarm**.
- EventBridge needs a **resource-based policy** on Lambda/SNS/SQS but an **IAM role** for ECS, Kinesis, Step Functions and SSM targets.
- CloudTrail is **regional** in storage but a multi-Region trail captures every Region; global service events (IAM, STS, CloudFront) are delivered to us-east-1.
- Config is **per Region**; use an **aggregator** for a multi-account, multi-Region view.
- CloudTrail Insights detects **unusual API call volume/error rates**. Amazon GuardDuty detects **threats** (malicious IPs, crypto mining). Don't swap them.

## Key takeaways

- CloudWatch = performance metrics, logs, alarms, dashboards. CloudTrail = who did what (API). Config = what the resource looked like and whether it was compliant.
- Unified CloudWatch agent for memory, disk, and on-premises servers; config in SSM Parameter Store.
- High-resolution custom metrics go down to 1 second; alarms can use 10 s or 30 s periods.
- Metric data is kept 15 months, rolled up.
- Logs retention: never expire by default, 1 day to 10 years.
- Subscription filters (Kinesis, Firehose, Lambda) for real time; export task for batch (up to 12 h).
- Composite alarms reduce noise with AND/OR/NOT.
- Alarm actions: EC2 stop/terminate/reboot/recover, Auto Scaling, SNS, Lambda, SSM.
- EventBridge: default, partner and custom buses; event patterns or schedules; archive and replay; schema registry; resource policies for cross-account.
- CloudTrail: 90-day event history free; trails to S3 + Athena for long-term; data events opt-in; Insights for anomalies; log file integrity validation.
- Organization trail = one trail for all accounts, members cannot disable it.
- Config rules (managed, Lambda, Guard) evaluate on change or periodically; remediate with SSM Automation; notify via EventBridge/SNS.
- Contributor Insights = top-N; Container Insights = ECS/EKS/Fargate; Lambda Insights = layer; Application Insights = automated app dashboards.
- Network Synthetic Monitor = agentless hybrid network probes over DX/VPN.

## Further reading

- https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Subscriptions.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Install-CloudWatch-Agent.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html
- https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html
- https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html
- https://docs.aws.amazon.com/config/latest/developerguide/remediation.html
