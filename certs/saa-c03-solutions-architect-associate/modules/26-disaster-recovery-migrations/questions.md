# Questions: Disaster Recovery & Migrations

SAA-C03 · Module 26 · 56 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.2 · **Difficulty:** easy

A business owner says: "If our order database fails, we can afford to lose at most the last 15 minutes of orders." Which disaster recovery metric is the business owner defining?

- A. Recovery time objective (RTO).
- B. Recovery point objective (RPO).
- C. Mean time between failures (MTBF).
- D. Service level agreement (SLA) uptime percentage.

---

### Q2
**Task:** 4.1 · **Difficulty:** easy

An internal reporting application runs in a single AWS Region. The business accepts an RPO of 12 hours and an RTO of 24 hours for a Regional disaster. Which DR strategy is the MOST cost-effective?

- A. Multi-site active-active in two Regions.
- B. Warm standby in a second Region.
- C. Pilot light in a second Region.
- D. Backup and restore, with backups copied to a second Region.

---

### Q3
**Task:** 2.2 · **Difficulty:** medium

A company needs a DR design in a second Region with an RPO of a few minutes and an RTO of under one hour, at low cost. The database must be continuously replicated, but application servers do not need to run until a disaster is declared. Which DR strategy does this describe?

- A. Pilot light.
- B. Backup and restore.
- C. Warm standby.
- D. Multi-site active-active.

---

### Q4
**Task:** 2.2 · **Difficulty:** medium

A trading platform must recover from a Regional outage within 5 minutes. The company is willing to pay to keep a complete but scaled-down copy of its production stack running in a second Region at all times, and it will scale that copy up during failover. Which DR strategy is this?

- A. Pilot light.
- B. Backup and restore.
- C. Warm standby.
- D. Cold site.

---

### Q5
**Task:** 2.2 · **Difficulty:** medium

A global payments company requires that a complete Regional failure causes no noticeable downtime and near-zero data loss. Cost is a secondary concern. Which architecture meets these requirements?

- A. Nightly AWS Backup copies to a second Region and CloudFormation templates to rebuild the stack.
- B. Full-capacity deployments in two Regions serving traffic at the same time, using Amazon Aurora Global Database or DynamoDB global tables, with Route 53 latency-based routing and health checks.
- C. A cross-Region RDS read replica and AMIs in the second Region, with Auto Scaling groups set to zero.
- D. A single-Region deployment across three Availability Zones with RDS Multi-AZ.

---

### Q6
**Task:** 2.2 · **Difficulty:** hard

A company is implementing a pilot light DR environment in us-west-2 for an application that runs on EC2 instances in an Auto Scaling group with an Amazon RDS for MySQL database in us-east-1. Which combination of steps should the company take? (Choose two.)

- A. Create a cross-Region read replica of the RDS database in us-west-2.
- B. Run a full-size Auto Scaling group in us-west-2 that receives 50% of production traffic.
- C. Enable RDS Multi-AZ in us-east-1 and rely on it for Regional failover.
- D. Copy the application AMIs to us-west-2 and define the Auto Scaling group and load balancer in a CloudFormation template (or keep the group at zero capacity) so they can be started during failover.
- E. Enable S3 Transfer Acceleration on all buckets.

---

### Q7
**Task:** 4.1 · **Difficulty:** medium

A company wants a backup-and-restore DR strategy for its EBS volumes, RDS databases, and EFS file systems. Backups must be stored in a second Region and kept for one year, at the lowest storage cost, with the least operational effort. Which solution meets these requirements?

- A. Write Lambda functions that take snapshots daily and copy them to the second Region.
- B. Use Amazon Data Lifecycle Manager for EBS and RDS automated backups for the databases, and replicate EFS with rsync.
- C. Create an AWS Backup plan with a daily rule, a copy rule to a vault in the second Region, lifecycle transition to cold storage for supported resources, and one-year retention.
- D. Use S3 Cross-Region Replication for all three resource types.

---

### Q8
**Task:** 2.2 · **Difficulty:** medium

A company runs a MySQL-compatible Amazon Aurora cluster in eu-west-1. It needs a cross-Region DR design with an RPO of about one second and an RTO of about one minute, without managing replication software. Which solution meets these requirements?

- A. Take Aurora snapshots every hour and copy them to eu-central-1.
- B. Use AWS DMS to replicate the cluster to a MySQL database on EC2 in eu-central-1.
- C. Enable Aurora Multi-AZ by adding Aurora Replicas in other Availability Zones of eu-west-1.
- D. Convert the cluster to an Aurora Global Database with a secondary cluster in eu-central-1.

