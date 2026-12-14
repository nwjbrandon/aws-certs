# Answers: EC2 Instance Storage: EBS, AMI, Instance Store, EFS

SAA-C03 · Module 05 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** A

**Why A:** gp3 costs about 20% less per GiB than gp2 and includes a baseline of 3,000 IOPS and 125 MiB/s at any size, which covers the measured load. Elastic Volumes changes the type while the volume stays attached and in use, so there is no downtime.

**Why not the others:**
- B: Recreating volumes requires downtime, and sc1 cannot be a boot volume or serve random I/O well.
- C: io1 charges for provisioned IOPS and is more expensive than gp3 for this load.
- D: EBS volumes cannot be shrunk, and swapping volumes requires downtime and data copying.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-modify-volume.html

---

### Q2
**Answer:** C

**Why C:** io2 Block Express supports up to 256,000 IOPS per volume, sub-millisecond latency and 99.999% durability. It is the only EBS type that meets all three requirements.

**Why not the others:**
- A: gp3 tops out at 80,000 IOPS (16,000 before September 2025) and has lower durability (99.8%-99.9%).
- B: io1 tops out at 64,000 IOPS and has 99.8%-99.9% durability.
- D: st1 is an HDD type with a maximum of 500 IOPS.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html

---

### Q3
**Answer:** B

**Why B:** st1 (Throughput Optimized HDD) is designed for large sequential workloads such as log processing and is much cheaper per GiB than SSD. A 10 TiB st1 volume has a baseline of about 400 MiB/s (40 MiB/s per TiB) and can burst to the 500 MiB/s maximum.

**Why not the others:**
- A: gp3 meets the throughput, but SSD storage costs considerably more per GiB at 10 TiB.
- C: sc1 has lower throughput (12 MiB/s per TiB baseline, 250 MiB/s max), which cannot sustain 400 MiB/s.
- D: io2 is the most expensive type and is built for IOPS, not cheap sequential throughput.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/hdd-vols.html

---

### Q4
**Answer:** D

**Why D:** sc1 (Cold HDD) is the lowest-cost EBS type, intended for infrequently accessed, throughput-oriented data. Weekly scans of archive files fit that profile.

**Why not the others:**
- A: gp2 is SSD and costs more per GiB.
- B: st1 is for frequently accessed throughput workloads and costs more than sc1.
- C: gp3 is SSD and costs more per GiB than either HDD type.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html

---

### Q5
**Answer:** A

**Why A:** HDD types (st1 and sc1) cannot be boot volumes. gp3 is the low-cost, general-purpose SSD type recommended for boot volumes.

**Why not the others:**
- B: sc1 is also HDD and cannot be a boot volume.
- C: Instance store roots are ephemeral, available only on some AMIs, and lose data on stop.
- D: Size does not change the rule; st1 can never be a boot volume.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html

---

### Q6
**Answer:** B

**Why B:** Instance store is physically attached to the host and delivers the highest random IOPS and lowest latency available on EC2, at no extra storage cost. Because the scratch files can be regenerated from S3, the ephemeral nature is acceptable.

**Why not the others:**
- A: io2 is persistent network storage; it costs more and is still slower than local NVMe for scratch I/O.
- C: EFS is a network file system with higher latency, not a scratch disk.
- D: gp3 is network storage capped at 80,000 IOPS (16,000 before September 2025), well below local NVMe.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html

---

### Q7
**Answer:** C

**Why C:** Instance store data persists only for the life of the instance on its current host. Stopping, hibernating or terminating the instance (or a host failure) loses the data.

**Why not the others:**
- A: Instance store data survives a reboot.
- B: EC2 never copies instance store data to EBS automatically.
- D: Instance store volumes cannot be detached or reattached.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html

---

### Q8
**Answer:** D

**Why D:** EBS volumes are bound to one AZ. A snapshot is stored at the Regional level and can be used to create a volume in any AZ in the Region.

**Why not the others:**
- A: A volume can be attached only to instances in its own AZ.
- B: Multi-Attach works only within one AZ, and only for io1/io2.
- C: Elastic Volumes changes size, type and performance, not the AZ.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html

