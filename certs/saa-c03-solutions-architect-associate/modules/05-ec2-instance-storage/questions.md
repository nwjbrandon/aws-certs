# Questions: EC2 Instance Storage: EBS, AMI, Instance Store, EFS

SAA-C03 · Module 05 · 62 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 4.1 · **Difficulty:** easy

A company has 200 gp2 volumes of 1 TiB each attached to production instances. Monitoring shows none of them needs more than 3,000 IOPS or 125 MiB/s. The company wants to lower storage cost without downtime. What should the solutions architect do?

- A. Modify the volumes to gp3 using Elastic Volumes while they remain attached.
- B. Snapshot each volume, delete it, and restore the snapshot as an sc1 volume.
- C. Modify the volumes to io1 with 3,000 provisioned IOPS.
- D. Detach each volume and attach a smaller gp2 volume in its place.

---

### Q2
**Task:** 3.1 · **Difficulty:** medium

An OLTP database on a single EC2 instance needs 150,000 IOPS on one volume, consistent sub-millisecond latency, and the highest durability EBS offers. Which volume type meets these requirements?

- A. gp3 with maximum provisioned IOPS
- B. io1 with maximum provisioned IOPS
- C. io2 Block Express
- D. st1

---

### Q3
**Task:** 4.1 · **Difficulty:** medium

A log analytics application reads 10 TiB of data sequentially in large blocks every hour and needs about 400 MiB/s of throughput. IOPS requirements are low. Which EBS volume type is the MOST cost-effective?

- A. gp3 with 400 MiB/s provisioned throughput
- B. st1
- C. sc1
- D. io2

---

### Q4
**Task:** 4.1 · **Difficulty:** easy

A company must keep 12 TiB of rarely read archive files on an EBS volume attached to a file server. The files are scanned about once a week. The goal is the lowest possible storage cost on EBS. Which volume type should be used?

- A. gp2
- B. st1
- C. gp3
- D. sc1

---

### Q5
**Task:** 3.1 · **Difficulty:** easy

An engineer tries to launch an instance with an st1 volume as the root device to save money and the launch fails. Which root volume type should the engineer use for a low-cost general-purpose boot volume?

- A. gp3
- B. sc1
- C. Instance store
- D. A larger st1 volume

---

### Q6
**Task:** 3.1 · **Difficulty:** easy

A video transcoding service needs a local scratch area with the highest possible random I/O performance. Intermediate files can be regenerated from source objects in Amazon S3 if they are lost. Which storage option is the BEST fit?

- A. io2 Block Express EBS volume
- B. NVMe instance store volumes on a storage-optimized instance
- C. Amazon EFS with Max I/O performance mode
- D. gp3 EBS volume with 80,000 provisioned IOPS

---

### Q7
**Task:** 3.1 · **Difficulty:** easy

A team stores session files on an instance store volume. After the instance was stopped and started for maintenance, all files were gone. What explains this?

- A. Instance store volumes are deleted when the instance is rebooted.
- B. Instance store data is automatically moved to an EBS snapshot on stop.
- C. Instance store is ephemeral; data does not survive a stop, hibernate or termination.
- D. The instance store volume was detached and must be reattached.

---

### Q8
**Task:** 3.1 · **Difficulty:** easy

An EBS data volume is attached to an instance in us-east-1a. The application must move to an instance in us-east-1b with the same data. What should the solutions architect do?

- A. Detach the volume and attach it to the instance in us-east-1b.
- B. Enable Multi-Attach on the volume and attach it to both instances.
- C. Change the volume's Availability Zone attribute with Elastic Volumes.
- D. Create a snapshot of the volume and create a new volume from it in us-east-1b.

---

### Q9
**Task:** 3.1 · **Difficulty:** medium

A company wants to be able to launch its application servers in eu-west-1 if us-east-1 becomes unavailable. The servers are built from a custom AMI with EBS snapshots. What must the company do?

- A. Nothing; AMIs are global and can be launched in any Region.
- B. Copy the AMI to eu-west-1, which also copies its backing snapshots.
- C. Share the AMI with the eu-west-1 Region using launch permissions.
- D. Enable cross-Region replication on the snapshots' S3 bucket.

