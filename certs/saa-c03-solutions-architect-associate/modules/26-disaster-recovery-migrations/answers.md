# Answers: Disaster Recovery & Migrations

SAA-C03 · Module 26 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** RPO is the maximum acceptable amount of data loss, measured as time back from the disaster to the last recoverable point. "Lose at most 15 minutes of orders" is an RPO of 15 minutes.

**Why not the others:**
- A: RTO is how long the service can be down, not how much data can be lost.
- C: MTBF is a reliability metric for components, not a recovery objective.
- D: An SLA uptime percentage describes availability over a period, not data loss in a disaster.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/business-continuity-plan-bcp.html

---

### Q2
**Answer:** D

**Why D:** With RPO and RTO in hours, backup and restore meets the objectives at the lowest cost. You pay only for backup storage in the second Region and rebuild when needed.

**Why not the others:**
- A: Active-active doubles infrastructure for near-zero RTO, which this application does not need.
- B: Warm standby keeps a running copy, which costs more than needed.
- C: Pilot light keeps live replicated data, which is cheaper than warm standby but still more than backups alone when hours are acceptable.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q3
**Answer:** A

**Why A:** Pilot light keeps core data live and replicated in the DR Region while application servers are switched off (or only defined in templates/AMIs). Recovery means starting and scaling them, which typically takes tens of minutes.

**Why not the others:**
- B: Backup and restore has RPO/RTO in hours, because data is restored from backups.
- C: Warm standby keeps a scaled-down application tier running, which the scenario says is not needed.
- D: Multi-site runs full capacity everywhere, at the highest cost.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q4
**Answer:** C

**Why C:** Warm standby runs a full, functional but scaled-down copy of production in the DR Region. Failover scales it up and moves traffic, so RTO is minutes.

**Why not the others:**
- A: In pilot light the application tier is not running, so recovery is slower.
- B: Backup and restore needs the whole stack rebuilt.
- D: A cold site has no running resources, which is the opposite of the description.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q5
**Answer:** B

**Why B:** Multi-site active-active serves production traffic from several Regions at once with replicated data stores (Aurora Global Database, DynamoDB global tables). Route 53 health checks route around a failed Region in seconds, giving near-zero RTO and RPO.

**Why not the others:**
- A: Backup and restore has hours of RTO and up to a day of data loss.
- C: That is pilot light, which needs time to scale up and promote the replica.
- D: Multi-AZ protects against AZ failures, not a Regional outage.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q6
**Answer:** A, D

**Why A, D:** Pilot light keeps the data layer live: a cross-Region read replica that can be promoted. The compute layer is ready but not running: AMIs in the DR Region plus infrastructure as code or a zero-capacity Auto Scaling group that can be scaled up during failover.

**Why not the others:**
- B: A full-size group serving traffic is active-active or warm standby, not pilot light, and costs much more.
- C: Multi-AZ protects only within us-east-1.
- E: Transfer Acceleration speeds up client uploads and plays no part in DR.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q7
**Answer:** C

**Why C:** AWS Backup protects EBS, RDS and EFS centrally. One backup plan can schedule backups, copy recovery points to a vault in another Region, move supported backups to cheaper cold storage, and enforce one-year retention, all with no custom code.

**Why not the others:**
- A: Custom Lambda code adds development and maintenance effort.
- B: This uses three different mechanisms, and rsync for EFS is a self-managed process.
- D: S3 Cross-Region Replication copies S3 objects only, not EBS, RDS or EFS.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/cross-region-backup.html

---

### Q8
**Answer:** D

**Why D:** Aurora Global Database replicates at the storage layer to secondary Regions with typical lag under one second. A secondary cluster can be promoted in about a minute, meeting both objectives with no replication software to manage.

**Why not the others:**
- A: Hourly snapshots give an RPO of up to an hour and a longer restore time.
- B: DMS to a self-managed database adds operational work and slower failover.
- C: Aurora Replicas in the same Region do not protect against a Regional outage.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html

---

### Q9
**Answer:** A

**Why A:** Route 53 failover routing returns the primary record while its health check passes and automatically returns the secondary (standby) record when it fails.

