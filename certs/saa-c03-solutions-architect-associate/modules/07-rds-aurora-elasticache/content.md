# Amazon RDS, Aurora & ElastiCache

SAA-C03 · Module 07 · facts checked against AWS documentation, December 2026

## Exam relevance

| Task | What the exam tests here |
|------|--------------------------|
| 3.3 Determine high-performing database solutions | Read replicas vs Multi-AZ, Aurora endpoints and replica auto scaling, RDS Proxy for connection storms, caching with ElastiCache, picking an engine |
| 2.2 Design highly available and/or fault-tolerant architectures | Multi-AZ instance vs Multi-AZ DB cluster, Aurora storage model and failover, Aurora Global Database RPO/RTO, cross-Region replicas for DR |
| 4.3 Design cost-optimized database solutions | Aurora Serverless v2 for spiky or idle workloads, I/O-Optimized vs Standard, snapshots instead of long stops, same-Region replica traffic is free, caching to avoid bigger DB instances |
| 1.3 Determine appropriate data security controls | KMS encryption at rest (set at creation), encrypting an unencrypted DB via snapshot copy, TLS in transit, IAM database authentication, Secrets Manager rotation, security groups, ElastiCache AUTH/IAM/TLS |

The exam loves pairs of near-identical answers: "read replica" vs "Multi-AZ standby", "Aurora Replica" vs "Aurora Global Database", "RDS Proxy" vs "ElastiCache", "snapshot restore" vs "Aurora clone", "lazy loading" vs "write-through".

## Core concepts

### Amazon RDS (Relational Database Service)

- Managed relational databases. Engines: MySQL, PostgreSQL, MariaDB, Oracle, Microsoft SQL Server, IBM Db2, plus Aurora (MySQL- and PostgreSQL-compatible).
- AWS handles provisioning, OS and engine patching (in your maintenance window), automated backups and point-in-time restore (PITR), monitoring (CloudWatch, Performance Insights / CloudWatch Database Insights), Multi-AZ, read replicas, and vertical scaling by changing instance class.
- You **cannot SSH** into a standard RDS instance. If you need OS access, use **RDS Custom** or self-manage on EC2.
- Storage is EBS-backed: gp2, gp3, io1, io2 Block Express (magnetic is legacy).

**Storage auto scaling**
- Set a **maximum storage threshold**; RDS grows storage when free space is **≤10% of allocated** for **at least 5 minutes**, and the previous storage optimization has finished (max four modifications per 24 hours).
- Increment is the largest of 10 GiB, 10% of allocated, or the predicted 7-hour growth.
- Storage never shrinks automatically. Works for all RDS engines. Good for unpredictable growth.

**Read replicas (read scaling)**
- Up to **15 read replicas** per source for MySQL, MariaDB, PostgreSQL, Oracle and SQL Server (AWS recommends about 5 for Oracle to limit lag). SQL Server replicas need Enterprise Edition.
- **Asynchronous** replication, so reads are **eventually consistent**.
- Same AZ, cross-AZ, or **cross-Region**. A replica can be **promoted** to a standalone DB (breaks replication), which is a DR technique.
- Applications must use the **replica's own endpoint** (connection string change). Replicas are for SELECT queries: reporting, analytics, read-heavy features.
- **Network cost:** replication traffic between AZs **in the same Region is free**; **cross-Region** replication incurs data transfer charges.
- A read replica can itself be configured as Multi-AZ.

**Multi-AZ (high availability)**
- **Multi-AZ DB instance deployment:** one primary plus one **standby in another AZ**, **synchronous** replication. The standby **does not serve reads**. Failover is automatic: the **same DNS endpoint** flips to the standby (typically 60-120 seconds). Triggers: AZ outage, instance or storage failure, OS patching, instance class change, manual reboot with failover.
- **Multi-AZ DB cluster deployment** (MySQL and PostgreSQL): one writer plus **two readable standbys** in three AZs, semi-synchronous replication, reader endpoint, faster failover (typically under 35 seconds), lower write latency.
- Going **Single-AZ to Multi-AZ** is an online modify: RDS snapshots the primary, restores a standby in another AZ, and sets up sync replication. **No downtime**, no app change.
- Multi-AZ is for **availability, not scaling** (instance deployment).

**RDS Custom**
- For **Oracle** and **SQL Server** only. Managed RDS features plus **access to the OS and database** (SSH or SSM Session Manager) to install patches, agents, or enable native features.
- Pause **automation mode** before customizing; take a snapshot first.

### Amazon Aurora

