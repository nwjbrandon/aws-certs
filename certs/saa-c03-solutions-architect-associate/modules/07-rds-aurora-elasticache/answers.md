# Answers: Amazon RDS, Aurora & ElastiCache

SAA-C03 · Module 07 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** A Multi-AZ deployment keeps a synchronous standby in another Availability Zone. On an AZ, instance or storage failure RDS fails over automatically and flips the same DNS endpoint to the standby, so the application needs no change.

**Why not the others:**
- A: Read replicas use asynchronous replication, have their own endpoint, and must be promoted manually, so failover is neither automatic nor endpoint-transparent.
- C: Restoring a snapshot creates a new instance with a new endpoint and loses data since the last backup. It is a manual recovery, not failover.
- D: An Aurora cross-Region replica is a different engine design and Region-level DR; it does not give automatic same-endpoint failover for an RDS for MySQL instance.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html

---

### Q2
**Answer:** A

**Why A:** A read replica receives changes asynchronously and serves SELECT traffic on its own endpoint. Pointing the BI tool at it moves the heavy reads off the primary with only a connection-string change.

**Why not the others:**
- B: In a Multi-AZ DB instance deployment the standby cannot accept connections, so the BI tool cannot query it.
- C: Storage auto scaling adds space; it does nothing for CPU or I/O contention from long queries.
- D: Caching hourly ad hoc analytics queries is ineffective and requires application changes; the queries would still hit the primary on cache misses.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html

---

### Q3
**Answer:** D

**Why D:** Replication data transfer between Availability Zones within the same Region is not charged for RDS read replicas. A same-Region, different-AZ replica meets the "outside the primary AZ" and "readable, small lag acceptable" needs at the lowest cost.

**Why not the others:**
- A: Cross-Region replication incurs inter-Region data transfer charges.
- B: The Multi-AZ standby in a DB instance deployment is not readable.
- C: Restoring snapshots every 15 minutes means repeatedly paying for new instances and S3 exports, and the copy would be up to 15 minutes stale plus restore time.

**Ref:** https://aws.amazon.com/rds/pricing/

---

### Q4
**Answer:** C

**Why C:** Encryption at rest can only be chosen when an RDS DB instance is created. The supported path is to snapshot the unencrypted instance, copy the snapshot with encryption enabled using the KMS key, and restore a new encrypted instance from the copy, then switch the application to it.

**Why not the others:**
- A: You cannot turn on encryption for an existing unencrypted DB instance by modifying it.
- B: You cannot create an encrypted read replica from an unencrypted source instance.
- D: EBS encryption by default affects EBS volumes you create in EC2; it does not change existing RDS storage, which RDS manages.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html

---

### Q5
**Answer:** B

**Why B:** RDS Proxy pools and shares database connections, so many short-lived Lambda invocations reuse a small number of database connections. It is fully managed and only requires pointing the functions at the proxy endpoint.

**Why not the others:**
- A: A bigger instance and higher max_connections only raise the ceiling; connection churn still consumes CPU and the next spike can exceed it again. It also costs more.
- C: A cache reduces repeated reads but does not pool connections, and it needs code changes to use.
- D: Replicas spread reads but each Lambda invocation still opens its own connection; writes still go to the writer.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html

---

### Q6
**Answer:** C

**Why C:** If an Aurora cluster has a replica, Aurora promotes it to writer on failure, typically in about 30 seconds. Placing it in a different AZ also covers AZ failure. Storage is already replicated across three AZs; what is missing is a standby compute instance.

**Why not the others:**
- A: Backup retention affects restore options, not failover time.
- B: Backtrack rewinds data to an earlier time (and is Aurora MySQL only); it does not provide failover.
- D: A global database is Region-level DR. It adds cost and still leaves the primary cluster without a local replica for fast in-Region failover.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html

---

### Q7
**Answer:** A

**Why A:** Aurora custom endpoints load-balance connections across a named subset of instances. One endpoint for the two analytics replicas and another for the four web replicas isolates the workloads without any routing logic in the application.

**Why not the others:**
- B: The reader endpoint balances across all replicas, so analytics would land on the small replicas and vice versa. Failover tiers only affect promotion order.
- C: Instance endpoints work but push load balancing and failure handling into application code.
- D: A nightly clone gives stale data and does not route the web read traffic at all.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.Endpoints.html

---

### Q8
**Answer:** D

**Why D:** Aurora Serverless v2 supports readers in other AZs, scales capacity with load, and drops to its minimum when idle, so the team pays little for nights and weekends and writes no scheduling code. The lowest minimum was 0.5 ACU for years; since November 2024 it is 0 ACUs, which pauses the instance completely. Either way, Serverless v2 is the cheapest option that meets the requirements.