---

### Q9
**Task:** 2.2 · **Difficulty:** medium

A company has a warm standby environment in a second Region behind its own Application Load Balancer. It wants DNS to send users to the standby automatically if the primary Region's application becomes unhealthy. Which solution meets this requirement?

- A. Amazon Route 53 failover routing with a health check on the primary endpoint.
- B. Amazon Route 53 simple routing with both ALB DNS names in one record.
- C. An Application Load Balancer that spans both Regions.
- D. Amazon CloudFront with the primary ALB as the only origin.

---

### Q10
**Task:** 2.2 · **Difficulty:** easy

A company wants to use AWS as the disaster recovery site for 200 on-premises physical and virtual servers. It needs an RPO measured in seconds and an RTO measured in minutes, and it does not want to pay for full duplicate servers in AWS while there is no disaster. Which service meets these requirements?

- A. AWS Backup with daily backups of on-premises VMs.
- B. AWS Elastic Disaster Recovery.
- C. VM Import/Export.
- D. AWS Storage Gateway Tape Gateway.

---

### Q11
**Task:** 2.2 · **Difficulty:** medium

A company uses AWS Elastic Disaster Recovery to protect its on-premises servers. Auditors require a quarterly DR test that must not affect production replication, and after a real disaster the company wants to move workloads back to its data center. Which capabilities support these requirements?

- A. Shut down the source servers each quarter and launch AWS instances to test.
- B. Use AWS Backup restore testing for the source servers.
- C. Launch drill instances from the replicated data without interrupting replication, and use DRS failback to replicate recovered instances back to the original environment.
- D. Export the replicated volumes with VM Import/Export and run them on premises to test.

---

### Q12
**Task:** 2.2 · **Difficulty:** hard

A ransomware attack encrypted the disks of several on-premises servers that are replicated to AWS with AWS Elastic Disaster Recovery. The encrypted data was already replicated to AWS. How can the company recover clean servers with the LEAST data loss?

- A. Launch recovery instances from the latest replicated state.
- B. Restore the servers from last month's tape backups.
- C. Use AWS Application Migration Service to replicate the servers again.
- D. Launch recovery instances from a point-in-time snapshot taken shortly before the encryption started.

---

### Q13
**Task:** 4.3 · **Difficulty:** easy

A company wants to migrate its production MySQL database from its data center to Amazon RDS for MySQL. The source database must remain fully available to users during the migration. Which service is designed for this?

- A. AWS Database Migration Service (AWS DMS).
- B. AWS Application Discovery Service.
- C. AWS DataSync.
- D. AWS Schema Conversion Tool alone.

---

### Q14
**Task:** 4.3 · **Difficulty:** medium

A company is migrating an on-premises Oracle database, including many stored procedures, to Amazon Aurora PostgreSQL with minimal downtime. Which combination of actions should it take? (Choose two.)

- A. Use AWS DMS alone, because it converts stored procedures automatically during the full load.
- B. Use AWS SCT or DMS Schema Conversion to convert the schema and database code to PostgreSQL.
- C. Use AWS DMS with a full load followed by change data capture (CDC) to move the data and keep it in sync until cutover.
- D. Use AWS Application Migration Service to replicate the Oracle server to EC2 and rename it to Aurora.
- E. Restore an Oracle RMAN backup directly into Aurora PostgreSQL.

---

### Q15
**Task:** 4.3 · **Difficulty:** medium

A company is migrating an on-premises PostgreSQL 16 database to Amazon RDS for PostgreSQL 16. A team member suggests running the AWS Schema Conversion Tool first. What should a solutions architect advise?

- A. SCT is required for every DMS migration.
- B. SCT is not needed for a homogeneous migration; use native tools or AWS DMS to migrate the data.
- C. SCT must be used because RDS for PostgreSQL uses a different storage engine.
- D. SCT should be used to convert the data, and DMS only for the schema.

---

### Q16
**Task:** 2.2 · **Difficulty:** medium

A company runs a long-running AWS DMS task that continuously replicates changes from an on-premises database to Amazon Aurora. It needs the replication to continue if the Availability Zone that hosts the replication instance fails. What should the company do?

