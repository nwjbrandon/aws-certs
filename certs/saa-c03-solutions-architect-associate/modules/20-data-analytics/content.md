# Data & Analytics

## Exam relevance

- **Task 3.5 (Determine high-performing data ingestion and transformation solutions):** build
  ingestion pipelines (streaming vs batch), transform formats (CSV/JSON to Parquet/ORC), catalog
  data, choose the right query or processing engine, and secure a data lake.
- **Task 4.3 (Design cost-optimized database solutions):** Athena scan costs (partitioning,
  columnar formats, compression), Redshift Serverless vs provisioned, Spot task nodes on EMR,
  querying S3 in place instead of loading it.
- Typical question shapes: "serverless SQL on S3" (Athena), "petabyte data warehouse with BI"
  (Redshift), "query S3 from Redshift without loading" (Spectrum), "Hadoop/Spark cluster" (EMR),
  "full-text search / log analytics" (OpenSearch), "ETL and catalog" (Glue), "central
  permissions with row/column security on a data lake" (Lake Formation), "Kafka" (MSK),
  "real-time stream analytics with Flink" (Managed Service for Apache Flink), "dashboards" (Amazon
  Quick).
- Module 15 covers Kinesis Data Streams and Amazon Data Firehose in depth; this module uses them
  as pipeline building blocks.

## Core concepts

### Amazon Athena

- Serverless, interactive SQL query service over data in Amazon S3 (built on Trino/Presto).
  Nothing to provision.
- Formats: CSV, TSV, JSON, ORC, Avro, Parquet, plus open table formats (Apache Iceberg, Hudi,
  Delta Lake). Uses the AWS Glue Data Catalog for table definitions.
- Pricing (SQL): **$5 per TB scanned**, 10 MB minimum per query. Optional **Provisioned
  Capacity** (DPU-based) for predictable workloads and concurrency.
- **Performance and cost tips (all reduce data scanned):**
  - Use **columnar formats (Parquet or ORC)** so only the needed columns are read.
  - **Compress** data (Snappy, gzip, zstd, LZ4...).
  - **Partition** data in S3 by commonly filtered columns, for example
    `s3://bucket/logs/year=2026/month=12/day=14/`. Use partition projection for many partitions.
  - Use **larger files (> 128 MB)** to reduce per-file overhead; avoid millions of tiny files.
  - Use **CTAS** (CREATE TABLE AS SELECT) or Glue to convert data to Parquet.
- **Federated Query:** query data in other sources (DynamoDB, RDS/Aurora, Redshift,
  DocumentDB, CloudWatch Logs, on-premises databases, and more) through **data source
  connectors that run on AWS Lambda**. Join across sources; store results in S3.
- **Workgroups:** separate users/teams, enforce per-query or per-workgroup data-scanned limits,
  track costs.
- Results are written to an S3 bucket. Commonly paired with Amazon Quick for dashboards.
- Exam tip: "analyze data in S3 with serverless SQL, ad hoc, pay per query" = Athena.

### Amazon Redshift

- Fully managed, petabyte-scale **OLAP data warehouse**, PostgreSQL-based SQL, **columnar
  storage** and **massively parallel processing (MPP)**. Not for OLTP.
- Two deployment options:
  - **Provisioned clusters:** leader node (plans queries, aggregates results) and compute nodes
    (execute queries, store data). RA3 nodes separate compute from Redshift Managed Storage.
    Reserved nodes give big discounts for steady use. DC2 node types are deprecated (2025).
  - **Redshift Serverless:** capacity in RPUs scales automatically; pay for compute only when
    queries run. Good for variable or unpredictable workloads.
- **Multi-AZ** for RA3 clusters (GA since Nov 2023), raising the SLA to 99.99%. Single-AZ
  clusters rely on snapshots for recovery.
- Faster than Athena for repeated, complex joins and aggregations on loaded data (sort keys,
  distribution styles, materialized views, result caching).
- **Concurrency scaling** adds transient capacity for bursts of concurrent queries. **Data
  sharing** shares live data across clusters/accounts without copying.
- **Snapshots and DR:**
  - Point-in-time, incremental, stored in S3. Restore into a **new** cluster.
  - Automated: roughly every 8 hours or every 5 GB per node of changes (or on a schedule), with a
    retention period (default 1 day, up to 35 days). Manual: kept until you delete them.
  - **Cross-Region snapshot copy** (automatic for automated and/or manual snapshots) for DR. For
    KMS-encrypted clusters, create a snapshot copy grant in the destination Region.
