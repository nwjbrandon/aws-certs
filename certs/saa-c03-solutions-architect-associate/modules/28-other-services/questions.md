# Questions: Other Services: CloudFormation, SES, Pinpoint, Systems Manager, Cost Explorer, Outposts, Batch, AppFlow, Amplify

SAA-C03 · Module 28 · 50 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.2 · **Difficulty:** easy

A company builds its development, test, and production environments by clicking through the AWS Management Console. The environments drift apart, and changes are not reviewed. The company wants every environment to be created identically and wants infrastructure changes to go through code review. Which solution meets these requirements?

- A. Create a golden AMI for each tier and launch it from EC2 launch templates in each environment.
- B. Describe the infrastructure in AWS CloudFormation templates stored in version control and deploy one stack per environment.
- C. Write shell scripts that call the AWS CLI and run them with AWS Systems Manager Run Command.
- D. Save an AWS Elastic Beanstalk configuration in production and copy the console settings to the other environments.

---

### Q2
**Task:** 2.2 · **Difficulty:** medium

A company uses AWS Organizations with 60 member accounts and adds new accounts every month. A security baseline of IAM roles and AWS Config rules must be deployed to every account in several Regions, including accounts created in the future. Which solution meets these requirements with the LEAST operational overhead?

- A. Use AWS CloudFormation StackSets with service-managed permissions and automatic deployment enabled for the target organizational units.
- B. Create an Amazon EventBridge rule for the CreateAccount event that invokes a Lambda function to create a CloudFormation stack in each new account and Region.
- C. Share an AWS Service Catalog portfolio with every account and ask each account owner to launch the baseline product.
- D. Run an AWS Systems Manager Automation runbook from the management account every night to create the resources in each account.

---

### Q3
**Task:** 2.2 · **Difficulty:** medium

Developers must deploy AWS CloudFormation stacks that create S3 buckets, Lambda functions, and IAM roles. The security team does not want the developers to hold permissions to create those resources directly. Which approach follows the principle of least privilege?

- A. Attach the AdministratorAccess policy to the developers' IAM group, and enable stack termination protection.
- B. Give the developers permissions to create the resources, and add a stack policy that denies updates to IAM roles.
- C. Create a CloudFormation service role that can create the resources, and grant developers CloudFormation permissions plus iam:PassRole for that role only.
- D. Have developers launch stacks with the root user credentials stored in AWS Secrets Manager.

---

### Q4
**Task:** 2.2 · **Difficulty:** medium

An operations team must update a production AWS CloudFormation stack that contains an Amazon RDS DB instance. Before the update runs, the team must know whether any resource, especially the database, will be replaced. What should the team do?

- A. Run drift detection on the stack and review the drift results.
- B. Enable termination protection on the stack, then run the update.
- C. Deploy the new template to a second stack and compare the outputs.
- D. Create a change set from the new template and review the proposed actions before executing it.

---

### Q5
**Task:** 2.2 · **Difficulty:** medium

An application's infrastructure is managed by AWS CloudFormation. During an incident, an engineer edited security group rules and an Auto Scaling group setting in the console. The team now wants to find exactly which stack resources no longer match the template. Which feature should the team use?

- A. CloudFormation drift detection
- B. CloudFormation change sets
- C. CloudFormation stack policies
- D. CloudFormation StackSets

---

### Q6
**Task:** 2.2 · **Difficulty:** medium

A test environment is created and deleted every week with AWS CloudFormation. The stack includes an Amazon RDS for PostgreSQL DB instance. When the stack is deleted, the company must keep a copy of the final database state without keeping the DB instance running. Which template change meets this requirement?

- A. Set DeletionPolicy: Retain on the DB instance resource.
- B. Set DeletionPolicy: Snapshot on the DB instance resource.
- C. Enable termination protection on the stack.
- D. Set the BackupRetentionPeriod property to 35 days.

---

### Q7
**Task:** 2.2 · **Difficulty:** hard

An AWS CloudFormation stack launches EC2 instances that run a long user data script to install an application. The stack reports CREATE_COMPLETE before the application is installed, and failed installs are not detected. The company wants the stack to wait for each instance to finish configuration and to roll back if configuration fails. Which solution meets these requirements?