- A. Create a second DMS task in another AZ that replicates the same tables.
- B. Use an Aurora read replica as the DMS target.
- C. Take snapshots of the replication instance every hour.
- D. Enable Multi-AZ on the DMS replication instance so that a synchronous standby in another AZ takes over.

---

### Q17
**Task:** 4.3 · **Difficulty:** hard

A company must migrate a 5 TB on-premises Microsoft SQL Server database to Amazon RDS for SQL Server. The application can tolerate no more than a few minutes of downtime. A Site-to-Site VPN connection to AWS already exists. Which combination of steps meets these requirements? (Choose two.)

- A. Run an AWS DMS task with full load and ongoing replication (CDC) from the on-premises database to RDS.
- B. Take a native full backup, upload it to S3, restore it to RDS, and switch the application once the restore finishes.
- C. Convert the schema with AWS SCT to a different engine.
- D. Ship the database files on removable drives and accept the resulting days of lag.
- E. When CDC latency is near zero, stop writes on the source, let the remaining changes apply, and point the application at RDS.

---

### Q18
**Task:** 4.3 · **Difficulty:** medium

A company wants to move an Amazon RDS for MySQL DB instance to Amazon Aurora MySQL with the shortest possible application downtime. Which approach should it use?

- A. Create an Aurora read replica of the RDS for MySQL instance, wait until replica lag reaches zero, then promote the Aurora replica and repoint the application.
- B. Take a manual snapshot, restore it as an Aurora MySQL cluster, and repoint the application.
- C. Export the database with mysqldump and import it into a new Aurora cluster.
- D. Modify the RDS instance's engine type to Aurora MySQL in place.

---

### Q19
**Task:** 4.3 · **Difficulty:** medium

A company has a 3 TB self-managed MySQL database in its data center and wants to create an Amazon Aurora MySQL cluster from it as quickly as possible. A short outage for the initial copy is acceptable. Which approach is fastest?

- A. Use mysqldump to export the database and replay it into Aurora.
- B. Use AWS Application Migration Service to copy the server.
- C. Create a physical backup with Percona XtraBackup, upload it to Amazon S3, and restore an Aurora MySQL cluster from the S3 backup.
- D. Use AWS SCT to convert the MySQL schema to Aurora.

---

### Q20
**Task:** 4.3 · **Difficulty:** medium

A team has exported tables from an external PostgreSQL database to files in Amazon S3. It wants to load these files into a new Amazon Aurora PostgreSQL cluster without provisioning extra servers. Which feature should it use?

- A. Aurora zero-ETL integration with Amazon Redshift.
- B. The `aws_s3` extension in Aurora PostgreSQL to import data from Amazon S3.
- C. Amazon S3 Batch Operations with a PUT copy job to Aurora.
- D. AWS DataSync with an Aurora location.

---

### Q21
**Task:** 2.2 · **Difficulty:** easy

A company protects EC2 instances, EBS volumes, RDS databases, DynamoDB tables, and EFS file systems with a mix of custom scripts. It wants a single managed service to schedule, retain, and monitor backups of all these resources. Which service should it use?

- A. Amazon Data Lifecycle Manager.
- B. AWS Elastic Disaster Recovery.
- C. AWS Storage Gateway.
- D. AWS Backup.

---

### Q22
**Task:** 1.3 · **Difficulty:** medium

A financial company must keep backups for 7 years in a write-once-read-many (WORM) state. No user, including the root user of the account, may delete the backups or shorten their retention once the configuration is final. Which solution meets this requirement?

- A. AWS Backup Vault Lock in compliance mode on the backup vault.
- B. AWS Backup Vault Lock in governance mode on the backup vault.
- C. An IAM policy that denies `backup:DeleteRecoveryPoint` to all IAM users.
- D. An SCP that denies backup deletion in the account.

---

### Q23
**Task:** 1.3 · **Difficulty:** medium

A company wants to protect its AWS Backup vault against accidental deletion of recovery points by most staff. However, a small team of backup administrators must still be able to change or remove the protection if retention requirements change. Which configuration meets these requirements?

- A. Vault Lock in compliance mode with a 72-hour grace time.
- B. S3 Object Lock on the vault.
- C. Vault Lock in governance mode, with only the backup administrators granted the IAM permissions to change or delete the lock.
- D. A logically air-gapped vault with no recovery account.

---

### Q24
**Task:** 1.3 · **Difficulty:** hard