**Why not the others:**
- A: A Reserved Instance discounts an instance that still runs (and is paid for) 24/7.
- B: Aurora Serverless v1 does not support Aurora Replicas or Multi-AZ readers, and it reached end of life on 31 March 2025.
- C: Scheduled stop/start works but requires building and maintaining automation, which the team wants to avoid.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.how-it-works.html

---

### Q9
**Answer:** B

**Why B:** Aurora Global Database replicates at the storage layer with typical lag under 1 second and supports cross-Region failover with an RTO typically under 1 minute. The secondary cluster also serves low-latency local reads in eu-west-1.

**Why not the others:**
- A: Restoring a backup takes far longer than 1 minute and the RPO is minutes, not 1 second.
- C: An RDS for PostgreSQL replica is a different service; you cannot attach it to an Aurora cluster as a cross-Region replica.
- D: DMS can replicate but adds operational overhead, has higher lag, and has no built-in fast failover.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html

---

### Q10
**Answer:** C

**Why C:** Valkey (and Redis OSS) sorted sets keep members unique and ordered by score, so each update is ranked immediately and range reads return the top N in sub-millisecond time.

**Why not the others:**
- A: A relational table can rank with ORDER BY, but at scale it will not deliver sub-millisecond reads on every update.
- B: Memcached stores simple key-value strings and has no sorted data structure, so ranking must be done in the application.
- D: An Aurora Replica still runs SQL queries from disk-backed storage and adds replica lag.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SelectEngine.html

---

### Q11
**Answer:** A, D

**Why A and D:** Valkey (like Redis OSS) supports replicas with Multi-AZ automatic failover and data persistence with backups and restore. Memcached node-based clusters have no replication and no persistence; losing a node loses its data.

**Why not the others:**
- B: Multi-threading is a Memcached strength, not a Valkey-only feature.
- C: Both engines can partition data across nodes (Memcached by client-side sharding, Valkey by cluster mode).
- E: Both are in-memory and both deliver sub-millisecond latency.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SelectEngine.html

---

### Q12
**Answer:** D

**Why D:** With IAM database authentication the functions call the RDS API using their execution role to generate a short-lived (15-minute) authentication token and use it instead of a password. No long-lived secret is stored anywhere.

**Why not the others:**
- A: An encrypted environment variable is still a long-lived password stored with the function.
- B: Security groups control network access; they do not replace database authentication.
- C: A plaintext parameter is a stored long-lived password and is also less secure than a SecureString.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html

---

### Q13
**Answer:** A

**Why A:** Modifying an instance to Multi-AZ is an online operation. RDS snapshots the primary, restores a standby from it in another AZ, and establishes synchronous replication. The primary stays available and the endpoint does not change.

**Why not the others:**
- B: No snapshot restore or endpoint change is required; you just modify the instance.
- C: The instance does not need to be stopped.
- D: Multi-AZ standbys use synchronous replication and fail over automatically; asynchronous replicas are read replicas, a different feature.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZSingleStandby.html

---

### Q14
**Answer:** B

**Why B:** A manual snapshot is retained until you delete it and costs only snapshot storage. Deleting the instance removes instance and provisioned storage charges, and the database can be restored when the project resumes.

**Why not the others:**
- A: A stopped RDS instance still bills for storage, and RDS automatically starts it again after 7 days, so it would run (and bill) repeatedly unless restopped.
- C: A small running instance still bills for compute and storage every hour for 6 months.
- D: A cross-Region replica is a full running instance plus data transfer, which costs more.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_StopInstance.html

---

### Q15
**Answer:** C

**Why C:** Storage auto scaling increases allocated storage automatically when free space stays at or below 10% for 5 minutes, and the maximum storage threshold caps how large (and costly) it can grow.

**Why not the others:**
- A: Read replicas hold a full copy of the data; they do not offload storage from the primary.
- B: io2 Block Express changes performance characteristics and cost, not capacity management.
- D: An alarm notifies people but still leaves the manual resize they want to stop doing.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.Autoscaling.html

---

### Q16
**Answer:** D

**Why D:** Automated backups plus transaction logs allow point-in-time restore to any second within the retention period, up to about 5 minutes ago. The restore creates a new instance, so the application must be pointed at the new endpoint.

**Why not the others:**
- A: The standby is synchronously replicated, so it already contains the delete.
- B: Backtrack is an Aurora MySQL feature; it is not available for RDS for PostgreSQL.
- C: A read replica applies the same changes asynchronously and will also have the rows deleted within seconds.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIT.html

---

### Q17
**Answer:** A

**Why A:** Aurora cloning uses a copy-on-write protocol. The clone initially shares the source's storage pages, so it is created in minutes regardless of size, adds storage only for changed pages, and does not load the production instances.

