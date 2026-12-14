# Choosing the Right Database

## Exam relevance

- **Task 3.3 (Determine high-performing database solutions):** pick the database engine and type
  that matches the access pattern (relational vs key-value vs document vs graph vs wide-column vs
  time series), add caching, read replicas or global replication for performance.
- **Task 4.3 (Design cost-optimized database solutions):** pick capacity modes (provisioned vs
  on-demand vs serverless), avoid license costs, right-size, use the cheapest engine that still
  meets the requirement.
- The exam rarely asks "what is DynamoDB". It describes a workload in 3-4 sentences and hides the
  deciding clue in one phrase: "relationships between entities", "MongoDB-compatible",
  "Cassandra Query Language", "sub-millisecond", "joins and transactions", "unpredictable
  traffic", "time-stamped sensor readings". Your job is to map the clue to the service.
- Module 07 covers RDS, Aurora and ElastiCache in depth. Module 18 covers DynamoDB. This module is
  the comparison layer across all of them, plus the specialty engines (DocumentDB, Neptune,
  Keyspaces, Timestream).

## Core concepts

### Questions to ask about any workload

| Dimension | What to look for in the scenario |
|---|---|
| Read/write mix | Read-heavy (add replicas or a cache), write-heavy (DynamoDB, sharding), spiky (on-demand or serverless) |
| Data volume and growth | GB vs TB vs PB; small items vs large objects (large objects go to S3) |
| Latency | Milliseconds (DynamoDB, RDS) vs microseconds (DAX, ElastiCache) |
| Data model and queries | Joins and transactions (relational), key lookups (key-value), JSON documents, graph traversals, wide-column, time series |
| Schema | Strict schema (relational) vs flexible schema (NoSQL) |
| Durability and source of truth | A cache is never the source of truth |
| Licensing and ops | Commercial licences (Oracle, SQL Server) vs open-source engines vs serverless |

### Database families on AWS

| Family | Services | Typical clue |
|---|---|---|
| Relational (OLTP) | Amazon RDS, Amazon Aurora | SQL, joins, ACID transactions, existing MySQL/PostgreSQL/Oracle/SQL Server app |
| Key-value / NoSQL | Amazon DynamoDB | Serverless, single-digit ms at any scale, flexible schema, access by key |
| In-memory | Amazon ElastiCache (Valkey, Redis OSS, Memcached), DynamoDB Accelerator (DAX) | Sub-ms or microsecond reads, caching, sessions, leaderboards |
| Document | Amazon DocumentDB (with MongoDB compatibility) | MongoDB drivers/APIs, JSON documents |
| Graph | Amazon Neptune | Highly connected data, relationships, social networks, fraud rings, knowledge graphs |
| Wide-column | Amazon Keyspaces (for Apache Cassandra) | Cassandra/CQL, migrate Cassandra without managing nodes |
| Time series | Amazon Timestream | Time-stamped IoT/telemetry/DevOps metrics |
| Object store | Amazon S3, S3 Glacier | Large objects, data lakes, archives |
| Data warehouse (OLAP) | Amazon Redshift, Athena, EMR (module 20) | Analytics, aggregations over large historical data, BI |
| Search | Amazon OpenSearch Service (module 20) | Full-text search, partial matches on any field, log analytics |

### Amazon RDS (summary)

- Managed relational database. Engines: MySQL, PostgreSQL, MariaDB, Oracle, SQL Server, Db2.
  RDS Custom (SQL Server, and Oracle until its end of support) gives OS and database-level access
  for apps that need it.
- You choose instance class and EBS storage (gp3, io2 Block Express). Storage auto scaling grows
  storage when it runs low.
- Read replicas (up to 15 for MySQL, MariaDB and PostgreSQL) scale reads. Multi-AZ (standby or
  the two-readable-standby Multi-AZ DB cluster) gives high availability.
- Automated backups with point-in-time restore, retention 1-35 days. Manual snapshots are kept
  until you delete them.
- Security: VPC security groups, KMS encryption at rest, TLS in transit, IAM database
  authentication, Secrets Manager integration for credential rotation.
- Maintenance windows can cause brief downtime.

### Amazon Aurora (summary)

