# EC2 Instance Storage: EBS, AMI, Instance Store, EFS

SAA-C03, Module 05 · builds on Modules 03-04 (EC2 basics, hibernation needs an encrypted EBS root)

## Exam relevance

- **3.1 High-performing storage**: choose the EBS volume type from IOPS/throughput/latency needs,
  instance store for extreme IOPS scratch space, EFS for shared POSIX file storage, Multi-Attach.
- **4.1 Cost-optimized storage**: gp2 to gp3 migration, st1/sc1 for throughput or cold data, EBS
  Snapshots Archive, EFS lifecycle to IA and Archive, One Zone classes, right-sizing with Elastic Volumes.
- **1.3 Data security controls**: EBS encryption with KMS, encrypting an unencrypted volume via
  snapshot copy, encryption by default, sharing encrypted snapshots/AMIs, EFS encryption at rest and in
  transit, Recycle Bin protection.

Typical question shapes: "database needs 100,000 IOPS sub-millisecond", "hundreds of Linux instances
need a shared file system", "lowest cost for large sequential logs", "encrypt an existing unencrypted
volume", "temporary cache with millions of IOPS", "launch pre-configured servers quickly".

## Core concepts

### Amazon EBS volumes

- Network-attached block storage. A volume lives in **one Availability Zone** and is replicated within
  that AZ. To move it to another AZ or Region, snapshot it and restore/copy the snapshot.
- Normally attached to one instance at a time (Multi-Attach is the exception). An instance can have
  many volumes.
- You provision size and (for gp3/io1/io2) IOPS and throughput. You pay for what you provision.
- **Elastic Volumes**: increase size, change type, or change IOPS/throughput while the volume is in use.
  You cannot shrink a volume. Since January 2026 you can make up to **four modifications per volume in
  a rolling 24-hour window**, each one starting after the previous one completes (the old rule was one
  modification every 6 hours).
- **Delete on termination**: on by default for the root volume, off by default for additional volumes
  attached at launch or later. Turn it off for the root if you must keep it after termination.
- EBS-optimized instances give dedicated bandwidth to EBS (default on current-generation types).

### EBS volume types (current numbers)

| Type | Class | Size | Max IOPS | Max throughput | Notes |
|---|---|---|---|---|---|
| **gp3** | General Purpose SSD | 1 GiB-64 TiB | 80,000 | 2,000 MiB/s | Baseline 3,000 IOPS and 125 MiB/s included at any size; IOPS and throughput provisioned independently of size. Default choice; about 20% cheaper per GiB than gp2 |
| **gp2** | General Purpose SSD | 1 GiB-16 TiB | 16,000 | 250 MiB/s | 3 IOPS per GiB (min 100), burst to 3,000 for small volumes; IOPS tied to size; max IOPS reached at 5,334 GiB |
| **io2 Block Express** | Provisioned IOPS SSD | 4 GiB-64 TiB | 256,000 | 4,000 MiB/s | Sub-millisecond latency, 99.999% durability, up to 1,000 IOPS per GiB, Multi-Attach |
| **io1** | Provisioned IOPS SSD | 4 GiB-16 TiB | 64,000 | 1,000 MiB/s | 50 IOPS per GiB; full IOPS only on Nitro instances (32,000 otherwise); Multi-Attach |
| **st1** | Throughput Optimized HDD | 125 GiB-16 TiB | 500 | 500 MiB/s | Big data, data warehouses, log processing; **cannot be a boot volume** |
| **sc1** | Cold HDD | 125 GiB-16 TiB | 250 | 250 MiB/s | Lowest cost, infrequently accessed data; **cannot be a boot volume** |

- Boot volumes: gp2, gp3, io1, io2 (and the previous-generation magnetic `standard`).
- When the scenario needs more than 80,000 IOPS or more than 2,000 MiB/s on one volume, or needs
  sustained sub-millisecond latency and five-nines durability, pick io2 Block Express.

### EBS Multi-Attach

- Attach one **io1 or io2** volume to **up to 16 Nitro instances in the same AZ**.
- Every instance has full read/write access, so the application must manage concurrent writes. Use a
  **cluster-aware file system** (for example GFS2, OCFS2), not XFS/ext4.
- Use cases: clustered Linux applications such as Oracle RAC-style or shared-disk HA clusters.
- If instances in different AZs need shared storage, use EFS (or FSx), not Multi-Attach.

### EBS snapshots

- Point-in-time, **incremental** backups stored in Regional, multi-AZ storage managed by AWS (built on
  Amazon S3, but you do not see them in a bucket).