- A. Add a DependsOn attribute from the Auto Scaling group to the launch template.
- B. Add an Amazon CloudWatch alarm on the StatusCheckFailed metric to the template.
- C. Set the stack creation timeout to 60 minutes.
- D. Add a CreationPolicy to the resource and have the instance run cfn-signal with the result of the configuration script.

---

### Q8
**Task:** 2.2 · **Difficulty:** medium

A CloudFormation stack creates an S3 bucket that applications fill with objects. Stack deletion fails because the bucket is not empty. The company also needs to register a record with a third-party API whenever the stack is created. CloudFormation does not support either action natively. What should a solutions architect use?

- A. A stack policy that allows deletion of non-empty buckets
- B. CloudFormation Outputs and Fn::ImportValue
- C. A Lambda-backed custom resource in the template
- D. A DeletionPolicy of Delete on the bucket

---

### Q9
**Task:** 2.2 · **Difficulty:** easy

A solutions architect inherits a large CloudFormation template and wants to see its resources and the connections between them as a diagram, and to add new resources by dragging them onto a canvas. Which AWS tool should the architect use?

- A. AWS Config resource relationships
- B. AWS Infrastructure Composer
- C. Amazon CloudWatch Application Signals
- D. AWS Trusted Advisor

---

### Q10
**Task:** 4.2 · **Difficulty:** medium

A development environment is defined in a single AWS CloudFormation template. It contains an Application Load Balancer, NAT gateways, EC2 instances, and a database that is reseeded from scripts each morning. The environment is only used from 08:00 to 18:00 on weekdays. Which solution is MOST cost-effective?

- A. Purchase a Compute Savings Plan that covers the EC2 instances.
- B. Use Instance Scheduler on AWS to stop the EC2 instances at night.
- C. Change the EC2 instances to burstable T-family instances.
- D. Delete the stack each evening and recreate it from the template each morning with a scheduled automation.

---

### Q11
**Task:** 2.2 · **Difficulty:** easy

An e-commerce application must send order confirmation and password reset emails in HTML to millions of customers. The company needs to send from its own domain and track bounces and complaints. Which AWS service should the application use?

- A. Amazon Simple Email Service (Amazon SES)
- B. Amazon Simple Notification Service (Amazon SNS) with email subscriptions
- C. Amazon WorkMail
- D. Amazon Simple Queue Service (Amazon SQS)

---

### Q12
**Task:** 2.2 · **Difficulty:** medium

A company sends marketing email through Amazon SES from example.com. Many messages arrive in recipients' spam folders. The company wants receiving mail servers to be able to verify that the messages are authorized and unaltered. Which actions should the company take? (Choose two.)

- A. Enable default encryption on the S3 bucket that stores email templates.
- B. Enable Easy DKIM for the example.com identity and publish the CNAME records in DNS.
- C. Send the email from an EC2 instance with an Elastic IP address instead of SES.
- D. Configure a custom MAIL FROM domain and publish an SPF record for it.
- E. Attach an ACM certificate to an Application Load Balancer in front of the application.

---

### Q13
**Task:** 2.2 · **Difficulty:** medium

A marketing analytics team wants every Amazon SES sending event (send, delivery, bounce, complaint, open, and click) delivered in near real time to Amazon S3 so it can be queried with Amazon Athena. Which solution requires the LEAST custom code?

- A. Poll the SES GetSendStatistics API every minute with a Lambda function and write the results to S3.
- B. Enable AWS CloudTrail data events for SES and query the trail with Athena.
- C. Create an SES configuration set with an Amazon Data Firehose event destination that delivers to S3.
- D. Subscribe an SQS queue to SES and run an EC2 consumer that writes to S3.

---

### Q14
**Task:** 2.2 · **Difficulty:** medium

A company wants customers to email invoices to invoices@example.com. Each message and its attachments must be stored durably, and a serverless process must extract data from each attachment as soon as it arrives. Which design meets these requirements with the LEAST operational overhead?

