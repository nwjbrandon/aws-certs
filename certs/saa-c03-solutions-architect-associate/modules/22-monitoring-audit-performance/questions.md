# Questions: Monitoring, Audit & Performance: CloudWatch, EventBridge, CloudTrail, Config

SAA-C03 · Module 22 · 66 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 3.2 · **Difficulty:** easy

An operations team runs a Java application on a fleet of Amazon EC2 instances. The application occasionally slows down and the team suspects memory pressure. The CloudWatch console shows CPU and network metrics for the instances but no memory metric. What should a solutions architect do to collect memory utilization with the LEAST effort?

- A. Enable detailed monitoring on each EC2 instance.
- B. Turn on VPC Flow Logs for the subnets that contain the instances.
- C. Install the unified CloudWatch agent on the instances and configure it to collect memory metrics.
- D. Create a CloudWatch metric filter on the default EC2 metrics namespace to derive memory usage.

---

### Q2
**Task:** 1.3 · **Difficulty:** easy

Yesterday a production Amazon DynamoDB table was deleted. The security team needs to find out which IAM identity deleted it and from which source IP address. No additional logging was configured in the account. Which service should the team use?

- A. AWS CloudTrail event history
- B. Amazon CloudWatch Logs Insights
- C. AWS Config resource timeline
- D. Amazon DynamoDB Streams

---

### Q3
**Task:** 1.3 · **Difficulty:** medium

An auditor asks a company to show how the inbound rules of a specific security group have changed over the past six months and whether the security group was ever non-compliant with a rule that forbids SSH from 0.0.0.0/0. Which AWS service provides this information MOST directly?

- A. Amazon CloudWatch metrics for the security group
- B. VPC Flow Logs stored in Amazon S3
- C. Amazon GuardDuty findings
- D. AWS Config with the restricted-ssh managed rule

---

### Q4
**Task:** 2.2 · **Difficulty:** medium

A legacy application runs on a single EBS-backed Amazon EC2 instance that has an Elastic IP address registered with partners' firewalls. The company wants the instance to come back automatically if the underlying AWS hardware fails, keeping the same instance ID, private IP address and Elastic IP address. Which solution meets these requirements?

- A. Place the instance in an Auto Scaling group with a minimum, maximum and desired capacity of 1.
- B. Create a CloudWatch alarm on the StatusCheckFailed_System metric with the EC2 recover action.
- C. Create a CloudWatch alarm on the StatusCheckFailed_Instance metric with the EC2 reboot action.
- D. Create an EventBridge rule that launches a new instance from the latest AMI when the instance stops.

---

### Q5
**Task:** 1.3 · **Difficulty:** medium

A company must copy application logs from Amazon CloudWatch Logs into an Amazon S3 bucket for a security analytics tool. The logs must arrive in S3 within a few minutes of being written. Which solution meets these requirements with the LEAST operational overhead?

- A. Schedule an AWS Lambda function every 5 minutes to call CreateExportTask for the log group.
- B. Use the CloudWatch Logs console to export the log group to S3 once a day.
- C. Create a subscription filter on the log group with an Amazon Data Firehose stream that delivers to the S3 bucket.
- D. Install the CloudWatch agent on the application servers and configure it to write directly to S3.

---

### Q6
**Task:** 1.1 · **Difficulty:** medium

A security policy requires the security team to receive an email within minutes whenever anyone signs in to the AWS Management Console with the root user of the production account. Which solution meets this requirement?

- A. Create an Amazon EventBridge rule that matches the AWS Console Sign In via CloudTrail event where the user identity type is Root, and target an Amazon SNS topic with an email subscription.
- B. Create an AWS Config rule that checks for root user sign-ins and sends compliance results to an SNS topic.
- C. Enable CloudTrail Insights and review the Insights events in the CloudTrail console each morning.
- D. Use IAM Access Analyzer to generate findings for root user activity and email the findings report.

---

### Q7
**Task:** 2.2 · **Difficulty:** medium

An on-call team receives too many pages. A web tier has one CloudWatch alarm for high CPU and another for high p99 latency. Engineers only want to be paged when both conditions are true at the same time, but they still want the individual alarms to exist for dashboards. What should a solutions architect do?

- A. Increase the evaluation periods of both alarms so they trigger less often.
- B. Replace both alarms with a single alarm on a metric math expression that adds CPU and latency.
- C. Configure an EventBridge rule that forwards alarm state changes to an SQS queue for batching.
- D. Create a composite alarm with an AND rule over the two alarms and send only the composite alarm to the paging SNS topic.

---

### Q8
**Task:** 1.3 · **Difficulty:** hard

A financial services company must keep AWS CloudTrail logs for 7 years. Auditors must be able to prove that no log file was modified or deleted after CloudTrail delivered it, and no one, including administrators, may delete logs during the retention period. Which combination of steps meets these requirements? (Choose two.)