---

### Q10
**Task:** 3.1 · **Difficulty:** medium

A clustered Linux application on four Nitro instances in one Availability Zone needs concurrent read/write access to the same block device. The application includes a cluster-aware file system. Which solution meets these requirements?

- A. An io2 volume with Multi-Attach enabled, attached to all four instances
- B. A gp3 volume with Multi-Attach enabled, attached to all four instances
- C. An st1 volume shared through NFS from one instance
- D. Four separate gp3 volumes synchronized with a cron job

---

### Q11
**Task:** 3.1 · **Difficulty:** medium

A company wants instances in three Availability Zones to read and write the same set of files concurrently. A proposal to use an EBS Multi-Attach volume was rejected. Which service should the solutions architect recommend for Linux instances?

- A. An io2 Multi-Attach volume in each Availability Zone
- B. Instance store volumes replicated with rsync
- C. Amazon EFS with mount targets in each Availability Zone
- D. EBS snapshots copied to each Availability Zone every hour

---

### Q12
**Task:** 3.1 · **Difficulty:** medium

Which statements about EBS Multi-Attach are correct? (Choose two.)

- A. It is supported on gp3 and st1 volumes.
- B. It is supported on io1 and io2 volumes.
- C. It lets one volume attach to instances in different Availability Zones.
- D. A volume can be attached to up to 16 Nitro-based instances in the same Availability Zone.
- E. Standard file systems such as XFS and ext4 are safe for concurrent writes from all instances.

---

### Q13
**Task:** 1.3 · **Difficulty:** medium

An audit finds an unencrypted EBS data volume attached to a production instance. The volume must be encrypted with a customer managed AWS KMS key. What is the correct approach?

- A. Enable encryption on the volume with Elastic Volumes.
- B. Turn on EBS encryption by default; existing volumes become encrypted automatically.
- C. Create a snapshot, copy it with encryption using the KMS key, create a volume from the copy, and replace the original volume.
- D. Install an OS-level agent that encrypts the volume in place, then mark it as encrypted in EC2.

---

### Q14
**Task:** 1.3 · **Difficulty:** easy

A security policy requires that every new EBS volume and snapshot copy in an account be encrypted, without depending on engineers to choose encryption. Which action satisfies this with the LEAST effort?

- A. Enable EBS encryption by default in each Region the account uses.
- B. Add a CloudWatch alarm that fires when an unencrypted volume is created.
- C. Require engineers to use launch templates that set encryption.
- D. Run a nightly Lambda function that deletes unencrypted volumes.

---

### Q15
**Task:** 1.3 · **Difficulty:** medium

A company must share an encrypted EBS snapshot with a partner account. The snapshot was encrypted with the AWS managed key aws/ebs. Sharing fails. What should the solutions architect do?

- A. Make the snapshot public so the partner can copy it.
- B. Share the aws/ebs key with the partner account.
- C. Decrypt the snapshot in place and then share it.
- D. Copy the snapshot and re-encrypt it with a customer managed key, share that key with the partner in its key policy, and share the copy.

---

### Q16
**Task:** 1.3 · **Difficulty:** medium

When EBS encryption is enabled for a volume, which data is encrypted? (Choose three.)

- A. Data at rest inside the volume
- B. Data moving between the volume and the instance
- C. Objects the application later uploads to Amazon S3
- D. All snapshots created from the volume
- E. Individual database columns at the application layer
- F. Data held in the instance's RAM

---

### Q17
**Task:** 4.1 · **Difficulty:** medium

A regulated company must keep monthly full EBS snapshots of a database for 7 years. The snapshots are almost never restored, and a restore can take up to 3 days. Which option is MOST cost-effective?

- A. Keep the snapshots in the standard snapshot tier.
- B. Move the snapshots to the EBS Snapshots Archive tier.
- C. Create AMIs from the snapshots and deregister them.
- D. Restore each snapshot to an sc1 volume and keep the volumes.

---

### Q18
**Task:** 4.1 · **Difficulty:** hard

A company keeps monthly EBS snapshots for 10 years. Snapshots from the last 3 months must be restorable within minutes for operational recovery. Older snapshots are kept only for audits and can take days to restore. Which approach is MOST cost-effective with the LEAST operational overhead?

