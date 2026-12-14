# Answers: Storage Extras: Snow Family, FSx, Storage Gateway, Transfer Family, DataSync

SAA-C03 · Module 14 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** A

**Why A:** 300 TB over a shared 500 Mbps link would take well over two months. Offline transfer with Snowball Edge devices avoids the network bottleneck and meets the deadline.

**Why not the others:**
- B: Acceleration improves long-distance throughput but still depends on the 500 Mbps link.
- C: DataSync is efficient but cannot exceed the available bandwidth; the transfer would take far longer than three weeks.
- D: The gateway uploads over the same constrained network link.

**Ref:** https://docs.aws.amazon.com/snowball/latest/developer-guide/whatisedge.html

---

### Q2
**Answer:** D

**Why D:** Compute Optimized devices provide on-device EC2 compute for edge processing in disconnected locations and support data import into S3 when shipped back.

**Why not the others:**
- A: DataSync requires network connectivity.
- B: There is no connectivity to reach the Region.
- C: The gateway needs a connection to upload data and does not provide compute for ML.

**Ref:** https://docs.aws.amazon.com/snowball/latest/developer-guide/whatisedge.html

---

### Q3
**Answer:** D

**Why D:** Snowball imports data only into Amazon S3. A lifecycle rule then moves objects to Glacier Deep Archive, the cheapest archival class.

**Why not the others:**
- A: The data is rarely retrieved, so staying in S3 Standard is not cost-effective.
- B: Snowball cannot import directly into Glacier vaults or Glacier storage classes in the job.
- C: EFS is not a Snowball import target and EFS Archive is more expensive than Deep Archive.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html

---

### Q4
**Answer:** B

**Why B:** Snowball Edge devices are tamper resistant, encrypted, tracked by AWS and shipped to and from the site, so staff never carry the data. A few devices hold 400 TB and load it into S3 far faster than the slow link. Since 7 November 2025, Snowball Edge is available only to existing customers such as this one.

**Why not the others:**
- A: Tape Gateway still uploads over the office network.
- C: At a Data Transfer Terminal, customers bring their own devices to the location, which the policy forbids.
- D: SFTP is limited by the slow office link.

**Ref:** https://docs.aws.amazon.com/snowball/latest/developer-guide/whatisedge.html

---

### Q5
**Answer:** C

**Why C:** FSx for Windows provides fully managed native Windows file shares over SMB with AD integration, NTFS ACLs, quotas and DFS Namespaces.

**Why not the others:**
- A: Lustre is a Linux HPC file system without SMB support.
- B: EFS is an NFS file system for Linux and doesn't support SMB or NTFS ACLs.
- D: OpenZFS supports NFS only.

**Ref:** https://docs.aws.amazon.com/fsx/latest/WindowsGuide/what-is.html

---

### Q6
**Answer:** A

**Why A:** Multi-AZ file systems keep a standby file server in a second AZ with synchronous replication and automatic failover.

**Why not the others:**
- B: Backups protect data, but restoring after an AZ failure takes time; it isn't highly available.
- C: Lustre doesn't serve SMB and persistent is replicated only within one AZ.
- D: Storage type affects performance and cost, not availability.

**Ref:** https://docs.aws.amazon.com/fsx/latest/WindowsGuide/high-availability-multiAZ.html

---

### Q7
**Answer:** C

**Why C:** Lustre delivers the needed parallel performance; scratch is cheapest for temporary processing, and the S3 data repository lazily loads inputs and exports results.

**Why not the others:**
- A: EFS cannot match Lustre's throughput and latency for this HPC workload and has no native S3 data repository.
- B: Persistent adds replication and cost that are unnecessary for short-lived jobs.
- D: Windows SMB file systems aren't designed for Linux HPC clusters.

**Ref:** https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-fsx-lustre.html

---

### Q8
**Answer:** D

**Why D:** Persistent file systems replicate data within the AZ and automatically replace failed file servers, suiting long-running workloads.

**Why not the others:**
- A: Scratch file systems don't replicate data; a server failure loses data.
- B: EBS volumes are not a shared parallel file system.
- C: This isn't a Lustre file system.

**Ref:** https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-fsx-lustre.html

---

### Q9
**Answer:** D