- A. Enable log file integrity validation on the trail.
- B. Create a CloudTrail Lake event data store with 7-year retention in the account.
- C. Increase the CloudTrail event history retention period to 7 years.
- D. Deliver the trail to an S3 bucket that has S3 Object Lock in compliance mode with a 7-year default retention.
- E. Also send the trail to a CloudWatch Logs log group with the retention set to never expire.

---

### Q9
**Task:** 1.3 · **Difficulty:** medium

A company wants any Amazon S3 bucket that becomes publicly readable to have public access blocked automatically, without engineers writing or maintaining custom code. Which solution meets this requirement?

- A. Enable Amazon Macie and configure it to block public access on buckets it finds.
- B. Use the AWS Config managed rule s3-bucket-public-read-prohibited with an automatic remediation that runs an AWS Systems Manager Automation document to block public access.
- C. Enable CloudTrail data events for all buckets and review them weekly.
- D. Create a CloudWatch alarm on the S3 BucketSizeBytes metric that triggers a Lambda function.

---

### Q10
**Task:** 3.2 · **Difficulty:** easy

A developer needs an AWS Lambda function to run every 15 minutes to clean up temporary records. The solution must be serverless and require minimal management. What should the developer use?

- A. A cron job on a small Amazon EC2 instance
- B. An Amazon SQS delay queue that re-sends a message every 15 minutes
- C. An Amazon EventBridge Scheduler schedule with a rate expression that invokes the function
- D. A CloudWatch alarm that invokes the function when the Invocations metric is zero

---

### Q11
**Task:** 1.3 · **Difficulty:** medium

An S3 bucket stores sensitive health records. Compliance requires the company to record every GetObject request on that bucket, including the IAM principal that made it, and keep the records in a central audit account. A multi-Region trail with default settings already exists. What should a solutions architect do?

- A. Nothing; the existing trail already captures GetObject requests as management events.
- B. Enable Amazon S3 Storage Lens for the bucket.
- C. Turn on CloudTrail Insights for the trail.
- D. Configure the trail to log S3 data events for that bucket.

---

### Q12
**Task:** 2.2 · **Difficulty:** hard

A company has 40 AWS accounts in AWS Organizations across three Regions. The security team wants copies of all new CloudWatch Logs data from every account and Region in a single log archive account, with a backup copy in a second Region of that account. The team wants the LEAST operational overhead. Which solution meets these requirements?

- A. Create CloudWatch Logs centralization rules from the management account (or a delegated administrator) that copy log data into the log archive account and specify a backup Region.
- B. Create subscription filters on every log group in every account that send to a cross-account destination backed by Kinesis Data Streams in the log archive account.
- C. Run a nightly Lambda function in each account that calls CreateExportTask into a central S3 bucket.
- D. Configure CloudWatch cross-account observability links from every account to the log archive account.

---

### Q13
**Task:** 1.1 · **Difficulty:** easy

Which AWS service continuously records resource configurations and evaluates them against desired settings, such as "all EBS volumes must be encrypted"?

- A. AWS CloudTrail
- B. AWS Config
- C. Amazon CloudWatch
- D. Amazon Inspector

---

### Q14
**Task:** 3.2 · **Difficulty:** easy

A network engineer sends VPC Flow Logs to CloudWatch Logs. The engineer wants a continuously updated graph of the 10 source IP addresses that generate the most rejected connections, without writing code. Which feature should the engineer use?

- A. CloudWatch Logs metric filters
- B. CloudWatch Application Insights
- C. CloudWatch Contributor Insights
- D. CloudWatch Metric Streams

---

### Q15
**Task:** 3.2 · **Difficulty:** medium

A team wants to troubleshoot an AWS Lambda function that has slow cold starts. They need per-invocation system metrics such as memory used, CPU time and initialization duration, collected with minimal code changes. What should they do?

- A. Enable CloudWatch Lambda Insights by adding the Lambda Insights extension layer to the function.
- B. Enable CloudWatch Container Insights for the function.
- C. Create a CloudWatch Logs metric filter on the REPORT lines and build a dashboard.
- D. Turn on CloudTrail data events for Lambda Invoke.

---

### Q16
**Task:** 2.2 · **Difficulty:** medium

A company connects its data center to a VPC through AWS Direct Connect with a Site-to-Site VPN as backup. The network team wants AWS-managed monitoring of round-trip time and packet loss from the VPC to several on-premises servers, without installing agents, and with metrics in CloudWatch. Which solution meets these requirements?

- A. CloudWatch Internet Monitor
- B. VPC Reachability Analyzer
- C. CloudWatch Synthetics canaries running in a Lambda function in the VPC
- D. CloudWatch Network Synthetic Monitor

---

