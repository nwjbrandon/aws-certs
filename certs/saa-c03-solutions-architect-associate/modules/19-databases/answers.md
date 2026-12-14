# Answers: Choosing the Right Database

SAA-C03 · Module 19 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** Walking several levels of "follows" relationships is a graph traversal. Neptune is a purpose-built graph database that stores billions of relationships and answers multi-hop queries in milliseconds, which is exactly the "people you may know" pattern.

**Why not the others:**
- A: DynamoDB is fast for key lookups, but each hop needs another round of queries in application code, and multi-level traversal gets slow and complex.
- B: Recursive self-joins in a relational database get slower with every level of depth and with table size.
- D: Redshift is an OLAP warehouse for batch analytics, not millisecond interactive traversals.

**Ref:** https://docs.aws.amazon.com/neptune/latest/userguide/intro.html

---

### Q2
**Answer:** A

**Why A:** DocumentDB is a managed document database that implements the MongoDB API, so existing MongoDB drivers, tools and most queries work with little or no change.

**Why not the others:**
- B: DynamoDB stores JSON-like items but has its own API; the data access layer would have to be rewritten.
- C: Keyspaces is Cassandra-compatible (CQL), not MongoDB-compatible.
- D: PostgreSQL JSONB can store documents, but queries would have to be rewritten in SQL.

**Ref:** https://docs.aws.amazon.com/documentdb/latest/developerguide/what-is.html

---

### Q3
**Answer:** D

**Why D:** Amazon Keyspaces is a serverless, Cassandra-compatible service. The team keeps its CQL code and drivers, and AWS handles nodes, patching, replication and scaling, which removes the operational burden.

**Why not the others:**
- A: DynamoDB is serverless, but a full rewrite of the data access layer is far more effort than needed.
- B: An Auto Scaling group still leaves the team running Cassandra, and Cassandra nodes need careful token rebalancing; overhead does not go away.
- C: DocumentDB is MongoDB-compatible, not CQL-compatible.

**Ref:** https://docs.aws.amazon.com/keyspaces/latest/devguide/what-is-keyspaces.html

---

### Q4
**Answer:** B

**Why B:** Timestream is purpose-built for time-stamped data. It provides built-in time series functions (such as interpolation and smoothing), and it tiers storage so that recent data is fast to query while older data is kept at lower cost.

**Why not the others:**
- A: PostgreSQL can store the data, but at millions of writes per second you would manage partitioning, scaling and retention yourself, at higher cost.
- C: ElastiCache is in-memory; keeping years of history in RAM is expensive and it is not durable storage.
- D: Neptune is for relationship-heavy graph data, not time series.

**Ref:** https://docs.aws.amazon.com/timestream/latest/developerguide/what-is-timestream.html

---

### Q5
**Answer:** C

**Why C:** On-demand mode needs no capacity planning, adapts instantly to traffic changes, and bills per request. For a new application with unknown and spiky traffic it is the most cost-effective and simplest choice.

**Why not the others:**
- A: Sizing for an unknown peak wastes money if traffic is low, and reserved capacity locks in a commitment the team cannot justify yet.
- B: Auto scaling reacts over minutes and still requires choosing minimums and maximums; sudden spikes can throttle.
- D: DAX caches reads only; it adds cost and does not remove the need to plan write capacity.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/capacity-mode.html

---

### Q6
**Answer:** A

**Why A:** For steady, predictable traffic, provisioned capacity with auto scaling is cheaper per request than on-demand, and reserved capacity gives an additional discount for the long-lived baseline.

**Why not the others:**
- B: DAX adds a cluster cost and only helps read-heavy hot-key patterns; it does not change the per-request on-demand price for writes.
- C: Standard-IA lowers storage cost but raises throughput cost; it helps storage-dominated tables, not a throughput-driven bill.
- D: Global tables add replicated writes in another Region and increase cost.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html

---

### Q7
**Answer:** D

**Why D:** DAX is an in-memory cache built for DynamoDB that delivers microsecond read latency. It is API-compatible, so the application only swaps the DynamoDB client for the DAX client.

