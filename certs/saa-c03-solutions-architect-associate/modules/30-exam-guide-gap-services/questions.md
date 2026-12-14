# Questions: Exam-Guide Services Not Covered in the Slides

SAA-C03 · Module 30 · 64 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.2 · **Difficulty:** easy

An ecommerce application is built from 14 microservices running on Amazon ECS and AWS Lambda. Customers report that checkout is sometimes slow, but each team says its own service is healthy. A solutions architect must identify which downstream call adds the latency for individual requests. Which AWS service should the architect use?

- A. AWS CloudTrail
- B. AWS X-Ray
- C. Amazon CloudWatch Logs Insights
- D. VPC Flow Logs

---

### Q2
**Task:** 2.2 · **Difficulty:** medium

A company exposes a REST API through Amazon API Gateway. The API invokes AWS Lambda functions that read from Amazon DynamoDB. The operations team wants an end-to-end view of each request, from the API stage through Lambda to DynamoDB, with the LEAST operational effort. Which combination of steps meets this requirement? (Choose two.)

- A. Enable VPC Flow Logs for the VPC that the Lambda functions use.
- B. Enable X-Ray tracing on the API Gateway stage.
- C. Create a CloudTrail trail with DynamoDB data events.
- D. Stream the Lambda function logs to Amazon Data Firehose.
- E. Enable active tracing on the Lambda functions.

---

### Q3
**Task:** 2.2 · **Difficulty:** medium

A development team is instrumenting a new Java service on Amazon EKS so that traces appear in AWS X-Ray. The company also plans to send the same traces to a third-party observability tool later, so the instrumentation must follow an open, vendor-neutral standard. What should the team do?

- A. Instrument the service with the AWS Distro for OpenTelemetry (ADOT) SDK and send traces through an OpenTelemetry-compatible collector to X-Ray.
- B. Instrument the service with the AWS X-Ray SDK for Java and run the X-Ray daemon as a DaemonSet.
- C. Enable X-Ray tracing on the Network Load Balancer in front of the service.
- D. Send application logs to CloudWatch Logs and create a metric filter for each request ID.

---

### Q4
**Task:** 4.2 · **Difficulty:** easy

A company runs 300 Amazon EC2 instances that were sized two years ago. The finance team suspects many are oversized. The company wants machine learning-based recommendations for better instance types based on actual utilization, with the LEAST effort. Which service should a solutions architect use?

- A. AWS Budgets
- B. AWS Cost and Usage Report
- C. AWS Compute Optimizer
- D. AWS License Manager

---

### Q5
**Task:** 4.2 · **Difficulty:** medium

A company enabled AWS Compute Optimizer. The recommendations for several memory-heavy Linux EC2 instances are based only on CPU and network metrics, and the team does not trust them. What should the solutions architect do so that Compute Optimizer considers memory utilization?

- A. Enable detailed monitoring on the instances.
- B. Install the Amazon CloudWatch agent on the instances and configure it to publish memory metrics.
- C. Enable AWS Config recording for EC2 instances.
- D. Turn on enhanced networking for the instances.

---

### Q6
**Task:** 3.2 · **Difficulty:** medium

A company has 400 AWS Lambda functions. Developers chose memory sizes by guesswork. Some functions time out under load while others are allocated far more memory than they use. The company wants data-driven recommendations for each function's memory setting with the LEAST custom work. What should a solutions architect recommend?

- A. Enable Lambda provisioned concurrency for every function.
- B. Use AWS Trusted Advisor to review the Lambda functions with high error rates.
- C. Create a CloudWatch dashboard of the Duration metric for each function and adjust the memory manually.
- D. Opt in to AWS Compute Optimizer and review its Lambda function recommendations.

---

### Q7
**Task:** 4.2 · **Difficulty:** hard

A financial services company runs a reporting fleet on EC2 that is busy only during the last five days of each month. AWS Compute Optimizer recommends downsizing most instances, but the recommendations do not reflect the month-end peaks. The company wants recommendations that capture the monthly cycle. What should the solutions architect do?

- A. Increase the CloudWatch metric retention period for the instances to 15 months.
- B. Configure an AWS Budgets usage budget for the instance hours.
- C. Activate enhanced infrastructure metrics in Compute Optimizer to use a lookback period of up to 93 days.
- D. Turn on detailed monitoring so that metrics are collected every minute.

---

### Q8
**Task:** 4.4 · **Difficulty:** medium

A company has dozens of AWS accounts. Over the years, teams left behind load balancers that have no healthy targets or traffic, and Elastic IP addresses that are not associated with any running instance. The company pays for these resources. It wants AWS to identify them, without writing custom scripts. Which solution meets this requirement?