### Q17
**Task:** 1.3 · **Difficulty:** easy

During an incident, an engineer needs to count how many log events containing "PaymentDeclined" were written in the last 2 hours, grouped by 5-minute intervals, across three log groups. The result is needed now, and no metric filter exists. What should the engineer use?

- A. Create a metric filter now and look at the resulting metric for the last 2 hours.
- B. Run a CloudWatch Logs Insights query against the three log groups.
- C. Export the log groups to S3 and query them with Amazon Athena.
- D. Create a subscription filter to Amazon OpenSearch Service and build a visualization.

---

### Q18
**Task:** 1.1 · **Difficulty:** hard

A company wants all member accounts in its organization to send specific AWS service events to a custom event bus in a central security account, where rules route them to an incident-response workflow. Accounts outside the organization must not be able to put events on the bus. Which configuration is required on the central event bus?

- A. An IAM role in the security account that each member account's users assume to call PutEvents.
- B. An SCP in the organization that allows events:PutEvents only to the central bus ARN.
- C. A resource-based policy on the event bus that allows events:PutEvents with a condition on aws:PrincipalOrgID equal to the organization ID.
- D. An archive on the event bus with a filter that drops events from external accounts.

---

### Q19
**Task:** 3.2 · **Difficulty:** medium

A trading application publishes a queue-depth metric. The operations team needs an alarm that can react within about 10 seconds of the value crossing a threshold. What should a solutions architect recommend?

- A. Enable EC2 detailed monitoring and create an alarm with a 1-minute period.
- B. Publish the metric as a standard-resolution custom metric and use an anomaly detection alarm.
- C. Send the value to CloudWatch Logs and create a metric filter with a 1-minute alarm.
- D. Publish the metric as a high-resolution custom metric and create an alarm with a 10-second period.

---

### Q20
**Task:** 1.3 · **Difficulty:** medium

A company wants to detect any Amazon EBS volume that is created without encryption and notify the security team automatically. Existing deployment pipelines must not be blocked. Which combination of steps meets these requirements? (Choose two.)

- A. Enable the AWS Config managed rule encrypted-volumes.
- B. Create an Amazon EventBridge rule that matches AWS Config compliance change events with a NON_COMPLIANT status and targets an SNS topic.
- C. Enable CloudTrail Insights on the account trail.
- D. Attach an SCP that denies ec2:CreateVolume when ec2:Encrypted is false.
- E. Create a CloudWatch alarm on the EBS VolumeIdleTime metric.

---

### Q21
**Task:** 1.3 · **Difficulty:** easy

Without creating a trail, for how long can a company view management events in the AWS CloudTrail event history?

- A. 30 days
- B. 90 days
- C. 1 year
- D. 7 years

---

### Q22
**Task:** 1.1 · **Difficulty:** medium

A company uses AWS Organizations with 25 member accounts. The security team must capture API activity from every existing and future account in all Regions, and administrators in member accounts must not be able to stop or delete the logging. Which solution meets these requirements with the LEAST operational overhead?

- A. Create a multi-Region trail in each member account with a CloudFormation StackSet and add an SCP that denies cloudtrail:StopLogging.
- B. Enable AWS Config in every account and Region and use an aggregator in the management account.
- C. Create an organization trail in the management account that applies to all Regions and delivers to a central S3 bucket.
- D. Enable CloudWatch cross-account observability and link every member account to the security account.

---

### Q23
**Task:** 2.2 · **Difficulty:** medium

An order-processing service consumes events from a custom Amazon EventBridge event bus. A bug in the consumer caused it to drop events for 3 hours. After deploying a fix, the team wants to reprocess the events from that window without asking producers to resend them. Which feature should have been configured to allow this?

- A. An EventBridge archive on the event bus, then a replay of the 3-hour window
- B. An EventBridge schema registry with schema discovery turned on
- C. A dead-letter queue on the rule target
- D. CloudTrail data events for EventBridge PutEvents

---

### Q24
**Task:** 3.2 · **Difficulty:** easy

A company runs microservices on Amazon ECS with AWS Fargate. The operations team wants CPU, memory, network and storage metrics aggregated at the cluster, service and task levels, along with diagnostic information such as container restart failures, with minimal setup. What should they enable?

- A. CloudWatch Lambda Insights
- B. CloudWatch Application Insights
- C. Detailed monitoring on the underlying EC2 instances
- D. CloudWatch Container Insights on the ECS cluster

---

### Q25
**Task:** 1.3 · **Difficulty:** medium

A compliance rule states that application logs in Amazon CloudWatch Logs must be encrypted with a key that the company controls and can disable. What should a solutions architect do?

