# Questions: More Solutions Architecture: Event Patterns, Caching, IP Blocking, HPC

SAA-C03 · Module 27 · 39 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.1 · **Difficulty:** medium

An order service publishes each new order once. The billing, shipping and analytics services must each process every order independently, at their own pace, and must not lose messages if one of them is down for several hours. Which design meets these requirements with the LEAST coupling?

- A. Send orders to one SQS queue that all three services poll.
- B. Publish each order to an Amazon SNS topic and subscribe three Amazon SQS queues, one per service.
- C. Have the order service send each order to three SQS queues with three separate API calls.
- D. Publish orders to an SNS topic with the three services subscribed through HTTPS endpoints.

---

### Q2
**Task:** 2.1 · **Difficulty:** easy

A team set up an SNS topic with an SQS queue subscription in the same account, but no messages arrive in the queue. The subscription is confirmed. What is the MOST likely cause?

- A. The SQS queue's access policy does not allow the SNS topic to send messages (sqs:SendMessage with the topic ARN as aws:SourceArn).
- B. SNS needs a Lambda function between the topic and the queue.
- C. SNS cannot deliver to SQS queues in the same Region.
- D. The queue must be a FIFO queue to receive SNS messages.

---

### Q3
**Task:** 2.1 · **Difficulty:** medium

An SNS topic receives events for all product categories. One SQS queue's consumer only cares about events where the attribute category equals "electronics". The team wants to avoid paying to receive and discard irrelevant messages. Which solution meets this requirement with the LEAST effort?

- A. Use an SQS delay queue to postpone irrelevant messages.
- B. Create a separate SNS topic per category and change the publisher.
- C. Apply an SNS subscription filter policy on the queue's subscription that matches category = electronics.
- D. Have the consumer read every message and delete those it does not need.

---

### Q4
**Task:** 2.1 · **Difficulty:** medium

A payments system publishes account transactions that must be processed in exact order per account by two downstream systems, with no duplicates. Which fan-out design meets these requirements?

- A. An SNS FIFO topic with two SQS FIFO queue subscriptions, using the account ID as the message group ID
- B. Amazon Kinesis Data Firehose delivering to two S3 buckets
- C. An SNS standard topic with two SQS standard queues subscribed
- D. An SNS standard topic with two SQS FIFO queues subscribed

---

### Q5
**Task:** 2.1 · **Difficulty:** medium

A Lambda function processes messages from an SQS standard queue through an event source mapping. Some malformed messages fail repeatedly and keep returning to the queue. The team wants these messages moved aside for later analysis after five attempts. What should the solutions architect configure?

- A. A redrive policy on the source SQS queue with a dead-letter queue and maxReceiveCount set to 5
- B. A longer visibility timeout so that the message is never retried
- C. An SNS topic subscribed to the queue to capture failures
- D. A dead-letter queue on the Lambda function's asynchronous invocation settings

---

### Q6
**Task:** 2.1 · **Difficulty:** hard

A Lambda function consumes an SQS FIFO queue. One malformed message in message group "customer-42" keeps failing. The team notices that other messages for customer-42 are stuck while messages for other customers continue to flow. Which solution keeps ordering guarantees while unblocking the group?

- A. Use an SNS topic between the queue and Lambda.
- B. Switch to an SQS standard queue.
- C. Increase the Lambda function's reserved concurrency.
- D. Configure a FIFO dead-letter queue on the source FIFO queue with an appropriate maxReceiveCount.

---

### Q7
**Task:** 2.1 · **Difficulty:** medium

An SNS topic invokes a Lambda function asynchronously. When the function fails after its retries, the team wants the failed event record, including details of the error, sent to an SQS queue for investigation. Which configuration meets this requirement BEST?

- A. Configure a redrive policy on the SNS topic.
- B. Configure an SQS event source mapping on the function.
- C. Configure an on-failure destination for the Lambda function's asynchronous invocations that points to the SQS queue.
- D. Enable SNS message filtering.

---

### Q8
**Task:** 2.1 · **Difficulty:** easy

A company wants to generate thumbnails whenever a .jpg file is uploaded to an S3 bucket. Which approach meets this requirement with the LEAST operational overhead?

- A. Enable S3 Inventory and process the daily report.
- B. Configure an S3 event notification for s3:ObjectCreated:* with a suffix filter of .jpg that invokes a Lambda function to create the thumbnail.
- C. Use S3 Replication to copy images to a second bucket that resizes them.
- D. Run a cron job on EC2 that lists the bucket every minute and processes new files.

---

### Q9
**Task:** 2.1 · **Difficulty:** medium