**Why D:** FSx for ONTAP is managed NetApp ONTAP with multi-protocol NFS, SMB and iSCSI access and native features like SnapMirror replication and FlexClone instant clones.

**Why not the others:**
- A: Volume Gateway provides iSCSI on premises but not multi-protocol NAS or NetApp features.
- B: EFS supports NFS only.
- C: OpenZFS supports NFS only and lacks NetApp features.

**Ref:** https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/what-is-fsx-ontap.html

---

### Q10
**Answer:** A

**Why A:** FSx for OpenZFS is a managed ZFS file system with NFS v3 to v4.2 access, snapshots, compression and point-in-time clones, making migration of ZFS workloads straightforward.

**Why not the others:**
- B: Lustre is an HPC file system and does not provide ZFS features.
- C: This changes the storage model to objects and adds a gateway.
- D: Designed for SMB Windows workloads.

**Ref:** https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/what-is-fsx.html

---

### Q11
**Answer:** A

**Why A:** S3 File Gateway presents S3 buckets as NFS or SMB shares, stores each file as an S3 object and caches recently used data on premises.

**Why not the others:**
- B: FSx stores data in its own file system, not as S3 objects.
- C: DataSync copies data in tasks; it doesn't present a live file share with a local cache.
- D: Volume Gateway presents iSCSI block volumes, not file shares.

**Ref:** https://docs.aws.amazon.com/filegateway/latest/files3/what-is-file-s3.html

---

### Q12
**Answer:** B

**Why B:** Cached volumes store primary data in S3 and keep frequently accessed data in a local cache, expanding capacity while giving low latency for hot data.

**Why not the others:**
- A: Stored mode keeps the entire dataset on premises, which doesn't expand capacity.
- C: It provides file shares (NFS/SMB), not iSCSI block volumes.
- D: Tape Gateway provides virtual tapes for backup software, not general-purpose volumes.

**Ref:** https://docs.aws.amazon.com/storagegateway/latest/vgw/StorageGatewayConcepts.html

---

### Q13
**Answer:** D

**Why D:** Stored volumes keep all data locally for low latency and asynchronously back up point-in-time snapshots to AWS as EBS snapshots, which can be restored to EBS volumes.

**Why not the others:**
- A: EFS isn't block storage and can't be restored as EBS volumes.
- B: File Gateway is not iSCSI and doesn't produce EBS snapshots.
- C: Cached mode keeps only hot data locally, so not all data has low-latency access.

**Ref:** https://docs.aws.amazon.com/storagegateway/latest/vgw/StorageGatewayConcepts.html

---

### Q14
**Answer:** C

**Why C:** Tape Gateway presents a virtual tape library over iSCSI to existing backup software, stores virtual tapes in S3 and archives them to S3 Glacier Flexible Retrieval or Deep Archive.

**Why not the others:**
- A: This doesn't emulate tapes and would require process changes.
- B: Backup software would have to be reconfigured to write to file shares.
- D: DataSync moves files; it doesn't emulate a tape library.

**Ref:** https://docs.aws.amazon.com/storagegateway/latest/tgw/WhatIsStorageGateway.html

---

### Q15
**Answer:** C

**Why C:** Ejected tapes move to the archive pool; Deep Archive is the lowest-cost class and its retrieval time fits the legal requirement.

**Why not the others:**
- A: Tapes in the library are in S3 Standard, which is more expensive.
- B: This works but costs more than Deep Archive when 12-48 hour retrieval is acceptable.
- D: Tape Gateway doesn't convert tapes to EBS snapshots.

**Ref:** https://docs.aws.amazon.com/storagegateway/latest/tgw/GettingStartedCreateTapes.html

---

### Q16
**Answer:** B

**Why B:** Transfer Family provides fully managed SFTP (and FTPS, FTP, AS2) endpoints backed by S3 or EFS, with no servers to manage.

**Why not the others:**
- A: It provides NFS/SMB, not SFTP.
- C: DataSync moves data between storage systems; partners can't connect with SFTP clients.
- D: This requires managing servers, patching and scaling.

**Ref:** https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html

---

### Q17
**Answer:** C, E

**Why C, E:**
- C: Using a custom hostname keeps partner configurations unchanged.
- E: Transfer Family integrates with Microsoft AD (via AWS Managed Microsoft AD or AD Connector) or a custom IdP, so existing credentials keep working.