- A. Nothing; CloudWatch Logs already encrypts with the AWS managed key aws/logs, which the company can disable.
- B. Create a customer managed KMS key whose key policy allows the CloudWatch Logs service principal to use it, and associate the key with the log groups.
- C. Enable SSE-S3 on the log groups.
- D. Export the logs to S3 every hour and encrypt the bucket with SSE-KMS.

---

### Q26
**Task:** 1.3 · **Difficulty:** medium

A company ingests several terabytes per month of verbose debug logs into CloudWatch Logs. The logs are needed only for occasional after-the-fact investigations with CloudWatch Logs Insights, and no alarms, metric filters or subscriptions use them. The company wants to reduce cost while keeping the logs in CloudWatch for 1 year. What should a solutions architect do?

- A. Keep the Standard log class and reduce retention to 1 day.
- B. Turn on CloudWatch Logs data protection for the log groups.
- C. Send the debug logs to new log groups that use the Essentials (formerly Infrequent Access) log class with 1-year retention.
- D. Enable Live Tail on the log groups instead of storing them.

---

### Q27
**Task:** 2.2 · **Difficulty:** hard

A team created a log group in the Essentials (formerly Infrequent Access) log class to save money. They now need to stream new events from the application in near real time to a Lambda function for alerting, but creating a subscription filter on the log group fails. What should they do?

- A. Create a new log group in the Standard log class, point the application at it, and add the subscription filter there.
- B. Change the log class of the existing log group to Standard and retry.
- C. Create a metric filter on the Essentials log group and alarm on it instead.
- D. Use the GetLogEvents API from the Lambda function every minute to poll the Essentials log group.

---

### Q28
**Task:** 1.1 · **Difficulty:** medium

An Amazon EventBridge rule on the default event bus matches EC2 instance state changes and targets a Lambda function that was created with the AWS CLI. The rule shows matched events, but the function is never invoked, and the FailedInvocations metric increases. What is the MOST likely fix?

- A. Attach the AWSLambdaRole managed policy to the EventBridge service-linked role.
- B. Enable CloudTrail data events for Lambda.
- C. Move the rule to a custom event bus.
- D. Add a statement to the Lambda function's resource-based policy that allows events.amazonaws.com to invoke the function, scoped to the rule ARN.

---

### Q29
**Task:** 3.2 · **Difficulty:** medium

A company uses a third-party observability platform and wants all Amazon CloudWatch metrics from its account to appear there within a few minutes, without writing polling code or exceeding GetMetricData API limits. What should a solutions architect recommend?

- A. Schedule a Lambda function to call GetMetricData every minute and push results to the platform.
- B. Create a CloudWatch metric stream that sends metrics through Amazon Data Firehose to the platform's HTTP endpoint.
- C. Export the CloudWatch metrics to S3 with CreateExportTask and give the platform access to the bucket.
- D. Use CloudWatch cross-account observability to share metrics with the platform.

---

### Q30
**Task:** 1.3 · **Difficulty:** medium

A company must verify that every EC2 instance's CostCenter tag value exists in an internal cost-center service that exposes a REST API. No AWS Config managed rule can call that API. What should a solutions architect use?

- A. AWS Config managed rule required-tags
- B. A tag policy in AWS Organizations
- C. An AWS Config custom rule backed by an AWS Lambda function that calls the API
- D. An AWS Config conformance pack built only from managed rules

---

### Q31
**Task:** 1.3 · **Difficulty:** hard

A company wants to be alerted automatically when the rate of TerminateInstances or DeleteBucket API calls in an account becomes unusual compared with the account's normal pattern, for example a sudden burst from a compromised automation role. Which solution meets this requirement with the LEAST custom development?

- A. Enable CloudTrail Insights for API call rate on the trail and create an EventBridge rule for Insights events that notifies an SNS topic.
- B. Create CloudWatch metric filters for each API name and set static thresholds on alarms.
- C. Enable AWS Config rules for EC2 and S3 resources.
- D. Use Amazon Athena to query CloudTrail logs in S3 every hour and compare counts with a baseline table.

---

### Q32
**Task:** 2.2 · **Difficulty:** medium

An EC2 Auto Scaling group runs a web application. When the group's average CPU utilization stays above 70% for 5 minutes, the group must add instances and the on-call engineer must be notified. Which combination of steps meets these requirements? (Choose two.)

- A. Create an EventBridge Scheduler schedule that increases desired capacity every 5 minutes.
- B. Create a CloudWatch alarm on the group's CPUUtilization and set a step scaling policy of the group as an alarm action.
- C. Create an AWS Config rule that evaluates the group's CPU.
- D. Enable CloudTrail Insights for the Auto Scaling API.
- E. Add an SNS topic with the engineer's subscription as another action on the same alarm.

---

### Q33
**Task:** 1.3 · **Difficulty:** medium

A company must continuously confirm that every Application Load Balancer redirects HTTP to HTTPS and keep a history of each load balancer's listener configuration for audits. Which service meets this requirement?

