# Questions: Well-Architected Framework, Trusted Advisor & Whitepapers

SAA-C03 · Module 29 · 32 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.2 · **Difficulty:** easy

An architecture review board wants to group its findings by AWS Well-Architected pillar. One finding concerns whether a workload performs its intended function correctly and consistently and recovers quickly when a component fails. Which pillar does this finding belong to?

- A. Performance Efficiency
- B. Operational Excellence
- C. Reliability
- D. Sustainability

---

### Q2
**Task:** 4.2 · **Difficulty:** medium

A retailer runs its order-processing web tier on twelve large EC2 instances sized for the annual holiday peak. For most of the year, average CPU utilization is below 15%. The CTO wants to apply the Well-Architected general design principle of "stop guessing your capacity needs." Which change BEST applies this principle?

- A. Purchase 3-year Standard Reserved Instances for all twelve instances to lower the hourly rate.
- B. Place the web tier in an EC2 Auto Scaling group with a target tracking policy so capacity follows demand.
- C. Replace the twelve instances with six instances of the next larger size to reduce management effort.
- D. Schedule a quarterly game day to measure peak load and resize the instances manually afterwards.

---

### Q3
**Task:** 1.1 · **Difficulty:** easy

A security team is writing internal guidance based on the design principles of the Well-Architected Security pillar. Which TWO statements are design principles of the Security pillar? (Choose two.)

- A. Scale horizontally to increase aggregate workload availability.
- B. Implement a strong identity foundation.
- C. Go global in minutes.
- D. Adopt a consumption model.
- E. Keep people away from data.

---

### Q4
**Task:** 2.2 · **Difficulty:** medium

A team uses the AWS Well-Architected Tool to review a payments workload. They want to record the exact state of the review just before a major release so that, six months later, they can compare how many high-risk issues have been resolved. What should they do?

- A. Save a milestone for the workload in the Well-Architected Tool.
- B. Create a second workload with the same name and answer the questions again in six months.
- C. Apply an additional lens from the Lens Catalog to the workload.
- D. Download the current Trusted Advisor report and store it in Amazon S3.

---

### Q5
**Task:** 1.1 · **Difficulty:** hard

A large enterprise has its own internal architecture standards, such as mandatory tagging and approved encryption patterns. It wants every application team to self-assess against these standards using the same question-and-answer experience, risk ratings and improvement plans that it already uses for Well-Architected reviews. The solution must require the LEAST operational overhead. What should the solutions architect recommend?

- A. Write AWS Config custom rules for each standard and ask teams to export the compliance results to a spreadsheet.
- B. Publish the standards as a portfolio in AWS Service Catalog and require teams to launch products from it.
- C. Enable a security standard in AWS Security Hub CSPM and map each control to an internal standard.
- D. Create a custom lens in the AWS Well-Architected Tool and share it with the application teams' accounts.

---

### Q6
**Task:** 1.1 · **Difficulty:** easy

A startup uses the AWS Basic Support plan. A developer opens the AWS Trusted Advisor console for the first time. Which checks can the startup use without changing its support plan?

- A. Every check in all Trusted Advisor categories, refreshed automatically.
- B. Only the cost optimization checks, such as low utilization EC2 instances.
- C. All Service Limits checks plus a selected set of Security and Fault Tolerance checks.
- D. None, because Trusted Advisor requires a Business-tier or higher support plan.

---

### Q7
**Task:** 1.1 · **Difficulty:** hard

A company on the Basic Support plan wants to automatically revoke any security group rule that Trusted Advisor flags as allowing unrestricted access, and it also wants to pull the results of all Trusted Advisor cost optimization checks into its own reporting tool through an API. Which action is required to meet these requirements?

- A. Upgrade to a Business-tier or higher support plan, then retrieve check results programmatically and use an Amazon EventBridge rule that invokes remediation.
- B. Stay on the Basic Support plan and call the AWS Support API to retrieve all check results.
- C. Enable AWS Compute Optimizer, which exposes all Trusted Advisor checks through its API.
- D. Enable the Trusted Advisor organizational view in the management account while remaining on the Basic Support plan.

---

### Q8
**Task:** 1.1 · **Difficulty:** easy

A compliance officer wants a quick, agentless view showing whether the account's root user has MFA enabled, whether any security groups allow unrestricted access to specific ports, and whether any S3 buckets have open access permissions. Which AWS service provides these checks with no installation?

- A. Amazon Inspector
- B. Amazon Macie
- C. Amazon GuardDuty
- D. AWS Trusted Advisor