A bucket needs object-created events delivered to three different consumers: a Lambda function, an SQS queue for a batch system, and an email alert. A developer tries to create three S3 event notifications with the same event type and the same prefix, and S3 rejects the configuration as overlapping. Which solution meets this requirement? (Choose two.)

- A. Send the S3 event notification to a single SNS topic and subscribe the Lambda function, the SQS queue and an email endpoint to the topic.
- B. Send the notification to an SQS FIFO queue and let it fan out.
- C. Create three buckets and replicate objects between them so each has its own notification.
- D. Enable Amazon EventBridge on the bucket and create EventBridge rules that route Object Created events to each target.
- E. Configure S3 Object Lambda to call all three consumers.

---

### Q10
**Task:** 2.1 · **Difficulty:** medium

A team needs S3 object-created events delivered to an SQS FIFO queue, filtered by object size and metadata, with the ability to replay past events after a consumer bug. Which solution meets these requirements?

- A. Configure an S3 event notification directly to the FIFO queue.
- B. Enable Amazon EventBridge notifications on the bucket, create a rule with content filtering that targets the FIFO queue, and turn on an event archive.
- C. Use CloudTrail data events delivered to the FIFO queue.
- D. Use S3 Event Notifications to SNS standard and subscribe the FIFO queue.

---

### Q11
**Task:** 1.2 · **Difficulty:** medium

The security team must receive an alert within minutes whenever anyone calls the DeleteTable API on any DynamoDB table in the account. Which solution meets this requirement with the LEAST operational overhead?

- A. Use AWS Config to take a daily snapshot and compare table lists.
- B. Enable DynamoDB Streams on all tables and invoke Lambda for delete events.
- C. Query CloudTrail logs in S3 with Athena every hour.
- D. Ensure CloudTrail is recording management events, and create an Amazon EventBridge rule that matches the DeleteTable API call and targets an SNS topic.

---

### Q12
**Task:** 2.1 · **Difficulty:** medium

A mobile app sends clickstream records over HTTPS. The company wants the records ingested into a stream and saved as files in Amazon S3, without writing or maintaining any Lambda code. Which architecture meets these requirements?

- A. Amazon SQS with a direct S3 integration
- B. An ALB that forwards records directly to Kinesis Data Streams
- C. API Gateway with a Lambda proxy integration that writes to S3
- D. API Gateway REST API with an AWS service integration to Kinesis Data Streams (PutRecord), with Amazon Data Firehose reading the stream and delivering to S3

---

### Q13
**Task:** 3.2 · **Difficulty:** medium

A global news site serves the same article pages to millions of readers. Pages change every few minutes. The backend runs on EC2 behind an ALB with an RDS database. Which caching layer will reduce origin load and improve latency for readers the MOST?

- A. Amazon CloudFront with a short TTL (for example, 60 seconds) in front of the ALB
- B. Larger EC2 instance types
- C. RDS read replicas in the same Region
- D. Amazon ElastiCache in front of RDS

---

### Q14
**Task:** 3.2 · **Difficulty:** medium

A REST API in Amazon API Gateway returns product catalog data that changes once an hour. The backend Lambda function queries DynamoDB and costs are rising with traffic. Which change reduces backend invocations with the LEAST effort?

- A. Add DAX in front of DynamoDB.
- B. Enable API Gateway caching on the stage with a TTL of up to one hour for the catalog method.
- C. Increase the Lambda memory size.
- D. Replace the REST API with an HTTP API.

---

### Q15
**Task:** 3.2 · **Difficulty:** medium

Which statements about caching strategy trade-offs are correct? (Choose two.)

- A. Caching at the database layer with ElastiCache removes the need for any cache invalidation strategy.
- B. Caching closer to the user (for example, at CloudFront edge locations) gives the lowest latency but makes invalidation and freshness harder to control.
- C. A longer TTL improves cache hit ratio and lowers cost but increases the chance of serving stale data.
- D. Dynamic, per-user content should always be cached at the edge with a long TTL.
- E. DAX can cache results from any relational database.

---

### Q16
**Task:** 1.2 · **Difficulty:** easy

A single EC2 instance with a public IP in a public subnet serves a website directly. A specific IP address is attacking the site. Which is the SIMPLEST way to block that IP address at the network layer?

- A. Attach AWS WAF directly to the EC2 instance.
- B. Enable AWS Shield Standard.
- C. Add a DENY rule for the IP to the subnet's network ACL with a rule number lower than the allow rules.
- D. Add a deny rule for the IP to the instance's security group.

---