- A. Use AWS Trusted Advisor cost optimization checks (with Business Support or higher) for idle load balancers and unassociated Elastic IP addresses.
- B. Use AWS Cost and Usage Report and build a custom Amazon Athena query for every account.
- C. Enable VPC Flow Logs in every VPC and analyze them with Amazon Detective.
- D. Use AWS Compute Optimizer EC2 instance rightsizing recommendations.

---

### Q9
**Task:** 4.2 · **Difficulty:** easy

A startup wants to receive an email when its AWS spend for the month is forecast to exceed USD 5,000, so that it can act before the bill arrives. Which solution meets this requirement with the LEAST effort?

- A. Create a CloudWatch alarm on the EstimatedCharges metric with a threshold of USD 5,000.
- B. Create an AWS Budgets cost budget of USD 5,000 with an alert on forecasted spend.
- C. Enable AWS Cost Anomaly Detection with a USD 5,000 monitor.
- D. Export the Cost and Usage Report to Amazon S3 and query it daily with Amazon Athena.

---

### Q10
**Task:** 4.2 · **Difficulty:** medium

A company gives each development team a sandbox account in an OU of AWS Organizations. When a sandbox account exceeds its monthly budget, the company wants to automatically prevent new EC2 instances from being launched in that account while leaving running workloads alone. Which solution requires the LEAST operational overhead?

- A. Create an EventBridge rule that invokes a Lambda function every hour to calculate spend from Cost Explorer and terminate instances.
- B. Use AWS Compute Optimizer to stop over-provisioned instances in the account.
- C. Configure AWS Trusted Advisor to send weekly cost optimization reports to the team leads.
- D. Configure an AWS Budgets budget action that applies a service control policy denying ec2:RunInstances to the account when the threshold is exceeded.

---

### Q11
**Task:** 4.2 · **Difficulty:** medium

A company purchased Compute Savings Plans last year. Workloads have since moved to AWS Lambda and AWS Fargate in other accounts, and the company is concerned that its commitment is being wasted. It wants to be notified when the Savings Plans are being used less than 90% of the time. What should a solutions architect configure?

- A. A Savings Plans utilization budget in AWS Budgets with a 90% threshold
- B. A Savings Plans coverage budget in AWS Budgets with a 90% threshold
- C. An AWS Cost Anomaly Detection monitor for Savings Plans
- D. A CloudWatch alarm on the Lambda ConcurrentExecutions metric

---

### Q12
**Task:** 4.1 · **Difficulty:** medium

A media company tags every resource with a `team` tag. Each team has a fixed monthly allowance for storage and compute and wants an alert when it reaches 80% of that allowance. The tags already appear in Cost Explorer. What should a solutions architect do?

- A. Create one AWS Cost Anomaly Detection monitor per team.
- B. Use AWS Compute Optimizer and filter recommendations by the team tag.
- C. Create an AWS Budgets cost budget for each team, filtered on the team cost allocation tag, with an 80% actual-cost alert.
- D. Create an S3 Storage Lens dashboard for each team.

---

### Q13
**Task:** 4.1 · **Difficulty:** medium

A company's FinOps team needs hourly, line-item billing data that includes individual resource IDs, so it can calculate the cost of each Amazon EBS volume and S3 bucket and run SQL queries against it. Which solution meets these requirements?

- A. Use the Cost Explorer resource-level view and download a CSV each day.
- B. Create a CUR 2.0 export in AWS Data Exports with resource IDs and hourly granularity, deliver it to Amazon S3, and query it with Amazon Athena.
- C. Turn on AWS Budgets reports and send them to the team by email.
- D. Use the AWS Billing console Bills page to export monthly invoices.

---

### Q14
**Task:** 4.1 · **Difficulty:** medium

A company wants to build chargeback reports in its own BI tool. The reports must use the most detailed AWS billing data available and must be refreshed automatically without manual downloads. Which combination of steps meets these requirements? (Choose two.)

