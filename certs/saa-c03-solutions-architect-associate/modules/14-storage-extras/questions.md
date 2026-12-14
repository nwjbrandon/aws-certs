# Questions: Storage Extras: Snow Family, FSx, Storage Gateway, Transfer Family, DataSync

SAA-C03 · Module 14 · 60 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 3.5 · **Difficulty:** easy

A company, an existing AWS Snowball Edge customer, must move 300 TB of archived video from its data center to Amazon S3 within three weeks. Its internet connection is 500 Mbps and is shared with production traffic. Which solution meets the deadline?

- A. Order AWS Snowball Edge Storage Optimized devices, copy the data locally, and ship them back for import into S3.
- B. Use S3 Transfer Acceleration from the data center.
- C. Use AWS DataSync over the existing internet connection.
- D. Deploy an S3 File Gateway and copy the files to the share.

---

### Q2
**Task:** 3.5 · **Difficulty:** medium

A research vessel collects sensor data at sea for months with no reliable connectivity. The data must be filtered and run through an ML model on board, and the results brought back to AWS at the end of each voyage. The company is an existing AWS Snowball Edge customer. Which solution meets these requirements?

- A. Use AWS DataSync agents on the vessel to stream data to S3.
- B. Use Amazon EC2 instances in the nearest AWS Region.
- C. Use an S3 File Gateway on the vessel.
- D. Use Snowball Edge Compute Optimized devices to run EC2 instances for processing on board, then ship the devices to AWS for import into S3.

---

### Q3
**Task:** 4.1 · **Difficulty:** medium

A company is importing 80 TB of historical records with AWS Snowball Edge. The records must end up in the lowest-cost archival storage class and are rarely retrieved. What is the correct approach?

- A. Import into S3 Standard and keep it there for faster restores.
- B. Configure the Snowball job to import directly into an Amazon Glacier vault.
- C. Import into Amazon EFS and enable EFS Archive.
- D. Import the data into an S3 bucket, then use an S3 Lifecycle rule to transition the objects to S3 Glacier Deep Archive.

---

### Q4
**Task:** 3.5 · **Difficulty:** medium

A company that is an existing AWS Snowball Edge customer needs to move 400 TB of media from its office into Amazon S3 as quickly as possible. Its office network is slow. Company policy forbids staff from carrying the media off site themselves; the data must travel in tamper-resistant, AWS-tracked devices. Which AWS option meets these requirements?

- A. Use AWS Storage Gateway Tape Gateway.
- B. Order AWS Snowball Edge Storage Optimized devices, copy the data on site, and ship them back to AWS for import into S3.
- C. Book an AWS Data Transfer Terminal session and bring the company's drives to the terminal location.
- D. Use AWS Transfer Family SFTP over the office network.

---

### Q5
**Task:** 3.1 · **Difficulty:** easy

A company is migrating Windows-based applications that use shared folders over SMB with permissions managed through Microsoft Active Directory and NTFS ACLs. Which AWS storage service should the company use?

- A. Amazon FSx for Lustre
- B. Amazon EFS
- C. Amazon FSx for Windows File Server
- D. Amazon FSx for OpenZFS

---

### Q6
**Task:** 3.1 · **Difficulty:** medium

A company runs a business-critical Windows file share on Amazon FSx for Windows File Server. It must remain available if an Availability Zone fails. Which configuration meets this requirement?

- A. Deploy the file system as Multi-AZ.
- B. Deploy a Single-AZ file system and take daily backups.
- C. Deploy FSx for Lustre persistent instead.
- D. Use the HDD storage type.

---

### Q7
**Task:** 3.1 · **Difficulty:** medium

A genomics company runs short-lived analysis jobs on thousands of EC2 instances. Input data is stored in S3. Jobs need sub-millisecond latency and hundreds of GB/s of aggregate throughput. Results must be written back to S3, and the file system is deleted after each job. Which solution is MOST cost-effective?