**Why not the others:**
- B: Simple routing returns all values with no health checks, so users can still be sent to a failed Region.
- C: An Application Load Balancer is Regional and cannot span Regions.
- D: With only one origin, CloudFront has nothing to fail over to (origin failover would need an origin group).

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-configuring.html

---

### Q10
**Answer:** B

**Why B:** AWS Elastic Disaster Recovery continuously replicates source servers at the block level to a low-cost staging area. It launches full recovery instances only on drill or failover, giving an RPO of seconds and an RTO of minutes without paying for idle duplicates.

**Why not the others:**
- A: Daily backups give an RPO of up to 24 hours.
- C: VM Import/Export converts VM images one at a time. It does not do continuous replication or orchestrate recovery.
- D: Tape Gateway is for archival backups, with slow recovery.

**Ref:** https://docs.aws.amazon.com/drs/latest/userguide/what-is-drs.html

---

### Q11
**Answer:** C

**Why C:** DRS supports non-disruptive recovery drills: you launch instances from replicated data while replication continues. After a real event, DRS failback replicates the recovered instances back to the original (or a new) source environment.

**Why not the others:**
- A: Shutting down production is disruptive and unnecessary.
- B: Restore testing validates AWS Backup recovery points, not DRS-replicated servers.
- D: VM Import/Export does not test DRS recovery and is not a failback mechanism.

**Ref:** https://docs.aws.amazon.com/drs/latest/userguide/failback.html

---

### Q12
**Answer:** D

**Why D:** DRS keeps point-in-time recovery snapshots of the replicated data. Choosing a point just before the ransomware started restores clean servers with minimal data loss.

**Why not the others:**
- A: The latest state already contains the encrypted data.
- B: Month-old tapes lose much more data than needed.
- C: Replicating again copies the encrypted disks.

**Ref:** https://docs.aws.amazon.com/drs/latest/userguide/CloudEndure-Concepts.html

---

### Q13
**Answer:** A

**Why A:** AWS DMS migrates databases while the source stays fully operational. It performs a full load and can continuously replicate changes until cutover.

**Why not the others:**
- B: Application Discovery Service inventories servers. It does not move data.
- C: DataSync moves files and objects, not live database transactions.
- D: SCT converts schemas between engines and does not migrate live data on its own.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html

---

### Q14
**Answer:** B, C

**Why B, C:** Heterogeneous migrations need the schema and code (stored procedures, functions) converted first, with AWS SCT or the managed DMS Schema Conversion. DMS then performs the full load and CDC to keep the target in sync until a short cutover.

**Why not the others:**
- A: DMS migrates tables and data. It does not convert stored procedures or other code objects.
- D: MGN rehosts the Oracle server unchanged. It cannot change the engine to Aurora PostgreSQL.
- E: RMAN backups are Oracle-specific and cannot be restored into PostgreSQL.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/CHAP_SchemaConversion.html

---

### Q15
**Answer:** B

**Why B:** Same-engine (homogeneous) migrations keep the same schema language, so SCT is unnecessary. Native tools (pg_dump/pg_restore) or DMS can migrate the data.

**Why not the others:**
- A: SCT is needed only when the engine changes.
- C: RDS for PostgreSQL runs the same PostgreSQL engine, so no conversion is needed.
- D: It is reversed: SCT converts schema, and DMS moves data.

**Ref:** https://docs.aws.amazon.com/SchemaConversionTool/latest/userguide/CHAP_Welcome.html

---

### Q16
**Answer:** D

**Why D:** A Multi-AZ DMS replication instance has a synchronous standby replica in another AZ. If the primary fails, DMS fails over to the standby and the task continues.

**Why not the others:**
- A: Two tasks writing the same tables cause conflicts and duplicate work.
- B: The target configuration does not protect the replication instance. Also, Aurora replicas are read-only.
- C: DMS replication instances cannot be snapshotted and restored like this. HA is achieved with Multi-AZ.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.html

---

### Q17
**Answer:** A, E

**Why A, E:** DMS full load plus CDC copies the 5 TB while the source stays online, then streams ongoing changes. At cutover you stop writes, let the small backlog apply, and repoint the application, which takes minutes.

**Why not the others:**
- B: Changes made during the multi-hour backup and restore would be lost, or the application would need to stay offline for that time.
- C: The engine is not changing, so no schema conversion is needed.
- D: Days of lag cannot meet a downtime of a few minutes.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Task.CDC.html