**Why not the others:**
- A: A GSI adds another way to query but reads are still millisecond-level, not microsecond.
- B: ElastiCache could cache items, but the developers would have to write and maintain cache-aside logic, which is more code change.
- C: More RCUs avoid throttling but do not reduce latency below DynamoDB's single-digit milliseconds.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html

---

### Q8
**Answer:** B

**Why B:** The same expensive query results are requested repeatedly and only change every 10 minutes, a textbook case for caching. Storing the results in ElastiCache with a matching TTL removes most of the load from the database and serves reads in sub-millisecond time.

**Why not the others:**
- A: The Multi-AZ standby is for availability and does not serve reads (in the single-standby configuration), so CPU load stays the same.
- C: The bottleneck is CPU from repeated queries, not storage I/O or size.
- D: DynamoDB does not support the joins and aggregations the reports use; it would require a redesign.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html

---

### Q9
**Answer:** C

**Why C:** Aurora stores six copies of data across three AZs in a shared cluster volume that grows automatically. Aurora Replicas share that volume, so failover promotes a replica typically in under 30 seconds, and the engine is fully relational with joins and ACID transactions.

**Why not the others:**
- A: RDS Multi-AZ keeps a synchronous standby on separate EBS storage, not six copies across three AZs, and storage autoscaling still works on allocated volumes.
- B: DynamoDB transactions are ACID, but DynamoDB does not support multi-table joins.
- D: Redshift is a data warehouse for analytics, not an OLTP order system.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html

---

### Q10
**Answer:** A

**Why A:** Aurora Serverless v2 scales capacity up and down in fine-grained steps as load changes, so there are no instance classes to choose, and a low minimum capacity keeps cost down when the clusters are quiet. No scripts are needed. The minimum was 0.5 ACU for years; since November 2024 it can be set to 0 ACUs so an idle cluster pauses. Either way Serverless v2 is the right choice.

**Why not the others:**
- B: Reserved instances commit to fixed capacity that runs 24/7 and does not follow the load.
- C: Read replicas of production cannot take test writes and would put test load on production.
- D: Fixed instances still need a class to be chosen, run around the clock, and move the team off Aurora.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.how-it-works.html

---

### Q11
**Answer:** D

**Why D:** Aurora Global Database replicates storage to secondary Regions (up to 10) with typical lag under one second, gives local reads in each Region, and supports managed failover or switchover to promote a secondary within minutes.

**Why not the others:**
- A: Cross-Region binlog replicas can work for RDS-style setups but have higher lag and manual promotion; it is more to operate than Global Database.
- B: Hourly snapshots give an RPO of up to an hour and no local reads.
- C: Four DMS tasks are more to build and run, and DMS replication is not designed for sub-second lag or managed failover.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html

---

### Q12
**Answer:** A

**Why A:** Global tables in the default mode are multi-active: each Region accepts local writes with single-digit-millisecond latency, and changes replicate asynchronously, typically within a second, which meets an RPO of a few seconds. Transactions run within the Region where they are called. This answer has been correct since global tables launched and still is.

**Why not the others:**
- B: MRSC (GA June 2025) replicates synchronously for an RPO of zero, but it does not support transactions and adds write latency. Neither RPO zero nor strong cross-Region reads is required.
- C: Aurora Global Database has a single writer Region. Write forwarding sends writes to the primary Region, so writes in other Regions are not local.
- D: Global Datastore replicates a cache from one primary Region. With the table in one Region, writes from other Regions are not local.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html

---

### Q13
**Answer:** C

**Why C:** Neptune Streams records every change to the graph in order, without duplicates, and exposes it through an HTTP REST endpoint. A poller (for example, Lambda) reads the stream and applies changes to OpenSearch within seconds.

**Why not the others:**
- A: An hourly batch rebuild misses the "within seconds" requirement and re-indexes everything.
- B: DynamoDB Streams is a DynamoDB feature; it does not exist for Neptune.
- D: Restoring snapshots is slow, coarse-grained and not supported into OpenSearch.