- You do not have to detach the volume, but for consistency you should flush I/O or stop the instance
  (or use application-consistent snapshots via AWS Backup / Systems Manager).
- Restore to any AZ in the Region; **copy across Regions or accounts** for DR and migration.
- **EBS Snapshots Archive**: move a full snapshot to an archive tier that is up to 75% cheaper. Minimum
  90-day archive period. Restoring back to the standard tier takes up to 24-72 hours.
- **Recycle Bin**: retention rules keep deleted snapshots (and AMIs, and since Nov 2025 EBS volumes)
  for 1 day to 1 year so accidental deletions can be recovered.
- **Fast Snapshot Restore (FSR)**: volumes created from the snapshot are fully initialized with no
  first-read latency penalty. Enabled per snapshot per AZ, billed per hour. Without FSR, blocks are
  lazily loaded from the snapshot on first access (or you pre-warm by reading every block; you can now
  also set a provisioned volume initialization rate).
- **Amazon Data Lifecycle Manager (DLM)** automates snapshot and EBS-backed AMI creation, retention,
  copy and archive. **AWS Backup** does the same across many services centrally.

### AMIs (Amazon Machine Images)

- A template to launch instances: root volume snapshot(s) plus launch permissions and block device
  mapping. Public AMIs, your own AMIs, and AWS Marketplace AMIs.
- AMIs are **Regional**. Copy an AMI to another Region to launch there (snapshots are copied too).
- Creating an AMI from an instance: stop it (recommended for consistency) or use no-reboot, then
  create the image; EBS snapshots are created behind the scenes.
- **Golden AMI**: pre-install software and configuration so instances boot ready to serve, which
  shortens scale-out time compared with long user data scripts. EC2 Image Builder automates the
  pipeline (build, test, distribute, share).
- Share AMIs with other accounts or an organization. For an AMI with encrypted snapshots, the
  customer managed KMS key must also be shared (AWS managed key `aws/ebs` cannot be shared).
- Deregistering an AMI does not delete its snapshots; delete those separately (or Recycle Bin rules
  apply).

### EC2 instance store

- Physical disks (often NVMe SSD) **attached to the host**. Very high IOPS and throughput (millions of
  random read IOPS on storage-optimized types such as i4i/i7ie) and very low latency.
- **Ephemeral**: data is lost on stop, hibernate, terminate, or underlying host failure. It survives a
  reboot.
- Size fixed by instance type, included in the instance price, cannot be detached or snapshotted
  natively.
- Use for buffers, caches, scratch data, temporary content, or data replicated across instances
  (distributed databases that handle node loss). Back it up yourself if needed.

### EBS encryption

- AES-256 using AWS KMS keys (the AWS managed key `aws/ebs` or a customer managed key).
- Encrypts data at rest, data in transit between the instance and the volume, all snapshots from the
  volume, and all volumes created from those snapshots. Minimal latency impact; handled transparently.
- **Encryption by default**: an account-level, per-Region setting that encrypts every new volume and
  snapshot copy.
- **Encrypt an unencrypted volume**: snapshot it, copy the snapshot with encryption enabled (or create
  the volume from the unencrypted snapshot with encryption enabled), create a new volume from it, and
  attach it in place of the old one. You cannot directly encrypt an existing volume or decrypt an
  encrypted one.
- Snapshots of encrypted volumes are encrypted. You can re-encrypt with a different key during copy
  (needed for cross-account sharing with a customer managed key).

### Amazon EFS (Elastic File System)

- Managed **NFS v4.1** file system for **Linux** (POSIX) clients. Mount on many EC2 instances,
  containers (ECS, EKS) and Lambda functions across AZs simultaneously. Not for Windows (use FSx for
  Windows File Server).
- Elastic capacity: grows and shrinks automatically to petabytes; pay per GB used (no provisioning).
  More expensive per GB than gp3, but shared and multi-AZ.
- Access control: security groups on mount targets (one mount target per AZ), POSIX permissions,
  IAM authorization and EFS **access points** (enforce a user/group and root directory per application).
- Encryption at rest with KMS (choose at creation) and in transit with TLS (mount helper `-o tls`).
- **Performance modes** (set at creation): **General Purpose** (default, lowest latency, recommended
  for almost everything) and **Max I/O** (legacy, higher latency, not available with Elastic
  throughput or One Zone).
- **Throughput modes**:
  - **Elastic** (default, recommended): scales automatically, pay per GB transferred; up to 20-60
    GiB/s read and 1-5 GiB/s write per file system depending on Region, 1.5 GiB/s per client.
  - **Provisioned**: you set throughput regardless of size; for steady, predictable high throughput.
  - **Bursting**: throughput scales with stored size (50 KiB/s per GiB baseline, burst credits).