---

### Q18
**Answer:** A

**Why A:** An Aurora read replica of an RDS for MySQL instance stays in sync through replication. When lag is zero, you promote it to a standalone Aurora cluster and switch the application, so downtime is only the cutover.

**Why not the others:**
- B: Snapshot restore works, but writes after the snapshot are lost unless the application is stopped for the whole restore, which means more downtime.
- C: mysqldump is a slow logical copy and needs a long outage.
- D: You cannot change an RDS instance to Aurora in place.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Migrating.RDSMySQL.Replica.html

---

### Q19
**Answer:** C

**Why C:** For large external MySQL databases, Aurora MySQL can be created directly from a Percona XtraBackup physical backup stored in S3. This is much faster than a logical export and import.

**Why not the others:**
- A: mysqldump is a logical export that is much slower for 3 TB.
- B: MGN would rehost MySQL on EC2, not create an Aurora cluster.
- D: MySQL to Aurora MySQL is the same engine family, so no schema conversion is needed.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Migrating.ExtMySQL.S3.html

---

### Q20
**Answer:** B

**Why B:** Aurora PostgreSQL's `aws_s3` extension provides `aws_s3.table_import_from_s3` to load data from S3 files directly into tables, with no extra servers.

**Why not the others:**
- A: Zero-ETL sends data from Aurora to Redshift, which is the opposite direction.
- C: S3 Batch Operations act on S3 objects and cannot write into a database.
- D: DataSync has no Aurora location type.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PostgreSQL.S3Import.html

---

### Q21
**Answer:** D

**Why D:** AWS Backup is a fully managed service that centralizes and automates backup scheduling, retention, copy and monitoring across EC2, EBS, RDS, DynamoDB, EFS, FSx and many other services, replacing custom scripts.

**Why not the others:**
- A: Data Lifecycle Manager manages only EBS snapshots and EBS-backed AMIs.
- B: Elastic Disaster Recovery replicates servers for recovery. It is not a backup manager for databases and file systems.
- C: Storage Gateway connects on-premises storage to AWS. It does not back up AWS resources.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html

---

### Q22
**Answer:** A

**Why A:** In compliance mode, once the grace time (at least 72 hours) ends, the Vault Lock configuration and retention are immutable. No one, including the root user or AWS, can delete recovery points early or shorten retention.

**Why not the others:**
- B: In governance mode, users with sufficient IAM permissions can remove or change the lock.
- C: IAM policies do not apply to the root user and can be changed by administrators.
- D: SCPs can be changed or detached by the management account, so they are not immutable WORM.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html

---

### Q23
**Answer:** C

**Why C:** Governance mode protects recovery points from deletion and retention changes, but principals with specific IAM permissions can still change or remove the lock. This matches the administrator exception.

**Why not the others:**
- A: Compliance mode becomes unchangeable after the grace time, so administrators could not adjust it later.
- B: S3 Object Lock is configured on S3 buckets, not on AWS Backup vaults.
- D: A logically air-gapped vault is locked in compliance mode, and with no recovery account it does not meet the administrator flexibility requirement.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html

---

### Q24
**Answer:** B

**Why B:** Cross-account copy puts recovery points in a vault that the production account's administrators cannot manage. Vault Lock in compliance mode makes them undeletable until their retention ends, even by that account's root user. The recovery account can restore from its own vault if production is compromised. Both features have been available for years. Since August 2024, AWS Backup also offers logically air-gapped vaults that can be shared through AWS RAM, which is another way to get the same isolation.

**Why not the others:**
- A: A vault in the same account can be emptied by whoever takes over that account, and root MFA does not protect against a compromised administrator.
- C: Same-account storage is still reachable by the attacker, and versioning alone does not stop permanent deletes by an administrator.
- D: More frequent backups do not help if the attacker can delete them all.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/create-cross-account-backup.html

---

### Q25
**Answer:** A, B, D

**Why A, B, D:** Cross-account copy in AWS Backup needs three things. Cross-account backup must be enabled in the organization's management account. Each backup plan needs a copy rule that targets the destination vault ARN. The destination vault needs an access policy that allows the source accounts to copy into it.

