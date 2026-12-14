# Answers: Monitoring, Audit & Performance: CloudWatch, EventBridge, CloudTrail, Config

SAA-C03 · Module 22 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** Memory is an operating-system metric the hypervisor cannot see, so EC2 does not publish it by default. The unified CloudWatch agent collects memory, disk and other OS-level metrics and publishes them as custom metrics, and its configuration can be pushed to the fleet with Systems Manager.

**Why not the others:**
- A: Detailed monitoring only raises the frequency of the existing hypervisor metrics to 1 minute; it adds no memory metric.
- B: Flow Logs capture IP traffic metadata, not memory.
- D: Metric filters work on log data in CloudWatch Logs, not on metrics, and no memory data exists to filter.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Install-CloudWatch-Agent.html

---

### Q2
**Answer:** A

**Why A:** CloudTrail is on by default and the event history keeps 90 days of management events. DeleteTable is a management event, and the record includes the user identity, source IP address and time.

**Why not the others:**
- B: Logs Insights queries log groups; without a trail delivering to CloudWatch Logs there is nothing to query.
- C: Config shows configuration changes, and only if a recorder was set up; it links to CloudTrail for the "who".
- D: DynamoDB Streams capture item-level changes and stop when the table is deleted; they do not record who called DeleteTable.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html

---

### Q3
**Answer:** D

**Why D:** AWS Config records configuration items for security groups, giving a timeline of every rule change, and the restricted-ssh managed rule records compliance history for the same resource. Both answers come from one place.

**Why not the others:**
- A: Security groups have no CloudWatch metrics describing their rules.
- B: Flow Logs show traffic that was accepted or rejected, not the configuration of the group.
- C: GuardDuty finds threats such as port probing; it does not track configuration history or compliance.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/restricted-ssh.html

---

### Q4
**Answer:** B

**Why B:** The recover action on a StatusCheckFailed_System alarm migrates the instance to healthy hardware while keeping the instance ID, private IP addresses, Elastic IP addresses and instance metadata. System status checks detect underlying host problems.

**Why not the others:**
- A: An Auto Scaling group replaces the instance with a new one that has a new instance ID and private IP, so partners' allow-lists would break unless extra automation reattaches addresses.
- C: Instance status checks detect OS-level problems; rebooting on the same failed host does not fix a hardware failure.
- D: Launching a new instance from an AMI changes the instance ID and private IP and needs custom work.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-recover.html

---

### Q5
**Answer:** C

**Why C:** Subscription filters stream log events in near real time, and Amazon Data Firehose buffers and delivers them to S3 with no servers to manage.

**Why not the others:**
- A: Export tasks are batch jobs; data can take up to 12 hours to become exportable, and AWS advises against using repeated exports for continuous archiving.
- B: A daily export does not meet "within a few minutes".
- D: The CloudWatch agent sends logs to CloudWatch Logs, not directly to S3.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Subscriptions.html

---

### Q6
**Answer:** A

**Why A:** Console sign-in events are recorded by CloudTrail and delivered to the EventBridge default bus. A rule matching the sign-in event for the Root identity type can send to SNS, which emails the team within minutes. (Sign-in events for global endpoints arrive in us-east-1, so the rule belongs there.)

**Why not the others:**
- B: Config evaluates resource configurations; there is no managed rule that reacts to individual sign-in events.
- C: Insights detects unusual API volumes; it is not an alert per sign-in, and a morning review is not "within minutes".
- D: IAM Access Analyzer reports external access and unused access, not sign-in events.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event-cloudtrail.html

---

### Q7
**Answer:** D

**Why D:** A composite alarm evaluates the states of other alarms with AND, OR and NOT. Routing only the composite alarm to the paging topic means engineers are paged only when both are in ALARM, while the underlying alarms stay for dashboards.

**Why not the others:**
- A: More evaluation periods delays alarms but still pages for each condition separately.
- B: Adding CPU percentage to milliseconds of latency produces a meaningless number and removes the separate alarms.
- C: Batching notifications in SQS does not express "both conditions at once" and adds components.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Create_Composite_Alarm.html

---

### Q8
**Answer:** A, D

