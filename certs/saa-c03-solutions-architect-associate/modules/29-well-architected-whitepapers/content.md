# Well-Architected Framework, Trusted Advisor & Whitepapers

SAA-C03, Module 29

## Exam relevance

The Well-Architected Framework is the reasoning model behind most SAA-C03 questions. Every
qualifier the exam uses maps to a pillar: "MOST secure" is Security, "highest availability" is
Reliability, "lowest latency" is Performance Efficiency, "MOST cost-effective" is Cost
Optimization, "LEAST operational overhead" is Operational Excellence. You will rarely be asked to
recite a pillar. You will often be asked to pick the option that applies one of its design
principles.

Task statements served here:

- **1.1 Design secure access to AWS resources**: shared responsibility model, least privilege,
  Security pillar design principles, Trusted Advisor security checks (root MFA, open ports).
- **2.2 Design highly available and/or fault-tolerant architectures**: DR strategies (backup and
  restore, pilot light, warm standby, multi-site active/active), RPO and RTO, service quotas in a
  standby Region, Reliability pillar design principles.
- **4.1 / 4.2 Design cost-optimized storage and compute**: Cost Optimization pillar principles,
  Trusted Advisor cost checks (idle and underutilized resources), cost allocation.

What the exam tends to test:

- Matching a scenario to the DR strategy with the lowest cost that still meets the RTO and RPO.
- Recognizing which Trusted Advisor checks exist and which support plan unlocks them.
- Picking the option that follows a design principle (automate, scale horizontally, use managed
  services, stop guessing capacity, keep people away from data).
- Knowing that the AWS Well-Architected Tool is a free self-service review in the console.

## Core concepts

### AWS Well-Architected Framework

A set of questions and best practices for evaluating cloud workloads. It is a constructive review,
not an audit. Six pillars: **Operational Excellence, Security, Reliability, Performance
Efficiency, Cost Optimization, Sustainability** (Sustainability was added in December 2021). The
pillars work together. You make trade-offs between them per workload (for example, a dev
environment may trade reliability for cost), but you should not ignore any of them.

**General design principles** (apply across all pillars):

| Principle | Meaning in practice |
|---|---|
| Stop guessing your capacity needs | Scale with demand (Auto Scaling, serverless) instead of buying for peak |
| Test systems at production scale | Create a full-size test environment on demand and delete it afterwards |
| Automate with architectural experimentation in mind | IaC (CloudFormation) makes environments cheap to recreate and compare |
| Consider evolutionary architectures | Design for change; decisions are not fixed for the life of the system |
| Drive architectures using data | Use metrics to make architecture choices, not guesses |
| Improve through game days | Rehearse events (flash sale, AZ loss) to test architecture and processes |

### The six pillars and their design principles

**1. Operational Excellence**: run and monitor systems, and continually improve processes.

- Organize teams around business outcomes
- Implement observability for actionable insights (CloudWatch, X-Ray)
- Safely automate where possible (operations as code: CloudFormation, Systems Manager)
- Make frequent, small, reversible changes
- Refine operations procedures frequently
- Anticipate failure (pre-mortems, game days)
- Learn from all operational events and metrics
- Use managed services

**2. Security**: protect data, systems and assets.

- Implement a strong identity foundation (least privilege, separation of duties, central identity,
  no long-term static credentials)
- Maintain traceability (CloudTrail, Config, CloudWatch Logs, alerting)
- Apply security at all layers (edge, VPC, subnet, load balancer, instance, OS, application, code)
- Automate security best practices
- Protect data in transit and at rest (KMS, TLS via ACM)
- Keep people away from data (reduce direct access and manual processing)
- Prepare for security events (incident response runbooks, simulations)

**3. Reliability**: perform the intended function correctly and consistently, and recover from
failure.

- Automatically recover from failure (monitor KPIs, trigger automation)
- Test recovery procedures
- Scale horizontally to increase aggregate workload availability (many small resources instead of
  one large one, so one failure has less impact)
- Stop guessing capacity
- Manage change through automation

**4. Performance Efficiency**: use computing resources efficiently as demand and technology change.

- Democratize advanced technologies (consume managed services instead of building expertise)
- Go global in minutes (multi-Region, CloudFront)
- Use serverless architectures
- Experiment more often
- Consider mechanical sympathy (use the technology that best fits the access pattern)

**5. Cost Optimization**: deliver business value at the lowest price point.

- Implement Cloud Financial Management
- Adopt a consumption model (pay for what you use; stop dev/test outside working hours)
- Measure overall efficiency (business output per cost)
- Stop spending money on undifferentiated heavy lifting (managed services instead of racking
  servers or running self-managed databases)
- Analyze and attribute expenditure (cost allocation tags, Cost Explorer, CUR)

**6. Sustainability**: minimize the environmental impact of running workloads.