**Ref:** https://docs.aws.amazon.com/neptune/latest/userguide/streams.html

---

### Q14
**Answer:** A

**Why A:** DocumentDB uses the same distributed storage design as Aurora: six copies across three AZs, with storage that grows automatically in 10 GB increments.

**Why not the others:**
- B: That describes DynamoDB.
- C: CQL is used by Amazon Keyspaces.
- D: That describes an in-memory cache such as Memcached; DocumentDB stores data durably.

**Ref:** https://docs.aws.amazon.com/documentdb/latest/developerguide/how-it-works.html

---

### Q15
**Answer:** D

**Why D:** DynamoDB is durable, serverless, and in on-demand mode needs no capacity planning for variable traffic. TTL deletes expired sessions automatically at no extra cost, so no cleanup jobs are required.

**Why not the others:**
- A: Memcached has no persistence or replication, so sessions can be lost, and sizing for peak wastes money.
- B: RDS requires instance sizing and a cleanup job, which the requirements exclude.
- C: S3 lifecycle rules work in days, not 30 minutes, and S3 is a poor fit for frequent small session updates.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html

---

### Q16
**Answer:** B

**Why B:** Valkey and Redis OSS sorted sets keep members ordered by score in memory, so updating a score and reading the top 100 are fast operations with sub-millisecond latency. This is a classic ElastiCache use case.

**Why not the others:**
- A: A materialized view refreshed every minute is not real time, and Redshift is not designed for sub-millisecond queries.
- C: An indexed relational query works but at 20 million rows and constant updates it will not reliably achieve sub-millisecond latency.
- D: A graph database is not designed for ordered ranking queries.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/elasticache-use-cases.html

---

### Q17
**Answer:** A

**Why A:** S3 is the right store for large binary objects, and DynamoDB gives low-latency key lookups for the listing attributes. Storing the S3 key in the item links them, a standard pattern.

**Why not the others:**
- B: DynamoDB items are limited to 400 KB, so 5-25 MB photos do not fit.
- C: Large BLOBs in a relational database bloat storage and backups and cost more than S3.
- D: ElastiCache is an in-memory cache; storing large photos in RAM is costly and it should not be the system of record.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-use-s3-too.html

---

### Q18
**Answer:** C

**Why C:** Aurora PostgreSQL has no commercial licence fee. Because the application uses standard SQL and stored procedures, AWS SCT can convert the schema and code, and AWS DMS can migrate the data, while the database stays fully managed.

**Why not the others:**
- A: BYOL on EC2 still pays Oracle licences and adds self-management.
- B: Standard Edition 2 is cheaper than Enterprise but still licensed, and it has core limits that may not fit; savings are smaller.
- D: DynamoDB is not relational; stored procedures and SQL would need a complete redesign.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Source.Oracle.html

---

### Q19
**Answer:** D

**Why D:** Redshift is a columnar, massively parallel data warehouse built for complex joins and aggregations over terabytes to petabytes, and it integrates with BI tools. Moving reports there also removes the load from the OLTP database.

**Why not the others:**
- A: A bigger OLTP instance still competes with transactions and is not optimized for scanning 40 TB.
- B: DynamoDB scans are expensive and do not support joins or SQL aggregations.
- C: A cache does not run analytical SQL across historical data.

**Ref:** https://docs.aws.amazon.com/redshift/latest/gsg/new-user-serverless.html

---

### Q20
**Answer:** B

**Why B:** The DynamoDB zero-ETL integration with OpenSearch Service (built on OpenSearch Ingestion) keeps an OpenSearch index in sync with the table automatically, and OpenSearch provides full-text search, partial matching and relevance ranking.

**Why not the others:**
- A: begins_with only matches prefixes of a key attribute; there is no relevance ranking or word search.
- C: Scans read the whole table on every search, which is slow and expensive.
- D: A nightly export is stale and Athena does not provide relevance-ranked full-text search.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/OpenSearchIngestionForDynamoDB.html

---

### Q21
**Answer:** A, B