- AWS-built engine, **MySQL- and PostgreSQL-compatible** (drivers unchanged). Up to ~5x MySQL / ~3x PostgreSQL throughput claims. Costs more per instance than RDS but often cheaper per unit of work.
- **Storage:** shared cluster volume, grows automatically in 10 GiB increments up to **256 TiB** (raised from 128 TiB in 2025). **6 copies across 3 AZs**: writes need 4 of 6, reads 3 of 6, self-healing, striped over hundreds of volumes. You pay for storage used.
- **Instances:** one **writer** plus up to **15 Aurora Replicas** sharing the same volume. Replica lag is typically **under 100 ms** (often single-digit ms). Failover promotes a replica, typically **within about 30 seconds**; you set **failover priority tiers** (0-15).
- With no replicas, Aurora recreates the writer on failure (slower). Keep at least one replica in another AZ for HA.

**Endpoints**
- **Cluster (writer) endpoint:** always points to the current writer.
- **Reader endpoint:** load-balances connections across replicas.
- **Custom endpoints:** a named subset of instances, e.g. large instances for analytics. Once you define custom endpoints you usually stop using the generic reader endpoint for those workloads.
- **Instance endpoints:** one specific instance (rarely the right exam answer).

**Aurora Replica Auto Scaling**: Application Auto Scaling target tracking on average replica CPU or connections adds or removes replicas; the reader endpoint picks them up automatically.

**Aurora Serverless v2**
- Capacity in **Aurora Capacity Units (ACUs)**, scales in fine-grained steps in seconds. Range **0 to 256 ACUs** on current versions. A **minimum of 0 ACU** turns on **auto-pause** (scale to zero, Nov 2024) for idle dev/test or intermittent workloads.
- Can mix provisioned and Serverless v2 instances in one cluster; supports Multi-AZ, read replicas, Global Database, RDS Proxy.
- Best for **unpredictable, spiky, intermittent** workloads, and for "no capacity planning".
- **Aurora Serverless v1 reached end of life on 31 March 2025.** Remaining v1 clusters were moved to v2.

**Aurora Global Database**
- One **primary Region** (read/write) and up to **10 secondary Regions** (read-only), raised from 5 in May 2025. Storage-level replication, typically **under 1 second** lag. Up to 16 read replicas per secondary cluster.
- **Managed switchover** (planned, RPO 0) and **failover** (unplanned, RTO typically under 1 minute, RPO typically seconds).
- **Write forwarding** lets secondary clusters accept writes and forward them to the primary.
- **Global writer endpoint** (2024) always points to the current primary, so apps don't change connection strings after a switchover/failover.
- Alternative: Aurora **cross-Region read replica** (binlog-based for Aurora MySQL); simpler but slower and not the recommended DR design.

**Other Aurora features**
- **Backtrack** (Aurora MySQL): rewind the cluster in place to a time within the backtrack window (up to 72 hours) without restoring a backup.
- **Database cloning:** copy-on-write; a new cluster initially shares pages with the source, so it is **fast and cheap**. Ideal for staging from production.
- **Aurora Machine Learning:** call ML from SQL. Amazon SageMaker AI (any model), Amazon Comprehend (sentiment), and Amazon Bedrock (generative AI). No ML expertise needed.
- **Babelfish for Aurora PostgreSQL:** understands **T-SQL** and the SQL Server wire protocol (TDS), so SQL Server apps can move to Aurora PostgreSQL with little or no code change (schema and data moved with AWS DMS / AWS SCT or the Babelfish Compass tool).
- **Storage configurations:** **Aurora Standard** (pay per I/O) vs **Aurora I/O-Optimized** (no I/O charges, higher instance and storage price). Pick I/O-Optimized when I/O is more than about **25%** of the Aurora bill.
- **Aurora Limitless Database** (PostgreSQL, 2024): horizontal write scaling via managed sharding. **Aurora DSQL** (2025): serverless distributed SQL, active-active multi-Region. Both are newer; know names only.

### Backups and restore

| | RDS | Aurora |
|--|--|--|
| Automated backups | Daily snapshot + transaction logs every 5 minutes | Continuous, incremental |
| Retention | **0-35 days** (0 disables) | **1-35 days** (cannot be disabled) |
| PITR | Any second within retention, up to ~5 min ago | Within retention |
| Manual snapshots | Kept until you delete them | Kept until you delete them |