- A. Amazon EFS with Max I/O mode
- B. Amazon FSx for Lustre persistent file system linked to S3
- C. Amazon FSx for Lustre scratch file system linked to the S3 bucket as a data repository
- D. Amazon FSx for Windows File Server with SSD storage

---

### Q8
**Task:** 3.1 · **Difficulty:** medium

A financial modeling team needs a Lustre file system for a project lasting 18 months. Data must survive the failure of a file server, and failed servers should be replaced automatically. Which deployment type should be chosen?

- A. FSx for Lustre scratch
- B. Amazon EBS gp3 volumes attached to each instance
- C. FSx for Windows File Server Single-AZ
- D. FSx for Lustre persistent

---

### Q9
**Task:** 3.1 · **Difficulty:** medium

A company is migrating from on-premises NetApp storage that serves the same datasets to Linux hosts over NFS, Windows hosts over SMB and database servers over iSCSI. It wants to keep using NetApp features such as SnapMirror and FlexClone. Which AWS service should it use?

- A. AWS Storage Gateway Volume Gateway
- B. Amazon EFS
- C. Amazon FSx for OpenZFS
- D. Amazon FSx for NetApp ONTAP

---

### Q10
**Task:** 3.1 · **Difficulty:** medium

A company runs Linux applications on an on-premises ZFS file server accessed over NFS. It wants to migrate to a managed AWS service with minimal changes and keep ZFS features such as snapshots and instant clones for test environments. Which service should it use?

- A. Amazon FSx for OpenZFS
- B. Amazon FSx for Lustre
- C. Amazon S3 with S3 File Gateway
- D. Amazon FSx for Windows File Server

---

### Q11
**Task:** 3.1 · **Difficulty:** easy

A company wants on-premises applications to read and write files over NFS and SMB, with the files stored as objects in Amazon S3 and recently used data cached locally. Which service should be used?

- A. AWS Storage Gateway S3 File Gateway
- B. Amazon FSx for Windows File Server
- C. AWS DataSync
- D. AWS Storage Gateway Volume Gateway

---

### Q12
**Task:** 3.1 · **Difficulty:** medium

A company wants to use AWS to expand its on-premises block storage capacity. Applications access iSCSI volumes, and only frequently accessed data needs low-latency local access; the full dataset can live in AWS. Which solution meets these requirements?

- A. Volume Gateway in stored mode
- B. Volume Gateway in cached mode
- C. S3 File Gateway
- D. Tape Gateway

---

### Q13
**Task:** 3.1 · **Difficulty:** medium

A hospital needs low-latency access to its entire imaging dataset on premises over iSCSI, but also wants off-site point-in-time backups in AWS that can be restored as Amazon EBS volumes for disaster recovery. Which solution meets these requirements?

- A. AWS DataSync scheduled hourly to Amazon EFS
- B. S3 File Gateway with an S3 lifecycle policy
- C. Volume Gateway in cached mode
- D. Volume Gateway in stored mode

---

### Q14
**Task:** 4.1 · **Difficulty:** easy

A company backs up to physical tape using commercial backup software. It wants to eliminate tape hardware and offsite tape storage without changing its backup processes. Which solution meets this requirement?

- A. Amazon FSx for Windows File Server
- B. S3 File Gateway
- C. AWS Storage Gateway Tape Gateway
- D. AWS DataSync

---

### Q15
**Task:** 4.1 · **Difficulty:** medium

A company uses Tape Gateway for backups. Tapes older than 30 days are rarely needed and only for legal requests, where a retrieval time of 12 to 48 hours is acceptable. Which action reduces storage costs the MOST?

- A. Keep all tapes in the virtual tape library in S3 Standard.
- B. Archive older tapes to the S3 Glacier Flexible Retrieval pool.
- C. Archive (eject) older virtual tapes to the S3 Glacier Deep Archive pool.
- D. Convert the tapes to EBS snapshots.

---