- A. Archive every snapshot as soon as it is created.
- B. Keep all snapshots in the standard tier and enable Fast Snapshot Restore on them.
- C. Use an Amazon Data Lifecycle Manager policy that keeps recent snapshots in the standard tier and archives them after 3 months.
- D. Copy every snapshot to another Region and delete the originals.

---

### Q19
**Task:** 1.3 · **Difficulty:** easy

An engineer accidentally deleted several EBS snapshots that were needed for recovery. The company wants to be able to recover deleted snapshots for 14 days in the future. What should the solutions architect configure?

- A. EBS Snapshots Archive
- B. Fast Snapshot Restore
- C. AWS CloudTrail data events for EBS
- D. A Recycle Bin retention rule for EBS snapshots

---

### Q20
**Task:** 3.1 · **Difficulty:** medium

During disaster recovery tests, databases on volumes restored from snapshots perform poorly for the first hour because blocks are loaded from the snapshot on first access. The company needs full performance immediately after restore for a few critical snapshots. What should be done?

- A. Enable Fast Snapshot Restore on those snapshots in the target Availability Zones.
- B. Move the snapshots to the archive tier.
- C. Restore the snapshots to st1 volumes.
- D. Increase the provisioned IOPS on the restored volumes.

---

### Q21
**Task:** 3.1 · **Difficulty:** easy

New instances in an Auto Scaling group take 20 minutes to become ready because a user data script installs packages and the application at boot. Which change reduces launch time the MOST?

- A. Use a larger instance type.
- B. Build a golden AMI with the software pre-installed and use it in the launch template.
- C. Move the user data script to an S3 bucket.
- D. Attach an EFS file system that holds the install packages.

---

### Q22
**Task:** 3.1 · **Difficulty:** easy

A team created a custom AMI in us-east-1. Engineers in ap-southeast-2 cannot see it in their console. What should be done so they can launch instances from it in ap-southeast-2?

- A. Make the AMI public.
- B. Share the AMI with the engineers' IAM users.
- C. Copy the AMI to ap-southeast-2.
- D. Create a snapshot of the AMI and attach it in ap-southeast-2.

---

### Q23
**Task:** 4.1 · **Difficulty:** medium

A team deregistered 300 old AMIs to cut costs, but the EBS snapshot charges did not change. Why?

- A. Deregistered AMIs remain billed for 30 days.
- B. AMI charges are separate from snapshot charges and continue until the account is closed.
- C. Snapshots move to the Recycle Bin automatically for 1 year.
- D. Deregistering an AMI does not delete its backing snapshots; they must be deleted separately.

---

### Q24
**Task:** 3.1 · **Difficulty:** medium

An application writes audit data to the root EBS volume. Compliance requires that this volume be kept after the instance is terminated by an Auto Scaling scale-in event. What should be configured?

- A. Enable termination protection on the instance.
- B. Set DeleteOnTermination to false for the root volume in the launch template.
- C. Take a snapshot of the root volume once a week.
- D. Use an instance store root volume.

---

### Q25
**Task:** 4.1 · **Difficulty:** easy

A company terminated 50 instances, but its EBS bill barely dropped. Each instance had a root volume and an extra data volume attached after launch with default settings. What is the reason?

- A. Root volumes are deleted on termination by default, but additional attached volumes are not.
- B. Neither root nor additional volumes are deleted on termination by default.
- C. EBS charges continue for 30 days after termination.
- D. Terminated instances keep their volumes until the AMI is deregistered.

---

### Q26
**Task:** 3.1 · **Difficulty:** medium

A gp3 data volume is almost full. The application must keep running. What is the correct way to add capacity?

- A. Stop the instance, detach the volume, and resize it.
- B. Create a new larger volume and use Multi-Attach to combine it with the old one.
- C. Increase the volume size with Elastic Volumes while it is in use, then extend the partition and file system in the operating system.
- D. Enable auto-scaling on the volume so it grows automatically.

---

### Q27
**Task:** 4.1 · **Difficulty:** medium