**Why not the others:**
- A: File Gateway doesn't provide SFTP.
- B: Partners would need new credentials, and IAM users are not used for SFTP login.
- D: Cognito doesn't natively front SFTP logins; it could be used only behind a custom IdP and still wouldn't reuse AD passwords directly.

**Ref:** https://docs.aws.amazon.com/transfer/latest/userguide/directory-services-users.html

---

### Q18
**Answer:** C

**Why C:** DataSync preserves POSIX metadata, verifies data integrity, transfers only changed files and supports scheduled tasks, minimizing effort for an incremental migration.

**Why not the others:**
- A: SFTP uploads would need custom scripting and may not preserve all metadata.
- B: This stores data in S3, not EFS.
- D: This works but requires scripting, monitoring and handling failures manually.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html

---

### Q19
**Answer:** C

**Why C:** DataSync can transfer between AWS storage services (EFS, S3, FSx) within or across Regions without deploying an agent.

**Why not the others:**
- A: Agents are needed for self-managed storage, not for AWS-to-AWS transfers.
- B: CRR replicates between S3 buckets, not from EFS.
- D: File Gateway is for on-premises access to S3, not EFS-to-S3 copies.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/how-datasync-transfer-works.html

---

### Q20
**Answer:** C

**Why C:** 2 PB would take about 6 months over 1 Gbps, so the bulk load must be offline. DataSync then efficiently syncs only changed files, giving a consistent final cutover.

**Why not the others:**
- A: The link is far too slow for 2 PB in 6 weeks.
- B: Uploads still traverse the 1 Gbps link.
- D: Changes after the copy would be lost, which fails the requirement.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html

---

### Q21
**Answer:** B

**Why B:** EFS is a fully elastic, multi-AZ NFS file system for Linux, with no capacity to provision.

**Why not the others:**
- A: Scratch Lustre is for temporary HPC data, not durable multi-AZ general purpose storage.
- C: Multi-Attach io volumes work within one AZ and need a cluster-aware file system.
- D: Designed for SMB/Windows workloads and requires provisioning storage capacity.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html

---

### Q22
**Answer:** B

**Why B:** HDD storage costs less per GB and suits broad workloads like home directories and CMS that don't need SSD latency.

**Why not the others:**
- A: This is expensive and not a managed shared file system.
- C: Lustre doesn't provide SMB home directories with AD integration.
- D: SSD is for latency-sensitive workloads and costs more.

**Ref:** https://docs.aws.amazon.com/fsx/latest/WindowsGuide/optimize-fsx-costs.html

---

### Q23
**Answer:** C

**Why C:** FSx for Windows supports DFS Namespaces to group shares from multiple file systems under one logical namespace.

**Why not the others:**
- A: This stores files in S3 and is not a namespace aggregator for FSx.
- B: Multi-AZ adds HA but doesn't merge namespaces.
- D: DNS weights cannot map share paths to different file systems.

**Ref:** https://docs.aws.amazon.com/fsx/latest/WindowsGuide/what-is.html

---

### Q24
**Answer:** C, D

**Why C, D:**
- C: Lustre clients on premises can mount the file system over private connectivity.
- D: Data repository associations lazily load S3 objects and export changes to S3.

**Why not the others:**
- A: Lustre is a Linux POSIX file system without SMB support.
- B: Persistent file systems replicate data within a single AZ.
- E: Scratch file systems don't replicate data at all.

**Ref:** https://docs.aws.amazon.com/fsx/latest/LustreGuide/what-is.html

---

### Q25
**Answer:** B

**Why B:** Storage Gateway provides continuous hybrid access with local caching for on-premises applications.

**Why not the others:**
- A: DataSync (or S3 replication) handles AWS-to-AWS copies.
- C: DataSync is designed for migrations with metadata preservation.
- D: DataSync supports other-cloud sources.

**Ref:** https://docs.aws.amazon.com/storagegateway/latest/userguide/WhatIsStorageGateway.html

---

### Q26
**Answer:** A

**Why A:** Lazy loading imports only file metadata up front and pulls object data on demand, so only accessed data occupies Lustre storage; the archive stays in S3.

