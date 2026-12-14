# Disaster Recovery & Migrations

SAA-C03 · Module 26 · facts checked against AWS docs and What's New, December 2026

## Exam relevance

- **Task 2.2 Design highly available and/or fault-tolerant architectures**: DR strategies, RPO and
  RTO, multi-Region designs, AWS Elastic Disaster Recovery, AWS Backup across Regions and accounts.
- **Task 4.1 / 4.3 Cost-optimized storage and database solutions**: choosing the cheapest DR strategy
  that still meets RPO/RTO, backup tiering to cold storage, database migration paths (DMS, snapshot
  restore, Aurora read replica).
- **Task 1.3 Data security controls**: immutable backups (Backup Vault Lock, logically air-gapped
  vaults), encrypted and cross-account backup copies.

What the exam tends to test:

- Matching a scenario's RPO/RTO and budget to backup and restore, pilot light, warm standby, or
  multi-site active/active.
- "Which service" for migration: DMS (databases, CDC), SCT / DMS Schema Conversion (heterogeneous
  schema), MGN (rehost servers), DRS (DR for servers), Application Discovery Service (inventory and
  dependencies), AWS Backup (central backup), VMware Cloud on AWS.
- Migration path for MySQL/PostgreSQL to Aurora with minimal downtime.
- How long a big data transfer will take over the network, and which offline/online method to use.

## Core concepts

### RPO and RTO

- **RPO (Recovery Point Objective)**: how much data you can lose, measured as time between the last
  good copy and the disaster. Driven by backup/replication frequency.
- **RTO (Recovery Time Objective)**: how long the application can be down, from disaster to recovery.
- Lower RPO and RTO cost more. The exam asks for the cheapest strategy that meets both numbers.

```
  data loss (RPO)            downtime (RTO)
<-----------------| DISASTER |----------------->
 last backup/replica          service restored
```

### DR strategies (cheapest to most expensive)

| Strategy | What runs in the DR Region | Typical RPO | Typical RTO | Cost |
|---|---|---|---|---|
| **Backup and restore** | Only backups (snapshots, AWS Backup copies, S3 replication). Infrastructure is recreated from IaC after a disaster. | Hours (last backup) | Hours to a day | Lowest |
| **Pilot light** | Core data is live and replicated (DB replica, S3 replication); app servers are off or not provisioned (AMIs ready). | Seconds to minutes | Tens of minutes | Low |
| **Warm standby** | A complete but scaled-down copy of production is always running and can take traffic; scale up on failover. | Seconds | Minutes | Medium |
| **Multi-site / hot site (active-active)** | Full production capacity in two or more Regions serving traffic. | Near zero | Near zero (seconds) | Highest |

- Pilot light vs warm standby: in pilot light the app tier is **not running**; in warm standby it
  **is running** (small) and could serve traffic right away.
- "All AWS multi-Region" designs use Aurora Global Database (typical replication lag under 1 second,
  cross-Region failover in about a minute), DynamoDB global tables, S3 Cross-Region Replication, and
  Route 53 health checks with failover, latency or weighted routing.
- The on-premises to AWS versions use the same patterns: AWS as the DR site for an on-premises data
  center (Storage Gateway, DRS, DMS replication, Direct Connect / VPN).

### DR tips

- **Backup**: EBS snapshots, RDS automated backups and snapshots copied to another Region, S3
  lifecycle to S3 Glacier storage classes, S3 Cross-Region Replication, on-premises to AWS through
  Snowball or Storage Gateway.
- **High availability**: Route 53 to move DNS between Regions, RDS Multi-AZ, ElastiCache Multi-AZ,
  EFS, S3; Site-to-Site VPN as a backup for Direct Connect.
- **Replication**: RDS cross-Region read replicas, Aurora Global Database, database replication to
  RDS from on-premises, Storage Gateway.
- **Automation**: CloudFormation / Elastic Beanstalk to recreate environments; CloudWatch alarms to
  recover or reboot EC2 instances; Lambda for custom automation.
- **Chaos testing**: AWS Fault Injection Service (formerly Fault Injection Simulator) to test
  resilience, inspired by Netflix's Simian Army.

### AWS Elastic Disaster Recovery (AWS DRS)