A 4 TiB gp3 data volume holds only 300 GiB of data. To standardize its fleet, the company wants this volume replaced by a 500 GiB gp3 volume with the same data. What should the solutions architect do?

- A. Decrease the volume size to 500 GiB with Elastic Volumes.
- B. Create a snapshot and restore it to a new 500 GiB volume.
- C. Change the volume type to sc1 and then reduce its size.
- D. Create a new 500 GiB gp3 volume, copy the data to it at the file system level, and swap the volumes.

---

### Q28
**Task:** 3.1 · **Difficulty:** medium

An engineer increases the IOPS of a gp3 volume and, a minute later, tries to change its throughput. The second request is rejected. What is the MOST likely reason?

- A. gp3 IOPS and throughput can be changed only when the volume is detached.
- B. A new modification cannot start until the previous modification on the same volume has completed.
- C. Elastic Volumes allows only one modification per volume per week.
- D. Throughput on gp3 is fixed at 125 MiB/s.

---

### Q29
**Task:** 3.1 · **Difficulty:** easy

A web application runs on Linux instances in an Auto Scaling group across three Availability Zones. Users upload images that every instance must be able to read immediately. Which storage should hold the uploads?

- A. Amazon EFS
- B. An io2 Multi-Attach volume
- C. Instance store volumes
- D. A gp3 volume on each instance

---

### Q30
**Task:** 3.1 · **Difficulty:** medium

A company runs a Windows-based application on several EC2 instances that need a shared SMB file share with Active Directory integration. Which service should the solutions architect choose?

- A. Amazon EFS
- B. EBS Multi-Attach with an io2 volume
- C. Amazon FSx for Windows File Server
- D. Instance store volumes shared through DFS

---

### Q31
**Task:** 4.1 · **Difficulty:** medium

An EFS file system stores 40 TB of project files. Analysis shows most files are not read again 30 days after creation, and files older than 90 days are opened only a few times a year. Users still need occasional access through the same file paths. Which change is MOST cost-effective?

- A. Move the files to an sc1 EBS volume attached to a file server.
- B. Configure EFS lifecycle management to move files to EFS Infrequent Access after 30 days and to EFS Archive after 90 days.
- C. Switch the file system to Provisioned throughput mode.
- D. Switch the file system to Max I/O performance mode.

---

### Q32
**Task:** 4.1 · **Difficulty:** medium

A development team needs a shared NFS file system for a test environment. The data can be recreated if an Availability Zone fails, and many files go untouched for weeks. Which configuration choices minimize cost? (Choose two.)

- A. Use Max I/O performance mode.
- B. Use Provisioned throughput mode set to the peak value.
- C. Add a lifecycle policy that moves files to Infrequent Access after a period without access.
- D. Create the file system with the One Zone storage class.
- E. Use the Regional (Standard) storage class with EFS Replication to another Region.

---

### Q33
**Task:** 3.1 · **Difficulty:** easy

An EFS file system serves a workload with spiky, unpredictable throughput that ranges from almost idle to several GiB/s. The team does not want to manage throughput settings. Which throughput mode should they use?

- A. Elastic
- B. Bursting
- C. Provisioned
- D. Max I/O

---

### Q34
**Task:** 4.1 · **Difficulty:** hard

A media workload reads from a 200 GiB EFS file system at a steady 800 MiB/s, 24 hours a day, every day. Bursting mode cannot sustain this rate for such a small file system. Which throughput configuration is generally the MOST cost-effective for this constant, predictable load?

- A. Bursting throughput with more data added as padding
- B. Elastic throughput, paying per GB transferred
- C. Provisioned throughput at 800 MiB/s
- D. Max I/O performance mode

---

### Q35
**Task:** 1.3 · **Difficulty:** medium

An EFS file system must be mountable only by instances in the application tier, which share the security group sg-app. How should access be restricted at the network level?

- A. Add a bucket policy to the file system that allows only sg-app.
- B. Attach a security group to each EFS mount target that allows inbound NFS (TCP 2049) only from sg-app.
- C. Create a network ACL that blocks port 443 to the mount targets.
- D. Disable the file system's DNS name so only IP-based mounts work.

---

