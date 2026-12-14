# Answers: Well-Architected Framework, Trusted Advisor & Whitepapers

SAA-C03 · Module 29 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** The Reliability pillar covers a workload's ability to perform its intended function correctly and consistently, and to recover from failure. Its design principles include automatic recovery, testing recovery procedures and scaling horizontally.

**Why not the others:**
- A: Performance Efficiency is about using resources efficiently to meet demand (instance selection, serverless, going global), not correctness and recovery.
- B: Operational Excellence focuses on running and monitoring systems and improving processes. It supports reliability but is not the pillar that defines it.
- D: Sustainability is about reducing environmental impact through utilization and efficient resources.

**Ref:** https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html

---

### Q2
**Answer:** B

**Why B:** "Stop guessing your capacity needs" means letting capacity follow demand instead of provisioning for a forecast peak. An Auto Scaling group with target tracking adds instances for the holiday peak and removes them the rest of the year, which also cuts cost.

**Why not the others:**
- A: Reserved Instances lower the rate for the same over-provisioned fleet. They lock in the guess rather than removing it.
- C: Fewer, larger instances still provide fixed capacity sized for peak, and they reduce availability.
- D: A game day is useful for testing, but manual resizing after a measurement is still a fixed capacity guess.

**Ref:** https://docs.aws.amazon.com/wellarchitected/2025-02-25/framework/general-design-principles.html

---

### Q3
**Answer:** B, E

**Why B, E:** The Security pillar design principles are: implement a strong identity foundation, maintain traceability, apply security at all layers, automate security best practices, protect data in transit and at rest, keep people away from data, and prepare for security events.

**Why not the others:**
- A: "Scale horizontally to increase aggregate workload availability" is a Reliability principle.
- C: "Go global in minutes" is a Performance Efficiency principle.
- D: "Adopt a consumption model" is a Cost Optimization principle.

**Ref:** https://docs.aws.amazon.com/wellarchitected/2025-02-25/framework/sec-design.html

---

### Q4
**Answer:** A

**Why A:** A milestone records the state of a workload review at a point in time. You can later compare the current review with the milestone to see how risks changed, which is exactly the before-and-after view the team wants.

**Why not the others:**
- B: A duplicate workload loses the link between reviews and makes comparison manual. Milestones exist for this purpose.
- C: A lens adds more questions (for example, the Serverless lens). It does not snapshot the review.
- D: Trusted Advisor checks resources, not answers to Well-Architected questions, so its report does not capture the review state.

**Ref:** https://docs.aws.amazon.com/wellarchitected/latest/userguide/milestones.html

---

### Q5
**Answer:** D

**Why D:** Custom lenses let an organization define its own pillars, questions, best practices and risk rules, and share them with other accounts or the organization. Teams then get the same review experience, risk ratings and improvement plans as the standard Framework lens, with no infrastructure to manage.

**Why not the others:**
- A: Config rules evaluate resource configuration, not design practices, and exporting to spreadsheets adds manual work and gives no improvement plan.
- B: Service Catalog controls which products teams can launch. It does not provide a self-assessment questionnaire.
- C: Security Hub CSPM standards contain AWS-defined automated controls. You cannot turn them into an internal question-based review.

**Ref:** https://docs.aws.amazon.com/wellarchitected/latest/userguide/lenses-custom.html

---

### Q6
**Answer:** C

**Why C:** With the Basic Support plan, Trusted Advisor gives access to all checks in the Service Limits category and a selected set of checks in the Security and Fault Tolerance categories. Security checks must be refreshed manually on this plan.

**Why not the others:**
- A: The full set of checks, with automatic refresh, requires a Business-tier or higher plan: Business Support or Enterprise Support at the time the exam guide was written, and Business Support+, Enterprise Support or Unified Operations today.
- B: Cost optimization checks are not part of the Basic set.
- D: Trusted Advisor is not unavailable on Basic; a core subset of checks is included.

**Ref:** https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html

---

### Q7
**Answer:** A

**Why A:** All cost optimization checks, programmatic access (the AWS Support API, and more recently the dedicated Trusted Advisor API), and monitoring check status with Amazon EventBridge require a Business-tier or higher plan. Historically that was Business or Enterprise Support; since December 2025 the plans are Business Support+, Enterprise Support and Unified Operations, with legacy Business Support discontinued on January 1, 2027. An EventBridge rule can invoke Lambda or Systems Manager Automation to revoke the rule.

**Why not the others:**
- B: The AWS Support API for Trusted Advisor is not available on the Basic plan, and Basic does not include cost optimization checks.
- C: Compute Optimizer provides its own right-sizing recommendations. It does not expose Trusted Advisor checks.
- D: The organizational view also requires a higher support plan and does not add API access or the missing checks.