---

### Q9
**Answer:** B

**Why B:** AMIs are Regional resources. Copying the AMI to eu-west-1 creates a new AMI there and copies its backing snapshots, so instances can launch in that Region.

**Why not the others:**
- A: AMIs are not global; they exist only in the Region where they are created or copied.
- C: Launch permissions share AMIs with accounts, not with Regions.
- D: Snapshot storage is managed by AWS; you cannot access or configure an S3 bucket for it.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/CopyingAMIs.html

---

### Q10
**Answer:** A

**Why A:** io1 and io2 volumes support Multi-Attach to up to 16 Nitro instances in the same AZ. With a cluster-aware file system, all four instances can read and write the same block device safely.

**Why not the others:**
- B: gp3 does not support Multi-Attach.
- C: st1 does not support Multi-Attach, and an NFS server on one instance is a single point of failure.
- D: Separate volumes synchronised by cron are not concurrent shared storage and risk data loss.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes-multi.html

---

### Q11
**Answer:** C

**Why C:** EFS is a Regional NFS file system with a mount target in each AZ, so Linux instances in all three AZs can read and write the same files concurrently.

**Why not the others:**
- A: Multi-Attach volumes cannot span AZs, so each AZ would see different data.
- B: rsync between instance stores is not real-time shared storage and data is lost on stop.
- D: Snapshot copies are point-in-time backups, not shared live storage.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html

---

### Q12
**Answer:** B, D

**Why B, D:** Multi-Attach is available only on Provisioned IOPS SSD volumes (io1 and io2), and one volume can attach to up to 16 Nitro-based instances in the same AZ.

**Why not the others:**
- A: gp3 and st1 do not support Multi-Attach.
- C: Multi-Attach is limited to a single AZ.
- E: Standard file systems are not cluster-aware; concurrent writes from several instances can corrupt data.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes-multi.html

---

### Q13
**Answer:** C

**Why C:** An existing unencrypted volume cannot be encrypted in place. You snapshot it, create an encrypted copy (or an encrypted volume from the snapshot) with the KMS key, create a volume, and swap it in.

**Why not the others:**
- A: Elastic Volumes cannot change encryption status.
- B: Encryption by default applies only to new volumes and snapshot copies, not existing ones.
- D: OS-level encryption does not make the EBS volume encrypted with KMS, and the encryption attribute cannot be set manually.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html

---

### Q14
**Answer:** A

**Why A:** EBS encryption by default is a per-Region account setting. Once enabled, every new volume and snapshot copy in that Region is encrypted automatically, with no action needed from engineers.

**Why not the others:**
- B: An alarm detects problems after the fact; it does not enforce encryption.
- C: Launch templates rely on engineers using them and do not cover all volume creation paths.
- D: Deleting volumes is reactive, disruptive and could destroy data.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/encryption-by-default.html

---

### Q15
**Answer:** D

**Why D:** Snapshots encrypted with the AWS managed key cannot be shared, because that key's policy cannot be changed. Copy the snapshot, re-encrypt it with a customer managed key, allow the partner account in the key policy, and share the copy.

**Why not the others:**
- A: Encrypted snapshots cannot be made public, and public sharing would expose data.
- B: AWS managed keys cannot be shared with other accounts.
- C: Snapshots cannot be decrypted in place.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-modifying-snapshot-permissions.html

---

### Q16
**Answer:** A, B, D

**Why A, B, D:** EBS encryption protects data at rest in the volume, data in transit between the instance and the volume, all snapshots created from the volume, and all volumes created from those snapshots.

**Why not the others:**
- C: Data the application sends to S3 is governed by S3 encryption settings, not EBS.
- E: Application-level column encryption is the application's responsibility.
- F: EBS encryption does not encrypt memory.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html

---

### Q17
**Answer:** B

**Why B:** EBS Snapshots Archive stores full snapshots at up to 75% lower cost for snapshots kept 90 days or longer and rarely accessed. Restoring takes up to 72 hours, which fits the 3-day allowance.

**Why not the others:**
- A: The standard tier is far more expensive for years of rarely restored snapshots.
- C: Deregistering AMIs does not change snapshot storage cost.
- D: Live sc1 volumes cost much more than archived snapshots.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-archive.html