- **Loading data:**
  - **COPY from S3** (the fastest bulk load; parallel across slices). Use Enhanced VPC Routing
    to keep COPY/UNLOAD traffic inside the VPC.
  - **Amazon Data Firehose** delivers to Redshift by staging in S3 and issuing COPY.
  - **Streaming ingestion** directly from Kinesis Data Streams or Amazon MSK into materialized
    views, low latency without S3 staging.
  - **Zero-ETL integrations** from Aurora, RDS for MySQL/PostgreSQL, DynamoDB and some SaaS apps.
  - JDBC inserts from applications should be batched; single-row inserts are slow.
- **Redshift Spectrum:** query data that stays in S3 from your Redshift cluster, joining it with
  local tables. Needs an existing Redshift cluster (or Serverless). Queries are pushed to
  thousands of Spectrum nodes, and you pay per TB scanned.

### Amazon OpenSearch Service

- Managed OpenSearch (successor to the Amazon Elasticsearch Service). Search on **any field,
  including partial matches** and relevance ranking; log and clickstream analytics.
- Commonly a **complement** to another database: DynamoDB or RDS is the source of truth, and
  OpenSearch holds a search index.
- Two modes: **managed domains (clusters)** and **OpenSearch Serverless** collections.
- Storage tiers on domains: hot, UltraWarm, cold.
- Query with the OpenSearch query DSL; SQL and PPL are supported through plugins.
- Ingestion: **Amazon Data Firehose**, **OpenSearch Ingestion** pipelines, IoT Core, CloudWatch
  Logs subscriptions (via Lambda/Firehose), **zero-ETL from DynamoDB**, Kinesis via Lambda.
- Security: VPC access, IAM, fine-grained access control, Cognito/SAML for Dashboards, KMS,
  TLS. Visualization with **OpenSearch Dashboards**.
- **Patterns:** DynamoDB → DynamoDB Streams → Lambda → OpenSearch; CloudWatch Logs →
  subscription filter → Firehose → OpenSearch; Kinesis Data Streams → Firehose → OpenSearch.

### Amazon EMR

- Managed big data platform ("Elastic MapReduce"): Apache Spark, Hadoop, Hive, HBase, Presto/Trino,
  Flink and more on clusters of EC2 instances (or EMR on EKS, or **EMR Serverless**).
- Use cases: large-scale data processing, ETL, ML at scale, web indexing, petabyte jobs needing
  custom frameworks.
- **Node types:**
  - **Primary (master) node:** coordinates the cluster, tracks health. Long-running.
  - **Core nodes:** run tasks **and store HDFS data**. Long-running; losing them can lose data.
  - **Task nodes (optional):** run tasks only, no HDFS. Ideal for **Spot Instances**.
- **Purchasing:** On-Demand (reliable), Reserved (1-3 years, EMR uses them automatically),
  Spot (cheap, can be interrupted; use for task nodes). Instance fleets mix types and purchase
  options.
- **Long-running vs transient clusters:** transient clusters start, run a job, and terminate,
  storing data in S3 via EMRFS, which is usually cheapest.
- **EMR Serverless:** run Spark/Hive jobs without managing clusters.

### Amazon Quick (formerly Amazon QuickSight)

- Amazon QuickSight was rebranded in October 2025. The suite is now **Amazon Quick**; the BI and
  dashboard capability is **Amazon Quick Sight**. APIs, ARNs and IAM actions still use
  `quicksight`.
- Serverless, ML-powered BI: interactive dashboards, embedded analytics, per-user / per-session
  pricing, natural-language Q&A.
- **SPICE**: in-memory engine; import data into SPICE for fast dashboards, or use direct query.
- Data sources: RDS, Aurora, Redshift, Athena, S3, OpenSearch, Timestream, third-party SaaS,
  on-premises databases (JDBC), and more.
- Users and groups are Quick users (or federated via IAM Identity Center / SAML), **not IAM
  users**. Enterprise edition adds **column-level security (CLS)** and **row-level security
  (RLS)**.
- **Analysis vs dashboard:** an analysis is the authoring workspace. A **dashboard** is a
  read-only, published snapshot of an analysis that keeps its filters, parameters, controls and
  sort order. You must **publish** an analysis to share it as a dashboard. Users who can see a
  dashboard can see its underlying data (unless restricted with RLS/CLS).

### AWS Glue

- Serverless data integration (ETL) service: Spark and Python shell jobs, no clusters to
  manage.