- Formerly CloudEndure Disaster Recovery. Recovers physical, virtual and cloud servers (on-premises,
  other clouds, or another AWS Region) into AWS.
- An agent on each source server does **continuous block-level replication** to a low-cost
  **staging area** subnet in your AWS account (small replication servers, cheap EBS volumes,
  snapshots). Full recovery instances are launched only for drills or a real failover.
- **RPO in seconds, RTO in minutes**. Point-in-time recovery lets you launch from an earlier point
  (for example before ransomware encryption).
- Non-disruptive **drills**, **failback** to the original source after the event, and AWS-to-AWS
  cross-Region or cross-AZ recovery.
- 2026 additions: **Recovery Plans** for ordered, multi-server application recovery, faster
  AWS-to-AWS recovery, and IPv6 support.
- Cost-wise it acts like a pilot light: you pay for the lightweight staging resources plus per-server
  replication fees, not for duplicate full servers.

### AWS Database Migration Service (DMS)

- Migrate databases to AWS quickly and securely; the **source database stays fully operational**
  during migration.
- Supports **homogeneous** (Oracle to Oracle, MySQL to Aurora MySQL) and **heterogeneous**
  (Oracle to PostgreSQL, SQL Server to Aurora MySQL) migrations.
- **Continuous data replication using CDC** (change data capture): full load, then ongoing changes,
  for minimal-downtime cutovers or ongoing replication.
- You run a **replication instance** (EC2-based, you choose the size) or **DMS Serverless** (capacity
  scales automatically). Endpoints define source and target; tasks define what to migrate.
- **Sources**: on-premises and EC2 databases (Oracle, SQL Server, MySQL, MariaDB, PostgreSQL,
  MongoDB, SAP ASE, Db2), Azure SQL Database, Amazon RDS including Aurora, Amazon S3, DocumentDB.
- **Targets**: on-premises and EC2 databases, Amazon RDS and Aurora, Redshift, DynamoDB, S3,
  OpenSearch Service, Kinesis Data Streams, Apache Kafka (Amazon MSK), DocumentDB, Neptune, Redis
  (ElastiCache / MemoryDB).
- **Multi-AZ deployment**: DMS creates a synchronous standby replication instance in another AZ for
  failover. This protects against AZ failure and reduces I/O freezes during backups; it is not a
  read target.
- **Security**: SSL/TLS for endpoints, KMS for replication instance storage, can run in a VPC with
  private connectivity (VPN / Direct Connect) to on-premises sources.

### AWS Schema Conversion Tool (SCT) and DMS Schema Conversion

- Converts a database schema (tables, views, stored procedures, functions) **from one engine to
  another**. Needed only for **heterogeneous** migrations; same-engine migrations do not need SCT.
- Examples: OLTP Oracle/SQL Server to Aurora PostgreSQL or MySQL; OLAP Teradata/Oracle/Netezza to
  Amazon Redshift.
- **DMS Schema Conversion** is the fully managed, console-based version built into DMS (free,
  generative AI assistance for code conversion). The SCT desktop application remains for data
  warehouses, ETL and application SQL conversion and for Regions without DMS Schema Conversion.
- DMS Fleet Advisor (database inventory) reached end of support in May 2026.

### Migrating MySQL and PostgreSQL to Aurora

| From | Option | Notes |
|---|---|---|
| RDS MySQL / PostgreSQL | Restore an RDS snapshot as an Aurora cluster | Simple; needs downtime from snapshot to cutover |
| RDS MySQL / PostgreSQL | Create an **Aurora read replica** of the RDS instance, wait for replica lag 0, promote it | Minimal downtime; costs extra while both run |
| External MySQL | **Percona XtraBackup** physical backup to S3, then restore an Aurora MySQL cluster from S3 | Faster than logical dumps for large databases |
| External MySQL | `mysqldump` into a running Aurora MySQL cluster | Simple but slower |
| External PostgreSQL | Backup to S3 and import with the **`aws_s3` extension** | |
| Any running source | **DMS** (full load + CDC) | Use when both databases are up and you need minimal downtime |

### AWS Backup