### Q16
**Task:** 3.5 · **Difficulty:** easy

A company exchanges files with external partners who use SFTP clients. The company wants the files stored in Amazon S3 and does not want to manage SFTP servers. Which service should be used?

- A. S3 File Gateway
- B. AWS Transfer Family with an SFTP endpoint
- C. AWS DataSync
- D. Amazon EC2 instances running an SFTP server with an S3 mount

---

### Q17
**Task:** 3.5 · **Difficulty:** medium

A company is moving an SFTP server to AWS Transfer Family. Partners authenticate today with usernames and passwords stored in the company's Microsoft Active Directory, and the company wants to keep that. Partners must continue to use the hostname sftp.example.com. Which steps should be taken? (Choose two.)

- A. Deploy an S3 File Gateway with SMB authentication.
- B. Create IAM users for every partner and distribute access keys.
- C. Create a DNS record for sftp.example.com that points to the Transfer Family server endpoint, for example in Route 53.
- D. Use Amazon Cognito user pools with the SAML protocol on port 22.
- E. Configure the Transfer Family server with AWS Directory Service for Microsoft Active Directory as the identity provider (or a custom identity provider that calls the directory).

---

### Q18
**Task:** 3.5 · **Difficulty:** medium

A company is migrating 50 TB from an on-premises NFS server to Amazon EFS over AWS Direct Connect. File permissions, timestamps and ownership must be preserved, and changes on the source must be synced nightly until cutover. Which solution meets these requirements with the LEAST operational overhead?

- A. Use AWS Transfer Family SFTP to upload files into EFS.
- B. Deploy S3 File Gateway and copy data into it.
- C. Deploy an AWS DataSync agent on premises and create a scheduled DataSync task from the NFS location to EFS.
- D. Mount EFS on premises and run rsync from a cron job.

---

### Q19
**Task:** 3.5 · **Difficulty:** easy

A company needs to copy 20 TB of data from an Amazon EFS file system in us-east-1 to an S3 bucket in eu-west-1 once a week. Which service should be used, and is an agent required?

- A. AWS DataSync, with an agent deployed on an EC2 instance in us-east-1
- B. S3 Cross-Region Replication from EFS
- C. AWS DataSync, without an agent, because both locations are AWS storage services
- D. AWS Storage Gateway S3 File Gateway

---

### Q20
**Task:** 3.5 · **Difficulty:** hard

A company must migrate 2 PB of file data from an on-premises NAS to Amazon S3 within 6 weeks. Its 1 Gbps internet link cannot be upgraded in time. Users will continue modifying files until cutover, and changes must be transferred at the end. The company is an existing AWS Snowball Edge customer. Which approach meets these requirements?

- A. Use AWS DataSync for the entire migration over the internet.
- B. Use S3 File Gateway and let users copy files into the share.
- C. Use Snowball Edge devices for the initial bulk copy, then use AWS DataSync over the network to transfer changes made since the copy until cutover.
- D. Use Snowball Edge for the bulk copy and accept losing changes made after the devices are shipped.

---

### Q21
**Task:** 3.1 · **Difficulty:** medium

An application team needs a shared file system for Linux EC2 instances in multiple Availability Zones. The workload is general purpose web content with unpredictable growth; the team wants storage to grow and shrink automatically with no capacity planning. Which service is MOST appropriate?

- A. Amazon FSx for Lustre scratch
- B. Amazon EFS
- C. Amazon EBS Multi-Attach
- D. Amazon FSx for Windows File Server

---

### Q22
**Task:** 4.1 · **Difficulty:** medium

A company stores home directories and a content management system on Amazon FSx for Windows File Server. Performance requirements are modest, but storage volume is large. Which configuration is MOST cost-effective?

- A. Use Amazon EBS io2 volumes shared between Windows servers.
- B. Use the HDD storage type.
- C. Use FSx for Lustre with HDD.
- D. Use the SSD storage type with maximum throughput capacity.