- **Glue Data Catalog:** central metadata repository (databases, tables, schemas). Populated by
  **crawlers** that infer schemas from S3, JDBC sources, DynamoDB. Used by Athena, Redshift
  Spectrum and EMR as a Hive-compatible metastore.
- Common exam task: **convert CSV/JSON to Parquet** with a Glue job (triggered by an S3 event via
  Lambda/EventBridge, or on a schedule), then query with Athena.
- **Job bookmarks:** track processed data so reruns do not reprocess old files.
- **Glue DataBrew:** visual, no-code data preparation with 250+ pre-built transformations.
- **Glue Studio:** visual editor to build, run and monitor ETL jobs.
- **Glue Streaming ETL:** Spark Structured Streaming jobs reading from Kinesis Data Streams,
  Kafka, or MSK.
- **Glue Data Quality:** rules to validate data; **zero-ETL integrations** from SaaS sources.

### AWS Lake Formation

- Build a secure **data lake** on S3 in days. Built on top of Glue (uses the Glue Data Catalog,
  crawlers, and blueprints).
- Discover, cleanse, transform and ingest data; **blueprints** to ingest from S3, RDS, and
  relational/NoSQL databases.
- **Centralized, fine-grained permissions:** database, table, **column, row and cell-level**
  security, and **LF-Tags** for tag-based access control. Permissions are enforced for Athena,
  Redshift Spectrum, EMR, Glue and Amazon Quick.
- **Cross-account sharing** of catalog tables through AWS RAM without copying data.
- Exam clue: "centralized permissions", "row-level/column-level security on the data lake",
  "many analytics tools share the same access rules".

### Amazon Managed Service for Apache Flink

- Formerly Amazon Kinesis Data Analytics for Apache Flink (renamed August 2023). The old SQL
  applications engine was retired.
- Run Apache Flink applications (Java, Scala, Python, SQL via Studio notebooks) on managed,
  auto scaling infrastructure, with checkpoints and snapshots for state.
- Sources: **Kinesis Data Streams** and **Amazon MSK** (Kafka). **It does not read from Amazon
  Data Firehose.** Sinks: KDS, Firehose, S3, OpenSearch, MSK, Timestream and others.
- Use cases: real-time anomaly detection, windowed aggregations, streaming ETL, enrichment.

### Amazon MSK (Managed Streaming for Apache Kafka)

- Fully managed Apache Kafka; an alternative to Kinesis when the company already uses Kafka or
  needs Kafka APIs and ecosystem (Kafka Connect, Kafka Streams).
- **MSK Provisioned:** MSK creates and manages brokers and (KRaft or ZooKeeper) controllers in
  your VPC across up to 3 AZs, recovers from failures automatically, stores data on EBS for as
  long as you configure. **Express brokers** (2024) give up to 3x throughput per broker, up to
  20x faster scaling, and no storage to manage.
- **MSK Serverless:** no capacity to manage; compute and storage scale automatically.
- **MSK Connect** runs Kafka Connect connectors (for example, to S3 or OpenSearch).
- Consumers: Managed Service for Apache Flink, Glue Streaming ETL, Lambda (MSK event source),
  applications on EC2/ECS/EKS, Firehose (MSK as a source).

### Kinesis Data Streams vs Amazon MSK

| | Kinesis Data Streams | Amazon MSK |
|---|---|---|
| Record size | 1 MiB default, configurable up to 10 MiB (since Oct 2025) | 1 MB default, configurable higher (for example 10 MB) |
| Unit of scale | Shards (split/merge) or on-demand mode | Topics with partitions (can only add partitions) |
| Encryption in flight | TLS | TLS (PLAINTEXT can be enabled) |
| Encryption at rest | KMS | KMS |
| Retention | Up to 365 days | As long as you configure (EBS / tiered storage) |
| API | AWS proprietary | Open-source Kafka APIs |

## Decision tables

### Which analytics service?

| Scenario clue | Pick |
|---|---|
| Ad hoc SQL directly on S3, serverless, pay per query | Athena |
| SQL across S3 plus DynamoDB/RDS/on-prem in one query | Athena Federated Query |
| Petabyte warehouse, complex joins, BI, consistent fast queries | Redshift |
| Data warehouse with spiky or unpredictable use, no capacity management | Redshift Serverless |
| Query S3 data from an existing Redshift cluster without loading it | Redshift Spectrum |
| Full-text search, partial match, log analytics dashboards | OpenSearch Service |
| Hadoop/Spark/Hive/HBase, custom big data frameworks | EMR (or EMR Serverless) |
| Serverless ETL, schema discovery, Parquet conversion | Glue (+ crawlers, Data Catalog) |
| No-code data cleansing for analysts | Glue DataBrew |
| Central data lake permissions, row/column/cell security | Lake Formation |
| Real-time stream processing with Flink | Managed Service for Apache Flink |
| Existing Kafka workloads, Kafka APIs | MSK (Serverless if no capacity management) |
| BI dashboards, embedded analytics | Amazon Quick (Quick Sight) |