- **Restoring always creates a new DB instance/cluster** with a new endpoint.
- Restore from **Amazon S3**: native MySQL backup files to RDS for MySQL; **Percona XtraBackup** files to Aurora MySQL.
- Cross-Region automated backup replication exists for RDS; snapshots can be copied cross-Region and cross-account. **AWS Backup** centralizes policies and long retention.
- A **stopped** DB still incurs storage charges and **restarts automatically after 7 days**. For long idle periods: snapshot, delete, restore later.

### Security

- **At rest:** AWS KMS encryption chosen **at creation**. Covers storage, automated backups, snapshots, replicas, logs.
  - You **cannot encrypt an existing unencrypted instance in place**: take a snapshot, **copy the snapshot with encryption enabled**, restore from the encrypted copy.
  - Replicas of an encrypted source are encrypted; an unencrypted source cannot have an encrypted read replica. Cross-Region replicas/copies use a KMS key in the destination Region.
- **In transit:** TLS; enforce with a parameter (e.g. `rds.force_ssl` for PostgreSQL/SQL Server, `require_secure_transport` for MySQL).
- **IAM database authentication** (MySQL, MariaDB, PostgreSQL, Aurora): short-lived auth token instead of a password; good for Lambda/EC2 roles.
- **AWS Secrets Manager** integration: RDS can manage the master user password in Secrets Manager with automatic rotation.
- **Network:** DB subnet groups in private subnets, security groups referencing app-tier security groups, "publicly accessible" off.
- **Audit:** export engine logs (audit, error, slow query) to CloudWatch Logs. Database Activity Streams for near-real-time monitoring.
- No SSH except RDS Custom.

### Amazon RDS Proxy

- Fully managed, **highly available (Multi-AZ)** proxy that **pools and shares connections**. Prevents "too many connections" from **Lambda** and other bursty clients, reduces CPU/memory used for connection churn.
- **Failover time reduced by up to 66%** for RDS and Aurora: the proxy keeps client connections and reroutes to the new primary.
- Can **enforce IAM authentication** and read DB credentials from **Secrets Manager**.
- Engines: RDS for MySQL, PostgreSQL, MariaDB, SQL Server; Aurora MySQL and Aurora PostgreSQL. **Not** RDS for Oracle or Db2.
- **Only reachable from inside the VPC** (never public). Most apps need no code change beyond pointing at the proxy endpoint.

### Amazon ElastiCache

- Managed in-memory cache. Engines: **Valkey** (open-source Redis fork, added Oct 2024, lowest price), **Redis OSS**, **Memcached**. Sub-millisecond latency.
- Two deployment options: **ElastiCache Serverless** (Nov 2023; no capacity planning, scales automatically, Multi-AZ, pay for data stored and ElastiCache Processing Units) and **node-based (self-designed) clusters**.
- Uses: DB query caching, **session store** (stateless web tier), leaderboards, rate limiting, pub/sub.
- **Requires application code changes** (the app must call the cache). That is the key difference from read replicas or RDS Proxy.

**Valkey / Redis OSS vs Memcached**

| Valkey / Redis OSS | Memcached |
|---|---|
| Replication, **Multi-AZ with automatic failover** | No replication, no HA (node loss = data loss) |
| Read replicas (up to 5 per shard), cluster mode sharding | Multiple nodes for **sharding** (partitioning) |
| Persistence (AOF), **backup and restore** | Non-persistent; backups only on Serverless |
| Rich data types: **sorted sets**, lists, hashes, geospatial, streams | Simple key/value strings |
| Pub/sub, Lua, transactions | **Multi-threaded**, simplest scaling |
| Global Datastore (cross-Region) | |

**Security**
- Security groups control network access; caches live in your VPC.
- **Valkey/Redis OSS:** in-transit **TLS**, at-rest encryption (KMS), **AUTH token** or **RBAC users**, and **IAM authentication** (Valkey 7.2+/Redis OSS 7+).
- IAM policies on the ElastiCache API control who can manage clusters, not data access (except IAM auth mode).
- **Memcached:** SASL authentication, TLS.

**Caching patterns**
- **Lazy loading (cache-aside):** read cache; on miss read DB and populate. Only requested data is cached; data can be **stale**; first read is slow (three round trips).
- **Write-through:** update cache whenever the DB is written. Cache is always fresh, but caches data that may never be read (use TTL) and adds write latency.
- **TTL** on keys bounds staleness and memory use. Combine lazy loading + write-through + TTL in practice.
- **Session store:** store session data with TTL so any instance behind the ALB can serve the user.
- Leaderboards: **sorted sets** give uniqueness and ordering in real time.

## Decision tables