**Why not the others:**
- B: Restoring a 20 TiB snapshot takes longer and creates a full second copy of the storage.
- C: A logical dump and import of 20 TiB takes many hours and loads production during the export.
- D: Aurora Replicas are read-only, and writes to production storage would affect production.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Clone.html

---

### Q18
**Answer:** A, B

**Why A and B:** Setting rds.force_ssl to 1 makes RDS for PostgreSQL reject non-TLS connections. A security group rule that references the application tier's security group limits network access to those instances only.

**Why not the others:**
- C: IAM policies govern RDS API actions, not SQL statements or the transport used by database clients.
- D: A public subnet increases exposure; the database should be in private subnets with security groups.
- E: Multi-AZ provides availability; it does not encrypt client connections.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/PostgreSQL.Concepts.General.SSL.html

---

### Q19
**Answer:** B

**Why B:** RDS Custom for SQL Server gives administrators access to the underlying OS (through RDP or Session Manager) to install agents, while still providing automated backups and other RDS management features. You pause automation while customizing.

**Why not the others:**
- A: Standard RDS for SQL Server does not allow OS access, so the agent cannot be installed.
- C: Babelfish lets SQL Server applications talk to Aurora PostgreSQL; it does not give OS access and the vendor app may not be supported on it.
- D: Aurora Serverless v2 supports only MySQL and PostgreSQL compatibility and gives no OS access.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-custom.html

---

### Q20
**Answer:** C

**Why C:** Babelfish for Aurora PostgreSQL understands T-SQL and the SQL Server wire protocol (TDS), so the application can keep using its SQL Server client driver with little or no code change, on a PostgreSQL-compatible engine without SQL Server licensing.

**Why not the others:**
- A: Express Edition still runs SQL Server and has strict size and resource limits; it is not open-source-compatible.
- B: Converting to MySQL requires rewriting T-SQL and changing drivers; SCT helps, but code changes are significant.
- D: RDS Custom for SQL Server still uses SQL Server licensing.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/babelfish.html

---

### Q21
**Answer:** D

**Why D:** An Aurora cluster volume stores six copies of data across three Availability Zones, striped over many storage nodes. Writes need a quorum of 4 of 6 and reads 3 of 6, so it tolerates losing two copies for writes and three for reads, and repairs itself.

**Why not the others:**
- A: That describes an RDS Multi-AZ DB instance deployment, not Aurora's shared cluster volume.
- B: Aurora storage is a distributed SSD-backed cluster volume; backups go to S3, but data is not loaded from S3 at start.
- C: Aurora keeps six copies across three AZs continuously, not two copies with periodic backup.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.StorageReliability.html

---

### Q22
**Answer:** A

**Why A:** Aurora Auto Scaling (Application Auto Scaling) adds and removes Aurora Replicas to keep a metric such as average replica CPU or connections at a target. New replicas join the reader endpoint automatically.

**Why not the others:**
- B: Aurora Replicas are managed DB instances; they cannot be placed in an EC2 Auto Scaling group.
- C: Aurora storage already grows automatically, and storage has nothing to do with CPU-bound reads.
- D: A fixed schedule does not react to unpredictable spikes and adds custom code to maintain.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Integrating.AutoScaling.html

---

### Q23
**Answer:** B

**Why B:** Write-through updates the cache every time the database is written, so cached prices are always current. Adding a TTL evicts items that are rarely read, limiting memory waste, which is the main downside of write-through.

**Why not the others:**
- A: Bigger nodes do nothing about staleness; lazy loading only refreshes data on a cache miss.
- C: A longer TTL makes stale prices last longer.
- D: Read replicas are asynchronous and add latency compared with an in-memory cache; they do not solve the requirement better.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html

---

### Q24
**Answer:** C

**Why C:** Storing sessions in ElastiCache moves state off the instances, so any instance can serve any user and scale-in does not log users out. In-memory reads are sub-millisecond and TTL expires old sessions automatically.

**Why not the others:**
- A: Sticky sessions keep users on one instance, but the session is still lost when that instance is terminated.
- B: An EBS volume is attached to one instance, so other instances cannot read the session.
- D: Instance store data is lost when the instance stops or terminates and is not shared.

**Ref:** https://aws.amazon.com/elasticache/faqs/

---

### Q25
**Answer:** D

**Why D:** RDS can manage the master user password in Secrets Manager. RDS creates the secret, rotates it automatically on a schedule, and applications read it from Secrets Manager. No custom rotation code is needed.

**Why not the others:**
- A: Parameter Store has no built-in rotation; the custom Lambda adds overhead.
- B: An S3 object plus scripts is custom, error-prone, and not a credentials service.
- C: IAM policies do not manage database user passwords.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-secrets-manager.html

---

### Q26
**Answer:** B

**Why B:** A Multi-AZ DB cluster has a writer and two readable standby instances in three AZs. It provides a reader endpoint, faster failover (typically under 35 seconds) and lower write latency than a Multi-AZ DB instance deployment. It is available for RDS for MySQL and RDS for PostgreSQL.