---

### Q18
**Answer:** C

**Why C:** Data Lifecycle Manager can create snapshots on a schedule, keep them in the standard tier for fast restore, and archive them automatically after a set period. That meets both restore objectives with no manual work and minimal cost.

**Why not the others:**
- A: Archived snapshots take up to 72 hours to restore, breaking the "within minutes" requirement for recent ones.
- B: Keeping 10 years in the standard tier is costly, and FSR adds hourly charges per snapshot per AZ.
- D: Cross-Region copies cost the same tier pricing plus transfer and do not address archiving.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-lifecycle.html

---

### Q19
**Answer:** D

**Why D:** Recycle Bin retention rules keep deleted EBS snapshots (and AMIs, and volumes) for a chosen period, from 1 day to 1 year, so they can be recovered after accidental deletion.

**Why not the others:**
- A: Archive is a cheaper storage tier, not protection against deletion.
- B: FSR speeds up restores; it does not keep deleted snapshots.
- C: CloudTrail records who deleted the snapshot but cannot bring it back.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin.html

---

### Q20
**Answer:** A

**Why A:** Fast Snapshot Restore creates volumes that are fully initialized at creation, removing the first-access latency of lazy loading. It is enabled per snapshot and per AZ, so it can be limited to the critical snapshots.

**Why not the others:**
- B: Archived snapshots are slower to use, not faster.
- C: st1 has lower random I/O performance and does not avoid lazy loading.
- D: More provisioned IOPS do not remove the latency of fetching blocks from the snapshot on first read.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-fast-snapshot-restore.html

---

### Q21
**Answer:** B

**Why B:** A golden AMI already contains the packages and application, so instances skip the long installation and become ready much faster. EC2 Image Builder can automate building and updating it.

**Why not the others:**
- A: A bigger instance may install slightly faster but still runs the full 20-minute process.
- C: Where the script is stored does not change how long it runs.
- D: Packages on EFS still need to be installed at boot.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIs.html

---

### Q22
**Answer:** C

**Why C:** AMIs are Regional. Copying the AMI to ap-southeast-2 makes it available for launches in that Region.

**Why not the others:**
- A: A public AMI is still Regional and making it public is a security risk.
- B: AMIs are shared with accounts or organizations, and sharing does not move them between Regions.
- D: Snapshots are also Regional, and an AMI is registered, not attached.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/CopyingAMIs.html

---

### Q23
**Answer:** D

**Why D:** Deregistering an AMI removes the image record but leaves its EBS snapshots. You keep paying for those snapshots until you delete them.

**Why not the others:**
- A: There is no 30-day billing period for deregistered AMIs.
- B: AMIs themselves are not billed; the cost comes from the snapshots.
- C: Snapshots go to the Recycle Bin only when deleted and a retention rule matches; deregistration does not delete them.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/deregister-ami.html

---

### Q24
**Answer:** B

**Why B:** The DeleteOnTermination flag of the root volume is true by default. Setting it to false in the launch template's block device mapping keeps the volume after the instance terminates.

**Why not the others:**
- A: Termination protection does not stop Auto Scaling from terminating instances during scale-in, and does not affect volume deletion.
- C: Weekly snapshots can lose up to a week of audit data.
- D: Instance store data is lost on termination.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-attaching-volume.html

---

### Q25
**Answer:** A

**Why A:** By default the root volume has DeleteOnTermination set to true, and volumes attached after launch have it set to false. The data volumes remained and kept billing.

**Why not the others:**
- B: Root volumes are deleted on termination by default.
- C: EBS has no 30-day post-termination charge.
- D: Volumes are not linked to AMI registration.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/terminating-instances.html

---

### Q26
**Answer:** C

**Why C:** Elastic Volumes increases size while the volume is attached and in use. After the modification, you extend the partition and file system inside the OS to use the new space.

**Why not the others:**
- A: There is no need to stop or detach the volume.
- B: Multi-Attach does not combine volumes, and gp3 does not support it.
- D: EBS volumes do not grow automatically.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/requesting-ebs-volume-modifications.html