| Scenario says | Choose |
|---|---|
| Survive AZ failure, automatic failover, no app changes | RDS **Multi-AZ** |
| Offload reporting / read-heavy queries | **Read replica** (or Aurora Replica + reader endpoint) |
| HA **and** readable standbys, fast failover, MySQL/PostgreSQL on RDS | **Multi-AZ DB cluster** |
| DR in another Region, RPO seconds, RTO < 1 min | **Aurora Global Database** |
| Cheaper cross-Region DR for RDS (not Aurora) | Cross-Region read replica (promote) or cross-Region backup replication |
| Need OS/root access to Oracle or SQL Server, still managed | **RDS Custom** |
| Need OS access for another engine or unsupported config | DB on **EC2** |
| Unpredictable/intermittent load, minimal capacity planning, idle at night | **Aurora Serverless v2** (min 0 ACU to auto-pause) |
| Thousands of Lambda connections exhaust DB | **RDS Proxy** |
| Faster failover for apps on RDS/Aurora | **RDS Proxy** |
| Repeated identical reads, sub-ms latency, reduce DB load | **ElastiCache** |
| Session state for a stateless web tier | **ElastiCache** (or DynamoDB) |
| Real-time leaderboard | ElastiCache for **Valkey/Redis OSS sorted sets** |
| Simple cache, multi-threaded, no persistence/HA needed | **Memcached** |
| Production copy for testing, fast and cheap | **Aurora cloning** |
| Undo a bad UPDATE minutes ago on Aurora MySQL, in place | **Backtrack** |
| Undo on RDS | **PITR** to a new instance |
| SQL Server app to Aurora with minimal code change | **Babelfish for Aurora PostgreSQL** |
| ML predictions from SQL | **Aurora ML** |
| Encrypt an existing unencrypted DB | Snapshot → **copy with encryption** → restore |
| Password-less DB auth from EC2/Lambda | **IAM database authentication** |
| Rotate DB credentials automatically | **Secrets Manager** |
| I/O is >25% of Aurora cost | **Aurora I/O-Optimized** |
| Analytics queries shouldn't hit OLTP replicas | **Aurora custom endpoint** |
| Storage keeps filling unpredictably | **RDS storage auto scaling** |

**Multi-AZ vs read replicas**

| | Multi-AZ (instance) | Read replica |
|--|--|--|
| Purpose | HA / DR within Region | Read scaling (and DR if cross-Region) |
| Replication | Synchronous | Asynchronous |
| Readable | No | Yes |
| Endpoint | Same endpoint after failover | Separate endpoint per replica |
| Failover | Automatic | Manual promotion |
| Region | Same Region | Same or cross-Region |

## Architecture patterns

**Read scaling with cache in front**

```
Users -> ALB -> EC2 ASG --(1) GET key--> ElastiCache (Valkey)
                     \--(2) miss: SELECT--> Aurora reader endpoint -> replicas
                     \--(3) writes -------> Aurora writer endpoint
```

**Serverless app with connection pooling**

```
API Gateway -> Lambda (in VPC) -> RDS Proxy (IAM auth, Secrets Manager) -> RDS/Aurora (Multi-AZ)
```

**Global application**

```
us-east-1 (primary, read/write)  ==storage replication <1s==>  eu-west-1 (secondary, read-only, write forwarding)
          ^ global writer endpoint follows the primary after switchover/failover
```

**Reporting without impacting OLTP**: Aurora cluster with two large replicas in a custom endpoint `analytics`; OLTP readers use the reader endpoint restricted to the remaining replicas (or use a clone for one-off heavy jobs).

## Recent changes

Exam items lag AWS launches. Changes from mid-2026 onwards are listed for awareness only; no answer key in this module depends on them. Limits that changed in 2025 (Aurora 256 TiB, 10 Global Database secondary Regions) are used only in questions whose answer is the same under the older values (128 TiB, 5 Regions).