- AWS-built engine compatible with MySQL and PostgreSQL. Compute and storage are separated.
- Storage: 6 copies across 3 AZs, self-healing, grows automatically up to 256 TiB (engine version
  dependent).
- Up to 15 Aurora Replicas with replica auto scaling. Writer endpoint, reader endpoint, and custom
  endpoints for subsets of instances.
- **Aurora Serverless v2:** scales in fine-grained ACU steps, and can scale to 0 ACUs (auto-pause)
  for idle dev/test clusters. Good for unpredictable or intermittent workloads.
- **Aurora Global Database:** one primary Region plus up to 10 secondary Regions (since May 2025),
  storage-based replication typically under 1 second, up to 16 read replicas per secondary
  Region, managed switchover/failover for DR.
- **Database cloning:** copy-on-write clone, much faster than restoring a snapshot. Good for test
  environments built from production.
- **Aurora machine learning:** call SageMaker AI and Amazon Comprehend from SQL.
- Same IAM, KMS, backup and monitoring features as RDS.

### Amazon ElastiCache (summary)

- Managed in-memory store: Valkey, Redis OSS, or Memcached. Sub-millisecond latency.
- Choose a node type (or use ElastiCache Serverless, which scales automatically with no node
  sizing).
- Valkey/Redis OSS: replication, Multi-AZ with automatic failover, cluster mode sharding, backups,
  sorted sets (leaderboards), pub/sub. Memcached: multi-threaded, sharding, no replication or
  persistence.
- Security: security groups, encryption at rest and in transit, AUTH tokens or IAM
  authentication (Valkey/Redis OSS).
- **Requires application code changes** (lazy loading or write-through logic). It is a cache, not
  a SQL database and not the system of record.

### Amazon DynamoDB (summary)

- Serverless key-value and document NoSQL database with single-digit millisecond latency at any
  scale. Item size limit 400 KB.
- Capacity modes: **on-demand** (pay per request, no planning, good for unknown or spiky traffic)
  and **provisioned** (set RCU/WCU, optional auto scaling, cheaper for steady predictable traffic,
  can buy reserved capacity).
- Multi-AZ by default. Transactions (ACID across items), TTL to expire items (good for sessions).
- **DAX:** in-memory write-through cache for DynamoDB, microsecond reads, no code rewrite beyond
  using the DAX client.
- **DynamoDB Streams** to Lambda, or Kinesis Data Streams for DynamoDB, for event-driven processing.
- **Global tables:** multi-Region, multi-active replication. Default mode is eventual consistency
  (multi-Region eventual consistency, MREC). Since June 2025 you can choose **multi-Region strong
  consistency (MRSC)** at table creation for a zero-RPO design across three Regions (or two
  Regions plus a witness).
- Backups: PITR with a configurable recovery period of 1-35 days, on-demand backups, AWS Backup.
  Restores always create a new table.
- **Export to S3** (from PITR data) uses no read capacity. **Import from S3** creates a new table
  without consuming write capacity.
- Good for rapidly evolving schemas, serverless apps, session stores, shopping carts, gaming
  state.

### Amazon S3 as a "database"

- Key-value store for objects. Great for large objects, poor for many tiny high-frequency writes.
- Max object size 50 TB (raised from 5 TB in December 2025). Single PUT limit is still 5 GB, so
  use multipart upload for large objects.
- Storage classes plus lifecycle rules for cost. Query in place with Athena (module 20).

### Amazon DocumentDB (with MongoDB compatibility)

- Managed document database that is compatible with MongoDB APIs and drivers. Think "Aurora, but
  for MongoDB": same cluster design (one primary, up to 15 replicas, storage replicated 6 ways
  across 3 AZs, grows automatically in 10 GB increments up to 128 TiB).
- **Elastic clusters** shard collections for millions of reads/writes per second and petabytes.
- **DocumentDB Serverless** (GA July 2025): capacity in DocumentDB Capacity Units (DCUs) that
  scales automatically, for variable workloads.
- Global clusters for cross-Region reads and DR.
- Clue words: "MongoDB", "JSON documents", "minimal code changes from MongoDB".

### Amazon Neptune

- Fully managed graph database. Supports property graphs (Apache TinkerPop Gremlin, openCypher)
  and RDF (SPARQL).