### Q17
**Task:** 1.2 · **Difficulty:** medium

A web application runs on EC2 instances in private subnets behind an internet-facing ALB. The team wants to block one attacking IP address. They add a deny rule in the network ACL of the private subnets, but the attacker can still reach the application. Why, and what is a better approach?

- A. The ALB terminates client connections and opens new ones to the instances from its own private IPs, so the private subnets never see the attacker's IP. Block the IP in the NACL of the ALB's public subnets, or with an AWS WAF rule on the ALB.
- B. NACLs only work for IPv6. Use a security group deny rule instead.
- C. NACL rules take 24 hours to propagate.
- D. The NACL needs an outbound deny rule as well.

---

### Q18
**Task:** 1.2 · **Difficulty:** medium

A TCP application uses a Network Load Balancer with instance targets, and client IP preservation is enabled. The team wants to allow only a specific set of partner IP ranges to reach the application and to block everyone else, with the least effort. Which approach is MOST appropriate?

- A. Associate a security group with the NLB that allows the listener port only from the partner IP ranges, and allow traffic in the target security group from the NLB's security group.
- B. Rely on the target instances' NACL to deny all but the partner ranges.
- C. Attach AWS WAF to the Network Load Balancer.
- D. Use CloudFront geo restriction.

---

### Q19
**Task:** 1.2 · **Difficulty:** hard

A website uses Amazon CloudFront in front of an internet-facing ALB. The company must block requests from specific IP addresses and from two countries. A network ACL deny rule for the attacker IPs on the ALB subnets had no effect. Which combination of actions meets the requirements? (Choose two.)

- A. Attach AWS Shield Advanced to the VPC.
- B. Add NACL deny rules for the CloudFront IP ranges.
- C. Create an AWS WAF web ACL with an IP set rule for the attacker IPs and associate it with the CloudFront distribution.
- D. Enable CloudFront geographic restrictions (or a WAF geo match rule) to block the two countries.
- E. Add the attacker IPs as deny rules in the ALB security group.

---

### Q20
**Task:** 1.2 · **Difficulty:** hard

A company wants to ensure its ALB only accepts traffic that came through its CloudFront distribution, so that attackers cannot bypass the WAF rules on CloudFront by calling the ALB directly. Which solution meets this requirement? (Choose two.)

- A. Restrict the ALB security group inbound rule to the AWS managed prefix list for CloudFront origin-facing servers.
- B. Use a CloudFront signed URL for every request to the ALB.
- C. Enable cross-zone load balancing.
- D. Have CloudFront add a secret custom header to origin requests, and configure the ALB listener rules (or a WAF rule on the ALB) to reject requests without it.
- E. Move the ALB into the same edge location as CloudFront.

---

### Q21
**Task:** 3.2 · **Difficulty:** medium

A research team runs a tightly coupled computational fluid dynamics simulation using MPI across 64 EC2 instances. Inter-node latency is the main bottleneck. Which combination of choices will MOST improve performance? (Choose two.)

- A. Spread the instances across three AZs for high availability.
- B. Use a spread placement group.
- C. Launch the instances in a cluster placement group in a single Availability Zone.
- D. Use instance types that support Elastic Fabric Adapter (EFA) and attach an EFA to each instance.
- E. Use instances with the Intel 82599 VF interface.

---

### Q22
**Task:** 3.2 · **Difficulty:** easy

Which statement about Elastic Fabric Adapter (EFA) is correct?

- A. EFA lets HPC and ML applications using MPI or NCCL bypass the OS kernel through Libfabric for lower-latency inter-node communication, on Linux.
- B. EFA is a separate paid add-on that requires a dedicated host.
- C. EFA traffic can be routed across VPCs and Availability Zones.
- D. EFA replaces the need for any VPC networking on the instance.

---

### Q23
**Task:** 3.2 · **Difficulty:** medium

An HPC workload needs a shared POSIX file system with hundreds of GB/s of throughput and sub-millisecond latency for thousands of compute cores. Input data lives in an S3 bucket, and results must be written back to S3. Which storage solution is MOST appropriate?

- A. Amazon S3 mounted directly with Mountpoint for Amazon S3
- B. Amazon FSx for Lustre linked to the S3 bucket through a data repository association
- C. Amazon EFS with Elastic Throughput
- D. EBS io2 Block Express volumes attached to each node

---

### Q24
**Task:** 3.2 · **Difficulty:** medium

A team wants to build and manage an HPC cluster on AWS with a Slurm scheduler, automatically scaling compute nodes, EFA networking and a shared FSx for Lustre file system, all defined in a simple configuration file. Which AWS tool is designed for this?