### Q36
**Task:** 1.3 · **Difficulty:** medium

Three applications share one EFS file system. Each must be confined to its own directory and must always act as a specific POSIX user and group, no matter which user runs the client. What should the solutions architect use?

- A. Three separate security groups on the mount targets
- B. Three IAM roles with S3 bucket policies
- C. One mount target per application
- D. An EFS access point for each application, with an enforced root directory and POSIX identity

---

### Q37
**Task:** 1.3 · **Difficulty:** medium

A compliance rule requires that all data between EC2 clients and an EFS file system be encrypted in transit. Which solution meets this requirement?

- A. Mount the file system with the EFS mount helper using the TLS option, and add a file system policy that denies access when aws:SecureTransport is false.
- B. Enable encryption at rest on the file system.
- C. Use an S3 gateway endpoint for EFS traffic.
- D. Place the mount targets in private subnets.

---

### Q38
**Task:** 1.3 · **Difficulty:** medium

An existing EFS file system was created without encryption at rest. Policy now requires encryption at rest. What should the solutions architect do?

- A. Edit the file system and turn on encryption at rest.
- B. Enable encryption in transit with TLS mounts.
- C. Create a new EFS file system with encryption at rest enabled and copy the data, for example with AWS DataSync.
- D. Enable EBS encryption by default in the Region.

---

### Q39
**Task:** 3.1 · **Difficulty:** easy

Which statements describe Amazon EFS? (Choose two.)

- A. It uses the NFS protocol and works with Linux-based clients.
- B. It is the recommended shared file system for Windows SMB clients.
- C. You must provision the file system size in advance.
- D. A Regional file system is limited to a single Availability Zone.
- E. You pay for the storage you actually use, and capacity grows and shrinks automatically.

---

### Q40
**Task:** 3.1 · **Difficulty:** medium

A small 100 GiB gp2 volume serves a database that performs well in the morning but slows down every afternoon. CloudWatch shows the BurstBalance metric dropping to zero. Which change fixes the problem MOST cost-effectively?

- A. Move to an st1 volume.
- B. Modify the volume to gp3, which provides a baseline of 3,000 IOPS regardless of size.
- C. Modify the volume to io2 with 64,000 IOPS.
- D. Attach a second gp2 volume and enable Multi-Attach.

---

### Q41
**Task:** 4.1 · **Difficulty:** medium

An application needs a 200 GiB volume with 10,000 IOPS and 500 MiB/s throughput. Which option meets the requirement MOST cost-effectively?

- A. gp2 sized to 3,334 GiB to reach 10,000 IOPS
- B. io2 with 10,000 provisioned IOPS
- C. st1 sized to 1 TiB
- D. gp3 at 200 GiB with 10,000 IOPS and 500 MiB/s provisioned

---

### Q42
**Task:** 3.1 · **Difficulty:** medium

A financial company's core database requires the highest EBS durability available (a 0.001% annual failure rate) on a single-Availability-Zone volume. Which volume type should it use?

- A. io2
- B. io1
- C. gp3
- D. gp2

---

### Q43
**Task:** 4.1 · **Difficulty:** medium

A cost review of EBS shows hundreds of gp2 volumes and dozens of volumes in the available (unattached) state that no one has used for months. Which actions reduce cost? (Choose two.)

- A. Convert every volume to io2 to improve efficiency.
- B. Move database volumes to instance store to avoid EBS charges.
- C. Snapshot the unused unattached volumes if needed for retention, then delete the volumes.
- D. Enable Fast Snapshot Restore on all snapshots.
- E. Migrate the gp2 volumes to gp3.

---

### Q44
**Task:** 4.1 · **Difficulty:** hard

A company runs a distributed NoSQL database that keeps three replicas of every item on different nodes and rebuilds a node automatically when one fails. The database needs very high random IOPS at the lowest cost per IOPS. Which storage choice is BEST?

- A. io2 Block Express volumes on each node
- B. gp3 volumes with 80,000 IOPS on each node
- C. NVMe instance store on storage-optimized instances
- D. A shared EFS file system in Max I/O mode

---

### Q45
**Task:** 3.1 · **Difficulty:** easy