- Fully managed, centralized backup across AWS services, no custom scripts. Supports EC2 and EBS,
  S3, RDS (all engines) and Aurora, DynamoDB, DocumentDB, Neptune, EFS, FSx (all types), Storage
  Gateway volume gateway, Redshift, Timestream, SAP HANA on EC2, VMware VMs (on-premises and VMware
  Cloud on AWS), EKS, and more.
- **Backup plans**: frequency (hourly, every 12 hours, daily, weekly, monthly, cron), backup window,
  lifecycle **transition to cold storage**, retention period, and **copy rules** to other Regions and
  other accounts (with AWS Organizations).
- **Resource assignment** by tags or resource IDs; on-demand backups; **point-in-time recovery**
  (continuous backup) for supported services such as RDS, Aurora and S3.
- **Organizations integration**: backup policies applied across accounts, cross-account management.
- **AWS Backup Vault Lock**: WORM protection for a backup vault. Prevents deletion and changes that
  shorten retention, including by the root user.
  - **Governance mode**: users with specific IAM permissions can change or remove the lock.
  - **Compliance mode**: after a grace time (cooling-off period, at least 72 hours) the lock is
    immutable; **nobody, including root and AWS, can delete or change it** until retention ends.
- **Logically air-gapped vault** (GA 2024): backups are locked in compliance mode, encrypted with an
  AWS owned key (or a customer key), and can be shared through AWS RAM with a recovery account.
  **Multi-party approval** (June 2025) lets a trusted approval team restore access even if the owning
  account is compromised. Use for ransomware resilience.
- **Restore testing** automates periodic restore jobs to prove backups can be recovered;
  **Backup Audit Manager** reports on compliance with backup controls.

### AWS Application Discovery Service

- Collects data about on-premises servers to plan migrations: server specs, utilization, and
  **dependency mapping** between servers.
- **Agentless Collector** (deploys as a VM in VMware vCenter): VM inventory, configuration and
  performance history (CPU, memory, disk). Replaced the older Agentless Discovery Connector.
- **Discovery Agent** (installed on each server, Windows and Linux): everything above plus
  system processes and **network connections**, which give the detailed dependency map.
- Data is viewed in AWS Migration Hub.
- **Status (Nov 2025)**: Application Discovery Service and Migration Hub stopped accepting new
  customers on 7 November 2025; existing customers can continue. AWS now points new migrations to
  **AWS Transform** (agentic AI service for discovery, wave planning and migration). The exam may still
  describe Application Discovery Service as the discovery tool.

### AWS Application Migration Service (MGN), now AWS Transform MGN

- **Lift-and-shift (rehost)** service for physical, virtual and cloud servers into AWS. Formerly
  CloudEndure Migration; replaced AWS Server Migration Service (SMS).
- Replication agent does **continuous block-level replication** to a staging area; you launch test
  instances, then perform a cutover with minimal downtime (minutes). Supports many applications and
  databases (SAP, Oracle, SQL Server) because it copies whole servers.
- Renamed **AWS Transform MGN** in June 2026 (same APIs and features). It is the rehost engine that
  AWS Transform uses.

### VM Import/Export and on-premises strategy

- **VM Import/Export**: import VM images (VMware, Hyper-V, KVM, etc.) as EC2 AMIs, and export
  EC2 instances back to on-premises formats. Useful for a VM-image-based DR repository.
- **Amazon Linux on-premises images**: Amazon Linux 2023 is available as KVM and VMware images for
  local development and testing (Amazon Linux 2 reached end of support on 30 June 2026).

### VMware Cloud on AWS and Amazon EVS

- **VMware Cloud on AWS**: VMware's software-defined data center (vSphere, vSAN, NSX, vCenter)
  running on dedicated bare-metal AWS infrastructure, managed by VMware (Broadcom). Customers keep using
  their VMware tools and skills to extend data center capacity, migrate vSphere workloads, run hybrid
  clouds, and do DR. VMs can access native AWS services (S3, RDS, etc.).
- **Amazon Elastic VMware Service (Amazon EVS)** (GA August 2025): run VMware Cloud Foundation
  directly in your own VPC on EC2 bare-metal instances, with your own VCF licenses.

### Transferring large amounts of data into AWS

Worked example: 200 TB over a 100 Mbps internet link.