---

### Q9
**Task:** 4.2 · **Difficulty:** medium

A company on a Business-tier support plan wants to use AWS Trusted Advisor to find resources it is paying for but not using. Which TWO Trusted Advisor checks would directly identify this kind of waste? (Choose two.)

- A. Idle Load Balancers
- B. Security Groups - Specific Ports Unrestricted
- C. Unassociated Elastic IP Addresses
- D. MFA on Root Account
- E. Amazon EBS Snapshots age (fault tolerance)

---

### Q10
**Task:** 2.2 · **Difficulty:** hard

A company runs a warm standby copy of its application in a second AWS Region. During a failover test, the Auto Scaling group in the standby Region could not scale beyond a small number of instances because of an On-Demand instance vCPU quota. What should the solutions architect do to prevent this during a real event?

- A. Rely on EC2 Auto Scaling to raise the Regional quota automatically when a failover is detected.
- B. Review the quotas in the standby Region with Service Quotas and the Trusted Advisor Service Limits checks, and request increases before an event.
- C. Do nothing, because service quotas are global and the primary Region's increase applies to every Region.
- D. Enable AWS Compute Optimizer in the standby Region so that it right-sizes instances to fit within the quota.

---

### Q11
**Task:** 2.2 · **Difficulty:** easy

A business continuity plan states that the order database can lose at most 15 minutes of transactions in a disaster. Which DR metric does this requirement define?

- A. Recovery point objective (RPO)
- B. Recovery time objective (RTO)
- C. Mean time between failures (MTBF)
- D. Service level agreement (SLA) uptime percentage

---

### Q12
**Task:** 2.2 · **Difficulty:** medium

An internal reporting application can be unavailable for up to 24 hours after a Regional disaster and can lose up to 12 hours of data. The company wants the LOWEST-cost DR strategy that meets these objectives. Which strategy should the solutions architect choose?

- A. Warm standby with a scaled-down copy of the application running in a second Region.
- B. Multi-site active/active across two Regions.
- C. Pilot light with an Aurora cross-Region replica and app servers defined in AWS CloudFormation.
- D. Backup and restore, with AWS Backup copying snapshots to a second Region and infrastructure defined in AWS CloudFormation.

---

### Q13
**Task:** 2.2 · **Difficulty:** medium

A company needs an RPO of under 1 minute and an RTO of about 30 minutes for a web application. To control cost, it does not want application servers running in the DR Region, but its relational database must always be current there. Which DR strategy matches these requirements?

- A. Backup and restore
- B. Pilot light
- C. Warm standby
- D. Multi-site active/active

---

### Q14
**Task:** 2.2 · **Difficulty:** medium

A company keeps a fully functional, scaled-down copy of its production stack running in a second Region. The copy has two EC2 instances behind an Application Load Balancer and an Aurora replica. On failover, the Auto Scaling group scales out to full size. What is this DR strategy called?

- A. Pilot light
- B. Backup and restore
- C. Warm standby
- D. Multi-site active/active

---

### Q15
**Task:** 2.2 · **Difficulty:** hard

A global trading platform must continue serving users with no noticeable downtime and near-zero data loss if an entire AWS Region fails. Users in North America and Europe should be served from the nearest Region during normal operation. Which design meets these requirements?

- A. Run the full stack in two Regions, store data in Amazon DynamoDB global tables, and use Amazon Route 53 latency-based routing with health checks.
- B. Run the full stack in one Region, copy nightly backups to a second Region with AWS Backup, and use Route 53 failover routing.
- C. Run the full stack in one Region with a cross-Region read replica and app servers stopped in the second Region.
- D. Run the full stack in one Region across three Availability Zones and use Amazon CloudFront to cache content globally.

---

### Q16
**Task:** 2.2 · **Difficulty:** hard

A company is choosing between pilot light and warm standby for a customer portal. The requirement is that, immediately after DNS is switched to the DR Region, the portal must be able to accept customer logins (at reduced capacity) while more capacity is added. The company wants the LOWEST cost that meets this requirement. Which approach should be used?

- A. Pilot light with an Aurora cross-Region replica and an Auto Scaling group with a desired capacity of zero.
- B. Backup and restore with AMIs and database snapshots copied to the DR Region every hour.
- C. Multi-site active/active with the full production fleet in both Regions.
- D. Warm standby with a minimal Auto Scaling group already running behind a load balancer and an Aurora cross-Region replica.

---

### Q17
**Task:** 2.2 · **Difficulty:** medium