- A. Run a Postfix mail server on EC2 that saves messages to Amazon EBS and runs a cron job.
- B. Configure Amazon SES email receiving with a receipt rule that stores messages in S3, and process new objects with AWS Lambda.
- C. Create an SNS topic with an email subscription for invoices@example.com and a Lambda subscriber.
- D. Use Amazon WorkMail and have staff download attachments to an Amazon FSx file share.

---

### Q15
**Task:** 2.2 · **Difficulty:** easy

A developer configured a new AWS account to send email with Amazon SES. Test messages to the developer's verified address work, but messages to customer addresses are rejected. What is the MOST likely cause and fix?

- A. The SMTP port is blocked; switch to the SES API.
- B. DKIM is not configured; enable Easy DKIM.
- C. The account has no dedicated IP address; lease a dedicated IP.
- D. The account is in the SES sandbox; request production access.

---

### Q16
**Task:** 2.2 · **Difficulty:** medium

A company is designing a new application that sends one-time passcodes by SMS. Customers must also be able to reply by SMS to the same number, and the application must process those replies. Which AWS capability should the company build on?

- A. Amazon Pinpoint campaigns and journeys
- B. Amazon SNS mobile text messaging with a standard topic
- C. Two-way SMS on a dedicated origination phone number in AWS End User Messaging SMS (formerly the Amazon Pinpoint SMS channel)
- D. Amazon SES with an SMS receipt rule

---

### Q17
**Task:** 2.2 · **Difficulty:** easy

A company reaches its Linux EC2 instances through a bastion host with SSH keys. The security team wants to remove the bastion host, close inbound port 22, stop managing SSH keys, and keep a log of every command run in each session. Which solution meets these requirements?

- A. Use AWS Systems Manager Session Manager with session logging to Amazon S3 or CloudWatch Logs.
- B. Use EC2 Instance Connect with a public IP address on each instance.
- C. Use AWS Client VPN and keep SSH access through the VPN.
- D. Replace the bastion host with a Network Load Balancer that forwards port 22.

---

### Q18
**Task:** 2.2 · **Difficulty:** hard

EC2 instances run Amazon Linux in private subnets that have no NAT gateway and no internet gateway route. The team cannot start AWS Systems Manager Session Manager sessions to the instances, and the instances do not appear as managed nodes. The SSM Agent is installed and running. Which actions together will fix the problem? (Choose two.)

- A. Create a gateway VPC endpoint for Amazon DynamoDB.
- B. Open inbound port 22 from 0.0.0.0/0 in the instances' security group.
- C. Create interface VPC endpoints for ssm, ssmmessages, and ec2messages in the VPC, with a security group that allows HTTPS from the instances.
- D. Associate an Elastic IP address with each instance.
- E. Give the instances permissions such as the AmazonSSMManagedInstanceCore managed policy through an instance profile or Default Host Management Configuration.

---

### Q19
**Task:** 2.2 · **Difficulty:** medium

An administrator must run the same shell script on 400 EC2 instances tagged Environment=Prod, limit execution to 10% of instances at a time, stop if more than 5 instances fail, and save the output to Amazon S3. SSH is not allowed. Which solution meets these requirements?

- A. AWS Systems Manager Session Manager with port forwarding
- B. AWS Systems Manager Run Command targeting the tag with concurrency and error thresholds
- C. EC2 user data updated in the launch template
- D. AWS Lambda functions that connect to each instance over SSH

---

### Q20
**Task:** 2.2 · **Difficulty:** medium

A company runs Windows and Linux servers on EC2 and in its own data center. It must install security patches every month during a fixed four-hour window on Sunday morning and produce a report of which servers are missing patches. Which solution meets these requirements with the LEAST operational effort?

- A. Bake new AMIs every month and replace all servers, including on-premises ones.
- B. Use AWS Config managed rules to install missing patches.
- C. Use Amazon Inspector to install patches when it finds vulnerabilities.
- D. Use AWS Systems Manager Patch Manager with patch baselines, run through a Systems Manager Maintenance Window, and review patch compliance.

---

### Q21
**Task:** 2.2 · **Difficulty:** medium

A company's policy says security groups must never allow SSH from 0.0.0.0/0. When a violation occurs, it must be detected and corrected automatically within minutes, without custom servers. Which solution meets these requirements?