**Why not the others:**
- A: The single standby of a Multi-AZ DB instance deployment cannot serve reads, and failover typically takes 60-120 seconds.
- C: Aurora is a different engine and a global database is cross-Region DR; the company wants to stay on RDS for PostgreSQL.
- D: Read replicas must be promoted manually; there is no automatic failover.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html

---

### Q27
**Answer:** C

**Why C:** Aurora I/O-Optimized removes per-request I/O charges in exchange for higher instance and storage prices. AWS recommends it when I/O exceeds about 25% of Aurora spend; it gives predictable pricing and is a configuration change with no application change.

**Why not the others:**
- A: Reserved Instances discount instance hours but do nothing about variable I/O charges.
- B: Migrating engines is a large project and loses Aurora features; it is not "without changing the application".
- D: Replicas add instance cost, and I/O is charged regardless of which instance performs it.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.StorageReliability.html

---

### Q28
**Answer:** A

**Why A:** Backtrack rewinds an Aurora MySQL cluster in place to a chosen time within the backtrack window, usually in minutes. No new cluster is created, so endpoints stay the same.

**Why not the others:**
- B: Point-in-time restore creates a new cluster with new endpoints and takes longer.
- C: A clone copies the current (already damaged) data and has its own endpoints.
- D: Replicas share the same storage volume, so they contain the faulty update.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Managing.Backtrack.html

---

### Q29
**Answer:** B

**Why B:** Aurora machine learning exposes Amazon Comprehend sentiment analysis as SQL functions, so analysts can classify reviews inside queries without building or training models.

**Why not the others:**
- A: Training a custom model needs ML expertise and a pipeline, which is far more effort.
- C: Keyword lists are crude and require custom code; they are not real sentiment analysis.
- D: OpenSearch Service has no managed sentiment plugin for this, and streaming data out adds infrastructure.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-ml.html

---

### Q30
**Answer:** D

**Why D:** AWS Backup centrally manages backup plans across services, including Aurora, with schedules and retention rules of years. Snapshots it creates are kept for the defined retention.

**Why not the others:**
- A: Automated backup retention is at most 35 days.
- B: Backtrack is Aurora MySQL only and its window is at most 72 hours.
- C: A running replica is not a backup; it replicates deletions and corruption and costs far more.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html

---

### Q31
**Answer:** A, B

**Why A and B:** The hot product pages are repeated and change rarely, which makes them ideal for an ElastiCache lazy-loading cache with a TTL. That removes most of the load and gives sub-millisecond reads. The reporting queries tolerate lag, so a read replica can serve them without touching the primary.

**Why not the others:**
- C: The standby of a Multi-AZ DB instance deployment does not serve reads.
- D: RDS Proxy pools connections; it does not cache query results.
- E: The bottleneck is CPU from read queries, not storage IOPS.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html

---

### Q32
**Answer:** A

**Why A:** ElastiCache for Valkey supports TLS in transit, and with in-transit encryption enabled you can require an AUTH token or role-based access control (RBAC) users, so clients must authenticate before running commands.

**Why not the others:**
- B: IAM policies on the ElastiCache API control management actions such as creating clusters, not client data access.
- C: Security groups limit network reachability but provide neither authentication nor encryption.
- D: Encryption at rest protects stored data and backups, not data moving between clients and the cache.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/auth.html

---

### Q33
**Answer:** C

**Why C:** An RDS cross-Region read replica receives asynchronous updates (RPO typically seconds to minutes), serves local reads in us-east-1, and can be promoted to a standalone writable instance during a disaster. It avoids an engine migration.

**Why not the others:**
- A: A global database meets the need but requires migrating to Aurora and costs more; the RPO requirement does not demand it.
- B: Hourly snapshot copies give up to an hour of data loss and cannot serve reads.
- D: Multi-AZ standbys are always in the same Region as the primary.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.XRgn.html

---

### Q34
**Answer:** B

**Why B:** Read replicas apply changes asynchronously, so a read immediately after a write can return the previous value. Reads that must see the latest write should go to the primary.

**Why not the others:**
- A: Storage type affects performance, not consistency.
- C: Read replicas do not cache query results for a fixed period.
- D: Multi-AZ has no effect on how quickly read replicas apply changes.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html

---

### Q35
**Answer:** D

**Why D:** RDS Proxy keeps client connections open and reroutes to the new primary itself, so applications are not affected by DNS propagation or caching. AWS states failover time is reduced by up to 66%.

**Why not the others:**
- A: RDS endpoint records are managed by RDS; you cannot change their TTL, and the issue is client-side caching.
- B: Read replicas need manual promotion, which is slower.
- C: The primary's IP changes on failover, so a hard-coded IP breaks failover completely.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html