---

### Q27
**Answer:** D

**Why D:** EBS volumes cannot be decreased in size, and a volume restored from a snapshot must be at least as large as the snapshot's source volume. The way to get a smaller volume is to create it, copy the data at file level (for example with rsync), and swap the volumes.

**Why not the others:**
- A: Elastic Volumes can only increase size, never decrease it.
- B: A volume created from a snapshot cannot be smaller than the original 4 TiB volume.
- C: Changing type does not allow shrinking, and sc1 is unsuitable as a general data volume here.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-modify-volume.html

---

### Q28
**Answer:** B

**Why B:** Elastic Volumes processes one modification at a time per volume. Under both the older and newer rules, a modification must finish before another can start on the same volume. Older guidance required a 6-hour wait between modifications; since January 2026 you can make up to four modifications per volume in a rolling 24-hour window, each after the previous one completes. Either way, a second change one minute later is rejected.

**Why not the others:**
- A: gp3 IOPS and throughput can be changed while attached and in use.
- C: There is no one-per-week limit.
- D: gp3 throughput can be provisioned up to 2,000 MiB/s.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-modify-volume.html

---

### Q29
**Answer:** A

**Why A:** EFS provides a shared NFS file system that all Linux instances in all AZs mount at the same time, so new uploads are visible to every instance.

**Why not the others:**
- B: Multi-Attach volumes are limited to one AZ and need a cluster-aware file system.
- C: Instance store is local to one instance and ephemeral.
- D: Separate volumes per instance are not shared.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html

---

### Q30
**Answer:** C

**Why C:** FSx for Windows File Server provides fully managed SMB shares with Active Directory integration for Windows clients.

**Why not the others:**
- A: EFS is NFS for Linux clients and is not supported on Windows.
- B: Multi-Attach is block storage in one AZ, not an SMB file share.
- D: Instance store is ephemeral and DFS on it would be self-managed and fragile.

**Ref:** https://docs.aws.amazon.com/fsx/latest/WindowsGuide/what-is.html

---

### Q31
**Answer:** B

**Why B:** EFS lifecycle management moves files that have not been accessed for a set time to Infrequent Access and then to Archive, which have much lower storage prices. Files stay in the same namespace and paths, so users can still open them.

**Why not the others:**
- A: A single-AZ file server on sc1 adds management, loses multi-AZ durability, and changes access paths.
- C: Throughput mode affects performance cost, not storage cost.
- D: Performance mode does not change storage pricing.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/lifecycle-management-efs.html

---

### Q32
**Answer:** C, D

**Why C, D:** One Zone file systems store data in a single AZ at a lower price, which suits dev/test data that can be recreated. A lifecycle policy moves untouched files to the cheaper Infrequent Access class.

**Why not the others:**
- A: Max I/O is a legacy performance mode that does not lower cost and is not available for One Zone.
- B: Provisioning throughput at peak means paying for capacity that is mostly unused.
- E: Regional storage plus cross-Region replication adds cost for durability the team does not need.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/features.html

---

### Q33
**Answer:** A

**Why A:** Elastic throughput (the default) scales automatically with workload demand and charges for what is used. It is recommended for spiky or unpredictable workloads.

**Why not the others:**
- B: Bursting ties throughput to stored size and can run out of burst credits.
- C: Provisioned needs a throughput value to be set and managed.
- D: Max I/O is a performance mode, not a throughput mode.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/performance.html

---

### Q34
**Answer:** C

**Why C:** Provisioned throughput lets you set throughput independent of storage size. AWS guidance is that for steady, predictable workloads with a high average-to-peak ratio, Provisioned is usually cheaper than paying Elastic per-GB transfer charges for constant heavy traffic.

**Why not the others:**
- A: Padding the file system with data to raise Bursting baseline adds storage cost and is a workaround.
- B: Elastic works, but continuous heavy transfer billed per GB usually costs more than a fixed provisioned rate.
- D: Max I/O is a performance mode and does not set throughput.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/performance.html

---

### Q35
**Answer:** B

**Why B:** Each EFS mount target has security groups. Allowing inbound NFS on TCP 2049 only from sg-app restricts network access to the application tier.