---

### Q23
**Task:** 3.1 · **Difficulty:** medium

A company has several FSx for Windows File Server file systems and wants users to access all shares through a single namespace such as \\corp.example.com\shares, without knowing which file system holds each share. Which feature should be used?

- A. S3 File Gateway with SMB
- B. FSx for Windows Multi-AZ deployment
- C. Microsoft Distributed File System (DFS) Namespaces
- D. Amazon Route 53 weighted records

---

### Q24
**Task:** 3.1 · **Difficulty:** medium

Which statements about Amazon FSx for Lustre are correct? (Choose two.)

- A. It supports SMB clients running Windows.
- B. Persistent file systems replicate data across three Availability Zones.
- C. It can be accessed from on-premises servers over AWS Direct Connect or VPN.
- D. It can be linked to an S3 bucket so that objects appear as files and results can be exported back to S3.
- E. Scratch file systems replicate data across Availability Zones.

---

### Q25
**Task:** 3.5 · **Difficulty:** medium

A company is choosing between AWS DataSync and AWS Storage Gateway. Which scenario is the BEST fit for AWS Storage Gateway rather than DataSync?

- A. Weekly copies between two S3 buckets in different Regions
- B. On-premises applications need ongoing, low-latency access to data stored in AWS through a local cache.
- C. A one-time migration of 100 TB of NFS data to Amazon EFS
- D. Moving files from Azure Blob Storage to Amazon S3

---

### Q26
**Task:** 3.1 · **Difficulty:** hard

A media company has a 5 PB archive in Amazon S3 that must also be processed by Linux render nodes requiring a POSIX file system with high throughput. Only a small, unpredictable subset of the data is accessed in any given week. The company wants to minimize storage cost without duplicating the whole archive into high-performance storage. Which solution meets these requirements?

- A. Create an FSx for Lustre file system with a data repository association to the S3 bucket so that files are lazily loaded on first access.
- B. Copy the archive to Amazon EBS volumes on each node.
- C. Copy the entire archive into an FSx for Lustre persistent SSD file system.
- D. Mount the bucket with S3 File Gateway on each render node.

---

### Q27
**Task:** 3.5 · **Difficulty:** medium

A company runs AWS Transfer Family with an internet-facing endpoint. Partners' firewalls only allow outbound connections to fixed IP addresses, and the company wants to restrict which partner IP addresses can connect using security groups. Which endpoint type should be used?

- A. A VPC endpoint type with internet-facing access using Elastic IP addresses, and a security group allowing partner IPs
- B. A public endpoint
- C. An FTP endpoint with plain FTP enabled
- D. A VPC internal endpoint

---

### Q28
**Task:** 3.5 · **Difficulty:** easy

Which storage services can AWS Transfer Family use to store transferred files? (Choose two.)

- A. Amazon EFS
- B. Amazon DynamoDB
- C. Amazon FSx for Windows File Server
- D. Amazon EBS
- E. Amazon S3

---

### Q29
**Task:** 3.5 · **Difficulty:** medium

A company copies on-premises SMB file shares to Amazon FSx for Windows File Server with AWS DataSync. During business hours the transfer must not use more than 200 Mbps of the WAN link, and at night it can use all available bandwidth. What should the solutions architect configure?

- A. A DataSync task bandwidth limit for business hours, adjusted for nights (for example via a schedule or by updating the task setting).
- B. A Snowball Edge device for business hours data
- C. AWS Transfer Family with SFTP rate limiting
- D. An S3 File Gateway with upload throttling

---

### Q30
**Task:** 3.1 · **Difficulty:** medium

A company needs a single managed file system that serves NFS clients and Windows SMB clients for the same dataset, with automatic storage tiering of cold data to a lower-cost tier and data deduplication. Which service meets these requirements?

- A. Amazon FSx for Lustre
- B. Amazon EFS
- C. Amazon FSx for OpenZFS
- D. Amazon FSx for NetApp ONTAP