**Why not the others:**
- C: AWS managed keys cannot be shared across accounts. Cross-account copies need resources encrypted with customer managed keys (for services whose backups use the source key), or services with independent AWS Backup encryption.
- E: S3 Cross-Region Replication is for S3 objects. It does not copy AWS Backup recovery points.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/create-cross-account-backup.html

---

### Q26
**Answer:** A

**Why A:** AWS Backup lifecycle rules can move supported recovery points, including EFS, to lower-cost cold storage after 90 days and delete them at the end of retention. Recovery points must stay in cold storage for at least 90 days, which a 7-year retention easily meets.

**Why not the others:**
- B: Keeping all backups in warm storage for 7 years costs more.
- C: Daily backups go beyond the monthly requirement and multiply storage cost.
- D: Manual copies add effort, and S3 Standard is an expensive tier for rarely used archives.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/plan-options-and-configuration.html

---

### Q27
**Answer:** C

**Why C:** AWS Backup resource assignments can select resources by tag. Any new resource with the `backup=prod` tag is backed up automatically, with no plan edits.

**Why not the others:**
- A: A manual process will be forgotten, and on-demand backups do not follow the schedule.
- B: Editing the plan weekly leaves gaps and adds work.
- D: Data Lifecycle Manager does not manage RDS backups.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/assigning-resources.html

---

### Q28
**Answer:** B

**Why B:** AWS Backup continuous backups for RDS (and Aurora, S3 and others) support point-in-time recovery to any second within the retention period (up to 35 days).

**Why not the others:**
- A: Daily snapshots can restore only to the snapshot time, not to 10:42.
- C: Multi-AZ fails over to a synchronous standby that already contains the corrupted data.
- D: A read replica also replicates the corruption.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/point-in-time-recovery.html

---

### Q29
**Answer:** D

**Why D:** AWS Backup restore testing runs scheduled restore jobs from selected recovery points, can validate them (for example with a Lambda function), and records results for audit. It is fully automated.

**Why not the others:**
- A: Manual runbooks are high effort and inconsistent.
- B: Vault Lock protects backups but does not show they can be restored.
- C: Successful backup jobs do not prove restorability.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/restore-testing.html

---

### Q30
**Answer:** D

**Why D:** Application Discovery Service collects server configuration, utilization and dependency data from on-premises environments to plan migrations. The data is viewed in AWS Migration Hub. Note: since November 2025 the service no longer onboards new customers (AWS Transform is the successor), but existing customers can still use it as described.

**Why not the others:**
- A: Block-level replication is what MGN and DRS do.
- B: Schema conversion is done with SCT or DMS Schema Conversion.
- C: Backups of on-premises VMs are done with AWS Backup (VMware) or Storage Gateway.

**Ref:** https://docs.aws.amazon.com/application-discovery/latest/userguide/what-is-appdiscovery.html

---

### Q31
**Answer:** C

**Why C:** The Discovery Agent runs on each server and collects system configuration, performance, running processes and network connections. That is the detail needed for an accurate dependency map.

**Why not the others:**
- A: The Agentless Collector gathers VM inventory and performance from vCenter, but not process-level network connections.
- B: A CSV import gives static inventory only, with no dependencies.
- D: AWS Config inventories AWS resources, not on-premises servers' network connections.

**Ref:** https://docs.aws.amazon.com/application-discovery/latest/userguide/what-is-appdiscovery.html

---

### Q32
**Answer:** B

**Why B:** AWS Application Migration Service is the recommended lift-and-shift (rehost) service. It replicates whole servers continuously and cuts over in minutes. (In June 2026 it was renamed AWS Transform MGN. The service and its behavior are unchanged, and either name refers to the right answer.)

**Why not the others:**
- A: DMS migrates databases, not whole servers.
- C: DataSync copies files and objects, not bootable servers.
- D: Elastic Beanstalk would need applications to be re-platformed.

**Ref:** https://docs.aws.amazon.com/mgn/latest/ug/what-is-application-migration-service.html

---

### Q33
**Answer:** D

**Why D:** MGN installs a replication agent that continuously replicates disks at the block level to a staging area subnet in AWS. You launch test instances for validation, then launch cutover instances from up-to-date data, so downtime is only the short final switch.

**Why not the others:**
- A: Nightly image copies would lose up to a day of changes and need long cutovers.
- B: MGN rehosts servers as EC2 instances. It does not containerize them.
- C: Source servers keep running during replication.