- Understand your impact
- Establish sustainability goals
- Maximize utilization (one host at 60% is more efficient than two at 30%)
- Anticipate and adopt new, more efficient hardware and software (for example, Graviton)
- Use managed services (shared infrastructure runs at higher utilization)
- Reduce the downstream impact of your cloud workloads

Sustainability has its own **shared responsibility model**: AWS is responsible for sustainability
*of* the cloud (efficient data centers, renewable energy, hardware). Customers are responsible for
sustainability *in* the cloud (right-sizing, utilization, data lifecycle, efficient code).

### AWS shared responsibility model (security)

- AWS: security **of** the cloud: physical facilities, hardware, network, hypervisor, and the
  infrastructure of managed services.
- Customer: security **in** the cloud: IAM, data, encryption choices, security groups and NACLs,
  guest OS patching on EC2, application code.
- The split shifts with the service type: on EC2 you patch the guest OS; on RDS AWS patches the
  database engine and OS (in your maintenance window); on Lambda and S3 you only manage code,
  data and access.

### AWS Well-Architected Tool

- Free service in the console (you pay only for the AWS resources you run). Self-service review of
  a **workload** against the Framework.
- Flow: define a workload, pick **lenses**, answer the questions per pillar, get **high-risk issues
  (HRIs)** and **medium-risk issues (MRIs)**, then follow the generated **improvement plan** with
  links to docs and videos.
- **Lenses**: the Well-Architected Framework lens is applied by default. The **Lens Catalog** adds
  AWS-published lenses (for example Serverless, SaaS, Machine Learning, Generative AI). **Custom
  lenses** let you write your own questions, best practices and risk rules (for example, internal
  standards) and share them with other accounts.
- **Milestones**: a point-in-time snapshot of a workload review (for example, before a launch) to
  compare progress later.
- **Sharing**: share workloads and custom lenses with other AWS accounts, IAM users, or the whole
  organization. **Review templates** and **profiles** (business context that prioritizes questions)
  standardize reviews.
- Integrates with Trusted Advisor (resource checks in the review) and exposes an API to export
  results.

### AWS Trusted Advisor

Inspects your account (no agent to install) and recommends improvements in six categories:

| Category | Example checks |
|---|---|
| Cost optimization | Low utilization EC2 instances, idle load balancers, underutilized EBS volumes, unassociated Elastic IP addresses, idle RDS DB instances, Savings Plans / RI recommendations |
| Performance | High-utilization EC2 instances, CloudFront configuration, EBS throughput |
| Security | Security groups with specific ports unrestricted (0.0.0.0/0), MFA on root account, S3 bucket permissions (open access), IAM use, public EBS / RDS snapshots, exposed access keys |
| Fault tolerance | EBS snapshots age, RDS Multi-AZ, load balancer AZ spread, Auto Scaling group health, Route 53 failover |
| Service limits | Usage approaching 80% of a service quota (VPCs, EIPs, On-Demand instance vCPUs, and more) |
| Operational excellence | CloudTrail / logging configuration, ELB access logging and similar operational checks |

Access by support plan (as of December 2026):

| Plan | Trusted Advisor |
|---|---|
| Basic (and legacy Developer) | All **Service Limits** checks plus a selected set of **Security** and **Fault Tolerance** checks; security checks must be refreshed manually |
| Business Support+, Enterprise Support, Unified Operations (and legacy Business) | All checks (500+), Trusted Advisor API and AWS Support API, EventBridge monitoring, organizational view, Trusted Advisor Priority (Enterprise) |

Other features: weekly email notifications; **organizational view** aggregates checks across an
AWS Organization; checks powered by AWS Config, Security Hub CSPM controls and Compute Optimizer
surface in Trusted Advisor; results can trigger EventBridge rules for automated remediation.

### Disaster Recovery of Workloads on AWS (whitepaper)

- **RPO (recovery point objective)**: maximum acceptable data loss measured in time since the last
  recovery point. Driven by backup and replication frequency.
- **RTO (recovery time objective)**: maximum acceptable delay between interruption and service
  restoration. Driven by how much is already running in the recovery site.
- Lower RPO and RTO cost more. Pick the cheapest strategy that still meets both numbers.

| Strategy | What runs in the DR Region | Typical RPO / RTO | Cost |
|---|---|---|---|
| Backup and restore | Nothing; only backups (AWS Backup cross-Region copies, S3 CRR, snapshots, AMIs) | Hours / 24 hours or less | Lowest |
| Pilot light | Core data live and replicated (DB replica, S3 replication); app servers switched off or not deployed; IaC ready | Minutes / tens of minutes | Low |
| Warm standby | Full, scaled-down but functional copy that can take traffic immediately; scale out on failover | Seconds to minutes / minutes | Medium |
| Multi-site active/active | Full production in two or more Regions, serving traffic at the same time | Near zero / near zero | Highest |

