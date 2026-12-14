# Amazon EC2: Basics

SAA-C03, Module 03

## Exam relevance

- **3.2 High-performing, elastic compute**: picking the instance family for a workload (compute, memory,
  storage, accelerated), and knowing what can be changed later (instance type needs a stop/start).
- **4.2 Cost-optimized compute**: the most heavily tested part of this module. Match each scenario to
  On-Demand, Reserved Instances, Savings Plans, Spot, Dedicated Hosts/Instances or Capacity Reservations.
- **1.2 Secure workloads**: security groups (stateful, allow-only, SG referencing), safe admin access
  (SSH keys, EC2 Instance Connect, Session Manager), IAM roles instead of keys (Module 02).

## Core concepts

### What EC2 gives you
Infrastructure as a service: virtual machines (instances), virtual drives (EBS), load balancing (ELB) and
scaling (Auto Scaling groups). Launch choices:
- **AMI / OS**: Linux, Windows, macOS.
- **Instance type**: vCPU, memory, network bandwidth, optional GPU/accelerators.
- **Storage**: network-attached (EBS, EFS) or hardware-attached (instance store).
- **Network**: subnet, public IP, security groups.
- **Key pair**, **IAM role (instance profile)**, **user data**.

### User data (bootstrapping)
- A script (shell on Linux, PowerShell/batch on Windows) passed at launch.
- Runs **once, at the first boot**, by default (cloud-init); it runs as **root**, so no `sudo` needed.
- Typical uses: install updates and packages, download app files, register with config tools.
- Changing user data on a stopped instance does not re-run it on the next start unless the script is
  configured to run on every boot. User data is not encrypted and can be read from instance metadata, so
  never put secrets in it.
- Long or slow bootstraps are better baked into a custom AMI (golden AMI) for faster launch.

### Instance types
Name format: `m7g.2xlarge` = family **m**, generation **7**, attribute **g** (Graviton), size **2xlarge**.
Common attributes: `g` Graviton (Arm), `a` AMD, `i` Intel, `d` local NVMe instance store, `n` extra
network bandwidth, `e` extra memory or storage, `z` high frequency.

| Category | Families | Built for | Example workloads |
|----------|----------|-----------|-------------------|
| General purpose | M, T (burstable), Mac | Balance of compute, memory, network | Web/app servers, code repos, small DBs, dev/test |
| Compute optimized | C | High-performance processors | Batch processing, media transcoding, HPC, scientific modelling, dedicated game servers, ML inference, high-performance web servers |
| Memory optimized | R, X, z, High Memory (u) | Large data sets in memory | In-memory databases and caches, SAP HANA, real-time big data analytics, high-performance relational/NoSQL DBs |
| Storage optimized | I, D, Im/Is | High sequential/random I/O on local storage | OLTP, NoSQL (Cassandra, MongoDB), data warehousing, distributed file systems, Elasticsearch/OpenSearch on EC2 |
| Accelerated computing | P, G, Trn, Inf, F | GPUs, AWS Trainium/Inferentia, FPGAs | ML training/inference, graphics rendering, genomics |

- **T (burstable)**: baseline CPU plus **CPU credits** earned when idle. When credits run out in standard
  mode, CPU is throttled to baseline. **Unlimited mode** (default for T3/T4g and newer) allows
  sustained bursting for an extra charge. Steady high CPU -> use M or C instead.
- **Graviton (Arm)** instances usually give the best price-performance for workloads that can run on
  Arm (most Linux, containers, managed runtimes).
- Changing instance type of an EBS-backed instance: **stop, change type, start** (vertical scaling).

### Security groups (SGs)
- A virtual firewall attached to **network interfaces (ENIs)** of instances; control inbound and outbound
  traffic by protocol, port and source/destination.
- **Allow rules only**; anything not allowed is denied. To *deny* a specific IP, use a network ACL (VPC
  module) or AWS WAF.
- **Stateful**: return traffic for an allowed connection is allowed automatically, in either direction.
- All rules are evaluated together (no rule order). An instance can have several SGs; their rules are
  combined (union). An SG can be attached to many instances.
- Sources can be an IPv4/IPv6 CIDR, a **prefix list**, or **another security group** (allows traffic
  from any ENI that has that SG, regardless of its IP; ideal for tiers and Auto Scaling).
