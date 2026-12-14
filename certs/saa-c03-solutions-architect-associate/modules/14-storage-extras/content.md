# Storage Extras: Snow Family, FSx, Storage Gateway, Transfer Family, DataSync

SAA-C03, Module 14 · Builds on Module 5 (EBS, EFS, instance store) and Modules 10-12 (S3 storage classes, lifecycle, security).

## Exam relevance

- **Task 3.1 High-performing, scalable storage**: choose the right file system (EFS vs FSx for Windows/Lustre/ONTAP/OpenZFS), deployment types, SSD vs HDD, hybrid storage with Storage Gateway.
- **Task 3.5 Data ingestion and transformation**: move data into AWS online (DataSync, Transfer Family, Storage Gateway) or offline (Snowball Edge, Data Transfer Terminal); pick by data size, bandwidth, deadline and protocol.
- **Task 4.1 Cost-optimized storage**: scratch vs persistent Lustre, HDD vs SSD, Intelligent-Tiering storage classes in FSx, tape replacement with Tape Gateway, archiving with S3 Glacier.

Typical exam patterns:
- "Windows file shares, SMB, Active Directory, NTFS ACLs" → FSx for Windows File Server.
- "HPC / ML training, sub-millisecond, hundreds of GB/s, process data in S3" → FSx for Lustre (scratch for temporary, persistent for long-running).
- "NFS + SMB + iSCSI, migrate NetApp, dedupe, instant clones" → FSx for NetApp ONTAP.
- "Migrate ZFS / Linux NFS workloads, point-in-time clones" → FSx for OpenZFS.
- "On-premises apps need NFS/SMB access to S3 with local cache" → S3 File Gateway.
- "iSCSI block volumes backed by AWS, cached vs stored" → Volume Gateway.
- "Replace physical tapes, keep backup software" → Tape Gateway.
- "Partners upload with SFTP into S3" → AWS Transfer Family.
- "Migrate / schedule sync from NFS/SMB to S3/EFS/FSx, preserve metadata" → DataSync.
- "Hundreds of TB, slow link, would take weeks" → offline transfer (Snowball Edge for existing customers, Data Transfer Terminal).

## Core concepts

### Offline data transfer: AWS Snow Family and its successors
- **Snowball Edge** is a rugged, secure device AWS ships to you: load data locally, ship it back, AWS imports into **S3**. Two models: **Storage Optimized** (about 210 TB usable NVMe) and **Compute Optimized** (more vCPU/memory, GPU option, for edge compute with EC2 instances or Lambda via IoT Greengrass). Data is encrypted with KMS keys; devices use tamper-evident enclosures and TPM.
- **Rule of thumb**: if moving the data over the network would take **more than about a week**, consider offline transfer. Example: 100 TB over 1 Gbps ≈ 12 days; 1 PB over 1 Gbps ≈ 124 days.
- **Edge computing**: process data where it is generated with limited or no connectivity (ships, trucks, mines): preprocessing, ML inference, transcoding.
- **Snowball cannot import directly into Glacier**: import to S3, then a **lifecycle rule** transitions objects to S3 Glacier storage classes.
- **Availability (important update)**: Snowcone and Snowmobile were retired in 2024. Since **7 Nov 2025 Snowball Edge is available only to existing customers**, and the Snow console stops working after 31 Dec 2026. New customers should use **AWS DataSync** (online), **AWS Data Transfer Terminal** (bring your own drives to a physical AWS site with high-speed links; Enterprise customers; locations in the US, Europe, Asia Pacific), AWS Partner offline transfer services, and **AWS Outposts** for edge compute. The exam may still describe Snowball; know both.

### Amazon FSx (managed third-party file systems)

| | FSx for Windows File Server | FSx for Lustre | FSx for NetApp ONTAP | FSx for OpenZFS |
|---|---|---|---|---|
| Protocols | SMB (Linux clients can also mount SMB shares) | Lustre client (POSIX, Linux) | NFS, SMB, iSCSI (and S3 via access points) | NFS v3/v4/v4.1/v4.2 (and S3 via access points) |
| Use cases | Windows apps, home dirs, SQL Server, SharePoint, .NET | HPC, ML training, media rendering, EDA, financial modeling | Lift-and-shift NetApp/NAS, multi-protocol, VMware Cloud on AWS | Lift-and-shift ZFS/Linux NFS, dev/test clones |
| Highlights | AD integration, NTFS ACLs, user quotas, DFS Namespaces, VSS shadow copies, FSRM | Hundreds of GB/s, millions of IOPS, sub-ms; S3 data repository (lazy load, export) | Auto grow/shrink, snapshots, SnapMirror replication, compression, dedupe, FlexClone instant clones | Snapshots, compression, instant clones, high IOPS with sub-ms latency |
| Availability | Single-AZ or **Multi-AZ** (active/standby) | Scratch or Persistent (single AZ) | Single-AZ or Multi-AZ | Single-AZ or Multi-AZ |
| Storage | SSD or HDD | SSD, HDD, or **Intelligent-Tiering** (2025, elastic) | SSD tier + elastic capacity pool tier | SSD or Intelligent-Tiering |
| Backups | Daily automatic backups to S3, AWS Backup | Persistent: backups to S3 | Snapshots + backups | Snapshots + backups |