---

### Q36
**Answer:** A

**Why A:** RDS Proxy endpoints are private to the VPC. Clients outside reach them only through connectivity into the VPC, such as VPC peering, Transit Gateway, VPN or Direct Connect.

**Why not the others:**
- B: RDS Proxy cannot be made publicly accessible.
- C: RDS Proxy pools and multiplexes connections; it does not cache results.
- D: RDS Proxy is not available for RDS for Oracle or RDS for Db2.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html

---

### Q37
**Answer:** C

**Why C:** Aurora Serverless v2 scales capacity in fine-grained steps within seconds as load changes, so the company pays for low capacity most of the month and still reaches the peak automatically when a sale starts.

**Why not the others:**
- A: Manual scaling cannot react to spikes that arrive with little warning, and resizing a provisioned writer causes a brief outage.
- B: Reserving a peak-sized instance locks in paying for capacity that is idle most of the month.
- D: Replicas add read capacity and cost, but the writer still handles all writes at peak.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.html

---

### Q38
**Answer:** B

**Why B:** Each Aurora Replica has a promotion tier from 0 (highest priority) to 15. On failover Aurora promotes the replica with the highest priority, choosing the largest if several share a tier.

**Why not the others:**
- A: Custom endpoints route client connections; they do not affect promotion order.
- C: Deleting replicas reduces read capacity and availability.
- D: Auto Scaling changes the number of replicas, not failover order.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html

---

### Q39
**Answer:** D

**Why D:** Write forwarding lets a secondary cluster in an Aurora global database accept write statements and forward them to the primary cluster, so the application uses its local endpoint for both reads and occasional writes.

**Why not the others:**
- A: Promoting (detaching) the secondary breaks replication and creates two independent databases.
- B: Aurora Replicas are read-only.
- C: DMS adds infrastructure and would create conflicting copies; it is not designed for this.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-write-forwarding.html

---

### Q40
**Answer:** A

**Why A:** Aurora MySQL can create a new DB cluster directly from Percona XtraBackup files stored in Amazon S3. Physical restore is much faster than a logical import for a multi-terabyte database.

**Why not the others:**
- B: You cannot attach EBS volumes to Aurora instances.
- C: A logical dump and import of 4 TB is far slower than a physical restore.
- D: That produces an RDS for MySQL instance, not an Aurora cluster.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Migrating.ExtMySQL.S3.html

---

### Q41
**Answer:** A, B

**Why A and B:** RDS Multi-AZ fails over automatically when the primary's Availability Zone is lost or the primary instance, host or storage fails. Other triggers include OS patching, instance class changes and a reboot with failover.

**Why not the others:**
- C: Read replica lag has no effect on Multi-AZ failover.
- D: Blocking queries are a database workload problem; the instance is still healthy, so RDS does not fail over.
- E: High CPU alone does not trigger failover.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZSingleStandby.html

---

### Q42
**Answer:** C

**Why C:** ElastiCache Serverless removes capacity planning: there are no node types or shards to choose, it scales automatically with traffic, and data is replicated across multiple AZs. You pay for data stored and processing units used.

**Why not the others:**
- A: Node-based Memcached still requires choosing node types and counts, and it has no replication.
- B: Manual resharding is exactly the operational work the team wants to avoid.
- D: Self-managed Valkey on EC2 puts patching, failover and scaling on the team.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html

---

### Q43
**Answer:** C

**Why C:** Reserved nodes give a large discount over On-Demand for a 1-year or 3-year term, with no change to the engine, version or node types. For a steady 24/7 cache that will not change for 3 years, a 3-year term gives the biggest saving.

**Why not the others:**
- A: A relational database is not a cache replacement and would require rewriting the application.
- B: Memcached does not support Redis OSS data types or commands, and it changes the engine.
- D: Valkey (available on ElastiCache since October 2024) is priced lower, but upgrading changes the engine, which change control forbids.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.Reserved.html

---

### Q44
**Answer:** A

**Why A:** Valkey supports replica nodes in other Availability Zones with Multi-AZ automatic failover. If a primary node fails, a replica is promoted and cached data is preserved, which avoids a cold-cache surge on the database.

**Why not the others:**
- B: More Memcached nodes spread data more thinly, but a failed node's data is still lost because Memcached has no replication.
- C: Auto Discovery helps clients find nodes; it does not replicate data.
- D: Encryption at rest is a security control and has no effect on availability.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/AutoFailover.html

---

### Q45
**Answer:** B

**Why B:** The reader endpoint load-balances connections across all available Aurora Replicas and automatically includes replicas added by Aurora Auto Scaling.

**Why not the others:**
- A: The cluster endpoint always points to the writer, so reads would not be spread.
- C: Instance endpoints require the application to know about each replica and to change when replicas are added.
- D: A custom endpoint with static members would not include new replicas.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.Endpoints.html