- **Storage classes**: EFS Standard (SSD, frequently accessed), EFS Infrequent Access (IA, much lower
  storage price, per-GB access fee), EFS Archive (rarely accessed, about 50% cheaper than IA, needs
  Elastic throughput). **Lifecycle management** moves files by last-access time (for example 30 days to
  IA, 90 days to Archive) and can move them back to Standard on first access.
- **Availability**: Regional (Standard, multi-AZ, for production) or **One Zone** (single AZ, lower
  cost, for dev/test or data that can be recreated; automatic backups on by default). One Zone file
  systems also support IA.
- Replication: EFS Replication copies a file system to another Region or AZ (RPO typically minutes).
  AWS Backup covers EFS backups.

## Decision tables

### Which storage?

| Scenario says... | Pick |
|---|---|
| Boot volume / general workloads / medium DB, best price-performance | gp3 |
| Database needs more than 80,000 IOPS, 99.999% durability, sub-ms latency | io2 Block Express |
| Several instances in one AZ share one block device, clustered app | io1/io2 Multi-Attach + cluster-aware file system |
| Large sequential reads (logs, big data, Kafka, data warehouse), cheap | st1 |
| Cold data on block storage, lowest cost, few scans per day | sc1 |
| Highest IOPS possible, temporary data, cache, scratch, replicated data | Instance store |
| Many Linux instances in several AZs share files | EFS (Standard) |
| Shared files for dev/test only, cheapest | EFS One Zone (+ IA) |
| Windows SMB shared file system | FSx for Windows File Server (not EFS) |
| Launch identical pre-configured servers quickly | Golden AMI (EC2 Image Builder) |
| Launch in another Region | Copy AMI / snapshot to that Region |
| Keep snapshots 90+ days, rarely restored | EBS Snapshots Archive |
| Protect against accidental snapshot/AMI deletion | Recycle Bin retention rule |
| Restored volumes must give full performance immediately | Fast Snapshot Restore |

### EBS vs EFS vs instance store

| | EBS | EFS | Instance store |
|---|---|---|---|
| Type | Block | File (NFS) | Block (local) |
| Scope | One AZ (one instance, or up to 16 with Multi-Attach io1/io2) | Regional (multi-AZ) or One Zone; thousands of clients | One host |
| Persistence | Independent of instance | Independent | Lost on stop/terminate/host failure |
| Capacity | Provisioned | Elastic, pay for use | Fixed by type |
| OS | Any | Linux only | Any |
| Cost per GB | Low | Higher (Standard) but IA/Archive much cheaper | Included in instance price |

### Encryption tasks

| Need | Do |
|---|---|
| Ensure every new volume is encrypted | Enable EBS encryption by default in each Region |
| Encrypt an existing unencrypted volume | Snapshot, copy with encryption (or create encrypted volume from snapshot), swap volumes |
| Share encrypted snapshot/AMI with another account | Use a customer managed key and share the key in its key policy |
| Enforce TLS to EFS | Mount with TLS, file system policy denying `aws:SecureTransport` = false |

## Architecture patterns

**Fast scale-out with golden AMIs**

```
EC2 Image Builder pipeline -> golden AMI (app pre-installed) -> launch template -> Auto Scaling group
                       \-> copy AMI to DR Region
```

**Shared content for a web fleet**

```
          +--------------- EFS (Standard, Elastic throughput, lifecycle -> IA -> Archive)
          |        mount target AZ-a      mount target AZ-b      mount target AZ-c
   EC2 web (AZ-a)          EC2 web (AZ-b)          EC2 web (AZ-c)
```

**Cross-Region DR for EBS**: DLM policy snapshots volumes every hour and copies them to a second
Region (encrypted with a KMS key in that Region). Recover by creating volumes from the copies.

**Encrypting an unencrypted volume**: volume -> snapshot (unencrypted) -> copy snapshot with
encryption (KMS key) -> create volume -> stop instance, detach old, attach new, start.

## Recent changes

Exam items lag behind launches. Practice-question answer keys in this module do not depend on any
change listed here; where a number changed, explanations give both the old and new value.

- **gp3 limits raised (Sep 2025)**: gp3 now goes to 64 TiB, 80,000 IOPS and 2,000 MiB/s (was 16 TiB,
  16,000 IOPS, 1,000 MiB/s). Older material that says "pick io1/io2 above 16,000 IOPS" is out of date.