- 200 TB = 200,000,000 MB × 8 = 1.6 × 10^9 Mb; at 100 Mbps that is 1.6 × 10^7 s ≈ **185 days** (at
  full utilization).
- Over a **1 Gbps Direct Connect**: about **18.5 days**, plus the time to provision the connection
  (often a month or more).
- **Offline**: a few Snowball devices in parallel, about one week end to end. Note: **AWS Snowball
  Edge is no longer available to new customers (since 7 November 2025)**; Snowcone and Snowmobile
  were retired earlier. New customers use **AWS DataSync** (online, can use most of a 10 Gbps link
  per task), the **AWS Data Transfer Terminal** (bring your own storage to an AWS physical
  location for high-speed upload), or partner solutions.
- **Ongoing replication**: Site-to-Site VPN or Direct Connect with DMS, DataSync, or Storage Gateway.

## Decision tables

### Pick the DR strategy

| Scenario says | Choose |
|---|---|
| "Lowest cost, RPO/RTO of hours is acceptable" | Backup and restore |
| "Database must be current, servers can be started in < 1 hour, keep costs low" | Pilot light |
| "Recover within minutes, a minimal copy of the full stack must always run" | Warm standby |
| "Zero downtime, near-zero data loss, cost is not a concern" | Multi-site active-active |
| "Replicate on-premises servers to AWS, RPO seconds, RTO minutes" | AWS Elastic Disaster Recovery |

### Pick the migration tool

| Scenario says | Choose |
|---|---|
| "Rehost hundreds of servers with minimal downtime" | AWS Application Migration Service (AWS Transform MGN) |
| "Migrate Oracle to Aurora PostgreSQL" | SCT / DMS Schema Conversion + DMS |
| "Keep the source database online, replicate ongoing changes" | DMS with CDC |
| "Discover servers, utilization and dependencies before migration" | Application Discovery Service (Discovery Agent for network dependencies) / AWS Transform |
| "Import a VM image as an AMI" | VM Import/Export |
| "Keep VMware tools while running in AWS" | VMware Cloud on AWS (or Amazon EVS) |
| "RDS MySQL to Aurora MySQL with minimal downtime" | Aurora read replica, then promote |
| "Large on-premises MySQL to Aurora, fast" | Percona XtraBackup to S3, restore to Aurora |
| "Online transfer of file data to S3/EFS/FSx" | AWS DataSync |

### Protect backups

| Scenario says | Choose |
|---|---|
| "Backups can't be deleted by anyone, even root, for 7 years" | AWS Backup Vault Lock in compliance mode |
| "Admins with special permission may need to remove the lock" | Vault Lock in governance mode |
| "Recover even if the whole account is compromised" | Logically air-gapped vault (+ multi-party approval) or cross-account copies |
| "Copy backups to another Region automatically" | AWS Backup copy rule in the backup plan |
| "Back up resources based on tags across many accounts" | AWS Backup plans with tag-based assignment + Organizations backup policies |

## Architecture patterns

### Pilot light vs warm standby

```
Pilot light (DR Region)                Warm standby (DR Region)
Route 53 (failover record)             Route 53 (failover or weighted)
ALB: optional / not provisioned        ALB: running
ASG: desired 0 (AMIs ready)            ASG: min 1-2 small instances
RDS: cross-Region read replica         RDS/Aurora: replica running
-> on disaster: scale ASG, promote DB  -> on disaster: scale up, promote DB
```

### DRS from on-premises

```
On-prem servers (agent) --continuous block replication--> Staging subnet (small EC2 + EBS + snapshots)
                                                         |
                                     drill / failover    v
                                                 Recovery subnet: full-size EC2 instances
                                     failback   <---- reverse replication to on-prem
```

### Minimal-downtime database migration

```
On-prem Oracle --(SCT/DMS Schema Conversion: schema)--> Aurora PostgreSQL
On-prem Oracle --(DMS full load + CDC over VPN/DX)---> Aurora PostgreSQL
Cutover: stop writes, let CDC drain, repoint application
```

## Recent changes

Exam items lag AWS launches by months. Changes from roughly mid-2026 onwards (the AWS Transform MGN
rename, DRS Recovery Plans, Amazon Linux 2 end of support) are background only: the practice
questions are written so their answers hold under both the old and the new behaviour.