- A newly created custom SG: **no inbound rules (all inbound denied), all outbound allowed**.
- SGs belong to one VPC in one Region.
- Troubleshooting: **connection timed out** -> SG (or NACL/route) is blocking; **connection refused** ->
  traffic reached the instance, the application is not listening or errored.
- Good practice: keep a separate SG for admin access (SSH/RDP) and restrict it to known CIDRs.

### Ports to know

| Port | Protocol | Use |
|------|----------|-----|
| 22 | SSH / SFTP | Linux admin login, secure file transfer |
| 21 | FTP | Legacy file transfer |
| 80 | HTTP | Unencrypted web |
| 443 | HTTPS | Encrypted web |
| 3389 | RDP | Windows remote desktop |
| 3306 / 5432 / 1433 / 1521 | MySQL+MariaDB+Aurora MySQL / PostgreSQL / SQL Server / Oracle | Databases (useful in later modules) |

### Connecting to instances

| Method | Needs | Notes |
|--------|-------|-------|
| SSH client (macOS/Linux/Windows 10+ OpenSSH) | Key pair `.pem`, port 22 open, reachable IP | Private key must be `chmod 400`, otherwise "unprotected private key file" error. Default user e.g. `ec2-user` on Amazon Linux. |
| PuTTY (older Windows) | `.ppk` key | Same network needs |
| **EC2 Instance Connect** | Supported AMI (Amazon Linux, Ubuntu...), IAM permission, port 22 open to the **EC2 Instance Connect prefix list** (console) or your IP (CLI) | Pushes a one-time public key (valid about 60 s); no long-term key management; browser SSH from the console |
| **EC2 Instance Connect Endpoint** | Endpoint in the VPC | SSH/RDP to instances with **no public IP**, without a bastion |
| **Systems Manager Session Manager** | SSM Agent + instance role | **No inbound ports, no keys, no bastion**; sessions logged to CloudWatch Logs/S3 (later module) |
| Bastion host | Public instance in a public subnet | Classic pattern; more to manage |

### Purchasing options

| Option | Commitment | Discount vs On-Demand (max) | Capacity guarantee | Best for |
|--------|-----------|----------------------------|--------------------|----------|
| On-Demand | None | 0% | No | Short, spiky, unpredictable, cannot be interrupted |
| Standard Reserved Instance | 1 or 3 years, fixed attributes (type, Region, tenancy, OS) | up to ~72% | Only if **zonal** | Steady-state 24/7 workloads (e.g. a database) |
| Convertible Reserved Instance | 1 or 3 years, can exchange for other family/OS/tenancy | up to ~66% | Only if zonal | Steady usage that may change family |
| Compute Savings Plans | $/hour for 1 or 3 years | up to ~66% | No | Any family, size, OS, tenancy, **Region**, plus **Fargate and Lambda** |
| EC2 Instance Savings Plans | $/hour for 1 or 3 years, one family in one Region | up to ~72% | No | Committed to a family (e.g. M7g in us-east-1), flexible size/OS/tenancy |
| Spot Instances | None | up to ~90% | No, can be reclaimed with a 2-minute notice | Fault-tolerant, flexible: batch, CI, analytics, image processing, stateless web in ASGs |
| Dedicated Hosts | On-Demand or reservation | Varies | A whole physical server | BYOL licensed per socket/core/VM, compliance needing host visibility/affinity |
| Dedicated Instances | Per instance | Varies | No | Hardware not shared with other customers, no host-level control |
| On-Demand Capacity Reservations | None (any duration) | **No discount by itself** | Yes, in a specific AZ | Guaranteed capacity for events, DR, regulated workloads |

Details that the exam likes:
- **On-Demand billing**: Linux and Windows are billed **per second after a 60-second minimum**; some
  other OSes (some commercial Linux distributions, macOS) are billed differently (per hour or 24h min on
  Mac Dedicated Hosts).
- **RI payment options**: No Upfront < Partial Upfront < All Upfront (largest discount). 3-year > 1-year.
- **RI scope**: **Regional** (discount applies in any AZ, and for Linux/Unix default tenancy across sizes
  in the family via normalisation: `2 x m5.xlarge` covers `1 x m5.2xlarge`) or **Zonal** (also reserves
  capacity in that AZ, no size flexibility).
- **Reserved Instance Marketplace**: sell unused **Standard** RIs (Convertible RIs cannot be sold).
- **Savings Plans** apply automatically to matching usage; they never reserve capacity. Other Savings
  Plans exist for SageMaker AI and (since Dec 2025) databases.