- A. Amazon CloudWatch, with a dashboard of the HTTPCode_ELB_3XX_Count metric
- B. AWS CloudTrail, with a trail that records ModifyListener calls
- C. Elastic Load Balancing access logs stored in S3
- D. AWS Config, with the alb-http-to-https-redirection-check managed rule

---

### Q34
**Task:** 1.1 · **Difficulty:** hard

Application logs in Account A must be delivered in near real time to an Amazon Kinesis data stream in Account B. Which configuration is required?

- A. In Account A, create a subscription filter that targets the Kinesis stream ARN in Account B directly, and add a stream resource policy in Account B.
- B. In Account B, create a CloudWatch Logs destination for the stream with an IAM role that can put records and a destination access policy that allows Account A; in Account A, create a subscription filter that uses the destination ARN.
- C. In Account A, export the log group to an S3 bucket in Account B and configure S3 event notifications to Kinesis.
- D. In Account B, create a Kinesis Data Streams consumer that calls FilterLogEvents in Account A every few seconds.

---

### Q35
**Task:** 3.2 · **Difficulty:** easy

An Auto Scaling group reacts too slowly to traffic spikes because its CPU alarm sees a new data point only every 5 minutes. What is the simplest way to get 1-minute EC2 metrics?

- A. Enable detailed monitoring for the instances.
- B. Install the CloudWatch agent and collect CPU as a custom metric.
- C. Create a metric stream for the AWS/EC2 namespace.
- D. Use CloudWatch Logs Insights on the instance system logs.

---

### Q36
**Task:** 2.2 · **Difficulty:** medium

A company must install the unified CloudWatch agent on 500 EC2 instances and on 50 on-premises servers. It wants one configuration file maintained in one place and pushed to all servers. Which approach requires the LEAST effort?

- A. Bake the configuration file into each AMI and rebuild the AMIs for every change.
- B. Store the configuration in an S3 bucket and run a cron job on each server that downloads it hourly.
- C. Store the agent configuration in AWS Systems Manager Parameter Store and use Systems Manager to install and configure the agent on all managed nodes.
- D. Use the legacy CloudWatch Logs agent, which needs no configuration.

---

### Q37
**Task:** 1.3 · **Difficulty:** medium

A security team wants a CloudWatch alarm when more than five failed AWS Management Console sign-ins occur in 5 minutes. A multi-Region trail exists and delivers to S3 only. Which steps are required?

- A. Enable CloudTrail Insights and alarm on the Insights event count.
- B. Use Amazon Athena on the S3 bucket and schedule a query every 5 minutes.
- C. Enable IAM Access Analyzer and alarm on its findings.
- D. Configure the trail to also send events to CloudWatch Logs, create a metric filter for failed ConsoleLogin events, and create an alarm on that metric.

---

### Q38
**Task:** 1.1 · **Difficulty:** medium

Whenever someone adds a security group rule that opens port 22 to 0.0.0.0/0, the rule must be removed within seconds. Which solution meets this requirement?

- A. Create an EventBridge rule that matches the AuthorizeSecurityGroupIngress API call recorded by CloudTrail and invokes a Lambda function that revokes the offending rule.
- B. Use the AWS Config restricted-ssh rule with a periodic trigger every 24 hours and automatic remediation.
- C. Enable VPC Flow Logs and alarm on accepted traffic to port 22.
- D. Run Amazon Inspector network reachability scans hourly.

---

### Q39
**Task:** 2.2 · **Difficulty:** easy

A new CloudWatch alarm on a custom metric keeps flipping to INSUFFICIENT_DATA. The application publishes the metric once every 5 minutes, and the alarm uses a 1-minute period with 1 evaluation period. What should a solutions architect change?

- A. Switch the metric to high resolution.
- B. Add the alarm to a composite alarm.
- C. Set the alarm period to 5 minutes, matching how often the metric is published.
- D. Enable detailed monitoring on the account.

---

### Q40
**Task:** 1.3 · **Difficulty:** medium

A company uses AWS Config in 12 accounts and 4 Regions. The compliance team wants a single view of rule compliance across all accounts and Regions from the security account. What should a solutions architect configure?

- A. A CloudWatch dashboard with widgets from every Region
- B. An organization trail with CloudTrail Insights
- C. Amazon EventBridge rules in every account that forward Config events to SQS
- D. An AWS Config aggregator in the security account, authorized for the organization

---

### Q41
**Task:** 2.2 · **Difficulty:** medium

An Amazon EventBridge rule should run an Amazon ECS task on Fargate whenever a specific event arrives. The rule was created, but tasks never start and CloudTrail shows AccessDenied errors for ecs:RunTask. What should a solutions architect do?