---

### Q46
**Answer:** A, C

**Why A and C:** A replica of an encrypted source is always encrypted. KMS keys are Regional, so for a cross-Region replica you specify a KMS key in the destination Region (eu-central-1), which RDS uses to encrypt the replica.

**Why not the others:**
- B: A read replica of an encrypted instance must also be encrypted.
- D: A KMS key in us-east-1 cannot encrypt resources in eu-central-1.
- E: Encryption cannot be turned off on an existing instance, and it is not required for cross-Region replicas.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.XRgn.html

---

### Q47
**Answer:** C

**Why C:** A global database switchover (formerly managed planned failover) waits for the secondary to be fully synchronized before changing roles, so there is no data loss (RPO 0). The old primary becomes a secondary and the topology stays intact.

**Why not the others:**
- A: Detaching and promoting breaks the global database and may lose recent writes.
- B: Global database failover is for unplanned outages and may lose the most recent writes not yet replicated.
- D: Snapshot and restore loses data written after the snapshot and creates a separate database.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-disaster-recovery.html

---

### Q48
**Answer:** D

**Why D:** Aurora MySQL supports a shared cluster volume up to 256 TiB and up to 15 Aurora Replicas that read the same storage, so replica lag is typically under 100 ms and replicas do not hold separate copies.

**Why not the others:**
- A: RDS for MySQL storage tops out at 64 TiB, and each read replica has its own copy of storage with asynchronous binlog replication.
- B: A Multi-AZ DB cluster has only two readable standbys and the same 64 TiB limit.
- C: Self-managed MySQL on EC2 adds operational work and still uses separate storage per replica.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.html

---

### Q49
**Answer:** A

**Why A:** Reserved DB instances give the largest discount for a steady workload that will run continuously on the same instance class for the term. A 3-year term offers the deepest savings.

**Why not the others:**
- B: On-Demand has no commitment discount, so it costs the most for 24/7 use.
- C: Database Savings Plans (launched December 2025) cover RDS, but only with a 1-year term and a lower maximum discount (up to 35%). Their strength is flexibility across engines, instance families and Regions, which this workload does not need; a 3-year reservation saves more.
- D: RDS does not offer Spot Instances.

**Ref:** https://aws.amazon.com/rds/reserved-instances/

---

### Q50
**Answer:** B

**Why B:** RDS Proxy can require IAM authentication from clients and retrieves the actual database credentials from Secrets Manager, so Lambda code holds no credentials. The proxy also pools connections, which fixes the exhaustion problem.

**Why not the others:**
- A: IAM authentication meets the auth requirement, but raising max_connections does not solve connection churn from many Lambda invocations.
- C: Environment variables store credentials in Lambda configuration, which is not allowed.
- D: Storing credentials in a cache is insecure and does nothing about connection exhaustion.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html

---

### Q51
**Answer:** C

**Why C:** RDS read replicas can themselves be configured as Multi-AZ. The replica then has a synchronous standby in another AZ and fails over automatically, so reporting continues without manual promotion.

**Why not the others:**
- A: Two replicas in the same AZ are both lost if that AZ fails.
- B: Multi-AZ on the source protects the primary, not the read replica.
- D: Backups do not keep the replica available; restoring takes time and manual work.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html

---

### Q52
**Answer:** D

**Why D:** RDS for MySQL supports the MariaDB Audit Plugin through an option group to log connections and queries per user. Publishing the audit log to CloudWatch Logs allows searching and setting a 1-year retention.

**Why not the others:**
- A: CloudTrail records RDS API calls such as CreateDBInstance, not SQL statements run inside the database.
- B: Flow logs show network traffic metadata, not users or SQL.
- C: Enhanced Monitoring reports OS metrics, not SQL activity.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Appendix.MySQL.Options.AuditPlugin.html

---

### Q53
**Answer:** A

**Why A:** Global Datastore replicates a Valkey or Redis OSS cluster to secondary Regions with typically sub-second lag. European users read from the local secondary, and a secondary can be promoted if the primary Region fails. AWS manages the replication.

**Why not the others:**
- B: Dual writes in application code add complexity and can produce inconsistent caches.
- C: Daily backups give up to a day of cache loss and do nothing for read latency.
- D: Global Accelerator improves network paths to one Region but keeps all reads in us-east-1 and adds no cross-Region copy.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Redis-Global-Datastore.html

---

### Q54
**Answer:** A, C, E

**Why A, C and E:** Secondary clusters serve local reads in their Regions, which is one of the main reasons to use a global database. Replication happens at the storage layer with typical lag under 1 second, and a secondary can be promoted with an RTO typically under 1 minute.