A company is worried that attackers could take over an AWS account and delete both its workloads and its backups. It wants to be able to restore backups even if the account that owns the workloads is compromised, and the backups must be immutable. Which solution meets these requirements with the LEAST operational overhead?

- A. Store backups in a standard backup vault in the same account and enable MFA for the root user.
- B. Use AWS Backup cross-account copy to send recovery points to a vault in a separate recovery account in the organization, and lock that vault with AWS Backup Vault Lock in compliance mode.
- C. Export all backups to an S3 bucket in the same account with versioning enabled.
- D. Increase backup frequency to every hour.

---

### Q25
**Task:** 2.2 · **Difficulty:** hard

A company uses AWS Organizations. Each workload account has an AWS Backup plan. The security team wants every recovery point also copied automatically into a vault in a central backup account. Which combination of steps is required? (Choose three.)

- A. Turn on cross-account backup in the AWS Backup settings of the organization's management account.
- B. Add a copy rule to each backup plan that targets the vault ARN in the central backup account.
- C. Share the AWS managed key `aws/backup` with the central backup account.
- D. Add a vault access policy to the destination vault in the central account that allows the organization's accounts to copy recovery points into it.
- E. Configure S3 Cross-Region Replication from each account to the central account.

---

### Q26
**Task:** 4.1 · **Difficulty:** medium

A company must keep monthly backups of its Amazon EFS file systems for 7 years. Backups older than 90 days are almost never restored. Which AWS Backup configuration is MOST cost-effective?

- A. A backup rule with a lifecycle that transitions recovery points to cold storage after 90 days and deletes them after 7 years.
- B. A backup rule with warm storage retention of 7 years.
- C. Daily backups with 7-year retention in warm storage.
- D. Manual EFS-to-S3 copies with S3 Standard storage.

---

### Q27
**Task:** 2.2 · **Difficulty:** easy

Development teams create new EC2 instances and RDS databases every week. The operations team wants all production resources backed up automatically without editing the backup plan each time. Which approach meets this requirement?

- A. Ask each team to start an on-demand backup after creating a resource.
- B. Add each new resource ARN to the backup plan in a weekly change window.
- C. Assign resources to the AWS Backup plan by tag, for example `backup=prod`, and enforce the tag through policy.
- D. Use Amazon Data Lifecycle Manager for RDS.

---

### Q28
**Task:** 2.2 · **Difficulty:** medium

A company needs to restore an Amazon RDS database to the state it was in at 10:42 yesterday, after a faulty deployment corrupted data at 10:45. Backups are managed by AWS Backup. Which feature makes this possible?

- A. Daily snapshot backups only.
- B. Continuous backup with point-in-time recovery (PITR) in AWS Backup.
- C. RDS Multi-AZ failover.
- D. A cross-Region read replica.

---

### Q29
**Task:** 2.2 · **Difficulty:** medium

An auditor asks a company to prove regularly that its AWS backups can really be restored, not only that backup jobs succeed. The company wants this done automatically with the least effort. Which solution meets this requirement?

- A. Write a monthly runbook for engineers to restore a random backup manually.
- B. Enable AWS Backup Vault Lock.
- C. Check AWS Backup job status in CloudWatch every day.
- D. Configure AWS Backup restore testing plans that periodically restore selected recovery points and validate them.

---

### Q30
**Task:** 2.2 · **Difficulty:** easy

Before migrating its data center, a company wants to collect server configuration, CPU and memory utilization, and dependencies between servers so that it can plan migration waves. The company is an existing AWS Application Discovery Service customer. How should it use the service?

- A. To replicate servers to AWS at the block level.
- B. To convert database schemas.
- C. To create backups of on-premises VMs.
- D. To gather inventory, utilization, and dependency data about on-premises servers for migration planning.

---

### Q31
**Task:** 2.2 · **Difficulty:** medium

A company uses AWS Application Discovery Service. For a set of critical Linux and Windows servers, it needs details of running processes and the network connections between servers to build an accurate dependency map. Which collection method should it use for these servers?

- A. The Agentless Collector deployed in VMware vCenter.
- B. Manual import of a CSV inventory file.
- C. The AWS Application Discovery Agent installed on each server.
- D. AWS Config inventory.

---

### Q32
**Task:** 2.2 · **Difficulty:** easy

A company must move 300 on-premises Windows and Linux servers to Amazon EC2 with as little change as possible and only minutes of downtime per application at cutover. Which service should it use?