**FSx for Windows File Server details**
- Joins your **Microsoft AD** (AWS Managed Microsoft AD or self-managed); supports NTFS ACLs, quotas, DFS Namespaces to group shares, DFS Replication for single-AZ setups.
- Accessible from on premises over VPN or Direct Connect; Linux EC2 can mount SMB shares.
- SSD for latency-sensitive workloads (databases, analytics); HDD for broad, cost-sensitive workloads (home directories, CMS).
- Scales to tens of GB/s throughput and hundreds of thousands to millions of IOPS.

**FSx for Lustre details**
- "Linux + cluster". Parallel distributed file system for compute-intensive workloads.
- **Scratch**: temporary storage, no replication, data lost if a server fails; high burst throughput (scratch 2: 200 MB/s per TiB baseline); cheapest for short-term processing.
- **Persistent**: long-term storage, data replicated within the same AZ, failed file servers replaced in minutes; for long-running or sensitive workloads. Persistent 2 is the current generation.
- **S3 integration**: link a data repository (S3 bucket/prefix) so objects appear as files (lazy loaded), and write results back to S3 (auto export).
- Accessible from on premises over VPN/Direct Connect.

**FSx for NetApp ONTAP**: works with Linux, Windows, macOS, VMware Cloud on AWS, WorkSpaces, AppStream 2.0, EC2/ECS/EKS. Point-in-time **instant cloning** for testing; storage efficiency (compression, dedupe) lowers cost; SnapMirror for DR.

**FSx for OpenZFS**: NFS only (no SMB); good for migrating ZFS or Linux file servers; instant clones; up to about a million IOPS with sub-millisecond latency on SSD.

### Hybrid storage: AWS Storage Gateway
Bridges on-premises applications to cloud storage. Runs as a VM on VMware ESXi, Microsoft Hyper-V or Linux KVM on premises, or as an EC2 instance. (The physical Storage Gateway Hardware Appliance was discontinued for new orders in May 2025.) Uses a local cache for low-latency access; data goes to AWS over HTTPS (Internet or Direct Connect).

| Gateway type | Protocol on premises | Backed by | Use |
|---|---|---|---|
| **S3 File Gateway** | NFS, SMB | S3 objects (Standard, Standard-IA, One Zone-IA, Intelligent-Tiering; lifecycle to Glacier classes) | File shares whose data lives as S3 objects; recently used data cached locally; SMB integrates with AD; IAM role per gateway for bucket access |
| **Volume Gateway – cached** | iSCSI | S3 with EBS snapshots | Primary data in AWS, frequently accessed data cached locally |
| **Volume Gateway – stored** | iSCSI | Full dataset on premises, async point-in-time backups to S3 as EBS snapshots | Low-latency access to all data; snapshots can be restored to on-premises volumes or EBS |
| **Tape Gateway** | iSCSI VTL (media changer + tape drives) | Virtual tapes in S3; archived tapes in S3 Glacier Flexible Retrieval or Deep Archive | Replace physical tapes without changing backup software (Veeam, Veritas, Commvault...) |

- **FSx File Gateway** (on-premises cache for FSx for Windows shares) is **no longer available to new customers** (since Oct 2024). For new designs, access FSx for Windows directly over VPN/Direct Connect, or use DFS/caching alternatives.
- Storage Gateway is for **ongoing hybrid access**; DataSync is for **migration/transfer jobs**.

### AWS Transfer Family
- Fully managed **SFTP, FTPS, FTP and AS2** endpoints that store files in **Amazon S3 or Amazon EFS**. No servers to run; multi-AZ; pay per endpoint-hour plus data uploaded/downloaded.
- Keep existing client workflows and DNS name (Route 53 CNAME); users authenticate with service-managed SSH keys or an identity provider (Microsoft AD, LDAP via custom Lambda/API Gateway, Okta, Cognito). IAM role grants the storage access.
- Endpoint types: public (SFTP only), VPC with internet-facing Elastic IPs (allowlisting, security groups), VPC internal. **FTP (unencrypted) is allowed only inside a VPC**.
- Managed workflows for post-upload processing (scan, decrypt, copy, tag). SFTP connectors push/pull files to external partner servers. **Transfer Family web apps** (2025) provide a browser UI for S3 file access.