- **EFS Elastic throughput** increased several times (2024): up to 20-60 GiB/s reads and 5 GiB/s
  writes per file system depending on Region; per-client limit 1.5 GiB/s. Older slides show 3 GiB/s
  read and 1 GiB/s write.
- **EFS Archive storage class (Nov 2023)**: third storage class for data accessed a few times a year;
  requires Elastic throughput.
- **Elastic Volumes (Jan 2026)**: up to four modifications per volume in a rolling 24-hour window,
  replacing the 6-hour wait between modifications.
- **Recycle Bin for EBS volumes (Nov 2025)**: deleted volumes can now be recovered, not only
  snapshots and AMIs.
- **EBS Adaptive Volumes (Dec 2026)**: new `gp3a` and `io2a` types bill for storage actually used
  rather than provisioned size. Too new to be on SAA-C03; note only.
- **EBS Multi-AZ volumes (Dec 2026)**: gp3 and io2 volumes can now be synchronously replicated across
  two AZs. Also too new for the exam; for exam answers treat EBS as single-AZ.
- **Provisioned volume initialization rate (2025)**: set a rate for hydrating a volume from a
  snapshot as a cheaper alternative to FSR for predictable restore times.
- io2 Block Express is now simply "io2"; all io2 volumes use the Block Express architecture.

## Exam traps

- EBS is AZ-scoped. "Attach this volume to an instance in another AZ" is impossible; snapshot and
  restore instead.
- Multi-Attach works only for **io1/io2**, only in **one AZ**, only on Nitro instances, max 16, and
  needs a cluster-aware file system. For cross-AZ sharing, use EFS.
- st1 and sc1 cannot be boot volumes.
- Instance store survives reboot but not stop, hibernate or terminate. Never use it for data that must
  persist unless it is replicated elsewhere.
- Root volumes are deleted on termination by default; additional volumes are not.
- You cannot shrink an EBS volume. Elastic Volumes allows up to four modifications per 24 hours (older
  material says one every 6 hours). After growing a volume, extend the partition and file system in the OS.
- You cannot encrypt an existing volume in place; you go through a snapshot.
- Snapshots of an encrypted volume cannot be shared if encrypted with the AWS managed key; use a
  customer managed key.
- EFS is Linux/NFS only. Windows shared storage = FSx for Windows File Server.
- EFS IA/Archive charge per GB retrieved; great for cold files, bad for hot files.
- Max I/O performance mode is legacy; General Purpose with Elastic throughput is the default answer.
- AMIs and snapshots are Regional; copy them to use them in another Region.

## Key takeaways

- EBS = network block storage locked to one AZ; snapshot to move it.
- gp3 is the default: 3,000 IOPS/125 MiB/s baseline, up to 80,000 IOPS/2,000 MiB/s, independent of size.
- gp2 IOPS scale with size (3 IOPS/GiB, max 16,000).
- io2 Block Express: up to 256,000 IOPS, 4,000 MiB/s, 64 TiB, sub-ms, 99.999% durability.
- st1 for throughput, sc1 for cheapest cold block storage; neither can boot.
- Multi-Attach: io1/io2, same AZ, up to 16 Nitro instances, cluster-aware file system.
- Snapshots are incremental, Regional, copyable across Regions/accounts.
- Snapshots Archive: 75% cheaper, 90-day minimum, up to 72 h to restore.
- Recycle Bin protects snapshots, AMIs and volumes from accidental deletion.
- FSR removes first-read latency on restored volumes.
- AMIs are Regional; golden AMIs speed up boot; EC2 Image Builder automates them.
- Instance store: highest IOPS, ephemeral, survives reboot only.
- EBS encryption uses KMS, covers volume, snapshots and data in transit to the instance.
- Encrypt unencrypted volume: snapshot -> encrypted copy -> new volume.
- EFS: NFS for Linux, multi-AZ, elastic, pay per use, security groups on mount targets.
- EFS storage classes: Standard, IA, Archive with lifecycle policies; One Zone for cheaper non-critical.
- EFS Elastic throughput is the default and recommended mode.

## Further reading

- https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html
- https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes-multi.html
- https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html
- https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-archive.html
- https://docs.aws.amazon.com/ebs/latest/userguide/ebs-fast-snapshot-restore.html
- https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin.html
- https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIs.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html
- https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html
- https://docs.aws.amazon.com/efs/latest/ug/performance.html
- https://docs.aws.amazon.com/efs/latest/ug/features.html
- https://aws.amazon.com/ebs/faqs/
- https://aws.amazon.com/efs/faq/