- A. AWS Database Migration Service.
- B. AWS Application Migration Service (AWS MGN).
- C. AWS DataSync.
- D. AWS Elastic Beanstalk.

---

### Q33
**Task:** 2.2 · **Difficulty:** medium

A company is using AWS Application Migration Service (AWS MGN) for a rehost migration. How does the service minimize downtime at cutover?

- A. It copies a VM image once per night and launches it during the maintenance window.
- B. It converts applications into containers on Amazon ECS before cutover.
- C. It requires the source servers to be shut down before replication starts.
- D. It continuously replicates source disks at the block level to a staging area, lets you launch test instances, and launches cutover instances from the up-to-date replicated data.

---

### Q34
**Task:** 2.2 · **Difficulty:** easy

A company runs thousands of VMs on VMware vSphere on premises. It wants to extend capacity into AWS quickly while its operations team keeps using vCenter and its existing VMware tools and skills. Which solution meets these requirements?

- A. VMware Cloud on AWS.
- B. Amazon ECS Anywhere.
- C. AWS Outposts with Amazon EKS.
- D. Rebuilding every VM as an EC2 instance from a new AMI.

---

### Q35
**Task:** 4.1 · **Difficulty:** medium

A company has a few VMware VM images of a legacy appliance. It wants to turn them into AMIs to launch on Amazon EC2, and later be able to export EC2 instances back to its on-premises virtualization platform if needed. Which service should it use?

- A. AWS Elastic Disaster Recovery.
- B. AWS Backup.
- C. VM Import/Export.
- D. EC2 Image Builder.

---

### Q36
**Task:** 4.1 · **Difficulty:** medium

A company plans to move 200 TB of archive data to Amazon S3 over its existing 100 Mbps internet connection, which it could use fully. Approximately how long would the transfer take?

- A. About 2 days.
- B. About 185 days.
- C. About 18 days.
- D. About 3 weeks.

---

### Q37
**Task:** 4.1 · **Difficulty:** hard

A company has 400 TB of file data on NFS servers on premises and an existing, mostly idle 10 Gbps AWS Direct Connect connection. The data must be in Amazon S3 within three weeks, changes made during the migration must be synchronized incrementally, and transfers must be verified and encrypted. Which solution meets these requirements with the LEAST operational overhead?

- A. Use a script that runs `aws s3 sync` from one on-premises server over the internet.
- B. Order a 1 Gbps Direct Connect connection and wait for it to be provisioned.
- C. Use AWS Storage Gateway Tape Gateway to archive the data to S3 Glacier.
- D. Use AWS DataSync agents on premises with tasks that copy over the Direct Connect connection to S3, then run incremental tasks until cutover.

---

### Q38
**Task:** 2.2 · **Difficulty:** medium

A company has already migrated its servers to AWS. It now wants protection against a Regional failure for 50 EC2-based applications in us-east-1, with an RPO of seconds and an RTO of minutes, and without running full-size copies of the servers in us-west-2. Which service fits best?

- A. AWS Elastic Disaster Recovery with cross-Region replication from us-east-1 to us-west-2.
- B. AWS Application Migration Service.
- C. Daily AMI copies to us-west-2.
- D. EC2 Auto Recovery with CloudWatch alarms.

---

### Q39
**Task:** 4.1 · **Difficulty:** hard

A company runs a non-critical internal application in one Region. In a Regional disaster it can tolerate an RTO of 8 hours and an RPO of 24 hours. The company wants the lowest-cost DR design. Which combination of actions should it take? (Choose two.)

- A. Use AWS Backup to copy daily EBS and RDS backups to a second Region.
- B. Run a scaled-down warm standby copy of the application in the second Region.
- C. Keep the infrastructure definition in AWS CloudFormation templates so the environment can be recreated in the second Region.
- D. Deploy active-active in both Regions with Route 53 latency routing.
- E. Add an Aurora Global Database secondary cluster in the second Region.

---

### Q40
**Task:** 4.3 · **Difficulty:** medium

A company wants to stream ongoing inserts and updates from its on-premises Oracle database to an analytics pipeline on AWS in near real time, without changing the application. Which solution meets this requirement?

- A. Use AWS Application Migration Service to replicate the Oracle server.
- B. Use AWS DataSync to copy the Oracle data files every 5 minutes.
- C. Use AWS DMS with change data capture and an Amazon Kinesis Data Streams target endpoint.
- D. Use AWS Backup to take continuous backups of the Oracle database.

---

### Q41
**Task:** 2.2 · **Difficulty:** medium