**Why not the others:**
- B: Duplicates data per node and doesn't scale.
- C: Duplicating 5 PB into SSD storage is very expensive.
- D: The gateway is for on-premises access and won't deliver HPC throughput to EC2 fleets.

**Ref:** https://docs.aws.amazon.com/fsx/latest/LustreGuide/create-dra-linked-data-repo.html

---

### Q27
**Answer:** A

**Why A:** VPC-hosted internet-facing endpoints use Elastic IP addresses that partners can allowlist, and security groups restrict which client IPs may connect.

**Why not the others:**
- B: Public endpoints have changing IPs and don't support security groups.
- C: FTP is unencrypted and only allowed for internal VPC endpoints.
- D: Internal endpoints aren't reachable from partners over the internet.

**Ref:** https://docs.aws.amazon.com/transfer/latest/userguide/create-server-in-vpc.html

---

### Q28
**Answer:** A, E

**Why A, E:**
- A: Transfer Family servers can use EFS file systems as their storage domain.
- E: Transfer Family servers can use S3 buckets as their storage domain.

**Why not the others:**
- B: DynamoDB is a database, not file storage for Transfer Family.
- C: FSx is not a Transfer Family storage domain.
- D: EBS volumes are not a Transfer Family storage option.

**Ref:** https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html

---

### Q29
**Answer:** A

**Why A:** DataSync supports per-task bandwidth throttling, which can be updated to use the full link outside business hours.

**Why not the others:**
- B: Offline devices don't help with continuous throttled sync.
- C: Transfer Family is not used for SMB-to-FSx migrations.
- D: The destination is FSx for Windows, which File Gateway doesn't target.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/configure-bandwidth.html

---

### Q30
**Answer:** D

**Why D:** ONTAP supports simultaneous NFS and SMB access to the same volumes, compression and deduplication, and automatic tiering to an elastic capacity pool.

**Why not the others:**
- A: Lustre doesn't support SMB or NFS clients natively.
- B: EFS doesn't support SMB.
- C: OpenZFS doesn't support SMB.

**Ref:** https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/what-is-fsx-ontap.html

---

### Q31
**Answer:** D, E

**Why D, E:**
- D: OpenZFS supports point-in-time clones created instantly from snapshots, sharing unchanged blocks.
- E: FlexClone volumes provide instant, space-efficient writable clones.

**Why not the others:**
- A: This is an archival object storage class, not a file system.
- B: EFS doesn't provide instant writable clones; you'd need to copy or restore from backup.
- C: Scratch Lustre doesn't offer clone functionality.

**Ref:** https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/snapshots-openzfs.html

---

### Q32
**Answer:** C

**Why C:** S3 File Gateway supports SMB with AD authentication, stores files as S3 objects and works with lifecycle policies to move objects to cheaper classes.

**Why not the others:**
- A: Data is stored as volume blocks, not objects, so S3 lifecycle can't tier individual files.
- B: Tape Gateway is for backup applications, not user file access.
- D: FSx File Gateway caches FSx for Windows shares, not S3, and is no longer available to new customers.

**Ref:** https://docs.aws.amazon.com/filegateway/latest/files3/what-is-file-s3.html

---

### Q33
**Answer:** A, E

**Why A, E:**
- A: Storage Gateway is distributed as a VM image for these hypervisors.
- E: A gateway can run on EC2, for example for DR or cloud-based workloads.

**Why not the others:**
- B: The hardware appliance is no longer offered for new orders, and it was never the only option.
- C: Fargate is not a supported gateway host.
- D: Lambda is not a supported gateway host.

**Ref:** https://docs.aws.amazon.com/filegateway/latest/files3/what-is-file-s3.html

---

### Q34
**Answer:** B

**Why B:** An S3-linked FSx for Lustre file system shows every object in the bucket as a file in the namespace but only needs SSD capacity for the hot data. Cold files can be released and are lazy-loaded from S3 on access. The full data set stays in the S3 bucket that other teams use. FSx for Lustre Intelligent-Tiering (2025) can also cut cost, but on its own it does not keep the data set in the company's S3 bucket.

**Why not the others:**
- A: EBS volumes aren't a shared Lustre namespace.
- C: Glacier is not a Lustre storage class.
- D: Scratch isn't replicated and doesn't tier data by access.