### Athena cost and performance levers

| Lever | Effect |
|---|---|
| Parquet / ORC | Reads only required columns, often 30-90% less data |
| Compression | Less data scanned and transferred |
| Partitioning (year/month/day) | Skips partitions not in the WHERE clause |
| Larger files (> 128 MB) | Fewer S3 requests and less per-file overhead |
| Workgroup data usage limits | Caps runaway query costs |
| Provisioned Capacity | Predictable cost and concurrency for heavy, steady use |

### EMR node purchasing

| Node | Stores HDFS? | Recommended purchase |
|---|---|---|
| Primary | No (coordinates) | On-Demand / Reserved |
| Core | Yes | On-Demand / Reserved (Spot risks data loss) |
| Task | No | Spot |

### Loading Redshift

| Source | Best method |
|---|---|
| Files in S3 | COPY (parallel), with Enhanced VPC Routing if traffic must stay private |
| Near-real-time streams, S3 staging acceptable | Amazon Data Firehose to Redshift |
| Low-latency streams from KDS or MSK | Redshift streaming ingestion |
| Aurora / RDS / DynamoDB operational data | Zero-ETL integration |
| Query in S3 without loading | Redshift Spectrum |

## Architecture patterns

### Serverless big data ingestion pipeline

```
IoT devices --> AWS IoT Core --> Kinesis Data Streams --> Amazon Data Firehose
                                                         (Lambda transform, Parquet conversion)
                                                               |
                                                               v
                                                      S3 ingestion bucket
                                                               |
                         S3 event --> SQS --> Lambda --> Athena query (SQL)
                                                               |
                                                               v
                                                      S3 reporting bucket
                                                               |
                                           +-------------------+------------------+
                                           v                                      v
                                     Amazon Quick                         Redshift (COPY / Spectrum)
```

- IoT Core collects device data. Kinesis Data Streams gives real-time collection. Firehose
  delivers to S3 in near real time (buffer interval from 0 seconds up to 900 seconds; 60 s is a
  common setting), optionally converting to Parquet or invoking Lambda for transformation.
- S3 events can trigger SQS/Lambda, which runs Athena queries; results land in S3 for Quick
  dashboards or Redshift.

### Data lake with governance

```
Sources (S3, RDS, on-prem) --> Glue crawlers / Lake Formation blueprints --> S3 data lake (Parquet)
                                         |
                                Glue Data Catalog + Lake Formation permissions
                                         |
            +-------------+--------------+--------------+------------+
            v             v              v              v
         Athena     Redshift Spectrum   EMR      Amazon Quick
```

### Search alongside a database

```
App --> DynamoDB --(zero-ETL / Streams + Lambda)--> OpenSearch --> search API
```

### Streaming analytics

```
Producers --> MSK or Kinesis Data Streams --> Managed Service for Apache Flink
          --> (alerts to SNS/Lambda, aggregates to S3, Timestream, OpenSearch)
```

## Recent changes

- **Amazon QuickSight → Amazon Quick** (October 2025; first "Amazon Quick Suite", then
  "Amazon Quick"). The BI component is **Amazon Quick Sight**. API names stay `quicksight`.
  Some late-2026 sources report a further rename to "AWS Quick"; AWS docs still use Amazon Quick.
- **Kinesis Data Analytics → Amazon Managed Service for Apache Flink** (August 2023).
  **Kinesis Data Firehose → Amazon Data Firehose** (February 2024).
- **Kinesis Data Streams** maximum record size increased to **10 MiB** (October 2025), up from
  1 MiB. Per-shard throughput is still 1 MiB/s average.
- **Amazon MSK Express brokers** (GA November 2024).
- **Redshift Multi-AZ** for RA3 (GA November 2023). **DC2 node types deprecated** (2025); use RA3
  or Redshift Serverless.
- **Zero-ETL integrations**: Aurora MySQL/PostgreSQL, RDS for MySQL, DynamoDB → Redshift;
  DynamoDB → OpenSearch; S3 → OpenSearch direct query.