- A. Add a resource-based policy to the ECS cluster that allows events.amazonaws.com.
- B. Enable EventBridge archive on the default event bus.
- C. Give the rule target an IAM role that EventBridge can assume, with ecs:RunTask permission and iam:PassRole for the task roles.
- D. Move the rule to a partner event bus.

---

### Q42
**Task:** 1.3 · **Difficulty:** easy

An Application Load Balancer's listener rules were changed last night, breaking routing. The operations manager wants to know which IAM principal made the change. Which service should be checked first?

- A. AWS CloudTrail
- B. Amazon CloudWatch metrics for the load balancer
- C. Elastic Load Balancing access logs
- D. AWS Trusted Advisor

---

### Q43
**Task:** 1.3 · **Difficulty:** medium

An engineer created a CloudWatch Logs metric filter for "OutOfMemoryError" today and an alarm on the resulting metric. The application logged dozens of these errors last week, but the metric shows no data for last week. Why?

- A. Metric filters only work on log groups encrypted with KMS.
- B. Metric filters only evaluate log events ingested after the filter is created.
- C. The log group retention must be set to never expire for metric filters to work.
- D. Metric filters publish data only after a 7-day delay.

---

### Q44
**Task:** 3.2 · **Difficulty:** easy

CloudWatch Logs storage costs keep growing for a team's log groups. Company policy only requires these logs for 30 days. What is the simplest way to reduce cost?

- A. Export the logs to S3 every day and delete the log groups manually.
- B. Turn on CloudWatch Logs data protection.
- C. Move the log groups to a different Region.
- D. Set the retention of each log group to 30 days, because the default is never expire.

---

### Q45
**Task:** 1.1 · **Difficulty:** hard

A log archive account holds the S3 bucket that receives an organization trail. Which actions improve the security of the CloudTrail log files? (Choose two.)

- A. Configure the trail to encrypt log files with SSE-KMS using a customer managed key, and allow kms:Decrypt only to the security team's roles.
- B. Grant the auditors' external account public read access to the bucket so they can download logs quickly.
- C. Use a bucket policy that allows cloudtrail.amazonaws.com to put objects only when aws:SourceArn matches the organization trail ARN.
- D. Suspend versioning on the bucket to save storage.
- E. Grant each member account s3:DeleteObject so they can remove their own logs.

---

### Q46
**Task:** 2.2 · **Difficulty:** medium

An EC2 instance sometimes stops responding after a faulty kernel update and its instance status check fails, while the system status check stays healthy. The team wants an automatic first response. What should they configure?

- A. A CloudWatch alarm on StatusCheckFailed_Instance with the EC2 reboot action.
- B. A CloudWatch alarm on StatusCheckFailed_System with the EC2 recover action.
- C. An AWS Config rule that reports the instance as non-compliant.
- D. CloudTrail Insights on the account.

---

### Q47
**Task:** 1.3 · **Difficulty:** medium

A company wants the same set of AWS Config rules and remediation actions for PCI requirements deployed to every account in its organization, managed as one unit from a delegated administrator account. What should a solutions architect use?

- A. AWS Control Tower Account Factory
- B. One AWS Config rule per account, created manually
- C. An AWS Config organization conformance pack
- D. CloudTrail organization trail

---

### Q48
**Task:** 3.2 · **Difficulty:** hard

A company runs a .NET application with Microsoft SQL Server on EC2 instances behind a load balancer. The small operations team wants AWS to set up relevant metrics, logs and alarms for the application stack automatically, detect problems such as memory leaks or SQL deadlocks, and show related issues together on a dashboard. Which feature meets these requirements with the LEAST effort?

- A. CloudWatch Contributor Insights
- B. CloudWatch Container Insights
- C. CloudWatch Logs Insights saved queries
- D. CloudWatch Application Insights

---

### Q49
**Task:** 1.1 · **Difficulty:** medium

Developers consuming events from a custom EventBridge bus keep breaking when producers add fields. They want to see the structure of every event type on the bus, track versions, and generate code bindings in their language. What should they use?

- A. EventBridge archive and replay
- B. EventBridge schema registry with schema discovery on the bus
- C. CloudWatch Logs Insights on a log group target
- D. EventBridge API destinations

---

### Q50
**Task:** 2.2 · **Difficulty:** hard

A company uses a SaaS help-desk product that is an EventBridge partner. It wants new tickets to trigger AWS Step Functions workflows without running polling servers or managing webhooks. Which solution meets these requirements?

- A. Set up the partner event source, associate it with a partner event bus, and create a rule on that bus that targets the state machine.
- B. Create an API Gateway REST API and a Lambda function that receives webhooks and starts executions.
- C. Run a scheduled Lambda function that calls the SaaS API every minute for new tickets.
- D. Create a rule on the default event bus that matches the SaaS product's events.

---