- A. Enable VPC Flow Logs and alert the security team when port 22 traffic is seen.
- B. Use Amazon Inspector network reachability findings and open a ticket.
- C. Use an AWS Config rule for unrestricted SSH with automatic remediation that runs an AWS Systems Manager Automation runbook.
- D. Use AWS Trusted Advisor and review the security checks weekly.

---

### Q22
**Task:** 2.2 · **Difficulty:** hard

Before every application release, operators manually stop an EC2 instance, create an AMI, start the instance again, and post a message to an SNS topic. The company wants this multi-step procedure to run automatically when a release event arrives on Amazon EventBridge, using AWS-managed building blocks with the LEAST custom code. Which solution should a solutions architect recommend?

- A. A custom AWS Systems Manager Automation runbook with steps to stop the instance, create the image, start the instance, and publish to SNS, targeted by the EventBridge rule
- B. An AWS Systems Manager Run Command document that runs on the instance and calls the AWS CLI to stop the instance and create an image of itself
- C. A cron job on a separate EC2 utility instance that polls for release events
- D. An AWS Batch job that runs a container with the AWS CLI commands

---

### Q23
**Task:** 2.2 · **Difficulty:** medium

A company wants to manage 300 on-premises Linux VMs with AWS Systems Manager so it can patch them and use Session Manager alongside its EC2 fleet. What must the company do first?

- A. Migrate the VMs to EC2 with AWS Application Migration Service.
- B. Create a Systems Manager hybrid activation and install the SSM Agent on each VM with the activation code and ID.
- C. Install the CloudWatch agent on each VM and attach an instance profile.
- D. Set up an AWS Site-to-Site VPN and open port 22 to the VMs from the VPC.

---

### Q24
**Task:** 4.2 · **Difficulty:** easy

The finance team wants to see AWS costs for each service per month over the last year, filter by linked account, and view a forecast of next quarter's spend, without building any pipelines. Which AWS tool should it use?

- A. AWS Compute Optimizer
- B. AWS Pricing Calculator
- C. AWS Cost Explorer
- D. Amazon CloudWatch billing alarms

---

### Q25
**Task:** 4.2 · **Difficulty:** medium

A company has run a steady mix of EC2, AWS Fargate, and AWS Lambda workloads for a year and expects similar usage for the next three years. It may change instance families and Regions. The company wants an AWS recommendation for how much hourly commitment to purchase. What should a solutions architect do?

- A. Use AWS Compute Optimizer to choose Standard Reserved Instances for each instance.
- B. Use AWS Budgets to create a Savings Plans coverage budget and buy what it suggests.
- C. Use Cost Explorer rightsizing recommendations and buy Spot Instances.
- D. Use the Savings Plans recommendations in AWS Cost Explorer to size a Compute Savings Plan.

---

### Q26
**Task:** 4.2 · **Difficulty:** medium

Yesterday at 15:00 the company's EC2 spend jumped for about two hours. The team wants to see costs by the hour and by individual instance ID for the last few days, using the console, with the LEAST setup effort. What should the team do?

- A. Enable hourly and resource-level granularity in AWS Cost Explorer settings and filter the report by EC2 resource.
- B. Create a Cost and Usage Report export, load it into Amazon Redshift, and query it.
- C. Create a CloudWatch billing alarm with a 1-hour period.
- D. Create an AWS Budgets usage budget with daily granularity.

---

### Q27
**Task:** 4.1 · **Difficulty:** medium

A company stores data for 12 product teams in separate Amazon S3 buckets. The finance team wants to see the storage and request cost for each team in AWS Cost Explorer. Which actions are required? (Choose two.)

- A. Enable S3 Storage Lens advanced metrics on each bucket.
- B. Add a Team tag with the team name to each S3 bucket.
- C. Turn on S3 Requester Pays for every bucket.
- D. Enable S3 server access logging to a central bucket.
- E. Activate the Team tag as a user-defined cost allocation tag in the Billing and Cost Management console.

---

### Q28
**Task:** 4.2 · **Difficulty:** easy

A company is preparing its budget for the next 12 months. It wants an AWS-generated projection of its AWS spend for the whole period, based on historical usage. Which tool provides this directly?