**Why not the others:**
- A: Bucket policies apply to S3, not EFS (EFS has file system policies, which are IAM-based, not security-group based).
- C: NFS uses port 2049; blocking 443 does nothing.
- D: Disabling DNS does not stop network access by IP address.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/network-access.html

---

### Q36
**Answer:** D

**Why D:** EFS access points enforce a POSIX user and group for every request and can restrict each application to a specific root directory. One access point per application meets both requirements.

**Why not the others:**
- A: Security groups control network access, not directories or POSIX identity.
- B: S3 bucket policies do not apply to EFS.
- C: There is only one mount target per AZ, and mount targets do not enforce directories or identities.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/efs-access-points.html

---

### Q37
**Answer:** A

**Why A:** The EFS mount helper's TLS option encrypts NFS traffic in transit. A file system policy that denies requests where aws:SecureTransport is false enforces it for every client.

**Why not the others:**
- B: Encryption at rest does not protect data on the network.
- C: Gateway endpoints exist for S3 and DynamoDB and do not carry EFS traffic.
- D: Private subnets limit exposure but do not encrypt traffic.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/encryption-in-transit.html

---

### Q38
**Answer:** C

**Why C:** Encryption at rest for EFS can be enabled only when the file system is created. To meet the policy, create an encrypted file system and migrate the data, for example with AWS DataSync.

**Why not the others:**
- A: Encryption at rest cannot be turned on for an existing EFS file system.
- B: TLS protects data in transit, not at rest.
- D: EBS encryption by default applies to EBS, not EFS.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/encryption-at-rest.html

---

### Q39
**Answer:** A, E

**Why A, E:** EFS is an NFS file system for Linux clients, and its capacity is elastic: it grows and shrinks automatically and you pay for what you store.

**Why not the others:**
- B: Windows SMB workloads should use FSx for Windows File Server.
- C: No capacity provisioning is needed.
- D: Regional file systems store data across multiple AZs; only One Zone uses a single AZ.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html

---

### Q40
**Answer:** B

**Why B:** A 100 GiB gp2 volume has a baseline of only 300 IOPS and relies on burst credits to reach 3,000. When BurstBalance hits zero, performance drops. gp3 gives 3,000 IOPS baseline at any size, and costs less per GiB.

**Why not the others:**
- A: st1 has very low IOPS and suits sequential throughput, not databases.
- C: io2 at 64,000 IOPS is far more expensive than needed.
- D: gp2 does not support Multi-Attach, and a second volume does not help the first.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html

---

### Q41
**Answer:** D

**Why D:** gp3 lets you provision IOPS and throughput independently of size, so a 200 GiB volume can have 10,000 IOPS and 500 MiB/s at gp3 prices.

**Why not the others:**
- A: Over-provisioning gp2 to 3,334 GiB pays for storage you do not need, and gp2 throughput tops out at 250 MiB/s.
- B: io2 provisioned IOPS are priced much higher than gp3 IOPS.
- C: st1 has a maximum of 500 IOPS.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html

---

### Q42
**Answer:** A

**Why A:** io2 volumes are designed for 99.999% durability (0.001% annual failure rate). The other types offer 99.8%-99.9%.

**Why not the others:**
- B: io1 has 99.8%-99.9% durability.
- C: gp3 has 99.8%-99.9% durability.
- D: gp2 has 99.8%-99.9% durability.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html

---

### Q43
**Answer:** C, E

**Why C, E:** Unattached volumes still bill for provisioned storage; snapshotting them (if retention requires) and deleting them stops that cost. Migrating gp2 to gp3 lowers price per GiB with equal or better baseline performance.

**Why not the others:**
- A: io2 is the most expensive type.
- B: Instance store is ephemeral and unsuitable for database data that must persist.
- D: FSR adds hourly charges.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html

---

### Q44
**Answer:** C

**Why C:** Storage-optimized instances with NVMe instance store deliver extremely high random IOPS, and the storage cost is included in the instance price. Because the database replicates every item three times and rebuilds failed nodes, losing a node's local data is tolerated.