**Ref:** https://docs.aws.amazon.com/mgn/latest/ug/what-is-application-migration-service.html

---

### Q34
**Answer:** A

**Why A:** VMware Cloud on AWS runs the VMware software-defined data center (vSphere, vSAN, NSX, vCenter) on dedicated AWS bare-metal infrastructure. Teams keep their tools and skills and can still reach native AWS services. (Amazon EVS, GA in 2025, is a newer AWS-native option for VMware Cloud Foundation, but it also keeps VMware tooling.)

**Why not the others:**
- B: ECS Anywhere runs containers on customer infrastructure. It does not run VMware VMs in AWS.
- C: Outposts brings AWS infrastructure on premises. It does not extend vSphere into AWS.
- D: Rebuilding every VM is slow and drops the VMware tooling.

**Ref:** https://aws.amazon.com/vmware/

---

### Q35
**Answer:** C

**Why C:** VM Import/Export imports VM images (VMware, Hyper-V, and others) as AMIs and can export EC2 instances back to on-premises formats.

**Why not the others:**
- A: DRS is for continuous replication and recovery of running servers, not one-off image conversion and export.
- B: AWS Backup protects resources. It does not convert VM images to AMIs.
- D: Image Builder automates building AMIs from recipes. It does not import existing VM images.

**Ref:** https://docs.aws.amazon.com/vm-import/latest/userguide/what-is-vmimport.html

---

### Q36
**Answer:** B

**Why B:** 200 TB = 200,000,000 MB × 8 = 1.6 billion megabits. At 100 Mbps that is 16 million seconds, about 185 days, even with the link fully used.

**Why not the others:**
- A: Two days would need roughly a 10 Gbps link.
- C: About 18.5 days is the time over a 1 Gbps link.
- D: Three weeks would also need about 1 Gbps.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html

---

### Q37
**Answer:** D

**Why D:** DataSync is a managed online transfer service. Its agents read NFS shares and copy data to S3 over Direct Connect, with encryption in transit, integrity verification and incremental transfers, and a task can use most of a 10 Gbps link. 400 TB at about 8 Gbps takes roughly 5 days, well within three weeks.

**Why not the others:**
- A: A single-server script over the internet is slow, has no built-in verification, and needs manual retries.
- B: A new 1 Gbps connection would take weeks to provision and give less bandwidth than the existing link.
- C: Tape Gateway is for backup archives, not file migration with incremental sync.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html

---

### Q38
**Answer:** A

**Why A:** Elastic Disaster Recovery supports AWS-to-AWS cross-Region recovery for EC2. It replicates continuously to a lightweight staging area in the target Region (RPO in seconds) and launches recovery instances in minutes, without full-size idle servers.

**Why not the others:**
- B: MGN is a migration service, not an ongoing DR solution.
- C: Daily AMIs give an RPO of up to 24 hours.
- D: EC2 auto recovery recovers instances from hardware failures in the same AZ, not from a Regional outage.

**Ref:** https://docs.aws.amazon.com/drs/latest/userguide/what-is-drs.html

---

### Q39
**Answer:** A, C

**Why A, C:** Backup and restore is the cheapest strategy that meets an 8-hour RTO and 24-hour RPO. Daily cross-Region backup copies cover the data, and CloudFormation templates let the environment be rebuilt in the second Region within the RTO.

**Why not the others:**
- B: Warm standby keeps resources running continuously, which is more than needed.
- D: Active-active is the most expensive option.
- E: An Aurora Global Database secondary cluster runs continuously and is overkill for a 24-hour RPO.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q40
**Answer:** C

**Why C:** DMS can read ongoing changes (CDC) from Oracle and write them to targets such as Kinesis Data Streams or Amazon MSK for near-real-time analytics, with no application change.

**Why not the others:**
- A: MGN replicates whole servers for migration, not change streams for analytics.
- B: Copying live database files is inconsistent and not a change stream.
- D: AWS Backup does not back up on-premises Oracle databases and does not stream changes.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.Kinesis.html

---

### Q41
**Answer:** B

**Why B:** In warm standby, everything already runs at small scale. Failover means promoting the Aurora secondary to the writer (a cross-Region failover of the global database), scaling compute up to production size, and shifting DNS through Route 53 failover health checks.