**Why A, D:** Log file integrity validation produces signed SHA-256 digest files that prove whether any log file was changed or deleted after delivery. S3 Object Lock in compliance mode stops any user, including the root user, from deleting or overwriting object versions until the 7-year retention ends.

**Why not the others:**
- B: An event data store can be deleted by an administrator once termination protection is turned off, so it doesn't meet "no one may delete" the way Object Lock compliance mode does. (Also, CloudTrail Lake has been closed to new customers since 31 May 2026; the answer is the same either way.)
- C: Event history is fixed at 90 days and cannot be extended.
- E: CloudWatch Logs retention can be changed and log groups can be deleted by administrators, so it does not give immutability.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html

---

### Q9
**Answer:** B

**Why B:** The managed Config rule detects public-read buckets, and an automatic remediation action runs an AWS-managed Systems Manager Automation document to turn on block public access. No custom code is needed.

**Why not the others:**
- A: Macie discovers sensitive data and reports bucket security posture, but it does not change bucket settings.
- C: Logging object access and reviewing weekly is neither automatic nor preventive of exposure.
- D: Bucket size has nothing to do with public access, and the Lambda function is custom code.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/remediation.html

---

### Q10
**Answer:** C

**Why C:** EventBridge Scheduler creates fully managed recurring schedules with rate or cron expressions and invokes Lambda directly. It is the recommended way to run scheduled serverless tasks.

**Why not the others:**
- A: An EC2 instance is a server to patch and pay for, against the serverless requirement.
- B: SQS delay queues allow at most 15 minutes of delay per message and need code to keep re-sending, which is fragile.
- D: Alarms react to metric thresholds, not to a clock; this would be unreliable.

**Ref:** https://docs.aws.amazon.com/scheduler/latest/UserGuide/what-is-scheduler.html

---

### Q11
**Answer:** D

**Why D:** S3 object-level operations like GetObject are data events, which are off by default. Adding a data event selector for that bucket to the trail records each request with the caller's identity and delivers it to the trail's (central) S3 bucket.

**Why not the others:**
- A: Default trails log management events only, such as CreateBucket or PutBucketPolicy, not object reads.
- B: Storage Lens gives aggregated usage and activity metrics, not per-request audit records.
- C: Insights flags unusual API volumes; it does not log each request.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html

---

### Q12
**Answer:** A

**Why A:** Log centralization rules are managed from the Organizations management account or a delegated administrator and copy new log data from many accounts and Regions into one destination account, with an optional backup Region. It needs no per-log-group setup.

**Why not the others:**
- B: Works, but needs subscription filters on every log group (and for new ones), a destination per Region and stream capacity management: much more overhead.
- C: Export tasks are batch, slow and need code in 40 accounts.
- D: Cross-account observability lets a monitoring account view telemetry; it does not copy data, and links are within a single Region.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs_Centralization.html

---

### Q13
**Answer:** B

**Why B:** AWS Config records configuration items and evaluates them against managed or custom rules, reporting compliant or non-compliant.

**Why not the others:**
- A: CloudTrail records API calls (who did what), not the desired state of resources.
- C: CloudWatch handles metrics, logs and alarms on performance.
- D: Inspector scans EC2, containers and Lambda for software vulnerabilities and network exposure.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html

---

### Q14
**Answer:** C

**Why C:** Contributor Insights analyzes structured log data and builds top-N time series, such as the top talkers or the IPs with the most rejected connections. It includes built-in rules for VPC Flow Logs.

**Why not the others:**
- A: A metric filter produces one aggregate metric (or a few dimensions); it does not rank unknown contributors.
- B: Application Insights builds dashboards for application stacks like .NET and SQL Server, not top-N network analysis.
- D: Metric Streams export metrics to Firehose; they do not analyze logs.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights.html

---

### Q15
**Answer:** A

**Why A:** Lambda Insights collects system-level metrics such as memory, CPU time, initialization (cold start) duration and network usage. It is enabled by adding the Lambda Insights extension as a layer, so no code changes are needed.

**Why not the others:**
- B: Container Insights is for ECS, EKS, Kubernetes and Fargate, not Lambda.
- C: Possible for some values but it is custom work and misses CPU and network metrics.
- D: Data events log who invoked the function, not its runtime performance.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Lambda-Insights.html