**Why A, B:** Finding rings linked through several intermediate devices and addresses is a multi-hop graph problem, which Neptune handles efficiently. Money transfers need ACID transactions and relational reporting with joins, which Aurora PostgreSQL provides. Using both is a polyglot design.

**Why not the others:**
- C: Redshift is an analytics warehouse, not a transactional store for individual transfers.
- D: Memcached is a non-persistent cache and cannot be a system of record.
- E: Keyspaces is a wide-column store without graph traversal support.

**Ref:** https://docs.aws.amazon.com/neptune/latest/userguide/intro.html

---

### Q22
**Answer:** A, B

**Why A, B:** DynamoDB export to S3 reads from point-in-time recovery data, so it consumes no read capacity and does not affect production. Athena then queries the exported files in place with SQL, serverless and billed per query.

**Why not the others:**
- C: A Scan consumes read capacity on the production table and adds an RDS instance to manage.
- D: DAX caches individual reads for the application; it is not an analytics engine and does not help with full-table SQL.
- E: A replica doubles write and storage cost and scanning it still consumes capacity.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.HowItWorks.html

---

### Q23
**Answer:** A

**Why A:** DynamoDB import from S3 creates a new table directly from CSV, DynamoDB JSON or Ion files. It does not consume write capacity and requires no loader code.

**Why not the others:**
- B: A Glue job is code to write and on-demand writes are billed per request.
- C: DMS works but needs a replication instance, endpoints and table mappings, and the writes consume capacity.
- D: A CLI loop is slow, error-prone, and pays for high provisioned WCUs.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.HowItWorks.html

---

### Q24
**Answer:** D

**Why D:** A read replica takes the read-only dashboard queries off the primary. Asynchronous replication lag of a few seconds is acceptable, and the only change is the dashboards' connection string.

**Why not the others:**
- A: In a single-standby Multi-AZ deployment the standby cannot accept connections.
- B: A larger instance may help briefly, but reads and writes still compete; it is also more expensive than offloading reads.
- C: Moving dashboard data to DynamoDB is a redesign, and SQL dashboards would not work unchanged.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html

---

### Q25
**Answer:** B

**Why B:** RDS Custom for SQL Server gives access to the underlying OS and database so the company can install agents and change OS settings, while AWS still automates backups, monitoring and other management tasks.

**Why not the others:**
- A: Parameter groups change database engine parameters only; standard RDS does not allow OS access.
- C: Babelfish lets Aurora PostgreSQL accept T-SQL, but it is not SQL Server, the vendor requires SQL Server, and there is still no OS access.
- D: EC2 meets the access needs, but the company would manage backups, patching and HA itself, which is less automation.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-custom.html

---

### Q26
**Answer:** B, E

**Why B, E:** TTL removes items after 12 months at no cost, shrinking the table's storage. TTL deletions appear in DynamoDB Streams, so a Lambda function (or Firehose) can archive them to S3, where they are stored cheaply for 7 years and queried with Athena when auditors need SQL.

**Why not the others:**
- A: DAX lowers read latency and can cut read costs for hot items, but the problem is storage cost.
- C: Global tables replicate every item to another Region, doubling storage cost.
- D: More read capacity adds cost and does nothing about storage.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/time-to-live-ttl-streams.html

---

### Q27
**Answer:** C

**Why C:** Neptune supports the RDF data model with SPARQL queries (as well as property graphs with Gremlin and openCypher), so the team can run its queries unchanged on a managed service.

**Why not the others:**
- A: DocumentDB uses the MongoDB API, not SPARQL.
- B: Keyspaces uses CQL and is not a graph database.
- D: PostgreSQL does not run SPARQL; the knowledge graph would need to be remodeled as tables.

**Ref:** https://docs.aws.amazon.com/neptune/latest/userguide/feature-overview-data-model.html

---

### Q28
**Answer:** A

**Why A:** Timestream for InfluxDB runs managed open-source InfluxDB, so Telegraf, InfluxDB APIs and existing dashboards keep working while AWS handles setup, patching, backups and availability. AWS recommends this engine for new time series workloads.