- **OpenSearch Ingestion** (serverless pipelines, 2023) and **OpenSearch Serverless** (2023).
- **Amazon S3 Tables** (December 2024): S3 buckets optimized for Apache Iceberg tables, queryable
  from Athena, Redshift, EMR.
- **Amazon SageMaker Unified Studio / SageMaker Lakehouse** (2024-2025) bring analytics and ML
  tools together; not on the SAA-C03 in-scope list, so background only.
- **EMR Serverless** (GA 2022) removes cluster management for Spark/Hive jobs.
- **AWS Glue Ray jobs** moved to maintenance (no new customers from 30 April 2026). Spark and
  Python shell jobs are unaffected. No question here depends on Ray.
- **Exam lag:** the current exam guide is v1.1 (29 October 2026). Changes from 2025 onwards above
  are described for accuracy, but every answer key in this module is written so it holds under
  both the older and the newer behaviour (for example, a Kinesis record question names both the
  1 MiB default and the 10 MiB maximum).

## Exam traps

- **Athena vs Redshift Spectrum:** both query S3 in place. Spectrum requires a Redshift cluster
  and is used to join S3 data with warehouse tables. Athena needs nothing provisioned.
- **Athena vs Redshift:** Athena is for ad hoc, infrequent queries; Redshift for heavy,
  repeated BI workloads needing consistent performance.
- **Flink cannot read from Firehose.** A Firehose → Flink design is wrong; use KDS or MSK as the
  source.
- **EMR core nodes store HDFS data.** Spot for core nodes risks data loss; use Spot for task
  nodes.
- **Redshift is not OLTP**, and OpenSearch is not a primary database of record.
- **Quick users are not IAM users.** Sharing a dashboard means publishing it and sharing with
  Quick users or groups.
- **Lake Formation is built on Glue**: if the question asks for fine-grained (row/column) data
  lake permissions, it is Lake Formation, not just Glue or S3 bucket policies.
- **Glue job bookmarks** stop reprocessing; **crawlers** only infer schema, they do not move data.
- **MSK partitions can only be added**, not removed. Kinesis shards can be split and merged.
- **Restoring a Redshift snapshot always creates a new cluster.**
- **Partitioning helps only if queries filter on the partition column.**

## Key takeaways

- Serverless SQL on S3 = Athena; save money with Parquet/ORC, compression, partitions, big files.
- Athena Federated Query uses Lambda connectors to reach non-S3 sources.
- Redshift = OLAP warehouse, columnar, MPP; provisioned (leader + compute nodes) or Serverless.
- Redshift DR = automated/manual snapshots and cross-Region snapshot copy; Multi-AZ for RA3.
- Load Redshift with COPY from S3, Firehose, streaming ingestion, or zero-ETL.
- Redshift Spectrum queries S3 from an existing Redshift cluster.
- OpenSearch = search on any field and log analytics; complement to a primary database.
- EMR = Hadoop/Spark clusters; task nodes on Spot; transient clusters + S3 for cost.
- Amazon Quick (QuickSight) = BI dashboards, SPICE, RLS/CLS in Enterprise edition.
- Glue = serverless ETL + Data Catalog + crawlers; job bookmarks; DataBrew for no-code prep.
- Lake Formation = data lake setup and fine-grained, centralized permissions on top of Glue.
- Managed Service for Apache Flink reads from KDS or MSK, never from Firehose.
- MSK = managed Kafka; MSK Serverless for no capacity management.
- Firehose = near-real-time delivery to S3/Redshift/OpenSearch with optional Lambda transform.

## Further reading

- Amazon Athena User Guide: https://docs.aws.amazon.com/athena/latest/ug/what-is.html
- Athena performance tuning: https://docs.aws.amazon.com/athena/latest/ug/performance-tuning.html
- Athena Federated Query: https://docs.aws.amazon.com/athena/latest/ug/connect-to-a-data-source.html
- Amazon Redshift Management Guide: https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html
- Redshift snapshots: https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html
- Redshift Spectrum: https://docs.aws.amazon.com/redshift/latest/dg/c-using-spectrum.html
- Amazon OpenSearch Service: https://docs.aws.amazon.com/opensearch-service/latest/developerguide/what-is.html
- Amazon EMR: https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-what-is-emr.html
- Amazon Quick: https://docs.aws.amazon.com/quick/latest/userguide/what-is.html
- AWS Glue: https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html
- AWS Lake Formation: https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html
- Managed Service for Apache Flink: https://docs.aws.amazon.com/managed-flink/latest/java/what-is.html
- Amazon MSK: https://docs.aws.amazon.com/msk/latest/developerguide/what-is-msk.html