A company is implementing a backup and restore DR strategy for a workload that uses Amazon EC2 with Amazon EBS volumes and stores documents in Amazon S3. Backups must be available in a second Region if the primary Region becomes unavailable. Which TWO actions should the solutions architect take? (Choose two.)

- A. Enable EBS Multi-Attach so volumes can be mounted from the second Region.
- B. Create a cross-Region read replica of each EBS volume.
- C. Configure an AWS Backup plan with a copy rule that copies EC2 and EBS recovery points to a backup vault in the second Region.
- D. Configure S3 Cross-Region Replication from the document bucket to a bucket in the second Region.
- E. Enable S3 Transfer Acceleration on the document bucket.

---

### Q18
**Task:** 4.2 · **Difficulty:** easy

Which list orders the AWS DR strategies from LOWEST to HIGHEST cost to run?

- A. Pilot light, backup and restore, warm standby, multi-site active/active
- B. Backup and restore, warm standby, pilot light, multi-site active/active
- C. Backup and restore, pilot light, warm standby, multi-site active/active
- D. Warm standby, pilot light, backup and restore, multi-site active/active

---

### Q19
**Task:** 2.2 · **Difficulty:** hard

A company uses a pilot light strategy. In the DR Region, an Amazon RDS for MySQL cross-Region read replica receives continuous replication, and the application tier is defined in an Auto Scaling group with a desired capacity of zero. The primary Region has failed. Which TWO steps are required to restore service in the DR Region? (Choose two.)

- A. Promote the cross-Region read replica to a standalone DB instance.
- B. Restore the database from the most recent automated snapshot in the DR Region.
- C. Enable Multi-AZ on the primary DB instance in the failed Region.
- D. Increase the desired capacity of the Auto Scaling group so the application tier launches.
- E. Nothing, because the DR Region is already serving traffic.

---

### Q20
**Task:** 1.1 · **Difficulty:** easy

Under the AWS shared responsibility model, who is responsible for applying security patches to the guest operating system of an Amazon EC2 instance?

- A. AWS, because EC2 is a managed service.
- B. The customer.
- C. AWS for Linux instances and the customer for Windows instances.
- D. The AWS Marketplace seller of the AMI.

---

### Q21
**Task:** 4.2 · **Difficulty:** hard

A development team's test environment of 30 EC2 instances and two RDS DB instances runs 24 hours a day, but developers only use it during business hours on weekdays. The company wants to apply the Cost Optimization design principle of "adopt a consumption model" with the LEAST ongoing manual effort. What should the solutions architect do?

- A. Deploy the Instance Scheduler on AWS solution and tag the resources so they stop outside business hours and start again on weekday mornings.
- B. Purchase Compute Savings Plans that cover the full 24-hour usage of the test environment.
- C. Ask developers to stop their instances manually at the end of each day.
- D. Move the test environment to larger instances so fewer instances are needed.

---

### Q22
**Task:** 4.1 · **Difficulty:** medium

A finance team wants to apply the Cost Optimization principle of "analyze and attribute expenditure." It needs to see monthly Amazon S3 and Amazon EBS costs broken down by the product team that owns each resource. All resources already carry a `team` tag. What should the solutions architect do?

- A. Enable S3 Storage Lens and filter the dashboard by the `team` tag.
- B. Create one AWS Budget per team with a filter on the service name.
- C. Ask AWS Trusted Advisor to generate a cost report grouped by team.
- D. Activate `team` as a cost allocation tag in the Billing console and group costs by that tag in AWS Cost Explorer.

---

### Q23
**Task:** 4.2 · **Difficulty:** medium

A company wants to reduce the environmental impact of a fleet of x86 EC2 instances that run at 20% average CPU utilization. Which TWO actions align MOST closely with the design principles of the Well-Architected Sustainability pillar? (Choose two.)

- A. Keep the instances over-provisioned so that capacity is always available for unexpected peaks.
- B. Right-size and consolidate the workload onto fewer instances with EC2 Auto Scaling to raise utilization.
- C. Move the workload to AWS Graviton-based instance types that deliver better performance per watt.
- D. Replicate all data to three additional Regions to improve durability.
- E. Increase the retention of all logs and snapshots to the maximum allowed.

---

### Q24
**Task:** 1.1 · **Difficulty:** easy

The Well-Architected Sustainability pillar describes a shared responsibility model. Which responsibility belongs to the customer?

- A. Improving the energy efficiency of AWS data centers.
- B. Right-sizing workloads and removing idle resources to maximize utilization.
- C. Procuring renewable energy for AWS Regions.
- D. Designing more efficient server hardware such as AWS Graviton chips.