- A. Configure a Cost and Usage Report (CUR 2.0) export that delivers files to an S3 bucket.
- B. Schedule a weekly Cost Explorer report and email it to the BI team.
- C. Use Amazon Athena (or the BI tool's Athena connector) to query the exported files in Amazon S3.
- D. Enable AWS Trusted Advisor cost optimization checks.
- E. Create AWS Budgets reports for each linked account.

---

### Q15
**Task:** 4.1 · **Difficulty:** medium

A company added a `cost-center` tag to all resources in its member accounts two weeks ago. The tag does not appear as a filter in AWS Cost Explorer or in the Cost and Usage Report. What is the MOST likely reason?

- A. Tags are visible only after AWS Config records them.
- B. The tag key contains a hyphen, which billing tools do not support.
- C. Cost Explorer shows only AWS-generated tags.
- D. The tag has not been activated as a cost allocation tag in the management account.

---

### Q16
**Task:** 1.1 · **Difficulty:** medium

A company has a central networking account that owns a VPC. Application teams in other accounts of the same organization must launch EC2 instances and RDS databases directly into private subnets of that VPC. The networking team must keep control of the route tables and subnets. Which solution meets these requirements?

- A. Create VPC peering connections from each application account's VPC to the central VPC.
- B. Create an IAM role in the networking account that application teams assume to launch resources.
- C. Share the subnets with the application accounts by using AWS Resource Access Manager.
- D. Use AWS Service Catalog to give the application teams a VPC product.

---

### Q17
**Task:** 4.4 · **Difficulty:** easy

A company created an AWS Transit Gateway in its network account. Workload VPCs in 30 other accounts in the same organization must attach to this transit gateway rather than creating their own. How should the network team make the transit gateway available to the other accounts?

- A. Share the transit gateway with the organization by using AWS Resource Access Manager.
- B. Add a resource-based policy to the transit gateway that allows the other accounts.
- C. Create a transit gateway peering attachment to each account.
- D. Create a VPC endpoint service for the transit gateway.

---

### Q18
**Task:** 1.2 · **Difficulty:** medium

A company uses Amazon Route 53 Resolver outbound endpoints in a shared-services VPC to forward queries for `corp.example.com` to on-premises DNS servers. Fifty VPCs in other accounts need the same forwarding behavior. The company wants to manage the rules in one place. What should a solutions architect do?

- A. Create the same forwarding rule and outbound endpoint in each account.
- B. Share the Resolver forwarding rules with the other accounts by using AWS RAM and associate the rules with their VPCs.
- C. Create a Route 53 public hosted zone for corp.example.com in the shared-services account.
- D. Peer every VPC with the shared-services VPC and enable DNS resolution over peering.

---

### Q19
**Task:** 4.4 · **Difficulty:** hard

A company runs 20 small application accounts. Each account has its own VPC with two NAT gateways and interface endpoints for five AWS services, and the VPCs are connected by a transit gateway. Network costs are high, but the teams must keep separate accounts for billing and IAM boundaries. Which change reduces network costs the MOST while keeping the account separation?

- A. Replace the transit gateway with full-mesh VPC peering.
- B. Replace the NAT gateways with NAT instances in each VPC.
- C. Move all workloads into a single account and use IAM tags for separation.
- D. Create a shared VPC in a network account, share its subnets with the application accounts through AWS RAM, and use one set of NAT gateways and interface endpoints.

---

### Q20
**Task:** 1.2 · **Difficulty:** easy

A security team wants a single place that collects findings from Amazon GuardDuty, Amazon Inspector and Amazon Macie, and continuously checks accounts against the CIS AWS Foundations Benchmark. Which service meets this requirement?

- A. Amazon Detective
- B. AWS Security Hub
- C. AWS Artifact
- D. AWS Trusted Advisor

---

### Q21
**Task:** 1.1 · **Difficulty:** medium

A company has 60 accounts in AWS Organizations across four Regions. The security team works from a dedicated security tooling account and needs one view of Security Hub findings and control results for all accounts and Regions, with new accounts enrolled automatically. Which solution meets these requirements?

- A. Enable Security Hub in the management account only and use it as the single pane.
- B. Ask each account owner to export findings to an S3 bucket in the security account every day.
- C. Designate the security tooling account as the Security Hub delegated administrator, enable auto-enable for new accounts, and configure cross-Region aggregation to a home Region.
- D. Enable Amazon Detective in each account and share the behavior graphs with the security account.

---

### Q22
**Task:** 1.2 · **Difficulty:** easy

Amazon GuardDuty reported that an IAM role was used to call APIs from an unusual IP address. An analyst needs to see which other resources the role and IP address interacted with over the past weeks, and how the activity compares with normal behavior, without building queries over raw logs. Which service should the analyst use?

- A. Amazon Detective
- B. AWS Security Hub
- C. Amazon Inspector
- D. AWS Config

---

### Q23
**Task:** 1.2 · **Difficulty:** medium

A company wants to continuously detect malicious activity such as cryptocurrency mining and credential exfiltration in its AWS accounts. When a threat is detected, analysts must be able to investigate its root cause with visualizations of related activity. Which combination of services meets these requirements with the LEAST operational overhead? (Choose two.)

- A. AWS Artifact
- B. Amazon GuardDuty
- C. AWS Trusted Advisor
- D. Amazon Macie
- E. Amazon Detective

---

### Q24
**Task:** 1.1 · **Difficulty:** easy

An external auditor asks a company for evidence that the AWS data centers hosting its workload have been assessed under SOC 2. Where can the company obtain this document?

- A. AWS Security Hub
- B. AWS Audit Manager
- C. AWS Trusted Advisor
- D. AWS Artifact

---

### Q25
**Task:** 1.1 · **Difficulty:** medium

A healthcare company with 25 accounts in AWS Organizations will start storing protected health information on AWS. Its compliance team must accept the AWS Business Associate Addendum (BAA) for all current and future accounts with the least effort. What should the team do?

- A. Open a support case in each account requesting a BAA.
- B. Enable the HIPAA security standard in AWS Security Hub in every account.
- C. From the management account, accept the organization BAA in AWS Artifact.
- D. Tag all resources that hold PHI with a `hipaa=true` tag.

---

### Q26
**Task:** 1.2 · **Difficulty:** easy

A company's 500 remote employees need secure access from their laptops to internal applications running in private subnets of a VPC. The company does not want to manage VPN servers. Which solution meets these requirements?

- A. AWS Client VPN
- B. AWS Site-to-Site VPN
- C. AWS Direct Connect
- D. An internet-facing Network Load Balancer in front of the applications

---

### Q27
**Task:** 1.2 · **Difficulty:** medium

A company is deploying AWS Client VPN. Employees already sign in to all SaaS applications through a SAML 2.0 identity provider that enforces multi-factor authentication. The company wants VPN users to use the same identities and MFA, and to grant access to different subnets based on IdP group. What should a solutions architect configure?

- A. Mutual certificate authentication with one client certificate per user
- B. Active Directory authentication through AWS Directory Service with group-based rules
- C. IAM users with MFA devices that sign in to the Client VPN endpoint
- D. SAML-based federated authentication with an IAM SAML identity provider and authorization rules that reference IdP group names

---

### Q28
**Task:** 4.4 · **Difficulty:** medium

A company uses AWS Client VPN for 2,000 remote employees. All employee traffic, including video streaming and web browsing, currently flows through the VPN and out through a NAT gateway in the VPC. Data processing charges are high. Employees only need the VPN to reach the VPC CIDR. What should a solutions architect do to reduce cost?

- A. Add more target network associations to the Client VPN endpoint.
- B. Replace the NAT gateway with a NAT instance.
- C. Enable split-tunnel on the Client VPN endpoint so that only traffic for the VPC routes goes through the VPN.
- D. Change the client CIDR range to a larger block.

---

### Q29
**Task:** 1.2 · **Difficulty:** hard

A company has an AWS Client VPN endpoint associated with subnets in VPC A. VPC A connects to the on-premises network 10.50.0.0/16 through a transit gateway and a Site-to-Site VPN. Remote users can reach resources in VPC A but not on-premises servers. The transit gateway and on-premises routing are correct. Which change will let users reach the on-premises network?

- A. Add a route for 10.50.0.0/16 to the Client VPN endpoint route table that targets the associated subnet, and add an authorization rule for 10.50.0.0/16.
- B. Add 10.50.0.0/16 to the client CIDR range of the endpoint.
- C. Enable split-tunnel on the endpoint.
- D. Create a VPC peering connection between VPC A and the on-premises network.

---

### Q30
**Task:** 3.2 · **Difficulty:** easy

A gaming company is building a cloud-rendered AR game for smartphones on a telecom carrier's 5G network. The game servers must respond in single-digit milliseconds, and traffic should not have to leave the carrier network to reach an AWS Region. Which AWS offering should the company use?

- A. AWS Outposts
- B. Amazon CloudFront edge locations
- C. AWS Global Accelerator
- D. AWS Wavelength

---

### Q31
**Task:** 3.2 · **Difficulty:** hard

A film studio in a large city runs graphics workstations that render scenes on EC2. The artists connect from the studio's wired office network, which uses a regular internet service provider, and they need single-digit millisecond latency to the render hosts. The nearest AWS Region is 1,200 km away. The studio does not want to host hardware on site. Which solution meets these requirements?

- A. Deploy the render hosts in an AWS Wavelength Zone.
- B. Order an AWS Outposts rack for the studio.
- C. Deploy the render hosts in an AWS Local Zone in the city.
- D. Use AWS Global Accelerator in front of instances in the nearest Region.

---

### Q32
**Task:** 3.2 · **Difficulty:** medium

A company extended its VPC into an AWS Wavelength Zone and launched EC2 instances in the new subnet. Mobile devices on the carrier's 5G network must reach the instances. Which VPC component must the route table of the Wavelength subnet point to?

- A. A carrier gateway
- B. An internet gateway
- C. A NAT gateway
- D. A virtual private gateway

---

### Q33
**Task:** 2.2 · **Difficulty:** medium

A company runs 40 Amazon EKS clusters and uses self-managed Prometheus servers for metrics. The Prometheus servers run out of storage, and the team spends time on scaling and high availability. Engineers want to keep their PromQL queries and exporters. Which solution requires the LEAST operational overhead?

- A. Replace Prometheus with Amazon CloudWatch Logs and rewrite all queries in Logs Insights.
- B. Run Prometheus on larger EC2 instances with EBS Provisioned IOPS volumes.
- C. Store metrics in Amazon Timestream through a custom Lambda function.
- D. Send metrics to Amazon Managed Service for Prometheus by using remote write or the managed collector.

---

### Q34
**Task:** 2.2 · **Difficulty:** medium

An operations team wants shared dashboards that combine CloudWatch metrics, Amazon Managed Service for Prometheus metrics, and X-Ray traces. Users must sign in with the company's existing AWS IAM Identity Center identities. The team does not want to patch or scale dashboard servers. Which solution meets these requirements?

- A. Install open-source Grafana on an EC2 Auto Scaling group behind an ALB.
- B. Use CloudWatch dashboards and share them with a public link.
- C. Create an Amazon Managed Grafana workspace with IAM Identity Center authentication and add the data sources.
- D. Use Amazon Quick dashboards connected to Amazon Athena.

---

### Q35
**Task:** 2.2 · **Difficulty:** medium

A company is migrating containerized microservices to Amazon EKS. Its engineers already know open-source Prometheus and Grafana and want to keep using them for metrics and dashboards, but without running any monitoring servers. Which combination of AWS services meets these requirements? (Choose two.)

- A. Amazon Managed Service for Prometheus
- B. Amazon OpenSearch Service
- C. AWS X-Ray
- D. Amazon Managed Grafana
- E. Amazon CloudWatch Synthetics

---

### Q36
**Task:** 4.2 · **Difficulty:** medium

A company has a licensing agreement that allows at most 96 vCPUs of a commercial database on EC2. Teams launch instances from a shared AMI, and the company was penalised in an audit for exceeding the count. The company wants launches that would exceed the limit to be blocked automatically. Which solution meets this requirement?

- A. Create an AWS Budgets usage budget for the instance type.
- B. Use an SCP that denies ec2:RunInstances for large instance types.
- C. Run a weekly AWS Config rule that reports instances launched from the AMI.
- D. Create an AWS License Manager license configuration with a vCPU hard limit of 96 and associate it with the AMI.

---

### Q37
**Task:** 4.2 · **Difficulty:** hard

A company is migrating Windows Server and SQL Server workloads and wants to bring its existing per-core licenses that require dedicated physical servers. It wants EC2 to place instances on Dedicated Hosts automatically, allocate and release hosts as needed, and track license usage, with the LEAST manual host management. Which solution meets these requirements?

- A. Use AWS License Manager license configurations with a host resource group so that instances launch onto Dedicated Hosts managed by License Manager.
- B. Use Dedicated Instances with AWS Budgets usage alerts.
- C. Buy Reserved Instances for Windows with SQL Server license included.
- D. Allocate Dedicated Hosts manually and track license counts in a spreadsheet.

---

### Q38
**Task:** 1.1 · **Difficulty:** easy

A central IT team wants developers to launch only pre-approved, compliant architectures, such as a three-tier web stack with encryption enabled, from a self-service catalog. Which AWS service is designed for this?

- A. AWS Resource Access Manager
- B. AWS Artifact
- C. AWS Service Catalog
- D. AWS Serverless Application Repository

---

### Q39
**Task:** 1.1 · **Difficulty:** medium

A company publishes an Amazon RDS product in AWS Service Catalog. Developers must be able to launch the product, but they must not have IAM permissions to create RDS instances, security groups, or KMS grants directly. What should the administrator configure?

- A. A TagOptions library attached to the portfolio
- B. A template constraint that limits the DB instance classes
- C. An IAM policy that grants developers rds:* with a condition on the product ID
- D. A launch constraint that specifies an IAM role Service Catalog uses to provision the product

---

### Q40
**Task:** 1.1 · **Difficulty:** medium

A cloud center of excellence maintains a Service Catalog portfolio of approved products in a central account. All 80 accounts in the company's organization, including accounts created in the future, must see the portfolio, while the central team continues to own and update the products. What should the team do?

- A. Share the portfolio with the organization or its OUs by using Service Catalog's AWS Organizations sharing.
- B. Copy the CloudFormation templates into each account and create a local portfolio.
- C. Share the portfolio through AWS RAM as a VPC resource.
- D. Publish the products to the AWS Serverless Application Repository.

---

### Q41
**Task:** 3.2 · **Difficulty:** easy

A platform engineering team wants to publish versioned environment templates and service templates, each combining infrastructure as code and a CI/CD pipeline, so that developers can deploy containerized and serverless microservices self-service. When the platform team updates a template, it wants to roll the update out to every service that uses it. Which AWS service was designed for this workflow?

- A. AWS Serverless Application Repository
- B. AWS Proton
- C. AWS Data Pipeline
- D. AWS License Manager

---

### Q42
**Task:** 1.1 · **Difficulty:** hard

A company's central cloud team wants to offer developers a governed catalog of approved infrastructure, such as encrypted RDS databases, S3 buckets with standard policies, and a baseline VPC. Developers must deploy the items self-service without IAM permissions to create the underlying resources, and the central team must be able to publish new versions. Which solution meets these requirements?

- A. Give developers AWS Proton service templates for their microservices.
- B. Publish the templates as AWS Data Pipeline definitions.
- C. Publish the templates as AWS Service Catalog products in a shared portfolio with launch constraints.
- D. Give developers the CloudFormation templates in an S3 bucket and grant them AdministratorAccess.

---

### Q43
**Task:** 4.1 · **Difficulty:** easy

An insurance company wants to enrich its risk models with historical weather data and property data sold by third-party providers. It wants to find, subscribe to, and pay for these datasets through AWS and receive new revisions in Amazon S3 automatically. Which service should it use?

- A. Amazon AppFlow
- B. AWS Data Exchange
- C. AWS DataSync
- D. AWS Glue Data Catalog

---

### Q44
**Task:** 4.1 · **Difficulty:** medium

A company subscribes to a 400 TB third-party dataset that the provider updates continuously. Analysts query a small part of it with Amazon Athena. The company wants to avoid paying to store its own copy and wants to always read the provider's latest objects. Which solution is MOST cost-effective?

- A. Subscribe to a file-based AWS Data Exchange data set and export every revision to the company's S3 bucket.
- B. Use AWS DataSync to copy the provider's bucket to the company's bucket every hour.
- C. Ask the provider to send AWS Snowball Edge devices every month.
- D. Subscribe to an AWS Data Exchange for Amazon S3 data set and query the provider's S3 objects in place.

---

### Q45
**Task:** 3.2 · **Difficulty:** easy

An exam question describes a web service that defines data-driven workflows which copy data between Amazon DynamoDB, Amazon RDS and Amazon S3 on a schedule, run activities on EC2 instances or EMR clusters that the service launches, check preconditions, and retry failed activities. Which AWS service is being described?

- A. AWS Step Functions
- B. AWS Data Pipeline
- C. AWS DataSync
- D. Amazon Data Firehose

---

### Q46
**Task:** 4.2 · **Difficulty:** medium

A company recently created a new AWS account. It needs a nightly job that extracts tables from an Amazon RDS for MySQL database, converts them to Parquet, and writes them to Amazon S3. The job runs for about 20 minutes. The company wants a serverless option with the LEAST cost and operational overhead. Which solution meets these requirements?

- A. Create an AWS Data Pipeline with an RdsDatabase source and an S3 output.
- B. Run a long-running Amazon EMR cluster and schedule a Spark job each night.
- C. Create an AWS Glue ETL job with a scheduled trigger.
- D. Run a cron job on an always-on EC2 instance.

---

### Q47
**Task:** 3.2 · **Difficulty:** easy

A smart-home company is building a security camera product. Thousands of cameras must stream live video to AWS, video must be stored durably for later playback, and the company wants to detect faces in the live streams with a managed computer vision service. Which combination of services meets these requirements?

- A. Amazon Kinesis Data Streams and Amazon Comprehend
- B. Amazon Kinesis Video Streams and Amazon Rekognition Video
- C. Amazon Data Firehose and Amazon Textract
- D. Amazon SQS and Amazon Polly

---

### Q48
**Task:** 3.2 · **Difficulty:** medium

A telehealth startup needs real-time, two-way audio and video between patients' mobile browsers and doctors, with sub-second latency and NAT traversal. It wants a fully managed signaling and relay capability rather than running its own STUN and TURN servers. Which solution meets these requirements?

- A. Amazon Kinesis Data Streams with enhanced fan-out
- B. Amazon CloudFront with Lambda@Edge
- C. Amazon SNS mobile push notifications
- D. Amazon Kinesis Video Streams with WebRTC

---

### Q49
**Task:** 3.2 · **Difficulty:** hard

A retailer has cameras in 2,000 stores. It must retain video for 30 days, run managed face detection on live video, and let regional managers watch recent footage in a web browser. The company wants the LEAST custom code. Which solution meets these requirements?

- A. Stream to Amazon Kinesis Video Streams with a 30-day retention period, attach an Amazon Rekognition Video stream processor, and use HLS playback sessions in the browser.
- B. Send individual frames as records to Amazon Kinesis Data Streams, use Lambda to call Rekognition image APIs, and store frames in S3 with a lifecycle rule.
- C. Upload MP4 files to Amazon S3 every 10 minutes, run Rekognition Video batch jobs on each file, and serve files through CloudFront.
- D. Use Amazon SQS to queue video chunks for EC2 workers that run an open-source face detection model.

---

### Q50
**Task:** 3.2 · **Difficulty:** easy

A bank's mobile team must test each release of its Android and iOS apps on dozens of real phone and tablet models before publishing. The team does not want to buy and maintain a device lab. Which AWS service should the team use?

- A. Amazon WorkSpaces
- B. AWS Device Farm
- C. AWS Amplify Hosting
- D. Amazon EC2 Mac instances running Xcode simulators

---

### Q51
**Task:** 3.2 · **Difficulty:** medium

A company's web team has Selenium test suites that take six hours to run sequentially against Chrome, Firefox and Microsoft Edge. The team wants to run the suites in parallel on managed desktop browsers and keep logs and video of each session, without managing a Selenium Grid. Which solution meets these requirements?

- A. Run a Selenium Grid on an Amazon ECS cluster with Fargate tasks.
- B. Use CloudWatch Synthetics canaries for each test case.
- C. Use AWS Device Farm desktop browser testing with the existing Selenium suites.
- D. Run the tests in parallel on EC2 Spot Instances launched by AWS Batch.

---

### Q52
**Task:** 1.1 · **Difficulty:** medium

A company built a serverless log-processing application with AWS SAM. It wants three partner AWS accounts to discover and deploy the application, but it must not be visible to the public. What should a solutions architect do with the LEAST effort?

- A. Publish the application publicly in the AWS Serverless Application Repository.
- B. Share the deployment S3 bucket publicly and send the partners the template URL.
- C. Create a CloudFormation StackSet that deploys into the partners' accounts from the company's account.
- D. Publish the application privately in the AWS Serverless Application Repository and share it with the three partner account IDs.

---

### Q53
**Task:** 3.2 · **Difficulty:** medium

A development team wants to reuse an authentication-handling serverless application that another team has published in the AWS Serverless Application Repository. The team wants to deploy it as part of its own SAM application so that both are managed in one stack. What should the team do?

- A. Copy the other team's Lambda code into its own repository.
- B. Reference the published application in its SAM template as an AWS::Serverless::Application nested application.
- C. Share the other team's Lambda functions through AWS RAM.
- D. Create an AWS Proton service from the published application.

---

### Q54
**Task:** 2.2 · **Difficulty:** medium

A company runs hundreds of EC2 instances. AWS occasionally schedules instance retirements because of underlying hardware degradation. The company wants an automated stop and start of affected instances during a maintenance window and a notification to the on-call channel, with the LEAST custom polling. What should a solutions architect do?

- A. Create an Amazon EventBridge rule for AWS Health events of type EC2 scheduled retirement that triggers an SSM Automation runbook and an SNS notification.
- B. Run a Lambda function every 5 minutes that calls DescribeInstanceStatus for every instance.
- C. Create a CloudWatch alarm on the StatusCheckFailed_System metric with an EC2 recover action.
- D. Use AWS Trusted Advisor to send a weekly report of instances due for retirement.

---

### Q55
**Task:** 2.2 · **Difficulty:** medium

A company has 150 accounts in AWS Organizations. The cloud operations team wants a single place to see AWS Health events, such as service issues and scheduled maintenance, that affect any account, without signing in to each account. What should the team do?

- A. Create a CloudTrail organization trail and search it for Health events.
- B. Enable the organizational view in AWS Health from the management account or a delegated administrator account.
- C. Bookmark the public service health page of the AWS Health Dashboard.
- D. Enable AWS Config aggregators for all accounts.

---

### Q56
**Task:** 2.2 · **Difficulty:** easy

An operations engineer wants to know whether an ongoing AWS service issue in us-east-1 affects the company's specific resources and whether any scheduled maintenance is planned for its RDS instances. Where should the engineer look?

- A. The service health view of the AWS Health Dashboard
- B. AWS Trusted Advisor
- C. AWS CloudTrail event history
- D. The "Your account health" view of the AWS Health Dashboard

---

### Q57
**Task:** 3.2 · **Difficulty:** medium

An application consists of an EC2 Auto Scaling group, an Amazon ECS service, an Amazon DynamoDB table in provisioned capacity mode, and Aurora replicas. The team wants to configure scaling for all of these resources together from one place, using a single strategy that balances availability and cost. Which service should the team use?

- A. Amazon EC2 Auto Scaling
- B. AWS Compute Optimizer
- C. AWS Auto Scaling scaling plans
- D. Amazon CloudWatch anomaly detection

---

### Q58
**Task:** 3.2 · **Difficulty:** medium

A solutions architect is designing an AWS Auto Scaling scaling plan for an application. Which resources can be included in the scaling plan? (Choose two.)

- A. Amazon Aurora DB cluster replicas
- B. The DB instance class of an Amazon RDS for PostgreSQL instance
- C. Amazon DynamoDB tables and global secondary indexes
- D. The size of Amazon EBS volumes
- E. The memory setting of AWS Lambda functions

---

### Q59
**Task:** 3.2 · **Difficulty:** hard

A news website runs on an EC2 Auto Scaling group. Traffic rises sharply every weekday at 07:00 and the instances take 8 minutes to become ready, so users see slow pages for the first minutes of the spike. The daily pattern shifts slowly over the year. The company wants capacity in place before the spike with the LEAST ongoing manual effort. What should a solutions architect do?

- A. Add a step scaling policy with a lower CPU threshold.
- B. Add a predictive scaling policy to the Auto Scaling group alongside the existing target tracking policy.
- C. Create scheduled actions for 06:50 each weekday and update them every month.
- D. Increase the health check grace period of the Auto Scaling group.

---

### Q60
**Task:** 4.1 · **Difficulty:** hard

A company wants monthly chargeback of AWS costs to 12 business units, based on a `business-unit` tag applied to resources in many accounts. The finance team needs line-item detail it can query, and each business unit must be warned when its spend passes a monthly allowance. Which combination of steps meets these requirements? (Choose three.)

- A. Activate `business-unit` as a cost allocation tag in the management account.
- B. Create a CUR 2.0 export in AWS Data Exports that includes resource tags and query it with Amazon Athena.
- C. Create one AWS Budgets cost budget per business unit filtered on the tag, with alert notifications.
- D. Enable AWS Compute Optimizer for all accounts.
- E. Enable the organizational view in AWS Health.
- F. Enable Amazon Detective in every account.

---

### Q61
**Task:** 1.1 · **Difficulty:** hard

A company wants developers to launch EC2 instances only from an approved template, only with the m7g.large or m7g.xlarge instance types, and without giving developers any ec2:RunInstances permissions. Which combination of AWS Service Catalog features meets these requirements? (Choose two.)

- A. A launch constraint with an IAM role that can launch the instances
- B. An IAM policy that grants developers ec2:* on all resources
- C. A template constraint that allows only m7g.large and m7g.xlarge for the instance type parameter
- D. An AWS Proton environment template
- E. An AWS RAM share of the approved AMI

---

### Q62
**Task:** 2.2 · **Difficulty:** medium

A high-volume API sends traces of every request to AWS X-Ray, and the tracing bill is growing quickly. The team still needs a representative sample for latency analysis and wants to trace more of the requests to one critical path. What should the team do?

- A. Configure X-Ray sampling rules with a low default rate and a higher rate for the critical URL path.
- B. Disable X-Ray and rely on CloudTrail.
- C. Add annotations to every segment.
- D. Increase the Lambda function memory so traces are smaller.

---

### Q63
**Task:** 1.2 · **Difficulty:** medium

A solutions architect is creating an AWS Client VPN endpoint so that remote employees can reach a VPC. Which items are required for the endpoint to accept connections and pass traffic to the VPC? (Choose two.)

- A. A server certificate in AWS Certificate Manager
- B. A customer gateway resource for each employee's home router
- C. An association between the endpoint and at least one subnet (target network) in the VPC
- D. A virtual private gateway attached to the VPC
- E. An AWS Direct Connect connection

---

### Q64
**Task:** 1.1 · **Difficulty:** medium

A company wants to use AWS Resource Access Manager to centralize shared resources in its organization. Which resources can be shared with other accounts by using AWS RAM? (Choose two.)

- A. An Amazon S3 bucket
- B. A VPC subnet
- C. An AWS KMS customer managed key
- D. An IAM role
- E. An AWS License Manager license configuration

---