A company runs a warm standby in us-west-2: a small Auto Scaling group behind an ALB and an Aurora Global Database secondary cluster. The primary Region, us-east-1, has just failed. Which sequence of actions completes the failover?

- A. Restore the latest Aurora snapshot in us-west-2, launch instances from AMIs, then create a Route 53 record.
- B. Promote the Aurora secondary cluster in us-west-2 to be the writer, scale out the us-west-2 Auto Scaling group to production capacity, and let Route 53 failover routing send traffic to us-west-2.
- C. Enable Multi-AZ on the us-west-2 cluster and wait for us-east-1 to recover.
- D. Copy the us-east-1 Auto Scaling group to us-west-2 with AWS Backup.

---

### Q42
**Task:** 1.3 · **Difficulty:** medium

An AWS Backup plan copies encrypted EBS and RDS recovery points from eu-west-1 to eu-north-1. The copy jobs must produce encrypted recovery points in eu-north-1. What must be configured?

- A. Nothing; the copies keep using the eu-west-1 KMS key.
- B. The destination backup vault in eu-north-1 with a KMS key in eu-north-1 that is used to encrypt the copies.
- C. A multi-Region KMS key is mandatory for every cross-Region copy.
- D. Unencrypted copies, which are then encrypted with S3 default encryption.

---

### Q43
**Task:** 4.3 · **Difficulty:** easy

A company wants to move its on-premises Teradata data warehouse to Amazon Redshift. Which AWS tool converts the data warehouse schema and SQL to Redshift-compatible code?

- A. AWS Application Migration Service.
- B. AWS DataSync.
- C. Amazon Redshift Spectrum.
- D. AWS Schema Conversion Tool (AWS SCT).

---

### Q44
**Task:** 4.3 · **Difficulty:** medium

A team migrates several databases with AWS DMS. The workloads vary widely, and the team does not want to choose, size, or scale replication instances. Which option meets this requirement?

- A. Use the largest replication instance class for every task.
- B. Use AWS DMS Serverless, which provisions and scales replication capacity automatically.
- C. Use AWS Glue jobs instead of DMS for change data capture.
- D. Enable Multi-AZ on a small replication instance.

---

### Q45
**Task:** 2.2 · **Difficulty:** medium

Which statement correctly describes the difference between the pilot light and warm standby DR strategies?

- A. In pilot light, the core data is replicated but application servers are not running; in warm standby, a scaled-down but fully functional copy of the whole workload is always running.
- B. In pilot light, the whole workload runs at full capacity; in warm standby, only backups are kept.
- C. Pilot light has a lower RTO than warm standby.
- D. Warm standby does not replicate data; pilot light does.

---

### Q46
**Task:** 2.2 · **Difficulty:** hard

A company is designing a multi-Region active-active architecture so that users in North America and Europe are each served from a nearby Region, and either Region can take all traffic if the other fails. Which combination of services supports this design? (Choose three.)

- A. Amazon DynamoDB global tables for application data.
- B. Amazon Route 53 latency-based routing with health checks.
- C. Amazon RDS Multi-AZ deployments as the cross-Region data layer.
- D. Amazon S3 Cross-Region Replication between buckets in the two Regions.
- E. A single NAT gateway shared by both Regions.
- F. Daily EBS snapshots as the main data replication method.

---

### Q47
**Task:** 2.2 · **Difficulty:** medium

A company's on-premises data center connects to AWS through a single AWS Direct Connect connection that carries DMS replication and DR traffic. The company wants a low-cost backup path in case the Direct Connect connection fails. Which solution meets this requirement?

- A. A second Direct Connect connection at the same location.
- B. VPC peering between the data center and the VPC.
- C. An AWS Site-to-Site VPN connection over the internet as a backup to Direct Connect.
- D. AWS Global Accelerator.

---

### Q48
**Task:** 2.2 · **Difficulty:** easy

A single-instance legacy application runs on an EBS-backed EC2 instance. The company wants the instance to be recovered automatically onto healthy hardware, keeping its instance ID, private IP address, and Elastic IP address, if the underlying host fails. Which solution meets this requirement?

- A. Use AWS Elastic Disaster Recovery to a second Region.
- B. Use the EC2 automatic recovery feature, or a CloudWatch alarm on the StatusCheckFailed_System metric with the EC2 recover action.
- C. Put the instance in an Auto Scaling group with a desired capacity of 2.
- D. Take an hourly AMI with AWS Backup.