- Up to 15 read replicas across AZs, storage replicated across 3 AZs, billions of relationships
  queried with millisecond latency.
- Use cases: social networks (friends of friends), fraud detection (rings of linked accounts),
  recommendation engines, knowledge graphs, identity graphs, network/IT dependency maps.
- **Neptune Streams:** ordered, de-duplicated, real-time log of every change to the graph,
  readable over an HTTP REST endpoint. Use it to push changes to OpenSearch, ElastiCache, S3, or
  to replicate the graph to another Region, or to trigger notifications.
- Neptune Global Database supports cross-Region reads and DR. Neptune Serverless and Neptune
  Analytics (in-memory graph analytics) also exist.

### Amazon Keyspaces (for Apache Cassandra)

- Serverless, managed Apache Cassandra-compatible wide-column database. Use the Cassandra Query
  Language (CQL) and existing Cassandra drivers.
- Tables replicated 3 times across multiple AZs. Single-digit ms latency, thousands of requests
  per second, scales tables up and down automatically.
- Capacity: on-demand, or provisioned with auto scaling. Encryption at rest, PITR up to 35 days.
- Multi-Region replication for active-active global tables.
- Use cases: migrate self-managed Cassandra, IoT device data, time-ordered events, high-scale
  writes without managing nodes.

### Amazon Timestream

- Purpose-built time series database. Two engines:
  - **Timestream for LiveAnalytics:** serverless, memory store for recent data plus magnetic
    store for history, scheduled queries, SQL with time series functions. Closed to new customers
    since 20 June 2025 (existing customers can keep using it).
  - **Timestream for InfluxDB:** managed InfluxDB (open source) instances and clusters. AWS now
    recommends this engine for new time series workloads.
- Ingest from IoT Core, Kinesis Data Streams, MSK, Managed Service for Apache Flink, Lambda,
  Telegraf. Visualise with Amazon Quick (QuickSight) or Grafana. Feed ML with SageMaker AI.
- Clue words: "time-stamped measurements", "sensor readings every second", "trend analysis over
  time", "downsample old data".

## Decision tables

### Pick the database from the scenario clue

| Scenario says | Pick | Why not the look-alike |
|---|---|---|
| Existing MySQL/PostgreSQL app, joins, transactions, managed | RDS or Aurora | DynamoDB has no joins |
| Higher throughput, faster failover, 15 low-lag replicas, global DR under 1 s | Aurora (Global Database) | RDS cross-Region replicas use async engine replication and have more lag |
| Intermittent or unpredictable relational workload | Aurora Serverless v2 | Provisioned RDS pays for idle capacity |
| SQL Server (or legacy Oracle) app needing OS-level customisation | RDS Custom | Plain RDS blocks OS access; EC2 means full self-management |
| Key-value, serverless, unlimited scale, ms latency | DynamoDB | RDS needs instance sizing |
| Microsecond reads on DynamoDB with no app redesign | DAX | ElastiCache needs cache logic in code |
| Cache SQL query results, sessions, leaderboards | ElastiCache (Valkey/Redis OSS) | DAX only fronts DynamoDB |
| MongoDB workload, managed | DocumentDB | DynamoDB is not MongoDB API compatible |
| Relationships, graph traversal, "friends of friends", fraud rings | Neptune | Relational self-joins get slow at depth |
| Cassandra / CQL, no node management | Keyspaces | DynamoDB needs a code rewrite away from CQL |
| Time-stamped IoT metrics, time functions, tiered retention | Timestream | Relational stores need manual partitioning and are costlier |
| Large files, images, video, backups | S3 | DynamoDB items max 400 KB |
| Analytics over TBs/PBs, BI dashboards | Redshift / Athena | OLTP databases are not built for scans |
| Full-text search on any field | OpenSearch Service | DynamoDB queries only by key or index |

### Capacity and cost choices

| Requirement | Choice |
|---|---|
| DynamoDB, new app, unknown traffic | On-demand capacity |
| DynamoDB, steady predictable traffic, lowest cost | Provisioned capacity + auto scaling (+ reserved capacity) |
| Aurora dev/test idle most of the day | Aurora Serverless v2 with scale to 0 ACU |
| Steady 24/7 RDS/Aurora | Reserved DB instances (or Database Savings Plans where offered) |
| Reduce read load on primary cheaply | Cache (ElastiCache/DAX) or read replicas |
| Avoid Oracle/SQL Server licensing | Migrate to Aurora PostgreSQL/MySQL (DMS + Schema Conversion) |
| Keep only recent hot rows in DynamoDB | TTL plus export older data to S3 |