An instance with instance store volumes needs an OS patch that requires a reboot. What happens to the data on the instance store volumes?

- A. It is lost and must be restored from backup.
- B. It is moved to an EBS volume during the reboot.
- C. It is lost only if the instance changes host.
- D. It persists through the reboot.

---

### Q46
**Task:** 3.1 · **Difficulty:** medium

An engineer creates AMIs of a running database server with the no-reboot option. Instances launched from those AMIs sometimes show file system inconsistencies. What should the engineer do to get consistent AMIs?

- A. Stop the instance (or let EC2 reboot it) before creating the AMI, or flush and freeze application writes first.
- B. Create the AMI from an instance store volume instead.
- C. Enable Multi-Attach on the root volume.
- D. Encrypt the root volume before creating the AMI.

---

### Q47
**Task:** 3.1 · **Difficulty:** medium

A company wants daily snapshots of tagged EBS volumes, retained for 30 days, with each snapshot copied to a second Region for disaster recovery. The solution must have minimal operational overhead. Which actions should the solutions architect take? (Choose two.)

- A. Use AWS Config to create snapshots on a schedule.
- B. Create an Amazon Data Lifecycle Manager policy that targets the tag with a daily schedule and 30-day retention.
- C. Use AWS CloudTrail to trigger snapshots when volumes change.
- D. Run a cron job on each instance that calls the CreateSnapshot API.
- E. Add a cross-Region copy rule to the Data Lifecycle Manager policy.

---

### Q48
**Task:** 4.1 · **Difficulty:** medium

A company with many AWS accounts wants a central backup policy for EBS volumes and EFS file systems, with consistent schedules and retention managed from one place. Which service fits BEST?

- A. Amazon Data Lifecycle Manager in each account
- B. EBS Snapshots Archive
- C. AWS Backup with backup policies through AWS Organizations
- D. EFS Replication

---

### Q49
**Task:** 3.1 · **Difficulty:** medium

A volume has three snapshots: Monday (full), Tuesday and Wednesday (incremental). The Monday snapshot is deleted. What happens when the Wednesday snapshot is restored?

- A. Only blocks changed on Tuesday and Wednesday are restored.
- B. The restore fails because the base snapshot is missing.
- C. The restore succeeds only if the Tuesday snapshot is also restored first.
- D. The restored volume contains all the data, because EBS keeps any blocks still referenced by later snapshots.

---

### Q50
**Task:** 3.1 · **Difficulty:** hard

A team provisioned a gp3 volume with 1,000 MiB/s of throughput on a small general purpose instance, but the measured throughput never exceeds about 600 MiB/s. Volume metrics show no throttling at the volume level. What is the MOST likely cause?

- A. The instance type's maximum EBS bandwidth is lower than the volume's provisioned throughput.
- B. gp3 throughput is capped at 125 MiB/s per TiB of size.
- C. The volume must be converted to st1 to reach 1,000 MiB/s.
- D. The volume is not encrypted, which limits throughput.

---

### Q51
**Task:** 1.3 · **Difficulty:** medium

A company wants to control EBS encryption keys itself, including rotation, key policy and the ability to immediately make volumes unusable by disabling the key during an incident. Which key option should be used?

- A. The AWS managed key aws/ebs
- B. A customer managed AWS KMS key
- C. An AWS owned key
- D. An SSE-S3 key

---

### Q52
**Task:** 1.3 · **Difficulty:** medium

A security team is worried that someone could make an EBS snapshot public by mistake. They want an account-level guardrail in each Region. What should they enable?

- A. EBS encryption by default
- B. Recycle Bin retention rules
- C. Block public access for EBS snapshots
- D. Fast Snapshot Restore

---

### Q53
**Task:** 4.1 · **Difficulty:** hard

After an EFS lifecycle policy started moving files to Infrequent Access after 7 days, the monthly bill went up. Investigation shows that a reporting job reads many of those files again every two weeks. Which change BEST reduces cost while keeping lifecycle management?

- A. Disable lifecycle management and keep everything in EFS Standard.
- B. Switch the file system to One Zone.
- C. Change the throughput mode to Provisioned.
- D. Lengthen the transition period and enable the policy that moves files back to Standard on first access.