**Why not the others:**
- B: Keyspaces can hold time-ordered rows but is not InfluxDB-compatible.
- C: TimescaleDB is a PostgreSQL extension, not InfluxDB; self-managing it on EC2 is not a managed service.
- D: DynamoDB is not InfluxDB-compatible and lacks time series functions.

**Ref:** https://docs.aws.amazon.com/timestream/latest/developerguide/timestream-for-influxdb.html

---

### Q29
**Answer:** D

**Why D:** Keyspaces is serverless and CQL-compatible, and its multi-Region replication creates active-active tables so the application can write locally in each Region with asynchronous replication between them.

**Why not the others:**
- A: Multi-datacenter Cassandra on EC2 works but is not serverless and carries heavy operational overhead.
- B: DynamoDB does not accept Cassandra drivers or CQL.
- C: DocumentDB is MongoDB-compatible, and its global clusters have a single writer Region.

**Ref:** https://docs.aws.amazon.com/keyspaces/latest/devguide/multiRegion-replication.html

---

### Q30
**Answer:** B

**Why B:** On-demand mode accommodates sudden traffic jumps without waiting for auto scaling, and between sales the company pays only for the few requests it serves. For spiky, unpredictable workloads it is the most cost-effective fix.

**Why not the others:**
- A: Provisioning for peak around the clock pays for capacity that sits idle almost all the time.
- C: DAX helps repeated reads but ticket purchases are writes, which DAX passes straight to the table.
- D: Auto scaling still relies on CloudWatch alarms that take minutes to trigger; a 50x jump in seconds would still throttle.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/on-demand-capacity-mode.html

---

### Q31
**Answer:** C

**Why C:** Aurora custom endpoints let you group specific instances. Sending analytics to an endpoint that contains only the two large replicas isolates them from the web workload, which keeps using the other replicas.

**Why not the others:**
- A: The writer endpoint would put long analytics queries on the primary, hurting writes.
- B: Changing instance type does not control which queries reach which replicas.
- D: A cross-Region replica adds cost and latency and is unnecessary for isolation within the same Region.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-custom-endpoint-creating.html

---

### Q32
**Answer:** A

**Why A:** Aurora cloning uses a copy-on-write protocol: the clone shares the same storage pages until data changes, so it is created quickly and only changed pages add storage cost.

**Why not the others:**
- B: Restoring a 6 TB snapshot takes much longer and creates a full independent copy of the storage.
- C: DMS is for migration and ongoing replication; setting it up for weekly copies is slow and costly.
- D: Export and re-import is the slowest option and copies all data.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Clone.html

---

### Q33
**Answer:** D

**Why D:** Aurora machine learning lets SQL functions call Amazon Comprehend for sentiment analysis directly on table data, with no separate pipeline or data movement.

**Why not the others:**
- A: Rekognition analyzes images and video, not text sentiment.
- B: Window functions do math over rows; they cannot infer sentiment.
- C: Polly converts text to speech; it does not analyze sentiment.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-ml.html

---

### Q34
**Answer:** C, D

**Why C, D:** Updating or invalidating the cache whenever the database is written keeps cached data in step with changes. A TTL guarantees that any entry missed by the write path expires and is reloaded, limiting how long stale data can live. These two are the standard fixes for lazy-loading staleness.

**Why not the others:**
- A: The engine choice does not address staleness; Memcached also loses replication and persistence.
- B: Replicas are asynchronous and can themselves return slightly stale data; they do not fix the cache.
- E: A larger node increases capacity, not freshness.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html

---

### Q35
**Answer:** B

**Why B:** Adding replicas in other AZs and enabling Multi-AZ with automatic failover lets ElastiCache promote a replica if the primary node or its AZ fails, keeping the cart data available.

**Why not the others:**
- A: Memcached does not replicate data; losing a node loses the keys on it.
- C: Hourly snapshots lose up to an hour of carts and restoring takes time.
- D: ElastiCache is not placed behind a load balancer; this does nothing for data durability.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/AutoFailover.html

---

### Q36
**Answer:** C

**Why C:** ElastiCache Serverless scales compute and memory automatically with traffic and requires no node types, shard counts or capacity planning, so it has the least operational effort for highly variable load.