### Global and DR options

| Engine | Cross-Region feature | Notes |
|---|---|---|
| RDS | Cross-Region read replica, cross-Region automated backup replication | Promote replica manually |
| Aurora | Global Database (up to 10 secondary Regions) | < 1 s lag, managed failover |
| DynamoDB | Global tables (MREC or MRSC) | Multi-active writes |
| DocumentDB | Global clusters | Read-only secondaries, promote on DR |
| Neptune | Global Database, or Neptune Streams-based replication | |
| Keyspaces | Multi-Region replication | Active-active |
| ElastiCache | Global Datastore (Valkey/Redis OSS) | Cross-Region reads, promote secondary |

## Architecture patterns

### Polyglot persistence (each part of the app uses the best fit)

```
               +--> Aurora (orders, payments: ACID, joins)
App tier ------+--> DynamoDB (shopping cart, sessions, TTL) --> DAX for hot reads
               +--> Neptune (product "people also bought" graph)
               +--> OpenSearch (product search, fed by DynamoDB zero-ETL / Streams)
               +--> S3 (product images) --> CloudFront
```

### Cache-aside in front of a relational database

```
Client -> App -> ElastiCache (hit? return)
                     | miss
                     v
                  RDS/Aurora -> write result into cache with TTL
```

### Graph change propagation with Neptune Streams

```
Neptune cluster --(Streams REST API)--> Lambda poller --> OpenSearch (search index)
                                                     \--> S3 (audit/archive)
```

### Time series ingestion

```
IoT devices -> IoT Core -> Kinesis Data Streams -> Managed Service for Apache Flink
            -> Timestream -> Amazon Quick / Grafana dashboards
```

## Recent changes

- **Aurora Global Database** supports up to **10 secondary Regions** (May 2025), up from 5.
- **Aurora Serverless v2** can scale to **0 ACUs** (auto-pause) since late 2024.
- **DynamoDB global tables with multi-Region strong consistency (MRSC)** became GA in June 2025.
  Consistency mode is chosen at table creation.
- **DynamoDB PITR** recovery period is configurable from 1 to 35 days (2025). On-demand
  throughput prices were cut by 50% in November 2024, which makes on-demand the default
  recommendation for most new tables.
- **ElastiCache** supports **Valkey** (open-source fork of Redis, since Oct 2024), and the Redis
  engine is now named "Redis OSS". ElastiCache Serverless removes node sizing.
- **DocumentDB Serverless** became GA in July 2025.
- **Amazon S3 max object size** is now **50 TB** (December 2025), up from 5 TB.
- **Amazon Timestream for LiveAnalytics** closed to new customers on 20 June 2025. AWS
  recommends **Timestream for InfluxDB** for new workloads. The slides predate this.
- **Amazon QLDB** (ledger database, listed on the slides) reached **end of support on 31 July
  2025**. AWS points ledger and audit use cases to Aurora PostgreSQL (for example with pgAudit).
  Do not pick QLDB for a new design.
- **Amazon RDS Custom for Oracle** entered sunset in 2026 and reaches **end of support on 31 March
  2027** (AWS points users to Oracle on EC2 or RDS for Oracle). RDS Custom for SQL Server continues.
- **Amazon Aurora DSQL** (GA 2025) is a new serverless, distributed SQL database with active-active
  multi-Region writes. It is not on the SAA-C03 in-scope list, so treat it as background only.
- **Database Savings Plans** (December 2025): commit to a $/hour spend for 1 year; the discount
  floats across Aurora, RDS, DynamoDB, ElastiCache, DocumentDB, Neptune, Keyspaces, Timestream
  and DMS, across engines, instance families and Regions. Cannot be stacked with RDS Reserved
  Instances or DynamoDB reserved capacity on the same usage.