**Ref:** https://docs.aws.amazon.com/awssupport/latest/user/cloudwatch-events-ta.html

---

### Q8
**Answer:** D

**Why D:** Trusted Advisor's security checks include MFA on Root Account, Security Groups - Specific Ports Unrestricted, and Amazon S3 Bucket Permissions. It inspects account configuration through APIs with nothing to install.

**Why not the others:**
- A: Inspector scans EC2 instances, container images and Lambda functions for software vulnerabilities and network reachability. It does not check root MFA.
- B: Macie discovers sensitive data in S3. It does not check root MFA or security groups.
- C: GuardDuty detects threats from logs (CloudTrail, VPC Flow Logs, DNS). It is not a best-practice configuration checklist.

**Ref:** https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor-check-reference.html

---

### Q9
**Answer:** A, C

**Why A, C:** Idle Load Balancers and Unassociated Elastic IP Addresses are cost optimization checks. Both flag resources that are billed while delivering no value.

**Why not the others:**
- B: This is a security check about open ports, not cost.
- D: This is a security check for the root user.
- E: The EBS snapshots check is a fault tolerance check about backup age. It looks for missing or old backups, not waste.

**Ref:** https://docs.aws.amazon.com/awssupport/latest/user/cost-optimization-checks.html

---

### Q10
**Answer:** B

**Why B:** Service quotas are per Region. The DR strategies in the AWS whitepaper call out that the recovery Region needs quotas high enough to scale to full production. Check them with Service Quotas and the Trusted Advisor Service Limits checks, and request increases ahead of time.

**Why not the others:**
- A: Auto Scaling cannot raise account quotas. Launches fail when the quota is reached.
- C: Most EC2 quotas, including On-Demand vCPU limits, are Regional.
- D: Compute Optimizer gives right-sizing recommendations. Shrinking instances does not deliver full production capacity during a failover.

**Ref:** https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html

---

### Q11
**Answer:** A

**Why A:** RPO is the maximum acceptable amount of time since the last data recovery point, which is how much data the business can lose. "Lose at most 15 minutes of transactions" is an RPO of 15 minutes.

**Why not the others:**
- B: RTO is the maximum acceptable downtime before service is restored, not the amount of data lost.
- C: MTBF measures how often failures occur, not how much data is lost.
- D: An SLA uptime percentage is an availability commitment, not a data loss objective.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/business-continuity-plan-bcp.html

---

### Q12
**Answer:** D

**Why D:** Backup and restore is the cheapest strategy and fits RTO and RPO measured in hours. Copying AWS Backup recovery points to a second Region and rebuilding infrastructure from CloudFormation can restore service within 24 hours with at most 12 hours of data loss.

**Why not the others:**
- A: Warm standby keeps compute running all the time, which costs more than the objectives require.
- B: Active/active doubles the production footprint. It is the most expensive option.
- C: Pilot light keeps a live database replica running continuously, which costs more than needed for a 24-hour RTO.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q13
**Answer:** B

**Why B:** Pilot light keeps core data live and replicated in the DR Region (meeting the sub-minute RPO), while application servers are off or not deployed until failover. Starting or deploying them gives an RTO in the tens of minutes.

**Why not the others:**
- A: Backup and restore relies on periodic backups, so an RPO under 1 minute is not realistic, and restore takes hours.
- C: Warm standby keeps application servers running, which the company wants to avoid.
- D: Active/active runs full compute in both Regions and costs far more than needed.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q14
**Answer:** C

**Why C:** Warm standby is a scaled-down but fully functional copy of production that is always running and can take traffic right away. On failover it scales out to full capacity.

**Why not the others:**
- A: In pilot light the application tier is not running, so the DR site cannot serve requests until servers are started.
- B: Backup and restore keeps no running infrastructure in the DR Region.
- D: Active/active serves production traffic from both sites at full capacity at all times.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q15
**Answer:** A

**Why A:** Multi-site active/active serves traffic from several Regions at once, giving near-zero RTO. DynamoDB global tables replicate writes across Regions (near-zero RPO), and Route 53 latency-based routing with health checks sends users to the nearest healthy Region.

**Why not the others:**
- B: Nightly backups give an RPO of up to 24 hours and a long restore time.
- C: This is pilot light. Users are not served from the nearest Region, and starting servers causes downtime.
- D: Multiple AZs protect against an AZ failure, not a Regional failure. CloudFront caching does not serve dynamic trading requests if the origin Region fails.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q16
**Answer:** D

**Why D:** Warm standby already has a minimal fleet running behind a load balancer, so it can accept logins the moment DNS is switched, then scale out. It is the cheapest strategy that can serve traffic immediately.