---

### Q16
**Answer:** D

**Why D:** Network Synthetic Monitor uses AWS-managed probes in your VPC subnets that send ICMP or TCP traffic to on-premises IP addresses over Direct Connect or VPN. It requires no agents and publishes packet loss and round-trip latency to CloudWatch.

**Why not the others:**
- A: Internet Monitor measures internet performance between end users and AWS-hosted apps, not private hybrid links.
- B: Reachability Analyzer checks configuration paths inside AWS; it sends no traffic and measures no latency.
- C: Canaries can test endpoints but must be scripted and maintained, which is more work than a managed probe and not designed for network-level loss metrics.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/what-is-network-monitor.html

---

### Q17
**Answer:** B

**Why B:** Logs Insights queries existing log data on demand across several log groups, with filter and stats commands such as `stats count(*) by bin(5m)`. It answers the question within seconds.

**Why not the others:**
- A: Metric filters are not retroactive; they only count events ingested after creation.
- C: Exporting can take up to 12 hours and adds steps.
- D: A subscription only sends new events, so the past 2 hours would be missing.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AnalyzingLogData.html

---

### Q18
**Answer:** C

**Why C:** Event buses support resource-based policies. A statement that allows events:PutEvents when aws:PrincipalOrgID matches the organization ID lets every current and future member account send events, and nobody outside the organization.

**Why not the others:**
- A: Member accounts forward AWS service events with EventBridge rules that target the central bus, and that delivery is authorized by the bus's resource policy. A role that people assume is not configuration on the bus and does not help service events get forwarded.
- B: SCPs limit what principals in member accounts can do; they cannot grant permission on the central bus or block outsiders.
- D: Archives store events for replay; they do not filter access.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-perms.html

---

### Q19
**Answer:** D

**Why D:** High-resolution custom metrics can be stored at 1-second granularity, and alarms on them can use 10-second or 30-second periods, giving near-immediate reaction.

**Why not the others:**
- A: Detailed monitoring applies to EC2 built-in metrics at 1-minute granularity; this is a custom metric and needs sub-minute alarms.
- B: Standard resolution is 1 minute, so an alarm cannot react within 10 seconds.
- C: Metric filters create standard-resolution metrics and add ingestion delay.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html

---

### Q20
**Answer:** A, B

**Why A, B:** The encrypted-volumes managed rule flags unencrypted EBS volumes without blocking their creation. AWS Config sends compliance change events to EventBridge, where a rule matching NON_COMPLIANT can notify the team through SNS.

**Why not the others:**
- C: CloudTrail Insights detects unusual API call rates, not unencrypted resources.
- D: An SCP would block volume creation, which the requirement forbids.
- E: VolumeIdleTime measures I/O idleness, not encryption.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/monitor-config-with-cloudwatchevents.html

---

### Q21
**Answer:** B

**Why B:** CloudTrail event history is enabled by default and shows the last 90 days of management events in each Region, at no charge. Longer retention needs a trail delivering to S3.

**Why not the others:**
- A: 30 days is not a CloudTrail retention value.
- C: There is no 1-year default; you would need a trail.
- D: 7 years is only possible by keeping trail logs in S3 (or a legacy Lake event data store).

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html

---

### Q22
**Answer:** C

**Why C:** An organization trail created in the management account (or by a delegated administrator) logs every member account, including new ones, and member accounts can see but not modify or delete it. Making it multi-Region covers all Regions.

**Why not the others:**
- A: Works but needs StackSets, an SCP and per-account trails: more to maintain.
- B: Config records resource configuration, not every API call.
- D: Cross-account observability shares metrics, logs and traces; it does not capture API activity.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html

---

### Q23
**Answer:** A

**Why A:** EventBridge archives store events sent to a bus (all or filtered, for a set or indefinite period), and a replay sends events from a chosen time window back to the bus so the fixed consumer can process them.

**Why not the others:**
- B: The schema registry documents event structures; it does not store events.
- C: A DLQ holds events EventBridge failed to deliver. Here delivery succeeded and the consumer dropped the events, so the DLQ would be empty.
- D: PutEvents data events record the API calls, not the event payloads for replay.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-archive.html

---