- **Capacity Reservations** charge the On-Demand rate whether instances run or not; combine with
  **Regional RIs or Savings Plans** to get a discount on reserved capacity.
- **Dedicated Host vs Dedicated Instance**: both mean single-tenant hardware. Only Dedicated Hosts give
  visibility of sockets and physical cores, host affinity and control of instance placement (needed for
  many BYOL licenses).

### Spot Instances in depth
- You pay the current **Spot price**, which changes gradually with long-term supply and demand. You may
  set a **maximum price** (default is the On-Demand price); if the Spot price rises above it, or EC2 needs
  the capacity back, the instance is interrupted.
- **Interruption notice: 2 minutes** (instance metadata and an EventBridge event). An earlier
  **rebalance recommendation** signal may arrive first. Interruption behaviour: **terminate** (default),
  **stop** or **hibernate** (keep EBS/in-memory state).
- **Spot requests**: *one-time* (request closes after launch) or *persistent* (relaunches after
  interruption, within a validity period). To end a persistent request: **cancel the request first, then
  terminate the instances**; otherwise the request launches replacements. Cancelling a request does not
  terminate running instances.
- **Spot Fleet / EC2 Fleet**: one request for a set of Spot (and optionally On-Demand) instances across
  many **capacity pools** (instance type + AZ) to reach a target capacity. Allocation strategies:

| Strategy | When |
|----------|------|
| `priceCapacityOptimized` (recommended) | Most workloads; pools with high capacity, then lowest price among them |
| `capacityOptimized` (and `...Prioritized`) | High cost of interruption; minimize interruptions over price |
| `diversified` | Large or long-running fleets; spread across all pools |
| `lowestPrice` (not recommended) | Cheapest pool only, highest interruption risk |

- Today the exam's best-practice answer for Spot in a web tier is an **Auto Scaling group with mixed
  instances** (On-Demand base + Spot), covered in Module 06.
- Spot is a poor fit for single-instance databases or stateful work that cannot checkpoint.

## Decision tables

| Scenario says | Pick |
|---------------|------|
| "Steady 24/7 for 3 years, same instance type" | Standard RI or EC2 Instance Savings Plan (3-year, All Upfront for max discount) |
| "Steady usage but may change instance family/Region, or uses Fargate/Lambda" | Compute Savings Plan |
| "Committed to one family in one Region, flexible on size/OS" | EC2 Instance Savings Plan |
| "Need to change instance family later, want RIs" | Convertible RI |
| "Short-term, unpredictable, cannot be interrupted" | On-Demand |
| "Fault tolerant, flexible timing, cheapest" | Spot |
| "Per-socket / per-core licensing, BYOL, host visibility" | Dedicated Host |
| "Must not share hardware with other customers", nothing about licensing | Dedicated Instances |
| "Guarantee capacity in an AZ, no long-term commitment" | On-Demand Capacity Reservation |
| "Guarantee capacity + discount, 1-3 year commitment OK" | Zonal RI (or ODCR + Savings Plan) |
| "Sell unused reservations" | RI Marketplace (Standard RIs only) |
| "Used only during business hours" | On-Demand + scheduled stop (commitments assume 24/7 use) |
| In-memory DB / cache / SAP HANA | Memory optimized (R/X) |
| Transcoding, HPC, batch, game servers | Compute optimized (C) |
| Cassandra / OLTP needing very high local IOPS | Storage optimized (I) |
| Low steady load with short spikes | Burstable (T) |
| Best price-performance for Linux/containers | Graviton (`g`) instances |

| Access need | Pick |
|-------------|------|
| No inbound ports at all, audit sessions | Session Manager |
| SSH to private instance, no public IP, no bastion | EC2 Instance Connect Endpoint |
| Browser SSH, no long-term key distribution | EC2 Instance Connect |
| App tier only reachable from web tier | SG rule with source = web tier SG |
| Block one bad IP | Network ACL deny (SGs cannot deny) |

## Architecture patterns

```
Internet --443--> [SG-web: 80/443 from 0.0.0.0/0] web instances
                         |
                         | 8080 (source = SG-web)
                         v
                  [SG-app: 8080 from SG-web] app instances
                         |
                         | 3306 (source = SG-app)
                         v
                  [SG-db: 3306 from SG-app] database
Admin: Session Manager (no port 22) or SSH only from corporate CIDR in a separate admin SG
```