**Why not the others:**
- A: io2 can reach high IOPS but provisioned IOPS are expensive at this scale.
- B: gp3 is capped at 80,000 IOPS (16,000 before September 2025) and charges for provisioned IOPS above baseline.
- D: A shared network file system adds latency and is not suited to a database's per-node storage.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html

---

### Q45
**Answer:** D

**Why D:** Instance store data persists through an operating system reboot, because the instance stays on the same host.

**Why not the others:**
- A: Data is lost on stop, hibernate or terminate, not reboot.
- B: EC2 does not move instance store data to EBS.
- C: A reboot does not move the instance to another host.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html

---

### Q46
**Answer:** A

**Why A:** With no-reboot, EC2 snapshots the volumes while the OS may have buffered writes, so the image can be crash-consistent at best. Letting EC2 reboot, stopping the instance, or flushing and freezing writes gives a consistent image.

**Why not the others:**
- B: AMIs of databases should be EBS-backed; instance store does not help consistency.
- C: Multi-Attach does not apply to root volumes for this purpose and does not affect consistency.
- D: Encryption has no effect on file system consistency.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/creating-an-ami-ebs.html

---

### Q47
**Answer:** B, E

**Why B, E:** An Amazon Data Lifecycle Manager policy targets volumes by tag, creates snapshots on a schedule and deletes them after the retention period. A cross-Region copy rule in the same policy copies each snapshot to the DR Region automatically.

**Why not the others:**
- A: AWS Config evaluates configuration compliance; it does not create snapshots.
- C: CloudTrail logs API calls; it does not schedule snapshots.
- D: Cron jobs on instances add operational overhead and fail if the instance is down.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-lifecycle.html

---

### Q48
**Answer:** C

**Why C:** AWS Backup centrally manages backups for EBS, EFS and many other services, and backup policies in AWS Organizations apply consistent schedules and retention across accounts.

**Why not the others:**
- A: DLM is per account and covers EBS snapshots and AMIs only, not EFS.
- B: Archive is a storage tier, not a backup policy tool.
- D: EFS Replication copies EFS file systems only and is not a backup policy.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/manage-cross-account.html

---

### Q49
**Answer:** D

**Why D:** EBS snapshots are incremental, but deleting a snapshot removes only data not needed by any other snapshot. Each remaining snapshot can still restore the full volume.

**Why not the others:**
- A: Restoring any snapshot gives the complete volume as of that point in time.
- B: There is no dependency failure; referenced blocks are kept.
- C: Snapshots are restored independently.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-deleting-snapshot.html

---

### Q50
**Answer:** A

**Why A:** Each instance type has a maximum EBS bandwidth. A small instance can limit total EBS throughput below what the volume is provisioned for, so a larger or EBS-bandwidth-optimised instance is needed.

**Why not the others:**
- B: gp3 throughput is provisioned independently of size (up to 1,000 MiB/s before September 2025 and 2,000 MiB/s since).
- C: st1 tops out at 500 MiB/s, so it would be slower, not faster.
- D: Encryption has minimal effect on throughput.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-performance.html

---

### Q51
**Answer:** B

**Why B:** A customer managed KMS key gives the company control of the key policy, rotation and enabling or disabling the key. Disabling the key prevents volumes encrypted with it from being attached or read once their cached data key is gone.

**Why not the others:**
- A: AWS managed keys have policies the customer cannot change and cannot be disabled.
- C: AWS owned keys are not visible to or controlled by the customer.
- D: SSE-S3 is for Amazon S3, not EBS.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk

---

### Q52
**Answer:** C

**Why C:** Block public access for EBS snapshots is a Regional account setting that prevents snapshots from being shared publicly.

**Why not the others:**
- A: Encryption by default does not stop someone from changing sharing settings on unencrypted snapshots created earlier.
- B: Recycle Bin protects against deletion, not exposure.
- D: FSR is a performance feature.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/block-public-access-snapshots.html

---

### Q53
**Answer:** D

**Why D:** IA charges for each GB read. Files that are read again every two weeks should not move to IA after 7 days. A longer transition period plus the "transition into Standard on first access" policy keeps hot files in Standard while still tiering truly cold files.