---

### Q31
**Task:** 3.1 · **Difficulty:** medium

A development team wants to create writable copies of a 10 TB production dataset in seconds for testing, without consuming storage for unchanged data. The data is on a managed file system in AWS accessed over NFS. Which services support this capability? (Choose two.)

- A. Amazon S3 Glacier Instant Retrieval
- B. Amazon EFS
- C. Amazon FSx for Lustre scratch
- D. Amazon FSx for OpenZFS
- E. Amazon FSx for NetApp ONTAP

---

### Q32
**Task:** 3.5 · **Difficulty:** medium

A company stores files in an on-premises SMB share and wants a gateway so that users access the files as SMB with Active Directory permissions, while data is stored in S3 and transitioned to cheaper storage classes as it ages. Which solution meets these requirements?

- A. Volume Gateway cached mode with NTFS on the iSCSI volume
- B. Tape Gateway
- C. S3 File Gateway with an SMB file share joined to Active Directory, plus S3 Lifecycle rules on the bucket
- D. FSx File Gateway

---

### Q33
**Task:** 3.5 · **Difficulty:** medium

Where can the AWS Storage Gateway software be deployed? (Choose two.)

- A. As a virtual machine on VMware ESXi, Microsoft Hyper-V or Linux KVM in the customer's data center
- B. Only on a new AWS Storage Gateway Hardware Appliance ordered from AWS
- C. As a container on AWS Fargate only
- D. As an AWS Lambda function
- E. As an Amazon EC2 instance

---

### Q34
**Task:** 4.1 · **Difficulty:** medium

A company runs analytics on a 50 TB persistent SSD FSx for Lustre file system. Only about 10% of the data is accessed frequently; the rest is cold but must remain visible in the same Lustre namespace. The durable copy of the full data set must live in an Amazon S3 bucket that other teams already use. The company wants to reduce cost. Which option should be considered?

- A. Move the data to Amazon EBS st1 volumes.
- B. Store the full data set in the S3 bucket, link it to the file system with a data repository association, and release cold files from the file system so they lazy-load from S3 when accessed.
- C. Use S3 Glacier Flexible Retrieval as the Lustre storage class.
- D. Switch to a scratch deployment type.

---

### Q35
**Task:** 3.5 · **Difficulty:** medium

A company needs to transfer files from an on-premises Hadoop cluster (HDFS) to Amazon S3 for a data lake migration. It wants a managed service that validates data integrity and can be scheduled. Which solution should be used?

- A. S3 File Gateway mounted on the Hadoop nodes
- B. AWS Snowball Edge Compute Optimized running Spark
- C. AWS DataSync with an agent configured for the HDFS location
- D. AWS Transfer Family with AS2

---

### Q36
**Task:** 3.1 · **Difficulty:** easy

Which AWS storage service is MOST appropriate for a POSIX-compliant file system shared by many Linux instances for a high performance computing workload needing hundreds of GB/s of throughput?

- A. Amazon FSx for Lustre
- B. Amazon FSx for Windows File Server
- C. Amazon EBS gp3
- D. Amazon S3

---

### Q37
**Task:** 3.5 · **Difficulty:** hard

A company's partners deliver EDI documents through the AS2 protocol and expect signed receipts (MDNs). The company wants the documents stored in Amazon S3 and processed automatically after arrival, without running servers. Which solution meets these requirements?

- A. Use AWS Transfer Family with an AS2 server and agreements, storing messages in S3 and triggering processing from the upload (for example via EventBridge or a managed workflow).
- B. Run an AS2 server on EC2 instances in an Auto Scaling group.
- C. Use AWS DataSync with an AS2 location.
- D. Use Amazon SES to receive documents by email.

---

### Q38
**Task:** 4.1 · **Difficulty:** medium