Key distinctions:

- Pilot light **cannot serve requests** until you deploy or start the app tier. Warm standby
  **can** serve (at reduced capacity) straight away.
- Backup and restore needs a full redeploy from IaC and restore from backup at failover time.
- All strategies need detection, failover routing (Route 53 health checks, failover routing, or
  Application Recovery Controller), and **service quotas raised in the DR Region in advance** so
  the standby can scale.
- Multi-site needs multi-Region data: DynamoDB global tables, Aurora Global Database (secondary
  Regions read-only, managed failover), S3 Cross-Region Replication.
- Test DR regularly (game days). An untested plan does not count.

### Reference architectures and AWS Solutions Library

- **AWS Architecture Center**: reference architecture diagrams, Well-Architected guidance,
  whitepapers and prescriptive guidance.
- **AWS Solutions Library**: vetted, AWS-built implementations deployable with CloudFormation (for
  example, Instance Scheduler on AWS).

## Decision tables

### Scenario to DR strategy

| Scenario says | Pick |
|---|---|
| RTO of a day, RPO of hours, lowest cost, non-critical | Backup and restore |
| Database must stay current in DR; app servers can be started at failover; tens of minutes RTO | Pilot light |
| Must take some production traffic immediately; RTO a few minutes; cost matters | Warm standby |
| Zero downtime, near-zero data loss, users served from several Regions | Multi-site active/active |
| "Lowest cost that meets RTO of 4 hours" | Usually backup and restore (if restore + redeploy fits) or pilot light |

### Scenario to pillar or principle

| Scenario says | Pillar / principle |
|---|---|
| Buy servers sized for peak "just in case" | Stop guessing capacity: Auto Scaling |
| Large quarterly releases keep breaking production | Operational Excellence: frequent, small, reversible changes |
| Operators query production DB by hand | Security: keep people away from data |
| Need to know who changed what | Security: maintain traceability (CloudTrail, Config) |
| Replace one big instance with many small instances behind ELB | Reliability: scale horizontally |
| Self-managed DB on EC2 needs patching and backups | Cost / Ops: stop undifferentiated heavy lifting, use managed services (RDS) |
| Dev environment runs 24/7, used 50 hours a week | Cost: adopt a consumption model (schedule stop/start) |
| Finance needs cost per team | Cost: analyze and attribute expenditure (cost allocation tags) |
| Use the latest more efficient instance generation / Graviton | Sustainability (and Performance Efficiency) |
| Rehearse a Black Friday load event | General principle: improve through game days |

### Trusted Advisor vs look-alikes

| Need | Service |
|---|---|
| Best-practice checks across cost, security, fault tolerance, limits, no setup | Trusted Advisor |
| Structured self-review of a workload's design with improvement plan | Well-Architected Tool |
| ML-based right-sizing recommendations with utilization history | Compute Optimizer |
| Continuous resource configuration compliance with custom rules | AWS Config |
| Aggregated security findings and security standards scores | Security Hub (CSPM) |
| View and raise quotas, CloudWatch alarms on quota usage | Service Quotas |

## Architecture patterns

### Pilot light vs warm standby

```
Pilot light                                  Warm standby
Primary Region      DR Region                Primary Region      DR Region
[ALB]               (ALB defined in IaC)     [ALB]               [ALB]
[ASG: 10 x EC2]     [ASG: 0 instances]       [ASG: 10 x EC2]     [ASG: 2 x EC2]  <- can serve now
[Aurora writer] --> [Aurora replica]         [Aurora writer] --> [Aurora replica]
Failover: deploy/scale app tier,             Failover: scale ASG out, promote
promote replica, switch DNS                  replica, switch DNS
```

### Automated Trusted Advisor remediation

```
Trusted Advisor check status change --> EventBridge rule --> Lambda / SSM Automation
   (e.g. security group open to 0.0.0.0/0 on port 22)        (revoke rule, notify via SNS)
```
Requires a plan with full Trusted Advisor access (a Business-tier plan or higher: Business/Enterprise historically, Business Support+/Enterprise/Unified Operations now).

### Well-Architected review cycle

```
Define workload -> apply lenses -> answer questions -> HRIs/MRIs -> improvement plan
       ^                                                                  |
       +----------------- save milestone, re-review after changes <-------+
```

## Recent changes

Exam lag: the exam guide (v1.1) is dated 29 Oct 2026 and items are written months earlier. None
of the questions in this module depends on the changes below. Support plans are phrased as
"Business-tier or higher", and the design principles tested are the long-standing ones.

- **Support plans (Dec 2025)**: Business Support+ launched on Dec 2, 2025. On the same date,
  Developer and Business Support closed to new subscriptions.