- A. AWS Batch with array jobs only
- B. AWS ParallelCluster
- C. AWS Elastic Beanstalk
- D. Amazon EMR

---

### Q25
**Task:** 3.2 · **Difficulty:** medium

A team runs a simulation job that must span 16 EC2 instances working together as one job (a single MPI run), and they want a fully managed batch scheduler that provisions the instances and cleans them up when the job ends. Which solution meets these requirements?

- A. Amazon ECS services with 16 tasks
- B. AWS Lambda with 16 concurrent invocations
- C. AWS Batch array jobs
- D. AWS Batch multi-node parallel jobs

---

### Q26
**Task:** 3.2 · **Difficulty:** medium

A genomics company runs thousands of independent, fault-tolerant analysis tasks. Each task can be restarted if interrupted. The company wants to minimize compute cost. Which approach is MOST cost-effective?

- A. Run the tasks on EC2 Spot Instances using AWS Batch with a Spot capacity-optimized allocation strategy across several instance types
- B. Run the tasks on On-Demand Instances in a cluster placement group
- C. Run all tasks on Dedicated Hosts
- D. Buy Reserved Instances for the peak number of instances

---

### Q27
**Task:** 3.2 · **Difficulty:** medium

An HPC application needs the highest possible random I/O performance for temporary scratch data on each node, and the data can be lost if an instance stops. Which storage is MOST suitable?

- A. Amazon S3 Standard
- B. Amazon EFS
- C. EBS gp3 volumes
- D. EC2 instance store NVMe volumes

---

### Q28
**Task:** 3.2 · **Difficulty:** easy

An existing HPC workload's EC2 instances use only basic networking. The team wants higher bandwidth, higher packets per second and lower latency for general TCP/IP traffic without changing the application to use MPI libraries. Which feature should the team use?

- A. A spread placement group
- B. Elastic Fabric Adapter (EFA) OS-bypass only
- C. Enhanced networking with the Elastic Network Adapter (ENA)
- D. Elastic IP addresses on every instance

---

### Q29
**Task:** 3.2 · **Difficulty:** medium

A new customer must move 300 TB of HPC input data from its data center to Amazon S3 over the next month and then keep syncing new files daily. The customer has a 10 Gbps AWS Direct Connect connection. Which solution is MOST appropriate in 2026?

- A. Use AWS Snowmobile.
- B. Use AWS DataSync over the Direct Connect connection for the initial transfer and scheduled incremental syncs.
- C. Order AWS Snowball Edge devices for the initial copy.
- D. Copy the data with a script over the public internet using the S3 CLI.

---

### Q30
**Task:** 2.2 · **Difficulty:** hard

A legacy application must run on exactly one EC2 instance at a time, and clients connect to a fixed public IP address. The company wants automatic recovery if the instance or its AZ fails, with the LEAST operational overhead. Which solution meets these requirements?

- A. Use EC2 auto recovery with a CloudWatch alarm.
- B. Run two instances behind an ALB.
- C. Create a Route 53 failover record to a standby instance in another Region.
- D. Use an Auto Scaling group with minimum, maximum and desired capacity of 1 spanning two AZs, and have the instance's user data associate the Elastic IP at boot using an instance role that allows ec2:AssociateAddress.

---

### Q31
**Task:** 2.2 · **Difficulty:** hard

A single-instance stateful application keeps its data on an EBS volume. The company is adding an Auto Scaling group (min = max = 1) across two AZs for recovery. EBS volumes are bound to one AZ. How can the replacement instance get the latest data in whichever AZ it launches?

- A. Enable EBS Multi-Attach across AZs.
- B. Use EBS volume copy to stream data between AZs continuously.
- C. Use an ASG lifecycle hook on termination to create an EBS snapshot (tagged), and a lifecycle hook on launch to create a volume from the latest snapshot in the new AZ and attach it.
- D. Store the data on instance store and rely on the ASG.

---

### Q32
**Task:** 2.2 · **Difficulty:** medium

A company runs a primary EC2 instance with an Elastic IP and a stopped standby instance in another AZ. It wants the Elastic IP to move automatically to the standby when the primary fails its health check. Which design meets this requirement with minimal custom infrastructure?

- A. Assign the same Elastic IP to both instances at once.
- B. Put both instances behind a Network Load Balancer.
- C. Create a CloudWatch alarm on the primary's status check (or an application health metric) that triggers an EventBridge rule or SNS-subscribed Lambda function, which starts the standby instance and reassociates the Elastic IP.
- D. Use a placement group so the instances share an IP address.