- A. AWS Pricing Calculator
- B. AWS Cost Explorer forecasting
- C. AWS Compute Optimizer
- D. AWS Trusted Advisor cost optimization checks

---

### Q29
**Task:** 4.2 · **Difficulty:** easy

A company was surprised by a large bill after a developer left a fleet of GPU instances running. Spend varies a lot from week to week, so fixed thresholds are hard to set. The company wants to be alerted about unusual spend patterns automatically. Which service meets this requirement?

- A. AWS Budgets with a monthly cost budget
- B. AWS Trusted Advisor
- C. AWS Cost Explorer saved reports
- D. AWS Cost Anomaly Detection

---

### Q30
**Task:** 4.2 · **Difficulty:** hard

A company tags every resource with a CostCenter cost allocation tag. Each cost center owner must receive an alert when spending for that cost center is unusual. The finance team does not want to define or maintain a spending threshold for each cost center. Which solution meets these requirements with the LEAST operational overhead?

- A. Create an AWS Budgets cost budget for each CostCenter value with an alert at 120% of forecast.
- B. Create a CloudWatch billing alarm for each CostCenter value.
- C. Create a monitor in AWS Cost Anomaly Detection for the CostCenter cost allocation tag, with alert subscriptions through Amazon SNS.
- D. Schedule a daily Cost Explorer report grouped by CostCenter and email it to all owners.

---

### Q31
**Task:** 4.2 · **Difficulty:** medium

A startup has two cost requirements. First, the CFO must be notified when actual monthly spend passes USD 20,000. Second, engineers must be notified when the daily cost of any individual service rises unexpectedly, even if the monthly total is still low. Which combination of services meets both requirements? (Choose two.)

- A. AWS Compute Optimizer recommendations
- B. AWS Cost Explorer 18-month forecast
- C. An AWS Budgets cost budget with an alert threshold on actual spend
- D. AWS Trusted Advisor service limits checks
- E. An AWS Cost Anomaly Detection monitor for AWS services with an alert subscription

---

### Q32
**Task:** 4.2 · **Difficulty:** easy

A manufacturer must run applications next to factory control systems that need single-digit millisecond latency. Regulations require the data to stay on the company's premises. The developers want to use the same EC2, EBS, and ECS APIs and tools they use in the AWS Region. Which solution meets these requirements?

- A. AWS Outposts racks installed in the company's data center
- B. AWS Local Zones in the nearest metropolitan area
- C. AWS Wavelength Zones in a telecom provider's network
- D. AWS Snowball Edge devices refreshed every quarter

---

### Q33
**Task:** 4.2 · **Difficulty:** medium

A company orders an AWS Outposts rack for its data center. Which responsibilities belong to the company rather than to AWS? (Choose two.)

- A. Replacing failed hardware components in the rack
- B. Providing reliable power and network connectivity, including the uplink to the AWS Region
- C. Patching and updating the Outposts infrastructure software
- D. Monitoring the health of the rack hardware
- E. Physical security and access control for the site where the rack is installed

---

### Q34
**Task:** 4.1 · **Difficulty:** medium

A hospital runs workloads on AWS Outposts in its own facility. An application uses the Amazon S3 API, and the objects must never leave the facility for data residency reasons. Which storage option should the application use?

- A. An S3 bucket in the nearest AWS Region with S3 Object Lock
- B. AWS Storage Gateway S3 File Gateway on an EC2 instance on the Outpost
- C. Amazon EBS volumes on the Outpost formatted with a file system
- D. Amazon S3 on Outposts buckets with access points on the Outpost

---

### Q35
**Task:** 4.2 · **Difficulty:** hard

A company runs a latency-sensitive application on an AWS Outposts rack. The rack has a fixed amount of EC2 capacity that the company ordered. The application must keep running locally if a single host in the rack fails. Which design meets this requirement?

- A. Rely on EC2 Auto Scaling to launch replacement capacity on the Outpost when a host fails, without additional capacity planning.
- B. Order enough capacity for N+1 hosts and spread the application's instances across hosts with a spread placement group on the Outpost.
- C. Configure the Auto Scaling group to launch replacement instances in the parent Region's Availability Zones.
- D. Use Dedicated Hosts in the parent Region with host recovery enabled.

---