**Why not the others:**
- A: Restoring from snapshots and launching from AMIs is a backup-and-restore or pilot light recovery, and it is slower and loses more data.
- C: Multi-AZ does not create a writer, and waiting for recovery is not failover.
- D: AWS Backup does not copy Auto Scaling groups.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-disaster-recovery.html

---

### Q42
**Answer:** B

**Why B:** KMS keys are Regional. For cross-Region copies, AWS Backup re-encrypts recovery points with the KMS key of the destination vault (or uses the source key for resources that support independent encryption, where it is copied in the destination). The destination vault must have a key in eu-north-1.

**Why not the others:**
- A: A single-Region key in eu-west-1 cannot encrypt data in eu-north-1.
- C: Multi-Region keys are optional. Any destination-Region key works.
- D: Encrypted recovery points are never copied unencrypted, and vault storage is not S3 default encryption.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/encryption.html

---

### Q43
**Answer:** D

**Why D:** AWS SCT converts data warehouse schemas and SQL from sources such as Teradata, Oracle, Netezza and Greenplum to Amazon Redshift. Data warehouse conversion is one of the jobs SCT still covers beyond DMS Schema Conversion.

**Why not the others:**
- A: MGN rehosts servers. It does not convert schemas.
- B: DataSync transfers files, not schemas.
- C: Redshift Spectrum queries data in S3. It is not a conversion tool.

**Ref:** https://docs.aws.amazon.com/SchemaConversionTool/latest/userguide/CHAP_Welcome.html

---

### Q44
**Answer:** B

**Why B:** DMS Serverless automatically provisions, monitors and scales replication capacity (in DMS capacity units) for each replication, so there are no instances to size.

**Why not the others:**
- A: Oversizing wastes money and is still manual sizing.
- C: Glue is an ETL service. It does not replace DMS CDC from operational databases without major custom work.
- D: Multi-AZ adds availability, not automatic scaling.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Serverless.html

---

### Q45
**Answer:** A

**Why A:** Pilot light replicates core data and keeps other resources off (or only defined) until needed. Warm standby runs a scaled-down working copy that could handle traffic at once, so it recovers faster and costs more.

**Why not the others:**
- B: This describes multi-site and backup and restore, not these two strategies.
- C: Warm standby has the lower RTO, because its resources are already running.
- D: Both strategies replicate data.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q46
**Answer:** A, B, D

**Why A, B, D:** DynamoDB global tables provide multi-active, multi-Region writes. Route 53 latency-based routing sends users to the nearest healthy Region and uses health checks to stop routing to a failed one. S3 Cross-Region Replication (both directions, if needed) keeps object data in both Regions.

**Why not the others:**
- C: RDS Multi-AZ works within a single Region.
- E: NAT gateways are zonal resources inside one VPC and cannot be shared across Regions.
- F: Daily snapshots give an RPO of up to 24 hours, which does not suit active-active.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q47
**Answer:** C

**Why C:** A Site-to-Site VPN over the internet is a cheap, quick-to-deploy backup path for Direct Connect. BGP can prefer Direct Connect and fail over to the VPN.

**Why not the others:**
- A: A second Direct Connect connection gives higher resiliency but costs much more, and at the same location it shares that location's failure risk.
- B: VPC peering connects VPCs, not on-premises networks.
- D: Global Accelerator improves internet routing to AWS endpoints. It is not a private hybrid link.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/aws-vpc-connectivity-options/aws-direct-connect-site-to-site-vpn.html

---

### Q48
**Answer:** B

**Why B:** EC2 automatic recovery (on by default for supported instances), or a CloudWatch alarm with the recover action on system status check failure, moves the instance to new hardware. It keeps the instance ID, private IP addresses, Elastic IP addresses and EBS volumes.

**Why not the others:**
- A: DRS adds cost and complexity for a host failure in one Region, and recovery creates a new instance.
- C: An Auto Scaling group replaces instances with new IDs and IPs, and a legacy single-instance application may not support two copies.
- D: Restoring an AMI gives a new instance with a new ID, after manual work.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-recover.html

---

### Q49
**Answer:** C

**Why C:** AWS Backup supports hourly backup frequency and copy rules to another Region. EBS snapshots are incremental, so this meets a 1-hour RPO cheaply with no code.