### Q51
**Task:** 1.3 · **Difficulty:** medium

The security team needs to list every EC2 instance of type t2.micro, with its account and Region, across all accounts in the organization, using a SQL-like query. AWS Config and an organization aggregator are already set up. What should they use?

- A. CloudTrail event history filtered by RunInstances
- B. Amazon Athena on the CloudWatch metrics
- C. AWS Config advanced query against the aggregator
- D. AWS Trusted Advisor cost optimization checks

---

### Q52
**Task:** 1.3 · **Difficulty:** medium

A company keeps 3 years of CloudTrail logs in an S3 bucket from its organization trail. Investigators occasionally need to run SQL queries over the full history. Which solution is MOST cost-effective?

- A. Import all logs into a CloudWatch Logs Standard log group and keep them there.
- B. Load the logs nightly into an Amazon Redshift provisioned cluster.
- C. Create a CloudTrail Lake event data store and import the trail logs.
- D. Create an Amazon Athena table over the trail's S3 location (with partition projection) and query it when needed.

---

### Q53
**Task:** 1.1 · **Difficulty:** medium

An EventBridge rule in Account A forwards events that Account B needs to an Amazon SQS queue owned by Account B. Account B's team must decide for itself which of these events reach the queue, and it must be able to add more targets later, without any changes in Account A. Which approach meets these requirements?

- A. Send the events from Account A to an event bus in Account B, and have Account B create its own rule on that bus that targets the queue.
- B. Configure the rule in Account A to target the queue ARN in Account B directly with an execution role, and add an SQS queue policy in Account B that allows that role to send messages.
- C. Subscribe the SQS queue to an SNS topic in Account A and send events to the topic.
- D. Use a Lambda function in Account A that receives events and writes them to the queue with cross-account credentials.

---

### Q54
**Task:** 3.2 · **Difficulty:** easy

An operations team runs the same application in us-east-1 and eu-west-1 and wants one CloudWatch view that shows latency and error metrics from both Regions side by side. What should they create?

- A. A single CloudWatch dashboard with widgets that reference metrics from each Region
- B. Two dashboards, because dashboards can only show metrics from their own Region
- C. A metric stream from each Region into a shared S3 bucket
- D. An AWS Config aggregator

---

### Q55
**Task:** 1.3 · **Difficulty:** medium

An application occasionally writes customer email addresses and credit card numbers into its CloudWatch Logs log group. The compliance team requires these values to be masked for most users while a small security group can still see unmasked data. Which solution meets this requirement with the LEAST development effort?

- A. Rewrite the application logging library to remove the values before writing.
- B. Stream the log group to Lambda, scrub values, and write to a second log group.
- C. Attach a CloudWatch Logs data protection policy that detects and masks those data identifiers, and grant logs:Unmask only to the security group.
- D. Encrypt the log group with a customer managed KMS key.

---

### Q56
**Task:** 1.3 · **Difficulty:** medium

A company runs an internet-facing Application Load Balancer. It needs to (1) alert when the target 5xx error rate spikes, (2) identify who modifies listener rules, and (3) continuously verify that HTTPS listeners use an ACM certificate. Which services meet these requirements? (Choose three.)

- A. A CloudWatch alarm on the HTTPCode_Target_5XX_Count metric
- B. AWS CloudTrail management events for elasticloadbalancing API calls
- C. An AWS Config managed rule that checks ELB certificates
- D. Amazon GuardDuty findings for the load balancer
- E. Amazon Inspector scans of the load balancer
- F. AWS Trusted Advisor checks for who changed the listener

---

### Q57
**Task:** 1.3 · **Difficulty:** hard

A company uses AWS Config rules to detect unencrypted Amazon RDS instances, but developers keep creating them and the security team must clean up later. The company now wants such instances to be impossible to create in member accounts. What should a solutions architect do?

- A. Add automatic remediation to the Config rule that deletes the non-compliant instance.
- B. Change the Config rule trigger from periodic to configuration change.
- C. Create an EventBridge rule that notifies developers when they create an unencrypted instance.
- D. Attach an SCP to the member accounts' OUs that denies rds:CreateDBInstance when rds:StorageEncrypted is false.

---

### Q58
**Task:** 2.2 · **Difficulty:** easy

A retailer wants to detect when its public website's login and checkout flow breaks, even at night when there are few real users. The check must run every 5 minutes and raise an alarm on failure. Which solution meets this requirement?

- A. CloudWatch Contributor Insights on the ALB access logs
- B. CloudWatch Synthetics canaries that script the login and checkout flow, with an alarm on the canary success metric
- C. CloudWatch Network Synthetic Monitor probes to the web servers
- D. AWS Config rules on the ALB

---

### Q59
**Task:** 1.1 · **Difficulty:** medium