### AWS DataSync
- Online data movement service: **on-premises or other clouds ↔ AWS**, and **AWS ↔ AWS** storage.
- Sources/targets: NFS, SMB, HDFS, self-managed object storage, Azure Blob, Google Cloud Storage → **S3 (any storage class, including Glacier classes), EFS, FSx for Windows, Lustre, ONTAP, OpenZFS**.
- **Agent** needed for on-premises (or other self-managed) storage; installed as a VM near the source. **No agent** for AWS-to-AWS transfers and, with Enhanced mode, some cloud-to-S3 transfers.
- Preserves file permissions and metadata (POSIX, SMB ACLs, timestamps); in-line integrity verification; encryption in transit (TLS); bandwidth throttling; filters.
- Tasks can be scheduled (hourly, daily, weekly) for ongoing sync; each task can saturate about 10 Gbps. **Enhanced mode** (2024-2026) removes file-count limits and parallelizes listing, transfer and verification for large datasets.
- Combine with Direct Connect for reliable bandwidth; for initial bulk loads larger than the network allows, seed offline first then sync incrementals with DataSync.

## Decision tables

### File storage chooser

| Requirement | Pick |
|---|---|
| Linux, NFS, elastic, multi-AZ, many EC2/containers | Amazon EFS |
| Windows SMB, AD, NTFS ACLs, DFS | FSx for Windows File Server |
| Windows file server HA across AZs | FSx for Windows **Multi-AZ** |
| HPC/ML scratch processing of S3 data, lowest cost | FSx for Lustre **scratch** + S3 data repository |
| Long-running HPC with durable data | FSx for Lustre **persistent** |
| NFS + SMB + iSCSI from one system, NetApp migration | FSx for NetApp ONTAP |
| ZFS migration, NFS, instant clones | FSx for OpenZFS |
| File data must also be readable via S3 API in place | FSx for OpenZFS / ONTAP with S3 access points (or Lustre S3 repository) |

### Data transfer chooser

| Requirement | Pick |
|---|---|
| One-time or scheduled migration of NFS/SMB data to S3/EFS/FSx, preserve metadata | DataSync |
| Copy between EFS and S3 / between AWS Regions or accounts | DataSync (no agent) |
| Ongoing on-premises access to S3-backed file shares with local cache | S3 File Gateway |
| On-premises block storage backed up to AWS | Volume Gateway (stored) |
| Expand on-premises block capacity using AWS | Volume Gateway (cached) |
| Replace tape library | Tape Gateway |
| External partners use SFTP/FTPS/AS2 | Transfer Family |
| 100s of TB-PB, slow link, deadline | Snowball Edge (existing customers) / Data Transfer Terminal / partner devices |
| Edge compute with no connectivity | Snowball Edge Compute Optimized (existing) / AWS Outposts |
| Archive into Glacier from Snowball | Import to S3 + lifecycle rule |

## Architecture patterns

**HPC on S3 data**

```
S3 data lake ──(data repository association, lazy load)──► FSx for Lustre (scratch) ◄── EC2 compute fleet
      ▲                                                               │
      └──────────────────── export results ───────────────────────────┘
```

**Hybrid file share**

```
On-prem apps ─NFS/SMB─► S3 File Gateway (VM, local cache) ─HTTPS─► S3 Standard ─lifecycle─► S3 Glacier
```

**Tape replacement**

```
Backup software ─iSCSI VTL─► Tape Gateway ─► Virtual tapes in S3 ─eject/archive─► S3 Glacier Deep Archive
```

**Migration with cutover**

```
NFS/SMB ─► DataSync agent ─TLS─► DataSync ─► EFS / FSx / S3   (scheduled incrementals until cutover)
```

## Recent changes