### Q36
**Task:** 3.2 · **Difficulty:** easy

A research group runs thousands of containerized analysis jobs every night. Each job runs for 10 to 12 hours, can be restarted if interrupted, and has no fixed deadline before morning. The group wants AWS to provision and scale the compute and wants the lowest cost. Which solution meets these requirements?

- A. AWS Lambda functions invoked by Amazon SQS
- B. An Amazon ECS service on Fargate with a fixed desired count
- C. AWS Batch with a managed compute environment that uses EC2 Spot Instances
- D. A fleet of On-Demand EC2 instances with a cron scheduler

---

### Q37
**Task:** 3.2 · **Difficulty:** medium

An engineering firm runs a tightly coupled computational fluid dynamics simulation that uses MPI to communicate across many instances. The firm wants a managed scheduler that launches all nodes of the job together and tears them down afterward. Which solution should a solutions architect recommend?

- A. AWS Batch multi-node parallel jobs
- B. AWS Batch array jobs
- C. AWS Lambda with provisioned concurrency
- D. Amazon ECS services spread across Availability Zones

---

### Q38
**Task:** 3.2 · **Difficulty:** medium

A media company must run the same thumbnail-generation container against 50,000 independent images listed in a manifest. Each image takes about 20 minutes to process. The company wants to submit the work as a single unit and track it easily in AWS Batch. Which job type should it use?

- A. A multi-node parallel job with 50,000 nodes
- B. 50,000 separate jobs submitted through a script with job dependencies between each pair
- C. A single job with a job timeout of 1,000,000 minutes
- D. An array job, where each child job uses its array index to choose an image

---

### Q39
**Task:** 4.2 · **Difficulty:** hard

A company runs fault-tolerant AWS Batch jobs on a managed Spot compute environment that uses one instance type. Many jobs fail when Spot capacity is reclaimed, and some jobs wait a long time for capacity. The company wants to keep using Spot to minimize cost. Which actions will improve reliability? (Choose two.)

- A. Increase the job timeout so that jobs are not stopped early.
- B. Use the SPOT_PRICE_CAPACITY_OPTIMIZED allocation strategy and allow several instance types and families.
- C. Pin the compute environment to a single Availability Zone.
- D. Set a retry strategy with multiple attempts in the job definition so interrupted jobs are retried automatically.
- E. Move all jobs to an On-Demand compute environment.

---

### Q40
**Task:** 3.2 · **Difficulty:** hard

When a video file is uploaded to Amazon S3, a containerized processing step must run. Processing takes 2 to 3 hours and needs 30 GB of memory. The company does not want to manage servers or clusters. Which solution meets these requirements with the LEAST operational overhead?

- A. An S3 event notification that invokes an AWS Lambda function with 10 GB of memory
- B. An Amazon EventBridge rule for the S3 event that submits an AWS Batch job to a Fargate compute environment
- C. An Auto Scaling group of EC2 instances that poll an SQS queue
- D. An Amazon EMR cluster that runs continuously and watches the bucket

---

### Q41
**Task:** 3.2 · **Difficulty:** easy

Which statement correctly compares AWS Lambda and AWS Batch?

- A. Lambda functions can run for up to 24 hours per invocation, and Batch jobs are limited to 1 hour.
- B. Batch only supports the runtimes that Lambda supports.
- C. Lambda functions have a short maximum timeout per invocation, while Batch jobs have no service-imposed duration limit and can use any container image.
- D. Batch is serverless only and cannot use EC2 instances.

---

### Q42
**Task:** 2.2 · **Difficulty:** easy

A sales operations team wants to copy opportunity records from Salesforce into Amazon S3 every night for analysis. The team has no developers and does not want to write or maintain API integration code. Which service should it use?

- A. Amazon AppFlow
- B. AWS DataSync
- C. AWS Transfer Family
- D. AWS Database Migration Service (AWS DMS)

---

### Q43
**Task:** 2.2 · **Difficulty:** medium

A financial company uses Amazon AppFlow to move customer records from a supported SaaS application into Amazon S3. Compliance requires that the data does not travel over the public internet. Which solution meets this requirement?