**Why not the others:**
- A: Pilot light with zero instances cannot accept any logins until instances launch and pass health checks.
- B: Backup and restore must rebuild the stack and restore data first, which takes hours.
- C: Active/active meets the requirement but costs much more than a scaled-down standby, so it fails the LOWEST cost qualifier.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q17
**Answer:** C, D

**Why C, D:** An AWS Backup plan with a cross-Region copy rule places EC2 and EBS recovery points in a vault in the second Region. S3 Cross-Region Replication keeps a copy of the documents in a bucket in the second Region. Together they make all data restorable if the primary Region fails.

**Why not the others:**
- A: EBS Multi-Attach lets several instances in the same AZ attach one io1/io2 volume. It does not work across Regions.
- B: EBS has no cross-Region read replicas. You copy snapshots instead.
- E: Transfer Acceleration speeds up uploads over long distances. It does not create a copy in another Region.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/cross-region-backup.html

---

### Q18
**Answer:** C

**Why C:** Cost rises as more infrastructure runs in the recovery Region: backup and restore (only backups), pilot light (data tier live), warm standby (full stack scaled down), multi-site active/active (full stack at full size).

**Why not the others:**
- A: Pilot light costs more than backup and restore, because it keeps a live data tier running.
- B: Warm standby runs more resources than pilot light, so it cannot be cheaper.
- D: Backup and restore is the cheapest option, not the third most expensive.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q19
**Answer:** A, D

**Why A, D:** To fail over a pilot light environment, promote the cross-Region read replica so it accepts writes, and launch the application tier by increasing the Auto Scaling group's desired capacity. Then switch DNS to the DR Region.

**Why not the others:**
- B: Restoring from a snapshot loses the data the replica already has and takes longer. The replica is the reason for using pilot light.
- C: The primary Region has failed, so changing the primary instance there does nothing for recovery.
- E: In pilot light the app tier is not running, so the DR Region is not serving traffic yet.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q20
**Answer:** B

**Why B:** EC2 is infrastructure as a service. AWS secures the hardware, network and hypervisor, and the customer is responsible for the guest operating system, including updates and security patches (often automated with Systems Manager Patch Manager).

**Why not the others:**
- A: EC2 is not managed at the OS level. AWS patches the OS for managed services such as RDS, not for EC2 instances.
- C: The responsibility does not change with the operating system. The customer patches both Linux and Windows guests.
- D: A Marketplace seller provides the AMI, but the customer running the instance owns its patching.

**Ref:** https://aws.amazon.com/compliance/shared-responsibility-model/

---

### Q21
**Answer:** A

**Why A:** Paying only for the hours you use is the consumption model. Instance Scheduler on AWS uses tags and schedules to stop and start EC2 and RDS instances automatically, which removes most of the running hours with no daily manual work.

**Why not the others:**
- B: A Savings Plan commits to paying for usage around the clock, which locks in the waste instead of removing it.
- C: Manual stops are error-prone and add ongoing effort, which fails the LEAST effort qualifier.
- D: Larger instances do not reduce the idle hours that cause the waste.

**Ref:** https://docs.aws.amazon.com/solutions/latest/instance-scheduler-on-aws/solution-overview.html

---

### Q22
**Answer:** D

**Why D:** User-defined tags only appear in billing data once they are activated as cost allocation tags. After activation, Cost Explorer can group S3 and EBS costs by the `team` tag, attributing spend to each owner.

**Why not the others:**
- A: S3 Storage Lens reports storage usage and activity metrics, not costs per tag, and it does not cover EBS.
- B: Budgets filtered only by service name cannot split costs by team, and budgets alert on thresholds rather than attributing spend.
- C: Trusted Advisor gives optimization recommendations. It does not produce cost reports grouped by tag.

**Ref:** https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html

---

### Q23
**Answer:** B, C

**Why B, C:** "Maximize utilization" means right-sizing and consolidating so fewer hosts run at higher utilization. "Anticipate and adopt new, more efficient hardware and software offerings" points to Graviton instances, which offer better performance per watt.

**Why not the others:**
- A: Over-provisioning keeps utilization low, which is the opposite of the pillar's guidance.
- D: Extra replicas increase the storage, network and energy footprint. Add them only when durability requirements demand it.
- E: Keeping data longer than needed increases the storage footprint. The pillar recommends lifecycle policies that remove unneeded data.

**Ref:** https://docs.aws.amazon.com/wellarchitected/latest/framework/sus-design-principles.html

---

### Q24
**Answer:** B

**Why B:** AWS is responsible for sustainability of the cloud, and customers are responsible for sustainability in the cloud. In the cloud means workload choices such as right-sizing, removing idle resources, and data lifecycle.

**Why not the others:**
- A: Data center efficiency is AWS's responsibility.
- C: Renewable energy procurement for AWS infrastructure is AWS's responsibility.
- D: AWS designs its hardware, including Graviton. The customer's part is choosing to use it.