- **2024**: Snowcone and Snowmobile retired; older Snowball Edge models discontinued. Slides still list Snowcone and Snowmobile.
- **Oct 2024**: Amazon FSx File Gateway closed to new customers (slides list "S3 & FSx File Gateway").
- **Oct 2024 onward**: DataSync Enhanced mode (S3-to-S3, then cross-cloud agentless in May 2025, on-premises NFS/SMB with agent in Dec 2025, EFS/FSx for Lustre in 2026).
- **Dec 2024**: AWS Data Transfer Terminal: physical upload sites (expanded through 2025-2026 to US, Europe, Sydney, Tokyo).
- **2025**: Transfer Family web apps; dual-stack endpoints.
- **May 2025**: FSx for Lustre Intelligent-Tiering storage class (elastic, lowest-cost Lustre). Storage Gateway Hardware Appliance no longer sold.
- **Jun/Dec 2025**: S3 access points can be attached to FSx for OpenZFS and FSx for NetApp ONTAP volumes.
- **7 Nov 2025**: **Snowball Edge available only to existing customers**; recommended alternatives are DataSync, Data Transfer Terminal, partners and Outposts. Slides present Snowball as the default offline option.
- **Nov 2025**: FSx for Windows supports File Server Resource Manager (FSRM).
- **Apr 2026**: Amazon S3 Files (S3 buckets accessible as NFS file systems, built on EFS) launched; may appear as a distractor in newer material.
- **Jul 2026**: DataSync Enhanced mode adds HDFS, Azure Blob and self-managed object storage agents, Hyper-V agents, and EFS/FSx for Lustre locations.
- **31 Dec 2026**: AWS Snow console and Snowball resources become inaccessible.
- **Exam lag**: changes from 2026 onward (S3 Files, the July 2026 DataSync additions, Snow console shutdown) are newer than most exam items. No answer in this bank depends on them; Snowball questions are framed for existing customers so the answer holds before and after the Nov 2025 availability change.

## Exam traps

- Snowball imports into **S3**, never directly into Glacier.
- Lustre **scratch** is not replicated; persistent is replicated **within one AZ** (not multi-AZ).
- FSx for Lustre is Linux-only; Windows clients need FSx for Windows or ONTAP.
- FSx for OpenZFS does **not** support SMB; ONTAP supports NFS, SMB and iSCSI.
- EFS is NFS for Linux; it is not for Windows SMB workloads.
- Volume Gateway **cached** keeps primary data in AWS; **stored** keeps primary data on premises.
- Tape Gateway archives go to S3 Glacier Flexible Retrieval or Deep Archive; retrieving an archived tape takes hours.
- DataSync is for transfers/sync jobs; Storage Gateway is for continuous hybrid access with caching.
- DataSync needs an **agent** only when one side is self-managed storage (on premises/other cloud in Basic mode).
- Transfer Family stores to S3 or EFS only (not FSx, not EBS). Plain FTP endpoints only inside a VPC.
- "Weeks to transfer over the network" plus "existing Snowball customer" → Snowball Edge; new customers → Data Transfer Terminal or DataSync over Direct Connect.

## Key takeaways

- Offline transfer when network time exceeds about a week; Snowball Edge for existing customers, Data Transfer Terminal or partners for new ones.
- Snowball → S3 → lifecycle → Glacier.
- FSx for Windows: SMB, AD, NTFS, DFS, Multi-AZ, SSD/HDD.
- FSx for Lustre: HPC/ML, S3 integration, scratch (cheap, temporary) vs persistent (durable, same-AZ replication).
- FSx for ONTAP: NFS/SMB/iSCSI, NetApp migration, dedupe/compression, instant clones.
- FSx for OpenZFS: NFS, ZFS migration, high IOPS, instant clones.
- Storage Gateway: S3 File Gateway (NFS/SMB to S3), Volume Gateway (iSCSI cached/stored, EBS snapshots), Tape Gateway (VTL to S3/Glacier).
- FSx File Gateway and the hardware appliance are no longer offered to new customers.
- Transfer Family: managed SFTP/FTPS/FTP/AS2 into S3 or EFS, with external identity providers.
- DataSync: agent-based or agentless transfers to S3/EFS/FSx, keeps metadata, schedules, up to 10 Gbps per task.
- Storage comparison: S3 objects, EBS one instance (Multi-Attach io volumes aside), instance store fastest but ephemeral, EFS shared Linux, FSx specialized file systems.

## Further reading

- https://docs.aws.amazon.com/snowball/latest/developer-guide/snowball-edge-availability-change.html
- https://docs.aws.amazon.com/datatransferterminal/latest/userguide/what-is-dtt.html
- https://docs.aws.amazon.com/fsx/latest/WindowsGuide/what-is.html
- https://docs.aws.amazon.com/fsx/latest/LustreGuide/using-fsx-lustre.html
- https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/what-is-fsx-ontap.html
- https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/what-is-fsx.html
- https://docs.aws.amazon.com/storagegateway/latest/userguide/WhatIsStorageGateway.html
- https://docs.aws.amazon.com/filegateway/latest/files3/what-is-file-s3.html
- https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html
- https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html
- https://aws.amazon.com/fsx/when-to-choose-fsx/