A company created a single-Region trail in eu-west-1, where all its workloads run. Auditors report that IAM CreateUser and AttachUserPolicy calls are missing from the trail's S3 bucket. What should a solutions architect do?

- A. Enable data events for IAM on the trail.
- B. Enable CloudTrail Insights on the trail.
- C. Convert the trail to a multi-Region trail, so that global service events delivered in us-east-1 are captured.
- D. Turn on AWS Config in eu-west-1.

---

### Q60
**Task:** 3.2 · **Difficulty:** medium

Messages arrive in an Amazon SQS queue. Only messages with "priority": "high" should start an AWS Step Functions workflow, and each message must first be enriched by calling an internal API. The team wants a managed point-to-point integration with the least custom code. What should they use?

- A. Amazon EventBridge Pipes with the queue as source, a filter, an API destination or Lambda enrichment, and the state machine as target
- B. An EC2 worker that polls the queue and starts executions
- C. CloudWatch alarm on ApproximateNumberOfMessagesVisible that starts the workflow
- D. An S3 event notification to Step Functions

---

### Q61
**Task:** 1.3 · **Difficulty:** medium

A company's AWS Config bill is high because thousands of short-lived resources in a test account change many times a day. Compliance only needs the latest configuration of those resource types once a day, while IAM and security group changes must still be recorded as they happen. What should a solutions architect do?

- A. Turn off the configuration recorder in the test account.
- B. Set the recording frequency to daily (periodic) for the high-churn resource types and keep continuous recording for IAM and security groups.
- C. Reduce the AWS Config delivery channel frequency to 24 hours.
- D. Replace AWS Config with CloudTrail Insights.

---

### Q62
**Task:** 2.2 · **Difficulty:** easy

A team built a CloudWatch alarm that publishes to an SNS topic, which pages on-call engineers. They want to confirm that the notification path works without generating real load on production. What is the simplest way?

- A. Lower the alarm threshold to 0 for an hour.
- B. Stop the production instances so the metric changes.
- C. Delete and recreate the alarm.
- D. Use the SetAlarmState API (aws cloudwatch set-alarm-state) to set the alarm to ALARM temporarily.

---

### Q63
**Task:** 1.1 · **Difficulty:** hard

A company accesses Amazon S3 from its VPCs through gateway and interface VPC endpoints. Security wants to (1) record API calls that pass through the company's VPC endpoints, including calls by principals outside the organization, and (2) stop principals outside the organization from using those endpoints. Which combination of steps meets these requirements? (Choose two.)

- A. Enable S3 server access logging on every bucket in the company.
- B. Turn on VPC Flow Logs for the endpoint subnets.
- C. Enable CloudTrail network activity events for the S3 event source on a trail.
- D. Enable CloudTrail Insights for API error rate.
- E. Add a VPC endpoint policy that allows access only when aws:PrincipalOrgID equals the organization ID.

---

### Q64
**Task:** 3.2 · **Difficulty:** medium

A company wants memory, disk and application log data from 200 on-premises Linux servers to appear in Amazon CloudWatch next to its EC2 metrics. Which combination of steps is required? (Choose two.)

- A. Enable detailed monitoring for the on-premises servers in the EC2 console.
- B. Install the unified CloudWatch agent on each server.
- C. Create a VPC Flow Log for the Direct Connect gateway.
- D. Give the agent AWS credentials with the CloudWatchAgentServerPolicy permissions, for example through a Systems Manager hybrid activation or an IAM Roles Anywhere profile.
- E. Create a CloudWatch Metric Stream from the data center.

---

### Q65
**Task:** 1.3 · **Difficulty:** medium

Which statements about Amazon CloudWatch Logs are correct? (Choose three.)

- A. Retention is set per log group, from 1 day up to 10 years, or never expire.
- B. Exporting a log group to Amazon S3 delivers log events in real time.
- C. Subscription filters can deliver log events to Kinesis Data Streams, Amazon Data Firehose and AWS Lambda.
- D. Log data is encrypted at rest by default, and a customer managed KMS key can be associated with a log group.
- E. A new metric filter also counts matching events that were ingested before it was created.
- F. CloudWatch Logs Insights can query only one log group per query.

---

### Q66
**Task:** 1.3 · **Difficulty:** hard

A trail logs read and write management events and S3 data events for all buckets in the account, and its cost has grown sharply. Auditors only require write management events and S3 data events for a single bucket named finance-records. Which combination of changes reduces cost while meeting the requirement? (Choose two.)

- A. Configure the trail's management events to log Write events only.
- B. Delete the trail and rely on CloudTrail event history.
- C. Enable CloudTrail Insights to replace data events.
- D. Use advanced event selectors to log S3 data events only for resources whose ARN starts with the finance-records bucket ARN.
- E. Send the trail to CloudWatch Logs as well and set a 1-day retention.

---