**Why not the others:**
- A: The team still has to choose shard counts and pays for the largest nodes all the time.
- B: A fixed 20-node Memcached cluster requires sizing and wastes capacity overnight.
- D: DAX only caches DynamoDB, not an arbitrary API.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.corecomponents.html

---

### Q37
**Answer:** D

**Why D:** Point-of-sale processing is OLTP: many small transactional reads and writes. Aurora PostgreSQL is built for that, with ACID transactions and high throughput.

**Why not the others:**
- A: Redshift, provisioned or Serverless, is a columnar OLAP warehouse optimized for large analytical queries, not high-rate single-row writes.
- B: Athena queries files in S3 and does not support transactional inserts and updates at this rate.
- C: EMR with HBase is a big data cluster to operate, not a managed relational transactional database.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html

---

### Q38
**Answer:** A

**Why A:** TransactWriteItems groups up to 100 actions across items and tables into one all-or-nothing ACID transaction, so the debit and credit either both apply or both fail.

**Why not the others:**
- B: Two separate calls can leave one applied and one failed; retries do not guarantee atomicity.
- C: BatchWriteItem is not atomic; individual puts can fail independently, and it does not support updates.
- D: Applying the credit asynchronously breaks atomicity and allows inconsistent balances.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html

---

### Q39
**Answer:** B

**Why B:** Neptune Global Database replicates a primary cluster to secondary Regions with low lag, serves local reads in the secondary Region, and allows the secondary to be promoted during a Regional outage.

**Why not the others:**
- A: Nightly snapshots provide backup only, with an RPO of up to a day and no live reads.
- C: More replicas in eu-west-1 do not help latency or DR in us-east-1.
- D: DynamoDB is not a graph database; the application would need a redesign.

**Ref:** https://docs.aws.amazon.com/neptune/latest/userguide/neptune-global-database.html

---

### Q40
**Answer:** C

**Why C:** Timestream for LiveAnalytics has a memory store for fast queries of recent data and a magnetic store for cost-effective long-term data. Retention policies move data between the tiers automatically.

**Why not the others:**
- A: There is no automatic move to Glacier Deep Archive; the magnetic store remains queryable.
- B: Keeping everything in memory would be very expensive; only the memory-store retention window is in memory.
- D: The engine is serverless; there are no EBS volumes to provision.

**Ref:** https://docs.aws.amazon.com/timestream/latest/developerguide/storage.html

---

### Q41
**Answer:** B

**Why B:** DynamoDB reserved capacity gives the biggest discount on steady provisioned throughput, with up to about three-quarters off for a 3-year term. The workload is stable, in one Region and in provisioned mode, which is exactly what reserved capacity suits. This has been the answer for steady provisioned DynamoDB tables for years.

**Why not the others:**
- A: RDS Reserved Instances apply only to RDS and Aurora DB instances, not DynamoDB.
- C: Compute Savings Plans cover EC2, Fargate and Lambda, not DynamoDB.
- D: Database Savings Plans (December 2025) are flexible across database services, but they have a 1-year term and a smaller discount than 3-year reserved capacity. That flexibility isn't needed for a stable table. Before December 2025 they did not exist.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/reserved-capacity.html

---

### Q42
**Answer:** B, D, F

**Why B, D, F:** Payments need ACID transactions and relational reports (Aurora). Nearby-driver lookups need in-memory geospatial commands with sub-millisecond latency (ElastiCache Valkey supports GEO commands). Multi-year analytics for BI fits a data warehouse (Redshift).

**Why not the others:**
- A: Relationship queries belong in a graph database such as Neptune, not a wide-column store.
- C: DynamoDB items are limited to 400 KB; images belong in S3.
- E: Free-text search belongs in OpenSearch Service, not a graph database.

**Ref:** https://docs.aws.amazon.com/decision-guides/latest/databases-on-aws-how-to-choose/databases-on-aws-how-to-choose.html

---

### Q43
**Answer:** C