- A. Route the flow through a NAT gateway with a fixed Elastic IP address.
- B. Encrypt the destination bucket with SSE-KMS.
- C. Set up an AWS Site-to-Site VPN to the SaaS provider.
- D. Configure the flow to use AWS PrivateLink to connect to the SaaS application.

---

### Q44
**Task:** 2.2 · **Difficulty:** medium

A company wants to load two data sources into Amazon S3: incident records from ServiceNow, and 40 TB of files on an on-premises NFS share that changes daily. Which combination of services is the MOST appropriate? (Choose two.)

- A. AWS Transfer Family for the ServiceNow records
- B. Amazon Kinesis Data Streams for the NFS share
- C. Amazon AppFlow for the NFS share
- D. Amazon AppFlow for the ServiceNow records
- E. AWS DataSync for the NFS share

---

### Q45
**Task:** 3.2 · **Difficulty:** easy

A small team is building a React web app and a mobile app that need user sign-up and sign-in, a GraphQL API, and file storage. The team wants hosting with a CI/CD pipeline that deploys each Git branch automatically. Which AWS service provides this with the LEAST operational overhead?

- A. AWS Elastic Beanstalk
- B. AWS Amplify
- C. Amazon ECS on AWS Fargate behind an Application Load Balancer
- D. Amazon S3 static website hosting with Amazon CloudFront

---

### Q46
**Task:** 3.2 · **Difficulty:** medium

A team builds a Next.js application that uses server-side rendering. It wants a managed hosting service that builds and deploys on every commit and creates a temporary preview environment for each pull request. Which solution requires the LEAST operational effort?

- A. Amazon S3 static website hosting behind Amazon CloudFront
- B. AWS Elastic Beanstalk with a Node.js platform and a custom deployment script
- C. AWS Amplify Hosting connected to the Git repository with pull request previews enabled
- D. Amazon EC2 instances in an Auto Scaling group behind an Application Load Balancer

---

### Q47
**Task:** 4.2 · **Difficulty:** medium

A company has hundreds of development EC2 instances and RDS DB instances across 20 AWS accounts and several Regions. They must run only between 07:00 and 19:00 on weekdays. Owners mark resources with a tag. The company wants a ready-made solution instead of writing its own code. What should a solutions architect recommend?

- A. Deploy Instance Scheduler on AWS with its CloudFormation template and configure schedules that match the tag.
- B. Buy Reserved Instances for the development instances.
- C. Create scheduled actions in EC2 Auto Scaling for each instance.
- D. Write a Lambda function in each account that stops instances with the tag.

---

### Q48
**Task:** 3.2 · **Difficulty:** hard

A company needs to run containerized model-training jobs that each need one GPU and run for about two hours. Jobs arrive unpredictably through a queue. The company wants a managed job scheduler and does not want to keep GPU instances running between jobs. Which solution meets these requirements?

- A. AWS Batch with a Fargate compute environment
- B. AWS Lambda functions with container images
- C. A long-running Amazon EMR cluster with GPU core nodes
- D. AWS Batch with a managed EC2 compute environment that allows GPU instance types and scales to zero vCPUs

---

### Q49
**Task:** 2.2 · **Difficulty:** medium

A network team manages the VPC in one AWS CloudFormation stack. Application teams deploy their own stacks and need the VPC ID and subnet IDs without hard-coding them. The network team must not be able to delete the VPC while another stack uses it. Which solution meets these requirements?

- A. Store the IDs in a text file in Amazon S3 and read it with a custom resource.
- B. Export the IDs as Outputs in the network stack and reference them with Fn::ImportValue in the application stacks.
- C. Use CloudFormation Mappings in each application template with the IDs typed in.
- D. Use nested stacks so that every application stack contains a copy of the VPC.

---

### Q50
**Task:** 2.2 · **Difficulty:** medium

A production CloudFormation stack contains an Amazon RDS DB instance. Operators often update the stack, and the company must prevent any stack update from replacing or deleting the database by mistake, while allowing updates to other resources. Which feature meets this requirement?

- A. Termination protection on the stack
- B. A DeletionPolicy of Retain on the DB instance
- C. A stack policy that denies Update:Replace and Update:Delete on the DB instance resource
- D. Drift detection scheduled every hour

---