### Q24
**Answer:** D

**Why D:** Container Insights collects, aggregates and summarizes metrics and logs from ECS (including Fargate), EKS and Kubernetes at cluster, service and task level, and adds diagnostics such as container restarts. On ECS it is a cluster setting.

**Why not the others:**
- A: Lambda Insights is for Lambda functions.
- B: Application Insights targets application stacks such as .NET or SQL Server and is not the container-level metrics feature.
- C: Fargate has no EC2 instances that you manage.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContainerInsights.html

---

### Q25
**Answer:** B

**Why B:** You can associate a customer managed KMS key with a log group. The key policy must allow the CloudWatch Logs service principal for that Region. The company controls the key and can disable it, which makes the data unreadable.

**Why not the others:**
- A: Default encryption uses keys the customer cannot manage or disable.
- C: SSE-S3 is an S3 option, not a log group setting.
- D: Leaves the logs in CloudWatch Logs without the required key and adds a pipeline.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/encrypt-log-data-kms.html

---

### Q26
**Answer:** C

**Why C:** The Essentials log class (formerly Infrequent Access) has a lower ingestion price and still supports Logs Insights, KMS encryption and retention settings. Subscriptions and metric filters are not supported, but these logs don't use them.

**Why not the others:**
- A: 1-day retention breaks the 1-year requirement.
- B: Data protection masks sensitive data and costs extra; it does not reduce ingestion cost.
- D: Live Tail is an interactive streaming view; it does not store logs, and it isn't available on Essentials anyway.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html

---

### Q27
**Answer:** A

**Why A:** Subscription filters are supported only on Standard log groups, and a log group's class cannot be changed after creation. The fix is a new Standard log group that receives the logs, with the subscription filter to Lambda.

**Why not the others:**
- B: The log class is fixed at creation.
- C: Metric filters are not supported on Essentials log groups either.
- D: GetLogEvents is not supported for Essentials log groups, and polling is not near-real-time streaming.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html

---

### Q28
**Answer:** D

**Why D:** For Lambda targets, EventBridge uses the function's resource-based policy. The console adds the permission automatically, but the CLI and SDK don't, so you must add lambda:InvokeFunction for events.amazonaws.com with the rule ARN as source.

**Why not the others:**
- A: EventBridge does not use an IAM role to invoke Lambda targets on the same account.
- B: Data events log invocations; they do not grant permission.
- C: The default bus is correct for EC2 state-change events; moving the rule would stop matching them.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-use-resource-based.html

---

### Q29
**Answer:** B

**Why B:** Metric streams push metrics continuously in near real time to Amazon Data Firehose, which can deliver to partner HTTP endpoints (and S3). It avoids polling and API limits.

**Why not the others:**
- A: Polling code is what the company wants to avoid and can hit API limits at scale.
- C: CreateExportTask is for CloudWatch Logs, not metrics.
- D: Cross-account observability shares between AWS accounts, not with an external platform.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html

---

### Q30
**Answer:** C

**Why C:** Custom Lambda rules let you run any logic, including calling an external API, and report each resource as compliant or non-compliant. (Guard custom policy rules cannot call external APIs.)

**Why not the others:**
- A: required-tags checks that tag keys exist and optionally match listed values; it cannot validate against an external service.
- B: Tag policies standardize tag keys and allowed values defined in the policy; they can't call an API.
- D: Only managed rules cannot meet the custom requirement.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_develop-rules.html

---

### Q31
**Answer:** A

**Why A:** CloudTrail Insights builds a baseline of normal write management API volume and logs an Insights event when the call rate (or error rate) is unusual. Insights events go to EventBridge, so a rule can notify SNS without custom code.

**Why not the others:**
- B: Static thresholds per API need tuning and don't learn a baseline.
- C: Config rules evaluate resource settings, not API call rates.
- D: Custom queries and a baseline table are significant development.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-insights-events-with-cloudtrail.html

---

### Q32
**Answer:** B, E

**Why B, E:** CloudWatch alarms can call Auto Scaling policies and SNS topics directly, and one alarm can have several actions. The alarm scales out the group and notifies the engineer.