**Ref:** https://docs.aws.amazon.com/fsx/latest/LustreGuide/create-dra-linked-data-repo.html

---

### Q35
**Answer:** C

**Why C:** DataSync supports HDFS as a source through an agent, with integrity verification and scheduling.

**Why not the others:**
- A: This adds a gateway and doesn't provide managed migration with verification.
- B: Overkill without a connectivity constraint; DataSync provides online managed transfer.
- D: AS2 is for B2B message exchange, not HDFS migrations.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/create-hdfs-location.html

---

### Q36
**Answer:** A

**Why A:** Lustre is a parallel file system designed for HPC throughput and sub-millisecond latency.

**Why not the others:**
- B: Designed for SMB/Windows workloads.
- C: EBS is block storage attached to a single instance in most cases.
- D: S3 is object storage, not POSIX.

**Ref:** https://docs.aws.amazon.com/fsx/latest/LustreGuide/what-is.html

---

### Q37
**Answer:** A

**Why A:** Transfer Family supports AS2 inbound and outbound with MDNs, stores messages in S3, and can trigger downstream processing without servers.

**Why not the others:**
- B: This requires managing servers and AS2 software.
- C: DataSync doesn't support AS2.
- D: Email is not AS2 and wouldn't meet partners' protocol requirements.

**Ref:** https://docs.aws.amazon.com/transfer/latest/userguide/create-b2b-server.html

---

### Q38
**Answer:** A

**Why A:** Tape Gateway lets the existing backup software write to virtual tapes, and archiving to Deep Archive gives the lowest long-term storage cost.

**Why not the others:**
- B: File system storage costs far more than archival storage.
- C: S3 Standard is much more expensive for 10-year retention.
- D: Snapshot storage costs much more than Deep Archive and changes the backup process.

**Ref:** https://docs.aws.amazon.com/storagegateway/latest/tgw/WhatIsStorageGateway.html

---

### Q39
**Answer:** C

**Why C:** DataSync supports FSx for OpenZFS as a source and S3 as a destination, copies only new and changed files, verifies the data and runs on a schedule with no scripts. Once the files are objects in the bucket, lifecycle rules can archive them.

**Why not the others:**
- A: File Gateway presents S3 buckets as files, not file systems as S3.
- B: S3 access points for FSx volumes (2025) give S3-API access to data that stays on FSx; the data is not stored in a bucket, so S3 Lifecycle and storage classes do not apply.
- D: CRR works between S3 buckets only.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/create-openzfs-location.html

---

### Q40
**Answer:** A

**Why A:** 100 TB × 8 bits ≈ 800,000 Gb; at 1 Gbps that's roughly 800,000 seconds, about 9-12 days with overhead. When network transfer exceeds about a week, offline transfer is worth considering.

**Why not the others:**
- B: 124 days corresponds to about 1 PB over 1 Gbps or 100 TB over 100 Mbps.
- C: 3 hours would require about 75 Gbps.
- D: DataSync compression depends on data and doesn't guarantee 10x.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/datasync-large-migration-timelines.html

---

### Q41
**Answer:** C

**Why C:** These are native capabilities of FSx for Windows; EFS supports only NFS for Linux.

**Why not the others:**
- A: Lambda integrates with EFS for file systems.
- B: That describes EFS; FSx for Windows requires specifying capacity (which can be increased).
- D: EFS is the natural fit for Linux NFS.

**Ref:** https://docs.aws.amazon.com/fsx/latest/WindowsGuide/what-is.html

---

### Q42
**Answer:** D

**Why D:** FSx File Gateway caches frequently used files locally in the branch and stores the data in FSx for Windows File Server, giving low-latency SMB access. FSx File Gateway stopped accepting new customers in October 2024, but existing customers such as this one can still deploy it.

**Why not the others:**
- A: S3 File Gateway stores data in S3 buckets, not FSx.
- B: Direct access over VPN works but has no local cache, so every file access pays WAN latency.
- C: Tape Gateway is for backups, not user file access.

**Ref:** https://docs.aws.amazon.com/filegateway/latest/filefsxw/what-is-file-fsxw.html

---

### Q43
**Answer:** B, E, F