- **Storage auto scaling rule changed:** the slide's "6 hours since last modification" rule is outdated. The docs now say scaling waits until storage optimization from the previous modification is finished, with at most four modifications in 24 hours.
- **Aurora storage limit 256 TiB** (July 2025, from 128 TiB).
- **Aurora Global Database: up to 10 secondary Regions** (May 2025, from 5). Global writer endpoint (2024).
- **Aurora Serverless v2 scale to zero** (Nov 2024) and **256 ACU** max. **Aurora Serverless v1 end of life 31 March 2025**: don't pick "Serverless v1" in new designs.
- **Amazon ElastiCache for Valkey** (Oct 2024). The Redis engine is now called **Redis OSS** in AWS docs. **ElastiCache Serverless** (Nov 2023). Valkey 8.x and 9.x (2026) engine versions followed; *(mid-2026 or later)* ElastiCache Serverless public endpoints and search features (Oct-Nov 2026).
- **RDS for Db2** (Nov 2023) joined the engine list.
- **RDS Multi-AZ DB clusters** (two readable standbys) and **RDS Blue/Green Deployments** for low-downtime upgrades and schema changes (switchover typically under a minute; RDS Proxy aware since 2026).
- **Aurora I/O-Optimized** (2023), **Aurora Limitless Database** (2024), **Aurora DSQL** (GA 2025).
- **RDS Extended Support**: paid continued support for engine major versions past end of standard support.
- **Database Savings Plans** (Dec 2025): 1-year $/hour commitment, up to 35% off, applies across Aurora, RDS, DynamoDB, ElastiCache (Valkey) and more regardless of engine, instance family, size or Region. RDS **Reserved Instances** (1 or 3 years) still give deeper discounts for a fixed instance class. The two cannot be combined on the same usage.
- RDS can **manage master passwords in Secrets Manager** (2022).
- Aurora ML can call **Amazon Bedrock**. SageMaker is now **Amazon SageMaker AI**.

## Exam traps

- **Multi-AZ standby is not readable** (instance deployment). If the question wants reads *and* HA, it's read replicas, Aurora, or a Multi-AZ DB cluster.
- **Read replicas are async**; they are not an HA answer within a Region unless promotion delay is acceptable.
- Read replicas **need connection string changes**; Multi-AZ does not.
- Cross-AZ replica traffic in one Region is **free**; cross-Region is **charged**.
- You **can't encrypt** an existing DB, or create an encrypted replica of an unencrypted DB. Snapshot + encrypted copy + restore.
- **Restore = new instance with new endpoint.** Update the app or a DNS CNAME.
- **RDS Proxy is not a cache** and never publicly accessible. ElastiCache is not a connection pooler.
- **ElastiCache needs code changes.** If the question says "no code changes", prefer read replicas, RDS Proxy, or a bigger instance.
- **Memcached has no replication or persistence.** Need HA, backup, sorted sets, pub/sub → Valkey/Redis OSS.
- **Aurora backups cannot be disabled** (min 1 day); RDS can be set to 0.
- **Backtrack** is Aurora **MySQL** only, and rewinds the whole cluster.
- **Global Database vs cross-Region read replica:** Global Database is the answer for RPO ~1 s and RTO < 1 min.
- **Aurora Serverless v2** is not "free when idle" unless min capacity is **0 ACU**; storage still costs.
- **RDS Custom** is only Oracle and SQL Server; MySQL with OS access means EC2.
- A stopped DB **restarts after 7 days**.
- IAM policies control the RDS/ElastiCache **API**, not SQL permissions (except IAM DB auth tokens).

## Key takeaways

- RDS = managed relational DB; no SSH (except RDS Custom for Oracle/SQL Server).
- Read replicas: up to 15, async, readable, own endpoint, cross-Region possible, promotable.
- Multi-AZ instance: sync, standby not readable, same endpoint, automatic failover.
- Multi-AZ DB cluster: writer + 2 readable standbys, faster failover.
- Single-AZ → Multi-AZ is an online change with no downtime.
- Storage auto scaling: ≤10% free for 5 min, up to the max threshold.
- Aurora: 6 copies / 3 AZs, 256 TiB, 15 replicas, failover ~30 s, writer/reader/custom endpoints.
- Aurora Serverless v2: ACUs, 0-256, scale to zero; v1 is retired.
- Aurora Global Database: 10 secondary Regions, <1 s lag, RTO <1 min.
- Cloning = fast copy-on-write copy; Backtrack = in-place rewind (MySQL).
- Babelfish = T-SQL on Aurora PostgreSQL. Aurora ML = SageMaker AI / Comprehend / Bedrock from SQL.
- Backups: RDS 0-35 days, Aurora 1-35; restores make new DBs.
- Encryption at creation only; fix via encrypted snapshot copy.
- RDS Proxy: pooling, Lambda, IAM + Secrets Manager, -66% failover, VPC only.
- ElastiCache: Valkey/Redis OSS (HA, persistence, sorted sets) vs Memcached (multi-threaded, no HA).
- Lazy loading = possibly stale; write-through = always fresh; add TTL.

## Further reading

- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.Autoscaling.html
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.html
- https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html
- https://aws.amazon.com/rds/faqs/
- https://aws.amazon.com/rds/aurora/faqs/
- https://aws.amazon.com/elasticache/faqs/