Cost layering for a typical company:
```
24/7 baseline   -> Savings Plans / RIs
Daytime peaks   -> On-Demand (Auto Scaling)
Nightly batch   -> Spot (fleet across many pools, checkpointing)
Licensed DB     -> Dedicated Host (BYOL)
Launch event    -> On-Demand Capacity Reservation (+ Savings Plan discount)
```

## Recent changes

- **EC2 Instance Connect Endpoint (June 2023)**: SSH/RDP to private instances without public IPs or
  bastions. The slides predate it.
- **Spot blocks (defined duration) were retired** in 2022/2023; they are no longer a purchasing option.
- **Capacity Blocks for ML (2023)**: reserve GPU capacity for a future window; out of scope except as a
  distractor.
- **Database Savings Plans (Dec 2025)**: $/hour commitment, 1 year, up to ~35% off across RDS, Aurora,
  DynamoDB, ElastiCache and more (OpenSearch and Neptune Analytics added Mar 2026). They do not cover EC2.
- **Interruptible Capacity Reservations (Nov 2025)** and EC2 Fleet support for them (Mar 2026).
- **Future-dated Capacity Reservations** (reserve up to 120 days ahead) can be **cancelled since June
  2026**, possibly with a charge. *Exam lag:* no answer here depends on this; the classic answer for
  "guaranteed capacity, no commitment" is still an On-Demand Capacity Reservation.
- **EC2 Capacity Manager Spot interruption metrics (Jan 2026)** and a **Related resources tab for
  security groups (Feb 2026)** are console conveniences only.
- Current generation families (M7/M8, C7/C8, R7/R8, many with Graviton) replace the M5/C5 examples in
  older material; the category letters are unchanged.

## Exam traps

- **Security groups cannot deny.** "Block a specific IP" = network ACL (or WAF for HTTP).
- **Timeout = security group / network; refused = application.**
- **Savings Plans and Regional RIs do not reserve capacity.** Only zonal RIs and Capacity Reservations
  (and Dedicated Hosts) do.
- **Capacity Reservations give no discount alone.**
- **Cancelling a Spot request does not terminate instances**; terminating instances of a persistent
  request without cancelling it gets them relaunched.
- **Dedicated Instance vs Dedicated Host**: licensing per socket/core -> Host.
- **Spot for databases or "must not be interrupted"** is always wrong.
- **Compute Savings Plans cover Fargate and Lambda**; EC2 Instance Savings Plans do not.
- **Convertible RIs** cannot be sold on the RI Marketplace.
- **User data runs once at first boot** by default and is not a secret store.
- **Opening 22 or 3389 to 0.0.0.0/0** is never the "most secure" answer.
- A commitment (RI/SP) only saves money if usage is near-continuous.

## Key takeaways

- Instance families: M/T general, C compute, R/X memory, I/D storage, P/G/Trn/Inf accelerated.
- `m7g.2xlarge` = family, generation, attributes, size.
- T instances burst on CPU credits; constant high CPU -> M/C.
- User data = first-boot bootstrap as root.
- SGs: allow-only, stateful, attached to ENIs, can reference other SGs; default inbound deny, outbound allow.
- Ports: 22 SSH/SFTP, 21 FTP, 80 HTTP, 443 HTTPS, 3389 RDP.
- Prefer Session Manager or Instance Connect (Endpoint) over open SSH.
- On-Demand: per-second billing (Linux/Windows), no commitment.
- Standard RI/EC2 Instance SP up to ~72%; Convertible RI/Compute SP up to ~66%; Spot up to ~90%.
- Compute SP spans families, Regions, Fargate and Lambda.
- Zonal RI and ODCR reserve capacity; Savings Plans never do.
- Dedicated Host = BYOL and host visibility; Dedicated Instance = just single-tenant hardware.
- Spot: 2-minute notice; terminate/stop/hibernate; cancel persistent requests before terminating.
- Spot Fleet: use `priceCapacityOptimized` by default.
- Layer purchase options: commitments for baseline, On-Demand for peaks, Spot for flexible work.

## Further reading

- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html
- https://docs.aws.amazon.com/ec2/latest/instancetypes/instance-type-names.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-linux-inst-eic.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-with-ec2-instance-connect-endpoint.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html
- https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-allocation-strategy.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-reservations.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-overview.html