**Why B, E, F:**
- B: DataSync can write directly to S3 storage classes including archival classes.
- E: Schedules allow recurring incremental transfers.
- F: Metadata like POSIX permissions, SMB ACLs and timestamps is preserved.

**Why not the others:**
- A: AWS-to-AWS transfers don't need an agent.
- C: That is S3 File Gateway.
- D: That is AWS Transfer Family.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html

---

### Q44
**Answer:** D

**Why D:** FSx for Windows Multi-AZ supports continuously available SMB shares used by SQL Server FCI across AZs, fully managed.

**Why not the others:**
- A: Lustre doesn't serve Windows SMB clients.
- B: Multi-Attach works only within a single AZ.
- C: EFS doesn't support Windows SMB clients.

**Ref:** https://docs.aws.amazon.com/fsx/latest/WindowsGuide/sql-server.html

---

### Q45
**Answer:** D

**Why D:** AWS lists Outposts as the edge compute alternative for new customers now that Snowball Edge is closed to them.

**Why not the others:**
- A: Lustre is a file system in AWS Regions.
- B: Snowcone has been discontinued.
- C: Transfer Family is a file transfer service, not edge compute.

**Ref:** https://docs.aws.amazon.com/snowball/latest/developer-guide/snowball-edge-availability-change.html

---

### Q46
**Answer:** B

**Why B:** ONTAP automatically tiers cold data from the SSD tier to the lower-cost capacity pool tier while keeping it in the same volumes.

**Why not the others:**
- A: Glacier classes are not ONTAP storage tiers.
- C: That removes data from the file system and changes access patterns.
- D: That is a different file system and isn't durable.

**Ref:** https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/managing-storage-capacity.html

---

### Q47
**Answer:** B

**Why B:** This is the defining difference between the two volume configurations.

**Why not the others:**
- A: Both modes present iSCSI block volumes.
- C: Volume Gateway stores data in S3 with EBS snapshots.
- D: Stored mode backs up point-in-time snapshots to AWS.

**Ref:** https://docs.aws.amazon.com/storagegateway/latest/vgw/StorageGatewayConcepts.html

---

### Q48
**Answer:** A

**Why A:** DataSync can read from Google Cloud Storage through its S3-compatible API, copy to S3 and verify the data, with scheduling and monitoring built in. Traditionally this needed a DataSync agent deployed on EC2 or in Google Cloud. Since 2025, Enhanced mode can do cross-cloud transfers without an agent. DataSync is the answer either way.

**Why not the others:**
- B: CRR works only between S3 buckets.
- C: This requires building and running custom transfer scripts.
- D: Snowball can't be shipped to another cloud provider's facility to load data.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/tutorial_transfer-google-cloud-storage.html

---

### Q49
**Answer:** B, E

**Why B, E:**
- B: Scratch is the lowest-cost Lustre option for short-lived processing where replication isn't needed.
- E: Persisting results in S3 lets the expensive file system be deleted as soon as the job ends.

**Why not the others:**
- A: EFS copy and storage add cost and time with lower HPC performance.
- C: Keeping the file system running indefinitely is more expensive than S3.
- D: Persistent costs more and isn't needed for temporary processing.

**Ref:** https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-fsx-lustre.html

---

### Q50
**Answer:** B

**Why B:** Managed workflows run post-upload steps such as copy, tag, decrypt and custom Lambda steps automatically for each uploaded file.

**Why not the others:**
- A: Batch Operations needs manifests and isn't triggered per upload.
- C: Object Lock prevents deletion; it doesn't process files.
- D: Filters include or exclude files in DataSync tasks.

**Ref:** https://docs.aws.amazon.com/transfer/latest/userguide/transfer-workflows.html

---

### Q51
**Answer:** C

**Why C:** Instance store is physically attached NVMe storage with very high IOPS, but it is ephemeral.

**Why not the others:**
- A: io2 provides high IOPS and persists independently of the instance.
- B: Lustre is network storage and persistent.
- D: EFS is durable, network-attached file storage.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html

---

### Q52
**Answer:** D

**Why D:** Splitting a very large dataset into several tasks with include filters, each with its own agent, lets listing, transfer and verification run in parallel and uses the spare bandwidth. This is the long-standing AWS guidance for large file counts. Since December 2025, Enhanced mode for on-premises NFS and SMB also parallelizes these steps within one task, but it is not one of the options and does not change the answer.