A company keeps 2 PB of backup data on physical tapes at an offsite vault and pays high fees for tape handling. It already uses backup software that supports virtual tape libraries. It wants to keep backups for 10 years at the lowest cost, with rare restores. Which solution is MOST cost-effective?

- A. Use Tape Gateway and archive virtual tapes to S3 Glacier Deep Archive.
- B. Use FSx for Windows File Server HDD for backups.
- C. Use DataSync to copy backup files to S3 Standard.
- D. Use Volume Gateway stored mode and keep EBS snapshots for 10 years.

---

### Q39
**Task:** 3.1 · **Difficulty:** medium

A company keeps its working data on an Amazon FSx for OpenZFS volume. Each night it needs a copy of new and changed files in an S3 bucket, where S3 Lifecycle rules archive them to S3 Glacier Deep Archive for long-term retention. The solution must be managed and need no custom scripts. Which solution meets these requirements?

- A. Use S3 File Gateway to present the volume.
- B. Attach an S3 access point to the FSx for OpenZFS volume and point the lifecycle rules at the access point.
- C. Create an AWS DataSync task from the FSx for OpenZFS location to the S3 bucket and run it on a nightly schedule.
- D. Enable S3 Cross-Region Replication from the volume.

---

### Q40
**Task:** 3.5 · **Difficulty:** easy

How long would it take, approximately, to transfer 100 TB over a dedicated 1 Gbps link at full utilization, and what does this imply?

- A. About 12 days; for larger datasets or shared links, offline transfer methods become attractive.
- B. About 124 days; only offline methods are feasible.
- C. About 3 hours; the network is always faster than offline methods.
- D. About 30 hours; DataSync compresses data 10x automatically.

---

### Q41
**Task:** 3.1 · **Difficulty:** medium

A company wants to choose between Amazon EFS and Amazon FSx for Windows File Server for a new application. Which requirement would point to FSx for Windows File Server?

- A. The application uses Lambda functions that need a shared file system.
- B. Storage must scale automatically with no capacity provisioning.
- C. The application runs on Windows Server and needs SMB shares with Windows ACLs and Active Directory authentication.
- D. The application runs on Linux containers in EKS that need NFS.

---

### Q42
**Task:** 3.5 · **Difficulty:** medium

A company is replacing a Windows file server in a branch office. Users need fast local access to frequently used files, and the data should be stored in Amazon FSx for Windows File Server. The company already uses Amazon FSx File Gateway in other branches. What should the solutions architect recommend?

- A. Deploy S3 File Gateway pointing to the FSx file system.
- B. Have branch users access FSx for Windows File Server directly over a Site-to-Site VPN.
- C. Deploy Tape Gateway for the branch users.
- D. Deploy Amazon FSx File Gateway in the branch office.

---

### Q43
**Task:** 3.5 · **Difficulty:** medium

Which statements about AWS DataSync are correct? (Choose three.)

- A. It requires an agent for every transfer, including S3-to-S3 transfers.
- B. It can transfer data to any S3 storage class, including S3 Glacier Flexible Retrieval and Deep Archive.
- C. It presents a persistent NFS mount backed by S3 to on-premises servers.
- D. It provides an SFTP endpoint for external partners.
- E. Tasks can run on a schedule to keep destinations in sync.
- F. It preserves file metadata such as permissions and timestamps when copying between supported file systems.

---

### Q44
**Task:** 3.1 · **Difficulty:** hard

A company runs SQL Server on EC2 Windows instances and wants shared storage for a SQL Server Failover Cluster Instance across two Availability Zones, using SMB continuously available file shares, with the least administrative effort. Which solution meets these requirements?

- A. FSx for Lustre persistent file system
- B. Amazon EBS io2 Multi-Attach volumes across both AZs
- C. Amazon EFS mounted on the Windows instances
- D. Amazon FSx for Windows File Server Multi-AZ file system as the SMB share for the cluster

---

### Q45
**Task:** 3.5 · **Difficulty:** medium