**Ref:** https://docs.aws.amazon.com/wellarchitected/latest/sustainability-pillar/the-shared-responsibility-model.html

---

### Q25
**Answer:** C

**Why C:** "Test recovery procedures" means actually exercising failure scenarios to validate that recovery works and meets the RTO. Regular game days that simulate an AZ loss expose gaps in the runbook before a real event.

**Why not the others:**
- A: More capacity does not prove that failover works, and an AZ failure can still happen.
- B: Storing the runbook safely does not test it.
- D: Trusted Advisor fault tolerance checks find configuration gaps, but they do not validate the recovery procedure.

**Ref:** https://docs.aws.amazon.com/wellarchitected/2025-02-25/framework/rel-dp.html

---

### Q26
**Answer:** A

**Why A:** Replacing one large resource with several smaller ones spread across AZs behind a load balancer means one failure removes only part of the capacity. Auto Scaling replaces failed instances automatically.

**Why not the others:**
- B: A bigger instance is vertical scaling and remains a single point of failure.
- C: Auto recovery helps with some hardware failures but still leaves one instance and downtime during recovery.
- D: Snapshots protect data but do not keep the service available.

**Ref:** https://docs.aws.amazon.com/wellarchitected/2025-02-25/framework/rel-dp.html

---

### Q27
**Answer:** D

**Why D:** Frequent, small, reversible changes reduce the blast radius of each deployment and make rollback simple. That directly addresses large quarterly releases that are hard to roll back.

**Why not the others:**
- A: Organizing teams around business outcomes is about ownership and structure. It does not change release size.
- B: Learning from events is valuable after outages, but it does not by itself prevent risky big-bang releases.
- C: Managed services reduce operational burden but do not change how application changes are released.

**Ref:** https://docs.aws.amazon.com/wellarchitected/2025-02-25/framework/oe-design-principles.html

---

### Q28
**Answer:** B

**Why B:** "Maintain traceability" means monitoring, alerting on and auditing actions and changes in real time. An organization trail records API calls such as AuthorizeSecurityGroupIngress across all accounts, Config records configuration history, and EventBridge alerts on high-risk changes.

**Why not the others:**
- A: Encryption protects data but does not record who changed a security group.
- C: AWS WAF filters web requests. It provides no audit trail of configuration changes.
- D: Centralized identity is good practice, but it does not by itself record or alert on changes.

**Ref:** https://docs.aws.amazon.com/wellarchitected/2025-02-25/framework/sec-design.html

---

### Q29
**Answer:** C

**Why C:** "Keep people away from data" means using tools and automation to reduce or eliminate direct access to and manual processing of data. A scheduled report written to a dashboard removes the need for engineers to query production at all.

**Why not the others:**
- A: Rotating the password protects the credential, but people still access the data directly.
- B: MFA strengthens authentication but keeps the same direct human access.
- D: A bastion host still gives people direct access to the database.

**Ref:** https://docs.aws.amazon.com/wellarchitected/2025-02-25/framework/sec-design.html

---

### Q30
**Answer:** A

**Why A:** The Well-Architected Tool generates an improvement plan from the review. It lists high-risk issues (HRIs) and medium-risk issues (MRIs) in priority order with recommended improvement items and links to guidance.

**Why not the others:**
- B: Trusted Advisor Priority is an Enterprise Support feature that surfaces account-team-curated recommendations. It is not the output of a Well-Architected review.
- C: The Well-Architected Tool does not deploy AWS Config rules.
- D: Compute Optimizer recommendations cover resource sizing only, not the review findings.

**Ref:** https://docs.aws.amazon.com/wellarchitected/latest/userguide/workloads.html

---

### Q31
**Answer:** D

**Why D:** The AWS Well-Architected Tool is available in the console at no additional charge. It guides architects through the six pillars and produces risks and improvement plans for each workload.

**Why not the others:**
- A: A paid Marketplace tool adds cost for something AWS provides for free.
- B: Enterprise Support has a minimum monthly fee far above the cost of a free self-review.
- C: Security Hub covers only security posture checks and has usage charges. It does not review all six pillars.

**Ref:** https://docs.aws.amazon.com/wellarchitected/latest/userguide/getting-started.html

---

### Q32
**Answer:** B

**Why B:** The AWS Architecture Center publishes reference architecture diagrams and best-practice guidance. The AWS Solutions Library provides vetted, AWS-built solutions that deploy with CloudFormation.

**Why not the others:**
- A: AWS Artifact provides compliance reports and agreements, not architectures.
- C: Service Catalog distributes products an administrator has already approved in the account. It is not a source of AWS reference designs.
- D: Trusted Advisor checks existing resources. It does not provide deployable reference architectures.

**Ref:** https://aws.amazon.com/architecture/