- **Exam lag:** the current exam guide is v1.1 (29 October 2026), and exam items are written
  months earlier. No answer key in this module depends on a change from mid-2026 onwards; where a
  limit changed (for example Aurora Global Database 5 → 10 secondary Regions, S3 objects 5 TB →
  50 TB), questions are written so the same answer holds under either value.
- **Amazon QuickSight** is now **Amazon Quick** (the BI part is Amazon Quick Sight).

## Exam traps

- **"No joins" vs "complex joins"**: DynamoDB, ElastiCache, Keyspaces have no joins. If the
  scenario needs joins and transactions, it wants RDS/Aurora.
- **ElastiCache vs DAX**: DAX only accelerates DynamoDB and needs almost no code change.
  ElastiCache can cache anything (including RDS query results) but needs cache logic in code.
- **"MongoDB-compatible"** means DocumentDB, not DynamoDB, even though both store JSON.
- **"Cassandra" or "CQL"** means Keyspaces. DynamoDB would need a rewrite.
- **"Relationships", "connected data", "graph"** means Neptune, even if the data is about users
  (which could tempt you toward RDS).
- **Neptune Streams vs DynamoDB Streams**: Neptune Streams is read through a REST API (you poll
  it). DynamoDB Streams triggers Lambda directly via an event source mapping.
- **Redshift is OLAP, not OLTP**. "Thousands of small transactions per second" is never Redshift.
- **Read replicas do not give HA by themselves**; Multi-AZ does. For RDS, read replicas scale
  reads; Multi-AZ standby (single standby) does not serve reads.
- **A cache is not durable storage**. If the requirement is "must not lose data", the cache needs
  a durable database behind it.
- **S3 is not a database for tiny high-rate updates**. Use DynamoDB for small mutable items.
- **Don't pick QLDB or Timestream for LiveAnalytics for new designs** if the answer set offers a
  current alternative. On the exam, "Timestream" generically is still the time series answer.

## Key takeaways

- Relational + joins + transactions = RDS or Aurora. Aurora when you want more performance,
  faster failover, global DR or serverless.
- Key-value at any scale, serverless = DynamoDB. Microsecond reads on it = DAX.
- Cache for anything else, sessions, leaderboards = ElastiCache (Valkey/Redis OSS).
- MongoDB = DocumentDB. Cassandra = Keyspaces. Graph = Neptune. Time series = Timestream.
- Big objects = S3 (up to 50 TB per object). Analytics = Redshift/Athena. Search = OpenSearch.
- Unpredictable traffic = on-demand DynamoDB or Aurora Serverless v2. Steady traffic = provisioned
  plus reserved.
- Aurora Global Database: up to 10 secondary Regions, < 1 s replication.
- DynamoDB global tables: multi-active; MRSC for strong consistency across Regions.
- DynamoDB export to S3 and import from S3 do not consume table capacity.
- Neptune Streams: change log for graph data, read over HTTP, used to sync to other stores.
- Keyspaces and DynamoDB both offer on-demand and provisioned capacity and PITR up to 35 days.
- Avoid licence costs by moving Oracle/SQL Server to Aurora PostgreSQL/MySQL.
- QLDB is retired; Timestream for LiveAnalytics is closed to new customers.

## Further reading

- Choosing an AWS database service: https://docs.aws.amazon.com/decision-guides/latest/databases-on-aws-how-to-choose/databases-on-aws-how-to-choose.html
- Amazon Aurora User Guide: https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html
- Amazon RDS User Guide: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html
- Amazon DynamoDB Developer Guide: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html
- Amazon ElastiCache User Guide: https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html
- Amazon DocumentDB Developer Guide: https://docs.aws.amazon.com/documentdb/latest/developerguide/what-is.html
- Amazon Neptune User Guide: https://docs.aws.amazon.com/neptune/latest/userguide/intro.html
- Neptune Streams: https://docs.aws.amazon.com/neptune/latest/userguide/streams.html
- Amazon Keyspaces Developer Guide: https://docs.aws.amazon.com/keyspaces/latest/devguide/what-is-keyspaces.html
- Amazon Timestream Developer Guide: https://docs.aws.amazon.com/timestream/latest/developerguide/what-is-timestream.html
- Timestream for LiveAnalytics availability change: https://docs.aws.amazon.com/timestream/latest/developerguide/AmazonTimestreamForLiveAnalytics-availability-change.html