---

### Q49
**Task:** 4.1 · **Difficulty:** medium

A company needs an RPO of 1 hour for the EBS volumes of an application, with copies stored in another Region for DR, while keeping costs low. Which solution meets these requirements with the LEAST effort?

- A. Run AWS Elastic Disaster Recovery on every instance.
- B. Use RAID 1 across two EBS volumes in different Regions.
- C. Create an AWS Backup plan with an hourly backup rule and a copy rule to a vault in the DR Region.
- D. Use a scheduled script that copies each volume's data to S3 every hour.

---

### Q50
**Task:** 2.2 · **Difficulty:** medium

A company stores critical documents in an S3 bucket in us-east-1. For DR, a copy of every new object must be in us-west-2, and the company needs a predictable replication time backed by an SLA, with metrics on pending replication. Which solution meets this requirement?

- A. S3 Cross-Region Replication with S3 Replication Time Control (S3 RTC) enabled.
- B. S3 Same-Region Replication with versioning.
- C. A nightly AWS Backup copy job for the bucket.
- D. S3 Transfer Acceleration on the source bucket.

---

### Q51
**Task:** 4.3 · **Difficulty:** medium

Before committing to migrate a large SQL Server database to Aurora PostgreSQL, a company wants an estimate of how much of the schema and code can be converted automatically and how much manual effort will be needed. Which tool provides this?

- A. AWS DMS premigration assessment for data validation.
- B. A database migration assessment report from AWS SCT (or DMS Schema Conversion).
- C. AWS Application Discovery Service.
- D. AWS Trusted Advisor.

---

### Q52
**Task:** 2.2 · **Difficulty:** medium

Developers want to test their applications on premises on the same Linux distribution they use on Amazon EC2, running it as a VM on their existing KVM and VMware hypervisors. Which option meets this requirement?

- A. Use VM Import/Export to export an Amazon Linux instance to each developer laptop every day.
- B. Use AWS Outposts servers for every developer.
- C. Run Amazon WorkSpaces with Linux.
- D. Download the official Amazon Linux virtual machine images for KVM or VMware and run them on premises.

---

### Q53
**Task:** 1.3 · **Difficulty:** hard

Yesterday, an administrator applied an AWS Backup Vault Lock in compliance mode with a 7-day grace time. Today the team realizes that the minimum retention value is wrong. What can the team do?

- A. Nothing; compliance mode can never be changed after it is applied.
- B. Ask AWS Support to remove the lock.
- C. Because the grace time has not ended, delete or change the Vault Lock configuration, then apply the correct one.
- D. Switch the lock to governance mode, which is always allowed.

---

### Q54
**Task:** 4.1 · **Difficulty:** medium

A company that is an existing AWS Snowball Edge customer must move 80 TB from a remote research site to Amazon S3 within two weeks. The site's only network link is 20 Mbps and cannot be upgraded in time. Which solution meets these requirements?

- A. Use AWS DataSync over the 20 Mbps link.
- B. Set up a Site-to-Site VPN and use the AWS CLI to upload the data.
- C. Order AWS Snowball Edge Storage Optimized devices, copy the data on site, and ship them back to AWS for import into S3.
- D. Order a 10 Gbps Direct Connect connection at the remote site.

---

### Q55
**Task:** 4.3 · **Difficulty:** hard

Which statements about AWS Database Migration Service are correct? (Choose two.)

- A. The source database remains fully operational during the migration.
- B. AWS SCT must be run before every DMS task, even for same-engine migrations.
- C. The standby replication instance in a Multi-AZ deployment can be used to run additional tasks.
- D. DMS supports change data capture for continuous replication after the full load.
- E. DMS can migrate data only into AWS, never from AWS to an on-premises database.

---

### Q56
**Task:** 1.3 · **Difficulty:** hard

A company wants its AWS backups to survive a ransomware attack in which an attacker gains administrator access to the production account. Which combination of measures should it implement? (Choose two.)

- A. Apply AWS Backup Vault Lock in compliance mode so that recovery points cannot be deleted before their retention ends.
- B. Copy recovery points to a vault in a separate account (or a logically air-gapped vault) that production administrators cannot manage.
- C. Keep all backups in the production account and rely on an IAM deny policy for backup deletion.
- D. Increase the backup frequency from daily to hourly.
- E. Shorten backup retention so that fewer recovery points exist to be encrypted.

---