**Why not the others:**
- A: A fixed schedule ignores actual CPU and keeps adding capacity.
- C: Config evaluates configuration compliance, not performance metrics.
- D: Insights detects unusual API activity and is unrelated to CPU.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-simple-step.html

---

### Q33
**Answer:** D

**Why D:** The managed rule checks that HTTP listeners on ALBs redirect to HTTPS, and Config keeps a configuration timeline for each load balancer and its listeners, which serves the audit.

**Why not the others:**
- A: Counting 3xx responses doesn't prove configuration compliance and has no configuration history.
- B: CloudTrail shows who changed listeners, but not whether the current configuration is compliant.
- C: Access logs record requests, not configuration.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/alb-http-to-https-redirection-check.html

---

### Q34
**Answer:** B

**Why B:** Cross-account subscriptions use a CloudWatch Logs destination in the recipient account. The destination wraps the Kinesis stream, uses an IAM role that CloudWatch Logs assumes to put records, and has an access policy naming the sender account. The sender's subscription filter points at the destination ARN.

**Why not the others:**
- A: Log group subscription filters can't target a Kinesis stream in another account directly; the destination is required.
- C: Export to S3 is batch (up to 12 hours), not near real time.
- D: Polling with FilterLogEvents across accounts is not supported this way and is not streaming.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CrossAccountSubscriptions.html

---

### Q35
**Answer:** A

**Why A:** Detailed monitoring publishes EC2 metrics every 1 minute instead of every 5 minutes, with no agent.

**Why not the others:**
- B: Works but is more effort than a single setting.
- C: Metric streams export metrics; they don't change publishing frequency.
- D: Logs Insights queries logs and does not produce scaling metrics.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-detailed-monitoring.html

---

### Q36
**Answer:** C

**Why C:** The agent reads its configuration from Parameter Store, and Systems Manager (Run Command or State Manager with the AmazonCloudWatch-ManageAgent document) can install and configure it on EC2 and on-premises managed nodes from one place.

**Why not the others:**
- A: Rebuilding AMIs for each change is slow, and it doesn't cover on-premises servers.
- B: Custom cron jobs on 550 servers are more to maintain.
- D: The legacy Logs agent is deprecated and collects only logs.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Install-CloudWatch-Agent.html

---

### Q37
**Answer:** D

**Why D:** Metric filters work on CloudWatch Logs, so the trail must also deliver to a log group. A metric filter matching failed ConsoleLogin events creates a metric, and an alarm with a threshold of 5 over 5 minutes alerts the team.

**Why not the others:**
- A: Insights detects unusual volumes against a baseline, not a fixed threshold, and needs no metric filter.
- B: Scheduled Athena queries are custom work and not an alarm.
- C: Access Analyzer doesn't report sign-in failures.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudwatch-alarms-for-cloudtrail.html

---

### Q38
**Answer:** A

**Why A:** CloudTrail sends management events to EventBridge in near real time. A rule matching AuthorizeSecurityGroupIngress can invoke Lambda, which inspects the request and calls RevokeSecurityGroupIngress within seconds.

**Why not the others:**
- B: A 24-hour periodic trigger is far too slow. (A change-triggered Config rule would be faster but still slower than EventBridge.)
- C: Flow Logs show traffic and do not change the rule.
- D: Hourly scans detect exposure but don't remove it.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event-cloudtrail.html

---

### Q39
**Answer:** C

**Why C:** With a 1-minute period and data every 5 minutes, most periods have no data and the alarm reports INSUFFICIENT_DATA. Aligning the period with the publishing interval (or changing missing-data treatment) fixes it.

**Why not the others:**
- A: Higher resolution doesn't help if the application still publishes every 5 minutes.
- B: Composite alarms combine alarm states; the child alarm would still flip.
- D: Detailed monitoring applies to EC2 metrics, not this custom metric.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html

---

### Q40
**Answer:** D

**Why D:** An aggregator collects Config configuration and compliance data from multiple accounts and Regions into one aggregator account. With an organization source, all member accounts are included automatically.

**Why not the others:**
- A: Dashboards show metrics, not Config compliance per rule and resource.
- B: CloudTrail Insights is about API anomalies.
- C: Forwarding events is custom work and gives a stream of changes, not a compliance view.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/aggregate-data.html

---