- **Support plans (2025-2026)**: AWS now offers Basic, Business Support+, Enterprise Support and
  Unified Operations. Developer Support, Business Support and Enterprise On-Ramp are discontinued on
  January 1, 2027 (outside GovCloud). The slides say the full set of Trusted Advisor checks and
  programmatic access need Business or Enterprise Support; today that means Business Support+,
  Enterprise Support or Unified Operations. Basic still gets all Service Limits checks and selected
  Security and Fault Tolerance checks.
- **Trusted Advisor** has a dedicated Trusted Advisor API (alongside the AWS Support API), shows
  checks from AWS Config, Security Hub CSPM and Compute Optimizer, and has an organizational view.
  The check count is now 500+.
- **AWS Security Hub** was relaunched in December 2025; the previous product is now called **AWS
  Security Hub CSPM**.
- **Well-Architected Framework, November 2026 update**: the six pillar whitepapers were
  consolidated into one document, organized into **Cloud Foundations** (organization-level
  decisions) and **Cloud Workloads** (the six pillars, grouped into capabilities). The six pillars
  are unchanged. The sustainability design principles were refreshed (adding "align computational
  approach to problem complexity" and "minimize the footprint of data and its processing"). The
  classic design principles above remain what the exam expects.
- **Well-Architected optimization** (December 2026): an AI-powered companion to the
  Well-Architected Tool that analyzes deployed resources and IaC and suggests remediations. The
  Tool remains the manual, guided review with HRIs, MRIs and milestones.
- **Lens Catalog** expanded in 2025 with Responsible AI, updated Machine Learning and Generative AI
  lenses.

## Exam traps

- **Trusted Advisor is not the Well-Architected Tool.** Trusted Advisor scans resources
  automatically. The WA Tool is a questionnaire about how you design and operate a workload.
- **Pilot light vs warm standby**: if the DR site must serve traffic the moment failover happens,
  pilot light is not enough. If cost is the qualifier and some minutes to start servers is fine,
  warm standby is overkill.
- **Backup and restore is not "no DR"**: it is a valid strategy when RTO/RPO are in hours.
- **Quotas are per Region**. A standby Region does not inherit quota increases from the primary.
- **Trusted Advisor on Basic** is not "nothing". It includes service limits and core security
  checks (root MFA, open security groups, S3 bucket permissions, public snapshots).
- **Shared responsibility**: guest OS patching on EC2 is the customer's job; on RDS it is AWS's.
- **"Stop guessing capacity"** appears in both the general principles and Reliability; the answer is
  elasticity, not buying bigger instances or Reserved Instances for peak.
- **The WA Tool is free.** An answer that pays a consultant or a Marketplace tool to do a
  self-review is rarely the most cost-effective choice.
- Multi-site active/active is the only strategy where RTO is close to zero, and it costs the most.

## Key takeaways

- Six pillars: Operational Excellence, Security, Reliability, Performance Efficiency, Cost
  Optimization, Sustainability.
- General principles: stop guessing capacity, test at production scale, automate, evolutionary
  architectures, data-driven, game days.
- Security principles: strong identity, traceability, all layers, automate, protect data, keep
  people away from data, prepare for events.
- Reliability principles: auto-recover, test recovery, scale horizontally, stop guessing capacity,
  automate change.
- Cost principles: CFM, consumption model, measure efficiency, stop undifferentiated heavy lifting,
  analyze and attribute spend.
- Sustainability: maximize utilization, adopt efficient hardware (Graviton), use managed services;
  AWS owns sustainability of the cloud, you own it in the cloud.
- WA Tool: free, workloads, lenses (catalog and custom), HRIs/MRIs, improvement plan, milestones,
  sharing.
- Trusted Advisor categories: cost, performance, security, fault tolerance, service limits,
  operational excellence.
- Basic plan: all Service Limits checks plus selected Security and Fault Tolerance checks.
- Business-tier or higher (Business/Enterprise, now Business Support+/Enterprise/Unified Operations): all checks, API, EventBridge, org view.
- RPO = data loss window; RTO = downtime window.
- DR cost order: backup and restore < pilot light < warm standby < multi-site active/active.
- Pilot light: data live, compute off. Warm standby: everything on, scaled down.
- Raise service quotas in the DR Region before you need them.
- Test DR with game days; untested DR is a risk.

## Further reading

- https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html
- https://docs.aws.amazon.com/wellarchitected/2025-02-25/framework/general-design-principles.html
- https://docs.aws.amazon.com/wellarchitected/latest/userguide/getting-started.html
- https://docs.aws.amazon.com/wellarchitected/latest/userguide/lenses-custom.html
- https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html
- https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor-check-reference.html
- https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html
- https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html
- https://docs.aws.amazon.com/wellarchitected/latest/sustainability-pillar/the-shared-responsibility-model.html
- https://aws.amazon.com/compliance/shared-responsibility-model/
- https://aws.amazon.com/architecture/