A company wants to process data on board ships using EC2-compatible compute and ship storage back to AWS, but it is a new AWS customer in 2026. AWS recommends which service family for edge compute instead of Snowball Edge Compute Optimized?

- A. Amazon FSx for Lustre
- B. AWS Snowcone
- C. AWS Transfer Family
- D. AWS Outposts (racks or servers)

---

### Q46
**Task:** 4.1 · **Difficulty:** medium

A company uses FSx for NetApp ONTAP with 100 TB of data, of which 80% has not been accessed for months. Which feature lowers storage cost without moving the data out of the file system?

- A. Use S3 Glacier Deep Archive as the ONTAP SSD tier.
- B. Enable a tiering policy so cold data moves to the elastic capacity pool tier.
- C. Archive the data with Tape Gateway.
- D. Switch the file system to FSx for Lustre scratch.

---

### Q47
**Task:** 3.1 · **Difficulty:** easy

Which statement BEST describes the difference between Volume Gateway cached and stored modes?

- A. Cached mode uses NFS; stored mode uses SMB.
- B. Cached mode keeps primary data in AWS with a local cache of hot data; stored mode keeps the full dataset on premises with asynchronous backups to AWS.
- C. Cached mode stores data in Glacier; stored mode stores data in EFS.
- D. Stored mode doesn't create snapshots.

---

### Q48
**Task:** 3.5 · **Difficulty:** medium

A company wants to move 500 TB from Google Cloud Storage to Amazon S3 using a managed AWS transfer service, with built-in data integrity verification and no custom transfer scripts. Which solution meets these requirements?

- A. AWS DataSync with a Google Cloud Storage source location and an Amazon S3 destination location
- B. S3 Cross-Region Replication from Google Cloud Storage
- C. AWS Transfer Family SFTP server, with a script that pulls from Google Cloud Storage
- D. AWS Snowball Edge shipped to Google's data center

---

### Q49
**Task:** 4.1 · **Difficulty:** medium

Which combination provides the MOST cost-effective storage for a temporary, 3-day HPC job that reads 100 TB from S3 and writes 2 TB of results that must be kept? (Choose two.)

- A. Copy the 100 TB to Amazon EFS before the job.
- B. Use an FSx for Lustre scratch file system for the duration of the job.
- C. Store the results on the Lustre file system indefinitely.
- D. Use an FSx for Lustre persistent file system and keep it after the job.
- E. Export the results to S3 through the data repository association and delete the file system afterwards.

---

### Q50
**Task:** 3.5 · **Difficulty:** medium

An organization uses AWS Transfer Family for SFTP uploads to S3. After each upload, files must be scanned for malware, decrypted with PGP and moved to a processing prefix, with minimal custom code. Which feature should be used?

- A. S3 Batch Operations scheduled hourly
- B. Transfer Family managed workflows
- C. S3 Object Lock
- D. DataSync filters

---

### Q51
**Task:** 3.1 · **Difficulty:** medium

Which storage option provides the highest IOPS and lowest latency for an EC2 instance, but loses data when the instance is stopped or terminated?

- A. Amazon EBS io2 Block Express
- B. Amazon FSx for Lustre persistent
- C. EC2 instance store
- D. Amazon EFS

---

### Q52
**Task:** 3.5 · **Difficulty:** hard

A company runs a nightly DataSync task from an on-premises NFS server to S3 over Direct Connect. The task now has hundreds of millions of small files and takes too long. Network bandwidth is not saturated, but the single task spends most of its time listing and verifying files. Which change is MOST likely to improve performance?

- A. Replace DataSync with AWS Transfer Family.
- B. Enable S3 Transfer Acceleration on the bucket.
- C. Replace DataSync with S3 File Gateway.
- D. Split the job into several DataSync tasks, each scoped to a different top-level folder with include filters, and run them in parallel on separate agents.

---

### Q53
**Task:** 3.1 · **Difficulty:** medium