### Q41
**Answer:** C

**Why C:** For targets such as ECS tasks, Kinesis streams, Step Functions and Systems Manager, EventBridge assumes an IAM role you attach to the target. The role needs ecs:RunTask and iam:PassRole for the task execution and task roles.

**Why not the others:**
- A: ECS clusters don't support resource-based policies for this; resource policies are used for Lambda, SNS, SQS and similar targets.
- B: Archives store events; they don't grant permissions.
- D: Partner buses receive SaaS events; they don't fix permissions.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-use-identity-based.html

---

### Q42
**Answer:** A

**Why A:** CloudTrail records ModifyRule, CreateRule and other ELB API calls with the identity, time and source IP.

**Why not the others:**
- B: Metrics show traffic and errors, not who changed configuration.
- C: Access logs record client requests to the load balancer.
- D: Trusted Advisor makes best-practice recommendations and doesn't log changes.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-monitoring.html

---

### Q43
**Answer:** B

**Why B:** Metric filters are not retroactive: they publish data points only for log events that arrive after the filter is created. Use Logs Insights to analyze older events.

**Why not the others:**
- A: Metric filters work with or without KMS encryption.
- C: Retention has no effect on metric filters.
- D: Metric data appears shortly after ingestion, not after 7 days.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/MonitoringLogData.html

---

### Q44
**Answer:** D

**Why D:** New log groups keep data forever by default. A 30-day retention setting makes CloudWatch Logs delete older events automatically, cutting storage cost.

**Why not the others:**
- A: Manual exports and deletion are effort and also delete current logs.
- B: Data protection masks sensitive data; it adds cost.
- C: Moving Regions doesn't reduce stored data.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html

---

### Q45
**Answer:** A, C

**Why A, C:** SSE-KMS with a customer managed key adds a second permission check: readers need kms:Decrypt as well as S3 access. A bucket policy that allows the CloudTrail service only for the specific trail ARN (aws:SourceArn) prevents confused-deputy writes from other trails.

**Why not the others:**
- B: Public access exposes sensitive audit data; share with auditors through scoped cross-account access instead.
- D: Versioning helps recover overwritten or deleted logs and is required for Object Lock; suspending it weakens protection.
- E: Allowing members to delete logs defeats the purpose of a central audit trail.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/create-s3-bucket-policy-for-cloudtrail.html

---

### Q46
**Answer:** A

**Why A:** Instance status check failures come from the OS or instance configuration. A reboot action on a StatusCheckFailed_Instance alarm is the standard automatic first response.

**Why not the others:**
- B: Recovery is for system status check failures (host hardware); here the system check is healthy.
- C: Config tracks configuration compliance and takes no action on health.
- D: Insights detects API anomalies, not instance health.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/UsingAlarmActions.html

---

### Q47
**Answer:** C

**Why C:** A conformance pack bundles Config rules and remediation actions into one unit; an organization conformance pack deploys and manages it across all member accounts from the management or delegated administrator account. AWS provides PCI sample templates.

**Why not the others:**
- A: Account Factory provisions accounts; it doesn't manage rule packs on existing accounts.
- B: Manual per-account rules don't scale and are not one managed unit.
- D: A trail logs API calls; it doesn't evaluate compliance.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/conformance-packs.html

---

### Q48
**Answer:** D

**Why D:** Application Insights scans the resources of an application such as .NET with SQL Server, recommends and configures metrics, logs and alarms, uses machine learning to detect problems, and groups related observations into problems on an automated dashboard. Findings also go to EventBridge and Systems Manager OpsCenter.

**Why not the others:**
- A: Contributor Insights shows top-N contributors from logs; it doesn't set up application monitoring.
- B: Container Insights is for containers on ECS/EKS/Kubernetes.
- C: Saved queries need manual design and don't detect problems automatically.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch-application-insights.html

---

### Q49
**Answer:** B

**Why B:** With schema discovery on, EventBridge infers schemas for events on the bus, stores versions in the registry and can generate code bindings for languages such as Java, Python and TypeScript.

**Why not the others:**
- A: Archives keep events for replay, not schema documentation.
- C: Querying logs doesn't give versioned schemas or code bindings.
- D: API destinations send events to HTTP endpoints.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-schema-registry.html