**Why not the others:**
- A: Disabling lifecycle management loses the savings on genuinely cold data.
- B: One Zone lowers price but changes availability and does not fix the access charges.
- C: Throughput mode does not affect IA access charges.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/lifecycle-management-efs.html

---

### Q54
**Answer:** A

**Why A:** KMS keys are Regional. When copying an encrypted snapshot to another Region, the copy is encrypted with a KMS key in the destination Region (a customer managed key you specify, or the default EBS key there).

**Why not the others:**
- B: Standard KMS keys are Regional, not global (multi-Region keys exist but still need a replica in the destination).
- C: An encrypted snapshot's copy stays encrypted.
- D: Snapshots are not stored in customer S3 buckets.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/ebs-copy-snapshot.html

---

### Q55
**Answer:** B

**Why B:** The EFS Archive storage class requires the Elastic throughput mode. Switching to Elastic makes the Archive lifecycle transition available.

**Why not the others:**
- A: Max I/O is not supported with Elastic throughput and does not enable Archive.
- C: Archive is not tied to One Zone.
- D: Replication is unrelated to storage class transitions.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/features.html

---

### Q56
**Answer:** A, C, D

**Why A, C, D:** EFS provides shared uploads across all AZs. gp3 is the cost-effective SSD boot volume. Instance store gives fast local scratch space for data that can be regenerated, at no additional cost.

**Why not the others:**
- B: sc1 cannot be a boot volume.
- E: gp3 does not support Multi-Attach, and Multi-Attach cannot span AZs.
- F: st1 cannot be a boot volume.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Storage.html

---

### Q57
**Answer:** C

**Why C:** EFS can be mounted by ECS tasks on Fargate and by Lambda functions, giving both persistent, shared file storage.

**Why not the others:**
- A: Lambda and Fargate cannot mount Multi-Attach EBS volumes this way, and gp3 does not support Multi-Attach.
- B: Fargate does not expose host instance store, and data would not persist.
- D: Snapshots are backups, not mountable shared storage.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/configuration-filesystem.html

---

### Q58
**Answer:** A

**Why A:** General Purpose performance mode (the default) has the lowest per-operation latency and is recommended for latency-sensitive workloads such as web serving and CMS.

**Why not the others:**
- B: Max I/O has higher latency and is a legacy option for highly parallel workloads.
- C: Provisioned is a throughput mode, not a performance mode.
- D: Bursting is a throughput mode, not a performance mode.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/performance.html

---

### Q59
**Answer:** D

**Why D:** Without FSR, blocks load lazily from the snapshot on first read. Reading every block in advance (fio or dd), or creating the volume with a provisioned initialization rate, fully hydrates the volume before go-live.

**Why not the others:**
- A: More IOPS do not remove the first-read latency of fetching from the snapshot.
- B: st1 performs poorly for databases and still loads lazily.
- C: Moving to another Region does nothing for initialization.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html

---

### Q60
**Answer:** B

**Why B:** EFS Replication continuously copies a file system to another Region, typically with an RPO of minutes, and is fully managed.

**Why not the others:**
- A: Nightly backups give an RPO of up to 24 hours.
- C: A cron rsync job is self-managed and slower to detect changes.
- D: EBS snapshots of client instances do not contain the EFS data.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/efs-replication.html

---

### Q61
**Answer:** C

**Why C:** A customer managed KMS key has a key policy the security team writes, and every use is logged in CloudTrail. Setting it as the default EBS encryption key makes new volumes use it automatically.

**Why not the others:**
- A: Application encryption adds work and does not meet the "keys at rest for EBS" requirement simply.
- B: AWS managed key policies cannot be modified.
- D: Instance store encryption uses hardware keys that the customer does not manage, and data is ephemeral.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/encryption-by-default.html

---

### Q62
**Answer:** B, D

**Why B, D:** Instance store data survives a reboot, and its cost is included in the instance's hourly price.

**Why not the others:**
- A: Instance store volumes cannot be detached or moved.
- C: The EBS snapshot API works on EBS volumes only.
- E: Instance store data is lost when the instance is stopped.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html

---