---

### Q25
**Task:** 2.2 · **Difficulty:** medium

A company has a documented multi-AZ failover runbook for its web application but has never exercised it. Leadership is worried the runbook will not work during a real outage. Which action BEST follows the Reliability pillar design principle of "test recovery procedures"?

- A. Add more EC2 instances to each Availability Zone so failover is never needed.
- B. Convert the runbook into a PDF and store it in an S3 bucket with versioning enabled.
- C. Schedule regular game days that simulate the loss of an Availability Zone in a production-like environment and verify recovery against the RTO.
- D. Enable AWS Trusted Advisor fault tolerance checks and close any findings.

---

### Q26
**Task:** 2.2 · **Difficulty:** medium

A media company serves video metadata from a single m5.4xlarge EC2 instance. When the instance fails, the service is unavailable until it is replaced. Which change BEST applies the Reliability pillar principle "scale horizontally to increase aggregate workload availability"?

- A. Replace the single instance with several smaller instances in an Auto Scaling group across multiple Availability Zones behind an Application Load Balancer.
- B. Upgrade the instance to m5.12xlarge so it can handle more load.
- C. Enable EC2 auto recovery on the existing instance.
- D. Take hourly EBS snapshots of the instance's volumes.

---

### Q27
**Task:** 2.2 · **Difficulty:** medium

A company deploys application changes once per quarter in a large release that changes hundreds of components at once. Several recent releases caused outages that were hard to roll back. Which Operational Excellence design principle should the company adopt to address this?

- A. Organize teams around business outcomes.
- B. Learn from all operational events and metrics.
- C. Use managed services.
- D. Make frequent, small, reversible changes.

---

### Q28
**Task:** 1.1 · **Difficulty:** medium

An auditor asks a company to prove who changed a security group and when, for every account in its AWS Organization, and wants alerts on high-risk changes. Which Security pillar design principle does this requirement represent, and which implementation fits it?

- A. Protect data in transit and at rest: enable default encryption on all S3 buckets.
- B. Maintain traceability: create an organization trail in AWS CloudTrail, record configuration changes with AWS Config, and alert with Amazon EventBridge.
- C. Apply security at all layers: add AWS WAF to every Application Load Balancer.
- D. Implement a strong identity foundation: replace IAM users with IAM Identity Center users.

---

### Q29
**Task:** 1.1 · **Difficulty:** medium

Support engineers at a company connect to the production database with a shared SQL account every week to run the same customer reports by hand. The security team wants to follow the Well-Architected principle of "keep people away from data." Which solution BEST meets this goal?

- A. Rotate the shared SQL account password every 30 days with AWS Secrets Manager.
- B. Require the support engineers to use MFA before connecting to the database.
- C. Automate the reports with a scheduled job that writes results to a dashboard the engineers can view, and remove their direct database access.
- D. Move the database to a private subnet and give the engineers a bastion host.

---

### Q30
**Task:** 2.2 · **Difficulty:** medium

After completing a review in the AWS Well-Architected Tool, a team wants a prioritized list of what to fix first, with links to guidance for each item. What does the Well-Architected Tool provide for this?

- A. An improvement plan that lists the high-risk and medium-risk issues identified by the review, with recommended actions.
- B. A Trusted Advisor Priority report created by the AWS account team.
- C. A list of AWS Config rules that are automatically deployed to the account.
- D. A Compute Optimizer export with right-sizing recommendations for every workload.

---

### Q31
**Task:** 4.2 · **Difficulty:** easy

A small company wants its architects to review three workloads against AWS best practices for all six pillars. Budget is tight. Which option is the MOST cost-effective way to perform a structured self-review?

- A. Purchase a third-party architecture assessment tool from AWS Marketplace.
- B. Upgrade to AWS Enterprise Support to obtain a Technical Account Manager for each review.
- C. Enable AWS Security Hub in every account and review the findings.
- D. Use the AWS Well-Architected Tool, which is available in the console at no additional charge.

---

### Q32
**Task:** 2.2 · **Difficulty:** easy

A solutions architect needs a vetted, AWS-built implementation that can be deployed with AWS CloudFormation, plus reference architecture diagrams for a common highly available web application pattern. Where should the architect look first?

- A. AWS Artifact
- B. The AWS Architecture Center and AWS Solutions Library
- C. AWS Service Catalog in the architect's own account
- D. AWS Trusted Advisor recommendations