A company needs Windows file shares for a single-AZ development environment at the lowest cost, and an HA production environment. Which deployments should the solutions architect choose? (Choose two.)

- A. Amazon EFS One Zone for development
- B. FSx for OpenZFS Multi-AZ for production
- C. FSx for Windows File Server Single-AZ with HDD storage for development
- D. FSx for Windows File Server Multi-AZ for production
- E. FSx for Lustre scratch for development

---

### Q54
**Task:** 3.5 · **Difficulty:** easy

Which AWS service provides fully managed FTP, FTPS, SFTP and AS2 endpoints?

- A. AWS Transfer Family
- B. AWS DataSync
- C. AWS Storage Gateway
- D. Amazon AppFlow

---

### Q55
**Task:** 3.1 · **Difficulty:** medium

A company wants to process data stored in its on-premises NAS with an HPC cluster that it is bursting into AWS. The data must be accessed with high throughput during the burst. What is a recommended approach?

- A. Mount the on-premises NAS from EC2 over VPN.
- B. Use Tape Gateway to present data to the cluster.
- C. Use Volume Gateway stored mode on each EC2 node.
- D. Copy the data to S3 or directly to FSx for Lustre with DataSync, then run the cluster against FSx for Lustre.

---

### Q56
**Task:** 3.1 · **Difficulty:** easy

A company needs to give Linux, Windows and macOS clients access to the same files, and also attach iSCSI LUNs to a database server, all from one managed AWS service. Which service should it choose?

- A. Amazon FSx for Windows File Server
- B. Amazon FSx for NetApp ONTAP
- C. Amazon FSx for OpenZFS
- D. Amazon EFS

---

### Q57
**Task:** 3.5 · **Difficulty:** medium

A company uses an S3 File Gateway on premises. Users report that files uploaded directly to the S3 bucket by another application do not appear in the NFS share for a long time. What should the solutions architect do?

- A. Replace the gateway with Volume Gateway cached mode.
- B. Enable S3 Versioning on the bucket.
- C. Switch the share from NFS to SMB.
- D. Refresh the file share cache (for example with an automated cache refresh or a RefreshCache API call triggered by S3 events).

---

### Q58
**Task:** 4.1 · **Difficulty:** medium

A company stores 300 TB of rarely accessed engineering files on an on-premises NAS and wants to move them to AWS with the lowest storage cost, while keeping the files reachable occasionally from on premises through a file share. Which design meets these requirements MOST cost-effectively?

- A. Migrate the files to FSx for Windows File Server SSD storage.
- B. Migrate the files to S3 Glacier Deep Archive and read them through S3 File Gateway.
- C. Migrate the files to Amazon EFS Standard.
- D. Migrate the files to S3 with DataSync, then expose the bucket on premises through S3 File Gateway, with a lifecycle rule that moves objects to S3 Standard-IA.

---

### Q59
**Task:** 3.5 · **Difficulty:** medium

Which tasks require deploying an AWS DataSync agent? (Choose two.)

- A. Copying data between two S3 buckets in different Regions
- B. Copying data from an on-premises NFS server to Amazon S3
- C. Copying data from Amazon FSx for Lustre to Amazon EFS
- D. Copying data from Amazon EFS to Amazon S3 in the same account
- E. Copying data from an on-premises SMB share to Amazon FSx for Windows File Server

---

### Q60
**Task:** 3.1 · **Difficulty:** hard

A company runs a Linux NFS workload on FSx for OpenZFS in a single AZ. It now requires the file system to survive an Availability Zone outage with automatic failover, while keeping NFS access and ZFS features. Which solution meets these requirements with the LEAST operational overhead?

- A. Move the workload to FSx for Windows File Server Multi-AZ.
- B. Move the workload to FSx for Lustre persistent.
- C. Create a Multi-AZ FSx for OpenZFS file system and migrate the data to it.
- D. Take daily backups of the Single-AZ file system and restore in another AZ after an outage.

---