- **AWS Application Migration Service renamed AWS Transform MGN** (June 2026); same service and APIs.
- **AWS Application Discovery Service and AWS Migration Hub** closed to new customers on
  7 November 2025; AWS Transform (May 2025) is the recommended successor. The Agentless Discovery
  Connector was replaced by the Agentless Collector.
- **AWS Snowball Edge** is available only to existing customers from 7 November 2025 (Snowcone and
  Snowmobile were retired earlier). New customers should use DataSync, the Data Transfer Terminal, or
  partners. The slides' Snowball-based transfer advice is now mostly historical.
- **VMware Cloud on AWS** is sold by Broadcom; **Amazon EVS** (Aug 2025) is the AWS-native way to run
  VMware Cloud Foundation in a VPC.
- **AWS DRS** added Recovery Plans, faster AWS-to-AWS recovery and IPv6 (2026).
- **AWS Backup**: logically air-gapped vaults (2024), multi-party approval (June 2025), restore testing.
- **DMS**: DMS Serverless and DMS Schema Conversion (with generative AI) are the managed options; DMS
  Fleet Advisor support ended May 2026.
- **Amazon Linux 2** reached end of support on 30 June 2026. Use Amazon Linux 2023 VM images for
  on-premises testing.

## Exam traps

- Pilot light ≠ warm standby: if anything in the app tier must already be serving, it is warm standby.
- "Lowest cost" with a generous RTO (hours) is backup and restore, not pilot light.
- DRS is for **disaster recovery**; MGN is for **migration**. Both use the same block-level replication idea.
- SCT is not needed for same-engine migrations; DMS alone is enough.
- DMS Multi-AZ gives a **standby** replication instance for failover, not extra throughput.
- Backup Vault Lock compliance mode cannot be undone after the grace period, even by root. Governance
  mode can be removed by privileged users.
- Application Discovery Service: the **agent** collects network connections and processes; the
  agentless collector does not map process-level dependencies.
- Aurora read replica migration from RDS needs time and costs extra while both run, but gives the
  smallest downtime.
- When calculating transfer time, remember bits vs bytes (× 8).

## Key takeaways

- RPO = data loss window; RTO = downtime window.
- Backup and restore < pilot light < warm standby < multi-site, in cost and in recovery speed.
- Pilot light: data replicated, compute off. Warm standby: everything running, scaled down.
- AWS DRS: continuous block replication, staging area, RPO seconds, RTO minutes, drills and failback.
- DMS: source stays online, full load + CDC, homogeneous and heterogeneous, Multi-AZ standby.
- SCT / DMS Schema Conversion: only for engine changes.
- RDS to Aurora: snapshot restore (downtime) or Aurora read replica + promote (minimal downtime).
- External MySQL to Aurora: Percona XtraBackup to S3; PostgreSQL: aws_s3 import; or DMS.
- AWS Backup: central plans, cross-Region and cross-account copies, cold storage tiering, PITR.
- Vault Lock compliance mode = WORM that even root cannot remove.
- Application Discovery Service: agent for dependencies; now closed to new customers (AWS Transform).
- MGN (AWS Transform MGN): rehost servers with minimal downtime.
- VMware Cloud on AWS: keep VMware tooling on AWS bare metal.
- 200 TB over 100 Mbps ≈ 185 days: use Direct Connect, DataSync on a fast link, or offline transfer.

## Further reading

- https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html
- https://docs.aws.amazon.com/drs/latest/userguide/what-is-drs.html
- https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html
- https://docs.aws.amazon.com/dms/latest/userguide/CHAP_SchemaConversion.html
- https://docs.aws.amazon.com/SchemaConversionTool/latest/userguide/CHAP_Welcome.html
- https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html
- https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html
- https://docs.aws.amazon.com/aws-backup/latest/devguide/logicallyairgappedvault.html
- https://docs.aws.amazon.com/application-discovery/latest/userguide/what-is-appdiscovery.html
- https://docs.aws.amazon.com/mgn/latest/ug/what-is-application-migration-service.html
- https://docs.aws.amazon.com/vm-import/latest/userguide/what-is-vmimport.html
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Migrating.html
- https://docs.aws.amazon.com/snowball/latest/developer-guide/snowball-edge-availability-change.html