**Why not the others:**
- B: Secondaries are read-only; write forwarding sends writes to the primary rather than accepting them locally.
- D: The limit is 10 secondary Regions (raised from 5 in May 2025), never 15.
- F: Replication is built in; DMS is not needed.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html

---

### Q55
**Answer:** B

**Why B:** Aurora always keeps continuous, incremental automated backups. The retention period is 1 to 35 days and point-in-time restore is available anywhere in that window.

**Why not the others:**
- A: Setting retention to 0 disables backups only for RDS DB instances, not Aurora.
- C: Automated backups expire after the retention period; use manual snapshots or AWS Backup for longer.
- D: Aurora backups are continuous and support point-in-time restore.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Backups.html

---

### Q56
**Answer:** C

**Why C:** An Aurora cluster can mix provisioned and Serverless v2 instances. A Serverless v2 reader scales up automatically for month-end reporting and scales down to a small capacity the rest of the month, so the company pays mostly for what it uses.

**Why not the others:**
- A: A large provisioned replica costs the same all month even when idle.
- B: A cross-Region replica adds data transfer and full instance cost for no benefit here.
- D: Resizing the writer is manual, causes brief downtime, and puts reporting on the writer.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.html

---

### Q57
**Answer:** D

**Why D:** Memcached is a simple, multi-threaded key-value cache that uses many cores on large nodes. It has no replication or persistence, which matches requirements where cache loss is acceptable and simplicity is preferred.

**Why not the others:**
- A: Replicas and cluster mode add cost and features the company does not need.
- B: A relational database table is not a purpose-built cache and is slower.
- C: AOF persistence is an unnecessary feature here and Redis OSS is single-threaded for command execution.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SelectEngine.html

---

### Q58
**Answer:** A

**Why A:** Placing the DB instance in a DB subnet group of private subnets (no route to an internet gateway) and setting Publicly accessible to No means it receives only a private IP address and cannot be reached from the internet.

**Why not the others:**
- B: A public endpoint is reachable from the internet; a password does not remove network exposure.
- C: IAM authentication controls who can log in but does not prevent internet exposure.
- D: You cannot attach an Elastic IP to an RDS DB instance, and doing so would contradict the requirement.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html

---

### Q59
**Answer:** B

**Why B:** RDS Blue/Green Deployments create a synchronized green copy that you can upgrade and test. On switchover, RDS renames the endpoints so the application keeps the same endpoint, and downtime is typically under a minute.

**Why not the others:**
- A: Promoting an upgraded replica works but changes the endpoint and requires manual cutover steps.
- C: An in-place upgrade causes downtime during the upgrade and gives no chance to test first.
- D: Restoring a snapshot leaves the copy out of sync with production and requires manual DNS changes.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/blue-green-deployments.html

---

### Q60
**Answer:** C

**Why C:** Only self-managed PostgreSQL on EC2 gives root OS access for PostgreSQL. The team takes on patching, backups and HA in exchange for full control.

**Why not the others:**
- A: Parameter groups tune supported settings; they cannot install unsupported extensions.
- B: RDS Custom is available only for Oracle and SQL Server, not PostgreSQL.
- D: Babelfish adds SQL Server compatibility; it gives no OS access.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-custom.html

---

### Q61
**Answer:** D

**Why D:** RDS Reserved Instances give the deepest discount for steady usage that stays on one engine, instance family and Region, and a 3-year term discounts more than a 1-year term. Size flexibility within the family still applies. Nothing in the plan calls for the flexibility that a Savings Plan trades discount for.

**Why not the others:**
- A: Database Savings Plans (December 2025) are flexible across engines and Regions but have a 1-year term and a smaller discount than 3-year RIs, so they are not the largest discount for a workload that will not change.
- B: Compute Savings Plans cover EC2, Fargate and Lambda, not RDS or Aurora.
- C: On-Demand pricing gives no commitment discount, and scale to zero only helps idle workloads.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithReservedDBInstances.html

---

### Q62
**Answer:** C, D

**Why C and D:** Multi-AZ provides automatic in-Region failover behind the same endpoint, with no application change. Read replicas add read capacity beyond a single instance. The two features solve different problems and are often combined.

**Why not the others:**
- A: Longer backup retention helps recovery, not failover or read scaling.
- B: Storage auto scaling manages capacity, not availability or read throughput.
- E: Memcached is a cache with no replication; it cannot provide database failover.

**Ref:** https://aws.amazon.com/rds/features/multi-az/

---

### Q63
**Answer:** B, E

**Why B and E:** RDS encryption at rest uses AWS KMS keys and covers the DB instance's storage, its automated backups, snapshots, read replicas and logs. It is transparent to applications.

**Why not the others:**
- A: Encryption can be chosen only when creating the instance; existing instances need a snapshot-copy-restore process.
- C: Encryption and decryption are transparent; no application change is needed.
- D: Encryption at rest is available for all RDS engines, not only Aurora.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html