---

### Q33
**Task:** 2.1 · **Difficulty:** medium

A team is choosing an integration pattern. Which statements correctly describe Lambda invocation behaviour with messaging services? (Choose two.)

- A. With SQS as an event source, Lambda polls the queue and invokes the function synchronously with batches. Failed messages return to the queue after the visibility timeout.
- B. SNS stores messages for up to 14 days if Lambda is unavailable.
- C. With SNS, the topic invokes Lambda asynchronously, and Lambda's async retries and on-failure destinations or DLQ apply.
- D. Lambda cannot be triggered by SQS FIFO queues.
- E. With SQS FIFO as an event source, Lambda processes messages from the same message group in parallel.

---

### Q34
**Task:** 2.1 · **Difficulty:** easy

Which destinations can Amazon S3 send event notifications to directly? (Choose three.)

- A. Amazon SNS standard topics
- B. AWS Lambda functions
- C. Amazon SQS FIFO queues
- D. Amazon Kinesis Data Streams
- E. Amazon SQS standard queues
- F. AWS Step Functions

---

### Q35
**Task:** 1.2 · **Difficulty:** medium

An API hosted on Amazon API Gateway (REST API, regional endpoint) is being abused by a small set of IP addresses and by a burst of requests from many IPs. Which combination provides protection with the LEAST custom code? (Choose two.)

- A. Enable API Gateway caching.
- B. Associate an AWS WAF web ACL with the API stage, with an IP set block rule and a rate-based rule.
- C. Configure API Gateway throttling (stage or usage plan limits) to protect the backend from bursts.
- D. Add deny rules to the Lambda function's security group.
- E. Add NACL deny rules in the VPC.

---

### Q36
**Task:** 2.1 · **Difficulty:** medium

An application uses an SQS queue to buffer orders between a web tier and a worker tier running in an Auto Scaling group. During sales the queue backs up. Which scaling approach is MOST appropriate for the worker tier?

- A. Scale the workers on the web tier's CPU utilization.
- B. Use target tracking on a custom metric of backlog per instance (ApproximateNumberOfMessagesVisible divided by the number of running workers).
- C. Use scheduled scaling only during business hours.
- D. Increase the SQS visibility timeout.

---

### Q37
**Task:** 2.1 · **Difficulty:** hard

A company's order microservice writes to DynamoDB. Five other teams want to react to new orders, each with different filtering needs, and some want to replay a day of events after deploying fixes. The order team does not want to change its code for each new consumer. Which design meets these requirements with the LEAST ongoing effort?

- A. Have the order service publish to an SNS standard topic and let each team subscribe an SQS queue with a filter policy.
- B. Give each team read access to the DynamoDB table so that they can poll for new items.
- C. Enable DynamoDB Streams on the table, use an EventBridge Pipe to send new-order records to a custom EventBridge event bus with an archive, and let each team create its own rules with content filters.
- D. Have the order service call each team's API directly.

---

### Q38
**Task:** 3.2 · **Difficulty:** hard

A financial firm runs a risk model nightly on a cluster of 200 EC2 instances. The job is tightly coupled (MPI) and must finish within a 4-hour window. It reads 50 TB from S3 and writes results back. Which architecture BEST meets the performance requirements while controlling cost? (Choose three.)

- A. Launch the cluster with AWS ParallelCluster (or AWS Batch multi-node parallel jobs) and scale the compute nodes to zero after the job.
- B. Use On-Demand Instances (or Capacity Reservations) with EFA in a cluster placement group in one AZ.
- C. Use Spot Instances for all 200 nodes to minimize cost.
- D. Spread the nodes across three AZs for resilience.
- E. Use an FSx for Lustre scratch file system linked to the S3 bucket for input and output.
- F. Use Amazon EFS One Zone as the shared file system.

---

### Q39
**Task:** 1.2 · **Difficulty:** hard

A public web application uses CloudFront, an ALB and EC2 instances in private subnets. The security team wants to automatically block IP addresses that send more than 2,000 requests in 5 minutes, block known malicious IPs from AWS threat intelligence, and block SQL injection attempts. Which solution meets these requirements with the LEAST operational overhead?

- A. Write a Lambda function that parses ALB access logs every 5 minutes and updates NACL deny rules.
- B. Enable AWS Shield Advanced only.
- C. Use Amazon GuardDuty to block the IPs automatically.
- D. Attach an AWS WAF web ACL to the CloudFront distribution with a rate-based rule, the AWS managed Amazon IP reputation list rule group and the SQL database (SQLi) managed rule group.

---