**Why not the others:**
- A: DRS gives an RPO of seconds at higher cost than needed.
- B: EBS volumes cannot be mirrored across Regions with RAID.
- D: Custom scripts add effort and do not give consistent, restorable volume backups.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/creating-a-backup-plan.html

---

### Q50
**Answer:** A

**Why A:** S3 Replication Time Control replicates 99.99% of new objects within 15 minutes, backed by an SLA, and provides replication metrics and event notifications. It is added to Cross-Region Replication.

**Why not the others:**
- B: Same-Region Replication keeps the copy in the same Region, which does not help with Regional DR.
- C: Nightly copies give a 24-hour RPO and no replication SLA.
- D: Transfer Acceleration speeds up uploads into the bucket. It does not replicate data.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html

---

### Q51
**Answer:** B

**Why B:** The database migration assessment report from SCT (also available in DMS Schema Conversion) summarizes which objects convert automatically and lists action items with estimated complexity for manual conversion.

**Why not the others:**
- A: Premigration assessments check DMS task settings and data types for the data load. They do not estimate code conversion effort.
- C: Application Discovery Service inventories servers, not schema convertibility.
- D: Trusted Advisor gives account best-practice checks, not migration assessments.

**Ref:** https://docs.aws.amazon.com/SchemaConversionTool/latest/userguide/CHAP_AssessmentReport.html

---

### Q52
**Answer:** D

**Why D:** AWS publishes Amazon Linux virtual machine images for on-premises hypervisors such as KVM and VMware, for local development and testing. (Amazon Linux 2 images were the traditional option. Since Amazon Linux 2 reached end of support on 30 June 2026, use the Amazon Linux 2023 KVM and VMware images, which have been available since December 2023. The answer is the same either way.)

**Why not the others:**
- A: Exporting instances daily is unnecessary work when official images exist.
- B: Outposts is expensive AWS-managed hardware, which is far too much for developer testing.
- C: WorkSpaces gives cloud desktops, not VMs on the developers' own hypervisors.

**Ref:** https://docs.aws.amazon.com/linux/al2023/ug/outside-ec2.html

---

### Q53
**Answer:** C

**Why C:** A compliance-mode Vault Lock has a grace time (at least 72 hours, here 7 days) before it becomes immutable. During that period the lock can be removed or changed. After it ends, no one can change it.

**Why not the others:**
- A: The lock is changeable during the grace time, which exists for exactly this kind of test.
- B: After the grace time even AWS cannot remove it, and during the grace time you do not need AWS.
- D: You cannot convert a lock to governance mode after compliance mode is immutable. During the grace time you change or delete the configuration.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html

---

### Q54
**Answer:** C

**Why C:** At 20 Mbps, 80 TB would take about a year (80 × 8 × 10^12 bits / 2 × 10^7 bits/s ≈ 370 days). An offline transfer with Snowball Edge devices finishes in about a week. Since 7 November 2025, Snowball Edge is available only to existing customers like this one. New customers would look at AWS Data Transfer Terminal or partner solutions.

**Why not the others:**
- A: DataSync is still limited by the 20 Mbps link.
- B: A VPN uses the same slow link.
- D: Provisioning Direct Connect to a remote site takes weeks to months, and the link cannot be upgraded in time.

**Ref:** https://docs.aws.amazon.com/snowball/latest/developer-guide/whatisedge.html

---

### Q55
**Answer:** A, D

**Why A, D:** DMS keeps the source available during migration and supports CDC to replicate ongoing changes after (or instead of) the full load.

**Why not the others:**
- B: SCT is needed only for heterogeneous migrations.
- C: The Multi-AZ standby is passive. It exists only for failover.
- E: DMS supports on-premises targets, so it can migrate from AWS to on premises.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html

---

### Q56
**Answer:** A, B

**Why A, B:** Compliance-mode Vault Lock makes recovery points undeletable until retention ends, even by administrators. Copying to a separate account or a logically air-gapped vault isolates backups from a compromised production account.

**Why not the others:**
- C: An administrator can remove or change the IAM deny policy.
- D: More frequent backups do not stop an attacker from deleting them.
- E: Shorter retention reduces recovery options and gives no protection.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html

---