---

### Q64
**Answer:** A

**Why A:** The Aurora global database writer endpoint is a single, stable endpoint that always resolves to the writer in the current primary Region. After a switchover or failover it automatically follows the new primary, so applications need no connection-string change.

**Why not the others:**
- B: A reader endpoint does not accept writes.
- C: Custom endpoints group instances within one cluster; they cannot span clusters in different Regions.
- D: ALBs handle HTTP(S), not database protocols, and cannot follow Aurora writer roles.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-connecting.html

---

### Q65
**Answer:** B

**Why B:** An ACU is about 2 GiB of memory plus corresponding CPU and networking. Aurora Serverless v2 capacity is set as a minimum and maximum number of ACUs and adjusts in increments of 0.5 ACU.

**Why not the others:**
- A: An ACU always includes memory; it is not a bare vCPU.
- C: I/O is billed separately (or included with I/O-Optimized), not measured in ACUs.
- D: Storage is billed separately per GiB-month and is not part of an ACU.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.how-it-works.html

---

### Q66
**Answer:** C

**Why C:** For a Multi-AZ DB instance, RDS applies an instance class change to the standby, fails over to it, and then updates the old primary, which becomes the new standby. Downtime is limited to the failover period.

**Why not the others:**
- A: Vertical scaling by modifying the instance class is a standard RDS operation.
- B: Storage auto scaling adds storage, not CPU.
- D: No snapshot restore or endpoint change is needed.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZSingleStandby.html

---

### Q67
**Answer:** A, B, E

**Why A, B and E:** With lazy loading the cache holds only data that was requested. A miss costs extra round trips (cache, database, cache write). If a node fails, the application falls back to the database and refills the cache, so the failure is not fatal, only slower.

**Why not the others:**
- C: Lazy loading only refreshes data on a miss, so cached data can be stale until it expires or is evicted.
- D: Updating the cache on every write describes write-through.
- F: The application populates the cache; no database triggers are needed.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html

---

### Q68
**Answer:** D

**Why D:** Identical lookups of rarely changing data are ideal for a cache. ElastiCache serves them from memory, removing most of the CPU load at a lower cost than doubling the instance, and the TTL keeps data no more than a day old.

**Why not the others:**
- A: Doubling the instance roughly doubles cost and still runs the same repeated queries.
- B: The bottleneck is CPU, not storage I/O.
- C: The Multi-AZ standby in a DB instance deployment does not serve traffic, so it cannot share the load.

**Ref:** https://aws.amazon.com/elasticache/faqs/

---

### Q69
**Answer:** A

**Why A:** ElastiCache for Valkey (7.2 and later) and Redis OSS (7.0 and later) support IAM authentication. With in-transit encryption enabled, you create a user with IAM authentication mode, and clients connect with short-lived tokens generated from their IAM role, so no shared password is used.

**Why not the others:**
- B: DescribeCacheClusters is a management API permission; it does not authenticate data-plane connections.
- C: An AUTH token in Secrets Manager is still a shared password.
- D: Security groups restrict network paths but do not authenticate identities.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/auth-iam.html

---

### Q70
**Answer:** B

**Why B:** Restoring from a snapshot always creates a new DB instance with a new endpoint. The application must be pointed at it, or the old instance renamed and the new one given the original identifier so the endpoint name is reused.

**Why not the others:**
- A: Restores never overwrite an existing instance.
- C: A restored instance is standalone; Multi-AZ promotion is not involved.
- D: RDS storage volumes cannot be attached or detached by users.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_RestoreFromSnapshot.html

---

### Q71
**Answer:** A, C

**Why A and C:** Cross-Region automated backup replication copies snapshots and transaction logs to eu-north-1 without running a DB instance there. During a disaster, a point-in-time restore from the replicated backups creates a new instance, giving an RPO of minutes.

**Why not the others:**
- B: A cross-Region read replica is a running instance billed continuously.
- D: Multi-AZ protects only within eu-west-1.
- E: A global database means migrating to Aurora and running a secondary cluster continuously.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReplicateBackups.html

---

### Q72
**Answer:** C

**Why C:** An SQS queue absorbs the burst durably and decouples the front end from the database. Consumers drain the queue at a steady rate the single writer can handle, and the business accepts the short delay. The writer is sized for the average load, not the peak. Sharded designs, such as Aurora PostgreSQL Limitless Database (2024, PostgreSQL only), are for sustained write loads beyond one writer and cost far more than buffering short bursts.

**Why not the others:**
- A: Replicas scale reads only; all writes still go to one writer.
- B: Write forwarding sends writes to the single primary writer, so it adds no write capacity.
- D: RDS Proxy pools connections; it does not add write throughput.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html

---