**Why not the others:**
- A: SFTP uploads of millions of files would be slower and require scripting.
- B: Traffic already uses Direct Connect; acceleration doesn't address slow listing and verification.
- C: A gateway provides ongoing access but doesn't make bulk nightly syncs of millions of files faster.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/create-task-how-to.html

---

### Q53
**Answer:** C, D

**Why C, D:**
- C: Single-AZ with HDD is the lowest-cost FSx for Windows configuration for non-critical workloads.
- D: Multi-AZ provides automatic failover across AZs for production availability.

**Why not the others:**
- A: EFS doesn't support SMB.
- B: OpenZFS doesn't support SMB.
- E: Lustre doesn't provide Windows SMB shares.

**Ref:** https://docs.aws.amazon.com/fsx/latest/WindowsGuide/high-availability-multiAZ.html

---

### Q54
**Answer:** A

**Why A:** Transfer Family supports all four protocols as managed endpoints.

**Why not the others:**
- B: DataSync moves data between storage systems using its own protocol.
- C: Storage Gateway offers NFS, SMB and iSCSI interfaces.
- D: AppFlow integrates SaaS applications, not file transfer protocols.

**Ref:** https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html

---

### Q55
**Answer:** D

**Why D:** Staging the data in AWS (S3 + Lustre data repository or Lustre directly) gives the cluster local, high-throughput access instead of reading across the WAN.

**Why not the others:**
- A: WAN latency and bandwidth limit throughput.
- B: Tapes are for backup, not live compute access.
- C: Volume Gateway runs on premises to present iSCSI volumes; it isn't for HPC data access in AWS.

**Ref:** https://docs.aws.amazon.com/fsx/latest/LustreGuide/what-is.html

---

### Q56
**Answer:** B

**Why B:** ONTAP is the only FSx option that serves NFS, SMB and iSCSI from the same file system.

**Why not the others:**
- A: FSx for Windows serves SMB and doesn't provide iSCSI LUNs.
- C: OpenZFS serves NFS only.
- D: EFS serves NFS only.

**Ref:** https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/what-is-fsx-ontap.html

---

### Q57
**Answer:** D

**Why D:** The gateway caches the bucket listing; objects written to S3 by other clients appear after the cache is refreshed. Automated cache refresh or event-driven RefreshCache keeps the share current.

**Why not the others:**
- A: Volume Gateway serves block volumes, not file shares of S3 objects.
- B: Versioning doesn't update the gateway's view of the bucket.
- C: The protocol doesn't affect how the gateway learns about new objects.

**Ref:** https://docs.aws.amazon.com/filegateway/latest/files3/refresh-cache.html

---

### Q58
**Answer:** D

**Why D:** S3 object storage with lifecycle transitions is far cheaper than file system storage for cold data, and S3 File Gateway gives occasional file-share access with a local cache. Standard-IA is supported by File Gateway; classes that need a restore (Flexible Retrieval, Deep Archive) don't work for direct file access through the gateway.

**Why not the others:**
- A: SSD file storage is much more expensive for cold data.
- B: Objects in Deep Archive must be restored before they can be read, so the share would return errors for direct access.
- C: EFS Standard is costlier than S3 for rarely accessed data.

**Ref:** https://docs.aws.amazon.com/filegateway/latest/files3/what-is-file-s3.html

---

### Q59
**Answer:** B, E

**Why B, E:**
- B: Self-managed on-premises storage needs an agent close to the source.
- E: SMB sources on premises also need an agent.

**Why not the others:**
- A: S3-to-S3 transfers don't need an agent.
- C: Transfers between AWS storage services don't need an agent.
- D: AWS-to-AWS transfers don't need an agent.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/do-i-need-datasync-agent.html

---

### Q60
**Answer:** C

**Why C:** FSx for OpenZFS offers a Multi-AZ deployment with a standby in another AZ and automatic failover, keeping NFS and ZFS features.

**Why not the others:**
- A: FSx for Windows serves SMB, not NFS with ZFS features.
- B: Lustre persistent replicates within one AZ and lacks ZFS features.
- D: Restoring from backup is manual and slow; it isn't automatic failover.

**Ref:** https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/availability-durability.html

---