**Why C:** A global secondary index with customer_email as the partition key and created_at as the sort key supports an efficient Query that returns a customer's tickets sorted by date. GSIs can be added to an existing table.

**Why not the others:**
- A: A Scan reads every item and is slow and expensive; the filter is applied after reading.
- B: Caching scans does not fix the access pattern and serves stale results.
- D: A local secondary index must share the table's partition key (ticket_id) and can only be created with the table.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html

---

### Q44
**Answer:** A

**Why A:** RDS storage autoscaling increases allocated storage automatically when free space runs low, up to a maximum threshold you set, so the instance does not run out of space and you do not pre-allocate.

**Why not the others:**
- B: A replica with more storage does not give the primary more space.
- C: A snapshot does not add space; the instance would still fill up.
- D: Multi-AZ improves availability, not capacity; the standby has the same storage size.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.Autoscaling.html

---

### Q45
**Answer:** B

**Why B:** DocumentDB elastic clusters shard collections across many nodes managed by AWS, scaling to millions of reads and writes per second and petabytes of storage while keeping MongoDB API compatibility.

**Why not the others:**
- A: Replicas scale reads only; a standard cluster still has one writer.
- C: A self-managed sharded MongoDB cluster brings heavy operational overhead.
- D: Global clusters add read-only Regions for DR and local reads; writes still go to one primary.

**Ref:** https://docs.aws.amazon.com/documentdb/latest/developerguide/docdb-using-elastic-clusters.html

---

### Q46
**Answer:** D

**Why D:** DynamoDB Streams captures each new item, and a Lambda event source mapping polls the stream for you and invokes the function within seconds, which can then send the email with SES. It is serverless and needs no polling code.

**Why not the others:**
- A: Scanning every minute is wasteful, adds latency, and is a polling job to maintain.
- B: Exports are bulk snapshots for analytics, not per-item events within seconds.
- C: Neptune Streams belongs to Neptune, not DynamoDB.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Lambda.html

---

### Q47
**Answer:** C

**Why C:** DocumentDB Serverless (supported on DocumentDB 5.0 and later) scales capacity in DocumentDB Capacity Units with the load, so idle periods cost little. Switching an existing cluster's instances to serverless does not require migrating data.

**Why not the others:**
- A: Moving to DynamoDB is a full application and data migration.
- B: Undersized instances would hurt the monthly reporting bursts.
- D: Reserving burst-sized capacity commits to paying for idle capacity.

**Ref:** https://docs.aws.amazon.com/documentdb/latest/developerguide/docdb-serverless.html

---

### Q48
**Answer:** A

**Why A:** ElastiCache Global Datastore replicates a primary Valkey/Redis OSS cluster to secondary clusters in other Regions for local low-latency reads, and a secondary can be promoted to primary if the primary Region fails.

**Why not the others:**
- B: A nightly-warmed separate cache is stale and has no managed promotion.
- C: DAX only fronts DynamoDB tables, and the data is in ElastiCache.
- D: Sending reads across the Pacific defeats the local-latency requirement and gives no DR.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Redis-Global-Datastore.html

---

### Q49
**Answer:** B

**Why B:** DynamoDB is schemaless apart from its key attributes, so each item can carry different attributes and new ones can be added at any time. Lookups by product ID are fast key reads, and the service is serverless.

**Why not the others:**
- A: A column per attribute requires frequent schema changes and creates very sparse tables.
- C: Redshift is an analytics warehouse, not a low-latency catalog store.
- D: Neptune is for relationship queries; simple key lookups do not need a graph.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.CoreComponents.html

---

### Q50
**Answer:** A, C

**Why A, C:** Keyspaces is Cassandra-compatible, so applications use CQL and existing Apache Cassandra drivers. Each table can use on-demand mode or provisioned mode with auto scaling.

**Why not the others:**
- B: Keyspaces is serverless; there are no nodes to size or patch.
- D: Gremlin is used by Amazon Neptune.
- E: Keyspaces replicates data three times across multiple AZs automatically.

**Ref:** https://docs.aws.amazon.com/keyspaces/latest/devguide/ReadWriteCapacityMode.html

---