---

### Q54
**Task:** 1.3 · **Difficulty:** medium

A company copies an encrypted EBS snapshot from us-east-1 to eu-central-1 for disaster recovery. The snapshot is encrypted with a customer managed key in us-east-1. What must be specified during the copy?

- A. A KMS key in eu-central-1 to encrypt the snapshot copy
- B. The same us-east-1 key, because KMS keys are global
- C. No key, because the copy is decrypted during transfer
- D. An S3 bucket in eu-central-1 to hold the copy

---

### Q55
**Task:** 4.1 · **Difficulty:** medium

A team wants to enable a lifecycle policy that moves rarely accessed files to EFS Archive, but the option is not available for their file system, which uses Provisioned throughput. What must they do?

- A. Switch to Max I/O performance mode.
- B. Change the file system's throughput mode to Elastic.
- C. Convert the file system to One Zone.
- D. Enable EFS Replication first.

---

### Q56
**Task:** 3.1 · **Difficulty:** hard

A company is designing a Linux web fleet in an Auto Scaling group across three Availability Zones. Each instance needs a boot volume, a fast local scratch area for image thumbnails that can be regenerated, and access to a shared library of user uploads. Which storage choices meet these needs? (Choose three.)

- A. Amazon EFS for the shared user uploads
- B. sc1 volumes for the boot volumes
- C. gp3 volumes for the boot volumes
- D. Instance store volumes for the thumbnail scratch area
- E. A gp3 Multi-Attach volume for the shared user uploads
- F. st1 volumes for the boot volumes

---

### Q57
**Task:** 3.1 · **Difficulty:** medium

An application runs as Amazon ECS tasks on AWS Fargate and as AWS Lambda functions. Both must read and write the same set of files, which must persist after tasks stop. Which storage should be used?

- A. EBS gp3 volume with Multi-Attach
- B. Instance store on the Fargate hosts
- C. Amazon EFS
- D. An EBS snapshot shared with both services

---

### Q58
**Task:** 3.1 · **Difficulty:** medium

A content management system serves many small files from EFS and is sensitive to latency. Which EFS performance mode should be used?

- A. General Purpose
- B. Max I/O
- C. Provisioned
- D. Bursting

---

### Q59
**Task:** 3.1 · **Difficulty:** hard

A team restores a 4 TiB database volume from a snapshot before a planned migration. Fast Snapshot Restore is not enabled, and the budget does not allow it. The team wants the database to have full performance when it goes live tomorrow. What should they do?

- A. Increase the restored volume's IOPS to the maximum.
- B. Restore the snapshot into an st1 volume first.
- C. Copy the snapshot to another Region and restore it there.
- D. Initialize the volume before go-live by reading all blocks (for example with fio or dd), or specify a volume initialization rate when creating the volume.

---

### Q60
**Task:** 3.1 · **Difficulty:** medium

A company needs a disaster recovery copy of an EFS file system in another Region with a recovery point objective measured in minutes and minimal management effort. What should the solutions architect use?

- A. Nightly AWS Backup jobs copied to the other Region
- B. EFS Replication to a destination file system in the other Region
- C. An rsync cron job from an EC2 instance
- D. EBS snapshots of the instances that mount the file system

---

### Q61
**Task:** 1.3 · **Difficulty:** easy

A company's policy says encryption keys for data at rest must have key usage audited in AWS CloudTrail and a key policy that the security team writes. Which approach should be used for new EBS volumes?

- A. Use unencrypted volumes and encrypt data in the application.
- B. Use the AWS managed key aws/ebs and modify its key policy.
- C. Use a customer managed KMS key and set it as the default key for EBS encryption.
- D. Use instance store volumes, which are always encrypted with a customer key.

---

### Q62
**Task:** 3.1 · **Difficulty:** medium

Which statements about EC2 instance store are correct? (Choose two.)

- A. Instance store volumes can be detached and attached to another instance.
- B. Data on instance store survives an operating system reboot.
- C. You can create EBS snapshots of instance store volumes with the CreateSnapshot API.
- D. The cost of instance store is included in the instance price.
- E. Instance store data persists after the instance is stopped.

---