---

### Q50
**Answer:** A

**Why A:** SaaS partners publish to a partner event source in your account. You associate it with a partner event bus and create rules there that target Step Functions directly. No servers or webhooks are needed.

**Why not the others:**
- B: Works but needs custom code and an endpoint to secure.
- C: Polling is what the company wants to avoid.
- D: Partner events arrive on the partner event bus, not the default bus.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-saas.html

---

### Q51
**Answer:** C

**Why C:** Config advanced query uses a SQL SELECT subset to query current configuration items, and run against an aggregator it covers all accounts and Regions.

**Why not the others:**
- A: Event history covers 90 days in one Region and shows API calls, not current state.
- B: Metrics don't contain instance types per account.
- D: Trusted Advisor checks give recommendations, not ad hoc inventory queries.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/querying-AWS-resources.html

---

### Q52
**Answer:** D

**Why D:** Athena queries data in place in S3 and charges per amount of data scanned. Partition projection keeps scans small. For occasional queries this is the cheapest option.

**Why not the others:**
- A: Ingesting and storing years of logs in CloudWatch Logs costs far more for rare queries.
- B: A provisioned cluster runs (and is billed) continuously.
- C: Importing 3 years of events into CloudTrail Lake incurs ingestion and retention charges for data that is rarely queried, which costs more than querying in place with Athena. (Lake has also been closed to new customers since 31 May 2026.)

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/cloudtrail-logs.html

---

### Q53
**Answer:** A

**Why A:** Bus-to-bus delivery puts the events on Account B's own event bus. Account B writes and changes its own rules on that bus, so it controls the filtering and can add targets without asking Account A. This is the long-standing cross-account pattern and still the right one when the receiving account must own the routing.

**Why not the others:**
- B: Since January 2025, EventBridge can deliver directly to an SQS queue in another account, but the filtering then lives in Account A's rule, so Account B cannot change it or add targets on its own. Before 2025 this direct target was not possible.
- C: An SNS topic in Account A keeps routing in Account A and adds a component.
- D: Custom code and cross-account credentials in Account A, with routing still owned by Account A.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-cross-account.html

---

### Q54
**Answer:** A

**Why A:** CloudWatch dashboards are global and widgets can show metrics from different Regions (and accounts) on the same dashboard.

**Why not the others:**
- B: Dashboards are not limited to one Region.
- C: Streaming to S3 doesn't give a live view.
- D: Config aggregators show configuration and compliance, not metrics.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Cross-Account-Cross-Region.html

---

### Q55
**Answer:** C

**Why C:** Data protection policies use managed data identifiers (email addresses, credit card numbers and more) to mask matching data at ingestion. Only principals with logs:Unmask can view the original values.

**Why not the others:**
- A: Works long-term but is development effort and would also remove values the security team must see.
- B: Custom pipeline with extra cost and code.
- D: Encryption at rest doesn't mask data for users who can read the log group.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html

---

### Q56
**Answer:** A, B, C

**Why A, B, C:** CloudWatch alarms handle performance alerts (5xx counts), CloudTrail records who called the ELB APIs, and Config managed rules (such as elb-acm-certificate-required) check listener configuration continuously.

**Why not the others:**
- D: GuardDuty detects threats; it doesn't check configuration or identify configuration authors.
- E: Inspector scans EC2, containers and Lambda for vulnerabilities, not load balancers.
- F: Trusted Advisor does not record who changed resources.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/elb-acm-certificate-required.html

---

### Q57
**Answer:** D

**Why D:** Config only detects. Prevention needs an authorization control: an SCP with a Deny on rds:CreateDBInstance when the rds:StorageEncrypted condition key is false blocks creation in every account under the OU.

**Why not the others:**
- A: The instance is still created and deleting databases automatically is risky.
- B: Faster detection is still detection.
- C: Notifications don't prevent anything.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html

---

### Q58
**Answer:** B

**Why B:** Synthetics canaries are scripts that run on a schedule (for example every 5 minutes) to exercise endpoints and user flows like login and checkout, publishing success and duration metrics you can alarm on.

**Why not the others:**
- A: Contributor Insights needs real traffic and shows top contributors, not flow health.
- C: Network Synthetic Monitor measures network loss/latency to hybrid destinations, not application flows.
- D: Config checks configuration, not whether the site works.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html

---

### Q59
**Answer:** C

**Why C:** Events from global services such as IAM are delivered to the us-east-1 Region. A single-Region trail in eu-west-1 doesn't capture them; a multi-Region trail does.

**Why not the others:**
- A: IAM calls are management events, not data events.
- B: Insights adds anomaly detection but won't record events the trail can't see.
- D: Config records configuration, not API calls.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html

---

### Q60
**Answer:** A

**Why A:** EventBridge Pipes connect a source (SQS) to a target (Step Functions) with optional filtering and an enrichment step (Lambda, API Gateway, API destination or Step Functions), without glue code.

**Why not the others:**
- B: A polling server adds operations work and code.
- C: Alarms react to queue depth, not individual messages, and can't pass message content.
- D: S3 notifications are for S3 object events, not SQS messages.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes.html

---

### Q61
**Answer:** B

**Why B:** AWS Config supports continuous or daily recording, and you can override the frequency per resource type. Daily recording records the latest state once every 24 hours, cutting the number of configuration items for high-churn resources while security-sensitive types stay continuous.

**Why not the others:**
- A: Stopping the recorder loses compliance data entirely.
- C: Delivery channel frequency controls how often snapshots are delivered to S3, not how many configuration items are recorded (and billed).
- D: Insights detects API anomalies and doesn't provide configuration compliance.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html

---

### Q62
**Answer:** D

**Why D:** SetAlarmState changes the alarm state temporarily, triggering its actions (the SNS notification). The alarm returns to its real state at the next evaluation.

**Why not the others:**
- A: Changing thresholds in production risks forgetting to revert and still depends on data.
- B: Stopping production instances causes an outage.
- C: Recreating the alarm doesn't trigger its actions.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_SetAlarmState.html

---

### Q63
**Answer:** C, E

**Why C, E:** Network activity events record API calls made through your VPC endpoints, including from principals outside your organization and calls denied by the endpoint policy. An endpoint policy with aws:PrincipalOrgID denies use of the endpoint by anyone outside the organization.

**Why not the others:**
- A: Server access logs cover only the company's own buckets, and calls to other buckets through the endpoint would be missed; they also don't block anything.
- B: Flow Logs show IP traffic, not API calls or principals.
- D: Insights flags unusual error rates; it neither records each call nor blocks access.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-network-events-with-cloudtrail.html

---

### Q64
**Answer:** B, D

**Why B, D:** The unified CloudWatch agent runs on on-premises Linux and Windows servers to collect system metrics and logs. Outside EC2 it needs credentials, provided through a Systems Manager hybrid activation, IAM Roles Anywhere, or an IAM user's keys, with the CloudWatchAgentServerPolicy permissions.

**Why not the others:**
- A: Detailed monitoring is an EC2 feature and doesn't apply to on-premises servers.
- C: Flow Logs capture network metadata, not memory, disk or application logs.
- E: Metric streams export CloudWatch metrics out of AWS; they don't ingest on-premises data.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/install-CloudWatch-Agent-on-premise.html

---

### Q65
**Answer:** A, C, D

**Why A, C, D:** Retention is per log group (1 day to 10 years, or never expire by default). Subscription filters deliver to Kinesis Data Streams, Data Firehose and Lambda. Log data is always encrypted at rest and you can associate a customer managed KMS key.

**Why not the others:**
- B: Export tasks are batch; data can take up to 12 hours to be exportable.
- E: Metric filters are not retroactive.
- F: Logs Insights can query many log groups at once, and with cross-account observability, many accounts.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html

---

### Q66
**Answer:** A, D

**Why A, D:** Trails can log only Write management events, which removes high-volume read calls. Advanced event selectors can limit S3 data events to a specific bucket using a resources.ARN StartsWith condition. Together they keep exactly what auditors need.

**Why not the others:**
- B: Event history keeps only 90 days of management events and no data events.
- C: Insights detects anomalies; it doesn't record object-level access and adds cost.
- E: Adding CloudWatch Logs delivery increases cost; the S3 trail cost is unchanged.

**Ref:** https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html

---
