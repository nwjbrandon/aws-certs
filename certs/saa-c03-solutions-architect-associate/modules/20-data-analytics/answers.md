# Answers: Data & Analytics

SAA-C03 · Module 20 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** Athena is serverless interactive SQL directly on data in S3. There is nothing to provision, and you pay only for the data each query scans, which suits occasional investigations.

**Why not the others:**
- A: A provisioned Redshift cluster bills continuously and requires loading data or Spectrum setup.
- C: EMR requires launching and managing a cluster.
- D: An RDS instance runs 24/7 and must import the data before querying it.

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/what-is.html

---

### Q2
**Answer:** B, D

**Why B, D:** Parquet is columnar, so Athena reads only the 4 columns needed instead of all 60. Partitioning by date lets Athena skip every partition outside the query's date filter. Together they cut the data scanned, and therefore the per-TB bill, dramatically.

**Why not the others:**
- A: Athena charges per TB scanned regardless of storage class; Standard-IA also adds retrieval charges.
- C: Transfer Acceleration speeds uploads over long distances; it does not affect Athena scans.
- E: More concurrency does not reduce the data each query scans.

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/performance-tuning.html

---

### Q3
**Answer:** A

**Why A:** Athena has per-file overhead for opening and reading S3 objects. Millions of tiny files make planning and reading slow. Compacting them into larger files (AWS suggests over about 128 MB) in a columnar format greatly improves performance.

**Why not the others:**
- B: Versioning keeps old object versions; it adds storage and does nothing for performance.
- C: Storage class does not change query speed and One Zone-IA adds retrieval fees.
- D: A longer timeout lets slow queries run longer but does not make them faster.

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/performance-tuning-data-optimization-techniques.html

---

### Q4
**Answer:** C

**Why C:** Athena Federated Query uses data source connectors running on AWS Lambda to query DynamoDB, JDBC-compatible databases such as MySQL (including on-premises over Direct Connect), and other sources in place, and join them with S3 data in a single SQL statement.

**Why not the others:**
- A: Nightly loads copy the data, which the requirement excludes, and the results are up to a day old.
- B: Redshift Spectrum queries data in S3; it does not create external tables over DynamoDB or MySQL.
- D: Exporting with EMR copies the data first and adds a cluster to manage.

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/federated-queries.html

---

### Q5
**Answer:** B

**Why B:** Athena workgroups separate users and queries, track per-workgroup metrics, and enforce data usage controls: a per-query limit that cancels queries scanning too much, and per-workgroup limits that trigger alarms or actions.

**Why not the others:**
- A: Bucket policies cannot measure or cap bytes scanned per query.
- C: AWS Budgets alerts on spend (and budget actions can apply policies), but it does not stop an individual runaway query or separate teams' usage within Athena.
- D: Concurrency limits restrict how many queries run, not how much data each one scans.

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/workgroups-setting-control-limits-cloudwatch.html

---

### Q6
**Answer:** A

**Why A:** Redshift is a petabyte-scale, columnar, MPP data warehouse built for complex analytical SQL with consistent performance and native BI tool integration.

**Why not the others:**
- B: DynamoDB is a key-value OLTP store without joins or aggregations.
- C: Aurora is an OLTP database; large analytical scans across hundreds of terabytes are not its design point.
- D: ElastiCache is an in-memory cache, not an analytics store.

**Ref:** https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html

---

### Q7
**Answer:** D

**Why D:** Redshift Spectrum lets an existing Redshift cluster query data in S3 through external tables and join it with local tables, without loading the S3 data.

**Why not the others:**
- A: Athena queries S3 and federated sources; it is not how a Redshift user joins warehouse tables with S3 inside Redshift, and it reverses the direction of the requirement.
- B: COPY loads the data into the cluster, which the requirement excludes.
- C: Merging datasets with EMR copies and reprocesses data, adding cost and delay.

**Ref:** https://docs.aws.amazon.com/redshift/latest/dg/c-using-spectrum.html

---

### Q8
**Answer:** C

**Why C:** Redshift can automatically copy snapshots to another Region. For a KMS-encrypted cluster, you create a snapshot copy grant so Redshift can use a KMS key in the destination Region. In a disaster, you restore the latest copied snapshot into a new cluster in us-west-2.

**Why not the others:**
- A: DMS is a migration tool and is not the standard way to protect a Redshift warehouse; it is far more effort.
- B: UNLOAD plus replication requires custom jobs and a reload process to rebuild the warehouse.
- D: Multi-AZ protects against an AZ failure in the same Region, not a Regional outage.

**Ref:** https://docs.aws.amazon.com/redshift/latest/mgmt/cross-region-snapshot-copy.html

---

### Q9
**Answer:** A

**Why A:** COPY is the fastest way to bulk load from S3 because it loads in parallel across the cluster's slices. Splitting the data into multiple files (ideally a multiple of the number of slices) maximizes parallelism, and COPY reads gzip-compressed files directly.

**Why not the others:**
- B: Row-by-row INSERTs are extremely slow for large volumes.
- C: Firehose is for streaming data; it does not read existing files from S3.
- D: DMS adds a replication instance and is slower and more complex than a native COPY.

**Ref:** https://docs.aws.amazon.com/redshift/latest/dg/c_loading-data-best-practices.html

---

### Q10
**Answer:** B

**Why B:** Enhanced VPC Routing forces COPY and UNLOAD traffic between Redshift and S3 (and other data repositories) through the VPC, so VPC endpoint policies, security groups and VPC Flow Logs apply.

**Why not the others:**
- A: Spectrum queries S3 data; it does not change how COPY/UNLOAD traffic is routed.
- C: Concurrency scaling adds query capacity during bursts.
- D: Data sharing shares live data between Redshift warehouses.

**Ref:** https://docs.aws.amazon.com/redshift/latest/mgmt/enhanced-vpc-routing.html

---

### Q11
**Answer:** D

**Why D:** Redshift Serverless provisions and scales capacity automatically and bills for compute only while queries run, so infrequent and bursty use costs little and there are no clusters to manage.

**Why not the others:**
- A: Reserved nodes discount 24/7 usage; for a few hours a week they pay for idle capacity.
- B: Pause/resume scripts are operational work, and the team still chooses node types and sizes.
- C: A long-running EMR cluster bills all the time and must be managed.

**Ref:** https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-whatis.html

---

### Q12
**Answer:** C

**Why C:** An Aurora zero-ETL integration with Redshift replicates data from Aurora into Redshift within seconds, using storage-level replication rather than extraction queries, with no ETL pipelines to build or maintain.

**Why not the others:**
- A: A 5-minute Glue job is a pipeline to maintain, data is minutes old, and the extraction queries load Aurora.
- B: DMS to S3 and COPY is a multi-step pipeline with more latency and operations.
- D: Federated queries run against Aurora for every report, adding exactly the load the company wants to avoid.

**Ref:** https://docs.aws.amazon.com/redshift/latest/mgmt/zero-etl-using.html

---

### Q13
**Answer:** A

**Why A:** Redshift streaming ingestion reads directly from Kinesis Data Streams (or MSK) into a materialized view, making data queryable within seconds without staging in S3 or running intermediate services.

**Why not the others:**
- B: Firehose stages data in S3 and issues COPY in batches, adding latency and an S3 staging step.
- C: Single-row INSERTs from Lambda are slow and inefficient for Redshift at high volume.
- D: Writing to S3 for Spectrum adds staging and an extra service, which the requirement excludes.

**Ref:** https://docs.aws.amazon.com/redshift/latest/dg/materialized-view-streaming-ingestion.html

---

### Q14
**Answer:** B

**Why B:** A Redshift Multi-AZ deployment (RA3) runs compute in two AZs against shared managed storage, so if one AZ fails the warehouse keeps serving queries without a snapshot restore.

**Why not the others:**
- A: Snapshots support recovery but restoring takes time; they do not keep the warehouse running.
- C: More nodes add capacity in the same AZ, not resilience against an AZ failure.
- D: Concurrency scaling handles query bursts, not AZ failures.

**Ref:** https://docs.aws.amazon.com/redshift/latest/mgmt/managing-cluster-multi-az.html

---

### Q15
**Answer:** D

**Why D:** The leader node is the endpoint for clients. It parses queries, builds execution plans, distributes compiled code to compute nodes, and aggregates the intermediate results before returning them.

**Why not the others:**
- A: Compute nodes store data and do the parallel processing; the leader coordinates.
- B: Cross-Region protection uses snapshot copy, not the leader node.
- C: The leader node has nothing to do with Athena.

**Ref:** https://docs.aws.amazon.com/redshift/latest/dg/c_high_level_system_architecture.html

---

### Q16
**Answer:** C

**Why C:** OpenSearch Service is built for full-text search with analyzers, fuzzy matching, partial matches and relevance scoring. The database stays the source of truth and OpenSearch holds the search index.

**Why not the others:**
- A: B-tree indexes help exact and prefix matches but do not provide relevance ranking or typo tolerance.
- B: A replica only offloads the same SQL queries; it does not add search capabilities.
- D: Athena runs SQL scans on S3, not relevance-ranked interactive search.

**Ref:** https://docs.aws.amazon.com/opensearch-service/latest/developerguide/what-is.html

---

### Q17
**Answer:** A

**Why A:** CloudWatch Logs subscription filters stream log events in near real time to Firehose (which supports cross-account delivery through a destination), and Firehose delivers them into OpenSearch Service, where engineers search by keyword and build dashboards in OpenSearch Dashboards, with no custom code.

**Why not the others:**
- B: Daily exports are not near real time, and Athena is not a keyword-search tool with dashboards.
- C: Logs Insights is per account and does not provide one central search across 40 accounts.
- D: Redshift is not a log search engine, and JDBC inserts from Lambda are custom code that scales poorly.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/SubscriptionFilters.html

---

### Q18
**Answer:** D

**Why D:** OpenSearch Serverless collections scale compute automatically and require no instance types, shard planning or cluster sizing, which minimizes operations for light and unpredictable use.

**Why not the others:**
- A: A provisioned domain requires choosing instances, node counts and shards.
- B: Self-managing OpenSearch on Spot Instances is the most operational work and risks interruptions.
- C: Kendra is an intelligent enterprise search service with a much higher price point and is not in SAA-C03 scope; the requirement is general full-text search with minimal operations.

**Ref:** https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-overview.html

---

### Q19
**Answer:** B

**Why B:** UltraWarm stores read-only indexes on S3-backed nodes at a much lower cost than hot storage, and cold storage is cheaper still while keeping data attachable for search. Index State Management automates moving indexes as they age.

**Why not the others:**
- A: More hot nodes increase cost, the opposite of the goal.
- C: Deleting and restoring snapshots makes the logs unsearchable until restored, failing compliance.
- D: DynamoDB is not a log search engine, and TTL deletes data rather than retaining it.

**Ref:** https://docs.aws.amazon.com/opensearch-service/latest/developerguide/ultrawarm.html

---

### Q20
**Answer:** C

**Why C:** EMR provisions and configures managed clusters running Spark, Hive and other Hadoop ecosystem frameworks, so existing jobs can move with minimal change.

**Why not the others:**
- A: DataBrew is a visual data preparation tool, not a Spark/Hive platform.
- B: Athena runs SQL on S3 but cannot run arbitrary Spark jobs.
- D: Redshift is a data warehouse, not a Hadoop platform.

**Ref:** https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-what-is-emr.html

---

### Q21
**Answer:** A

**Why A:** Task nodes add processing capacity without storing HDFS data, so Spot interruptions do not lose data, and Spot pricing is far cheaper than On-Demand for the temporary peak.

**Why not the others:**
- B: Core nodes store HDFS blocks; if Spot reclaims them, data can be lost and jobs can fail.
- C: The primary node coordinates the cluster; a larger primary does not add processing capacity.
- D: Reserving capacity for a few hours a day wastes money for the rest of the day.

**Ref:** https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-instances-guidelines.html

---

### Q22
**Answer:** D

**Why D:** A transient cluster starts for the job, reads and writes S3 through EMRFS, and terminates when finished, so the company pays for about 3 hours instead of 24. The Spark code does not change.

**Why not the others:**
- A: Reservations discount the 21 idle hours instead of eliminating them.
- B: Moving to Redshift means rewriting Spark jobs as SQL.
- C: The primary and remaining core node still run 24/7, and shrinking HDFS clusters each day is operationally risky.

**Ref:** https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-longrunning-transient.html

---

### Q23
**Answer:** C, E

**Why C, E:** Core nodes run tasks and store data in HDFS. Task nodes are optional, run tasks only and store no HDFS data, which makes them well suited to Spot Instances.

**Why not the others:**
- A: Task nodes do not store HDFS data, and they are the usual choice for Spot.
- B: The primary node manages the cluster; it does not do the bulk of processing.
- D: Task nodes are optional.

**Ref:** https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-master-core-task-nodes.html

---

### Q24
**Answer:** B

**Why B:** Amazon Quick (formerly QuickSight) is a serverless BI service with interactive dashboards, connectors for Redshift and Athena, embedded analytics for portals, and per-user/per-session pricing.

**Why not the others:**
- A: OpenSearch Dashboards visualizes OpenSearch data, not Redshift or Athena.
- C: Managed Grafana is aimed at operational metrics and observability, not business BI with embedding at this scale.
- D: EMR Studio is a notebook IDE for data engineers.

**Ref:** https://docs.aws.amazon.com/quick/latest/userguide/what-is.html

---

### Q25
**Answer:** C

**Why C:** Row-level security in Quick Sight (Enterprise edition) filters dataset rows per user or group using a permissions dataset, so one dashboard shows each manager only their region and shows executives everything.

**Why not the others:**
- A: Separate datasets and dashboards per region multiply maintenance.
- B: IAM policies cannot filter individual rows inside a dataset.
- D: LF-Tags govern data lake permissions for analytics engines, not Quick Sight dashboard rows.

**Ref:** https://docs.aws.amazon.com/quick/latest/userguide/restrict-access-to-a-data-set-using-row-level-security.html

---

### Q26
**Answer:** A

**Why A:** A dashboard is a read-only published snapshot of an analysis that keeps its filters, parameters and controls. Publishing it and sharing with a Quick group gives the executives view access without edit rights.

**Why not the others:**
- B: Sharing the analysis as co-owner gives edit rights.
- C: PDF exports are static and lose interactivity.
- D: Quick users are not IAM users, and UpdateAnalysis grants editing.

**Ref:** https://docs.aws.amazon.com/quick/latest/userguide/sharing-a-dashboard.html

---

### Q27
**Answer:** D

**Why D:** SPICE is Quick's in-memory engine. Importing the data once and refreshing daily makes dashboards fast and stops each view from triggering a new Athena scan.

**Why not the others:**
- A: A 1-minute reuse window barely helps for data that changes daily and views spread over the day.
- B: Moving the data to RDS adds a database to manage and does not remove repeated queries.
- C: A higher data limit allows more scanning; it does not speed anything up or cut cost.

**Ref:** https://docs.aws.amazon.com/quick/latest/userguide/spice.html

---

### Q28
**Answer:** C

**Why C:** A Glue crawler scans the data, infers the schema and partitions, and creates or updates tables in the Glue Data Catalog, which Athena uses directly.

**Why not the others:**
- A: S3 Inventory lists objects; it does not infer schemas or create tables.
- B: Macie finds sensitive data; it does not register tables.
- D: Manual CREATE TABLE statements are not automatic.

**Ref:** https://docs.aws.amazon.com/glue/latest/dg/add-crawler.html

---

### Q29
**Answer:** B

**Why B:** An S3 event notification (or an EventBridge rule on Object Created) invokes Lambda, which starts a Glue job for the new file. Glue converts the CSV to Parquet and writes it to the curated bucket. Every component is serverless.

**Why not the others:**
- A: A continuously running EMR cluster is not serverless and costs money while idle.
- C: Nightly batch conversion does not meet "shortly after it arrives".
- D: S3 Object Lambda transforms data at read time; it does not produce stored Parquet files.

**Ref:** https://docs.aws.amazon.com/glue/latest/dg/starting-workflow-eventbridge.html

---

### Q30
**Answer:** A

**Why A:** Glue job bookmarks persist state about what has already been processed, so each run processes only new data, cutting time and cost and avoiding duplicates.

**Why not the others:**
- B: Crawlers update the catalog schema; they do not track processed files.
- C: More DPUs make the job faster but it still reprocesses everything and still creates duplicates.
- D: Versioning keeps object versions; it does not tell Glue what is new.

**Ref:** https://docs.aws.amazon.com/glue/latest/dg/monitor-continuations.html

---

### Q31
**Answer:** D

**Why D:** Glue DataBrew is a visual data preparation tool with more than 250 pre-built transformations for cleaning and normalizing data, designed for analysts who do not write code.

**Why not the others:**
- A: Custom PySpark scripts require programming.
- B: EMR Notebooks are for writing code against Spark clusters.
- C: CTAS requires writing SQL and is not a visual cleansing tool.

**Ref:** https://docs.aws.amazon.com/databrew/latest/dg/what-is.html

---

### Q32
**Answer:** B

**Why B:** Lake Formation centralizes data lake permissions and enforces column-level and row-level (data filters) access for integrated engines including Athena, EMR and Redshift Spectrum, so rules are defined once.

**Why not the others:**
- A: Bucket policies work at object/prefix level and cannot hide columns or rows within a file.
- C: Copies per team multiply storage and create governance drift.
- D: Excluding columns from the catalog hides them from everyone, including HR.

**Ref:** https://docs.aws.amazon.com/lake-formation/latest/dg/data-filtering.html

---

### Q33
**Answer:** C

**Why C:** Lake Formation can grant table and column permissions to another AWS account (using AWS RAM under the hood). The consumer account queries the shared tables with Athena, the data stays in place, and access is limited to the granted columns.

**Why not the others:**
- A: Replication copies the data, which the company wants to avoid, and does not restrict columns.
- B: Public buckets are a severe security risk.
- D: Sharing credentials violates security best practices.

**Ref:** https://docs.aws.amazon.com/lake-formation/latest/dg/cross-account-permissions.html

---

### Q34
**Answer:** A

**Why A:** Lake Formation blueprints generate Glue workflows that ingest data from relational databases (through JDBC) and logs into the S3 data lake, either as a one-time load or incrementally.

**Why not the others:**
- B: Kinesis producers on database servers would need custom code and are designed for streams.
- C: Quick is for BI, not data lake ingestion.
- D: Athena CTAS creates tables from query results; it cannot pull data from RDS or on-premises databases without federated connectors and is not a repeatable ingestion workflow.

**Ref:** https://docs.aws.amazon.com/lake-formation/latest/dg/workflows-about.html

---

### Q35
**Answer:** D

**Why D:** Managed Service for Apache Flink runs existing Flink applications (Java, Scala, Python, SQL) on managed, auto scaling infrastructure, reading directly from Kinesis Data Streams for real-time windowed analytics.

**Why not the others:**
- A: DataBrew is batch data preparation, not stream processing.
- B: EMR can run Flink, but a long-running cluster is servers to manage.
- C: Athena runs SQL on data at rest, not real-time windows over a stream.

**Ref:** https://docs.aws.amazon.com/managed-flink/latest/java/what-is.html

---

### Q36
**Answer:** C

**Why C:** Managed Service for Apache Flink cannot use Amazon Data Firehose as a source. Ingesting into Kinesis Data Streams or MSK provides a stream Flink can read from; Firehose can still be used downstream as a sink.

**Why not the others:**
- A: Athena does not do real-time stream analytics.
- B: Dynamic partitioning controls S3 prefixes; it does not make Firehose readable by Flink.
- D: Buffering changes delivery batching, not whether Flink can consume from Firehose.

**Ref:** https://docs.aws.amazon.com/managed-flink/latest/java/how-sources.html

---

### Q37
**Answer:** B

**Why B:** Amazon MSK runs open-source Apache Kafka, so existing producers, consumers and Kafka Connect connectors work without code changes.

**Why not the others:**
- A: Kinesis Data Streams uses its own API; clients would have to be rewritten.
- C: SQS is a message queue with a different API and semantics.
- D: Amazon MQ supports ActiveMQ and RabbitMQ protocols, not Kafka.

**Ref:** https://docs.aws.amazon.com/msk/latest/developerguide/what-is-msk.html

---

### Q38
**Answer:** A

**Why A:** MSK Serverless runs Kafka without broker or storage sizing; it scales automatically and bills for throughput and storage used, while keeping Kafka APIs.

**Why not the others:**
- B: Provisioned Standard brokers require sizing and paying for peak capacity.
- C: Self-managed Kafka on EC2 is the most operational effort.
- D: Kinesis is not Kafka-compatible, and 100 provisioned shards is capacity planning.

**Ref:** https://docs.aws.amazon.com/msk/latest/developerguide/serverless.html

---

### Q39
**Answer:** D

**Why D:** A Kinesis record has a hard maximum size: 1 MiB by default, configurable up to 10 MiB since October 2025. A 40-60 MB payload exceeds both values, so the standard "claim check" pattern applies: write the payload to S3 and put a small record with the object key into the stream. Consumers keep the same ordering and fetch the object from S3.

**Why not the others:**
- A: Capacity mode changes throughput scaling, not the maximum record size.
- B: Even the raised maximum (10 MiB) is far below 40-60 MB.
- C: SQS messages are also small (256 KB historically, 1 MiB now), and splitting the flow across two services breaks ordering with the other events.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/large-records.html

---

### Q40
**Answer:** B

**Why B:** Lambda supports Amazon MSK as an event source. The event source mapping polls the topic, scales consumers with partitions, and invokes the function with batches of records, with no consumer instances to run.

**Why not the others:**
- A: Firehose can read from MSK, but it is a delivery service to destinations, not a way to run arbitrary processing per message.
- C: SQS cannot subscribe to Kafka topics.
- D: Polling every minute is custom code and adds latency.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html

---

### Q41
**Answer:** A

**Why A:** IoT Core ingests device data, Kinesis Data Streams collects it in real time, Firehose transforms records with Lambda and delivers them durably to S3, and Athena runs serverless SQL with results stored in S3. Every component is serverless and managed.

**Why not the others:**
- B: Kafka on EC2, EMR and RDS all involve servers to manage.
- C: EC2 workers and a provisioned Redshift cluster are not serverless.
- D: AWS Data Pipeline is in maintenance mode, and nightly export plus EMR is batch with clusters to manage.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/what-is-this-service.html

---

### Q42
**Answer:** C

**Why C:** Firehose record format conversion converts JSON to Parquet or ORC before writing to S3, using a schema from a Glue Data Catalog table. No code is required.

**Why not the others:**
- A: An EMR step is extra infrastructure and code.
- B: A Lambda function that writes Parquet is custom code, which the requirement excludes.
- D: The buffer interval affects file size, not format.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/record-format-conversion.html

---

### Q43
**Answer:** A, D

**Why A, D:** Lake Formation provides fine-grained permissions down to column, row and cell level, and LF-Tags let administrators grant access by tag so permissions scale across many databases and tables.

**Why not the others:**
- B: Managed Kafka is Amazon MSK.
- C: Storage class transitions are S3 Lifecycle features.
- E: The in-memory BI engine is SPICE in Amazon Quick.

**Ref:** https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html

---

### Q44
**Answer:** B, E

**Why B, E:** Firehose reads from the Kinesis data stream and delivers to OpenSearch for keyword search within about a minute, while backing up all records to S3. S3 lifecycle rules move the backup to cheaper storage classes for 7 years, and Athena queries it with SQL when auditors need it.

**Why not the others:**
- A: Keeping 7 years on hot nodes is very expensive.
- C: A provisioned Redshift cluster for rarely queried archive data costs far more than S3 plus Athena.
- D: ElastiCache is an in-memory cache, not long-term archival storage.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/create-destination.html

---

### Q45
**Answer:** D

**Why D:** Concurrency scaling automatically adds transient cluster capacity when queries queue, then removes it. Clusters earn free concurrency scaling credits daily, and you pay per second beyond them, so it is much cheaper than permanent capacity for a monthly peak.

**Why not the others:**
- A: Doubling the cluster permanently pays for capacity that is idle most of the month.
- B: A second cluster doubles cost and adds manual work.
- C: Multi-AZ is for availability, not concurrency.

**Ref:** https://docs.aws.amazon.com/redshift/latest/dg/concurrency-scaling.html

---

### Q46
**Answer:** C

**Why C:** Redshift data sharing gives other Redshift clusters or Serverless workgroups, including in other accounts, live read access to data without copying or moving it.

**Why not the others:**
- A: UNLOAD/COPY copies the data and is up to an hour stale.
- B: Shared snapshots must be restored into a new warehouse and are point-in-time copies.
- D: DMS copies data and adds infrastructure.

**Ref:** https://docs.aws.amazon.com/redshift/latest/dg/datashare-overview.html

---

### Q47
**Answer:** A

**Why A:** Glue streaming ETL jobs run Apache Spark Structured Streaming serverlessly, read from MSK or Kinesis, and write to S3 in Parquet, so existing Spark logic can run continuously without clusters.

**Why not the others:**
- B: Athena runs SQL on data at rest and does not consume Kafka topics continuously.
- C: SPICE is a BI cache, not a stream processor.
- D: EMR on EC2 can run Spark Streaming but requires managing a cluster.

**Ref:** https://docs.aws.amazon.com/glue/latest/dg/add-job-streaming.html

---

### Q48
**Answer:** B

**Why B:** Athena writes query results and metadata to an S3 query result location that you configure (or that is managed for the workgroup).

**Why not the others:**
- A: Athena queries data in place in S3; there is no loading step.
- C: Athena SQL is billed per data scanned (or by provisioned DPUs), not per cluster node.
- D: Athena supports CSV, JSON, Parquet, ORC, Avro and open table formats.

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/querying.html

---

### Q49
**Answer:** D

**Why D:** For ten queries a quarter on Parquet data already in S3, Athena costs only the data scanned per query, with no infrastructure running between queries.

**Why not the others:**
- A: A provisioned Redshift cluster would bill continuously for rare queries.
- B: A long-running EMR cluster bills continuously.
- C: RDS needs data import, an instance running all the time, and is not built for large scans.

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/what-is.html

---

### Q50
**Answer:** B, C, F

**Why B, C, F:** Firehose ingests the events and converts them to Parquet on the way to S3, using the schema in a Glue Data Catalog table. Athena reads the same catalog for ad hoc SQL, and Amazon Quick builds dashboards on top. All are serverless.

**Why not the others:**
- A: Self-managed Kafka on EC2 is not serverless.
- D: A 24/7 EMR cluster is not serverless and is unnecessary when Firehose can convert formats.
- E: A provisioned Redshift cluster is not serverless and is costly for ad hoc use.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/record-format-conversion.html

---

### Q51
**Answer:** B

**Why B:** Firehose can use a Kinesis data stream as its source and OpenSearch Service as its destination. It batches, retries, and backs up failed records to S3, with no consumer code.

**Why not the others:**
- A: A KCL application on EC2 is custom consumer code and servers to manage.
- C: DynamoDB Streams is a DynamoDB feature, not something enabled on Kinesis.
- D: Reading from OpenSearch is the wrong direction; Flink would also require building an application.

**Ref:** https://docs.aws.amazon.com/firehose/latest/dev/writing-with-kinesis-streams.html

---

### Q52
**Answer:** C

**Why C:** Glue ETL is serverless: you define jobs (visually in Glue Studio or with scripts) and Glue provisions and scales Spark capacity per run, with no clusters to manage.

**Why not the others:**
- A: EMR on EC2 means choosing, launching and managing clusters.
- B: Redshift requires loading the data and running a warehouse for simple file transformations.
- D: Kinesis Data Streams is for streaming ingestion, not batch file joins.

**Ref:** https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html

---

### Q53
**Answer:** A

**Why A:** Partition projection lets Athena calculate partition values from configured ranges and patterns instead of fetching metadata from the Data Catalog, which speeds up planning for highly partitioned tables and removes the need to add partitions manually.

**Why not the others:**
- B: Removing partitions makes queries scan far more data.
- C: Crawling every minute is costly and still leaves large metadata lookups.
- D: Athena cannot query objects in Glacier Flexible Retrieval without restoring them first.

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/partition-projection.html

---

### Q54
**Answer:** D

**Why D:** Apache Iceberg tables in Athena support ACID transactions, row-level UPDATE, DELETE and MERGE, and time travel queries, while staying serverless SQL on S3.

**Why not the others:**
- A: Rewriting whole CSV files is slow, error-prone and gives no ACID guarantees or time travel.
- B: DynamoDB is not an analytics data lake and PartiQL on DynamoDB is not designed for large analytical scans.
- C: HDFS-only storage ties data to a cluster and is not serverless SQL.

**Ref:** https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg.html

---

### Q55
**Answer:** B

**Why B:** Redshift can restore a single table from a snapshot into the existing cluster (as a new table name), avoiding a full cluster restore.

**Why not the others:**
- A: Restoring a whole cluster is slower and forces an application switch for one table.
- C: Spectrum queries external data in S3; it cannot read Redshift snapshots.
- D: Multi-AZ does not provide a point-in-time copy from before the drop; the drop is applied everywhere.

**Ref:** https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshot-restore-table-from-snapshot.html

---

### Q56
**Answer:** A, D

**Why A, D:** Kinesis Data Streams scales with shard splits and merges (or on-demand mode). MSK topics scale by adding partitions. MSK supports standard Kafka client APIs and runs brokers in the customer's VPC.

**Why not the others:**
- B: Kafka partitions can only be added, not removed.
- C: Kinesis uses the AWS Kinesis API, not the Kafka protocol.
- E: Both support encryption at rest with AWS KMS.

**Ref:** https://docs.aws.amazon.com/msk/latest/developerguide/what-is-msk.html

---

### Q57
**Answer:** C

**Why C:** A Quick VPC connection creates network interfaces in the VPC so Quick Sight can reach private data sources such as RDS over private networking without exposing them publicly.

**Why not the others:**
- A: A public endpoint violates the security requirement.
- B: Hourly exports add pipelines and stale data.
- D: Describing instances does not provide network connectivity or database credentials.

**Ref:** https://docs.aws.amazon.com/quick/latest/userguide/working-with-aws-vpc.html

---

### Q58
**Answer:** A

**Why A:** The Glue Data Catalog is a managed, Hive-compatible metastore that both EMR and Athena (and Redshift Spectrum) can use, so all tools share one set of table definitions.

**Why not the others:**
- B: A metastore used only by EMR keeps Athena separate.
- C: Object tags cannot describe table schemas for query engines.
- D: Custom schema tables in DynamoDB are not understood by EMR or Athena.

**Ref:** https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-spark-glue.html

---

### Q59
**Answer:** D

**Why D:** For a steady, always-on warehouse with a stable size, reserved nodes give a large discount compared with On-Demand pricing over a 1- or 3-year term.

**Why not the others:**
- A: Serverless is best for variable workloads; at constant high utilization it is usually more expensive.
- B: Pausing is not possible when the cluster is used 24 hours a day.
- C: Moving heavy, constant BI workloads to Athena can raise costs and lose performance features.

**Ref:** https://docs.aws.amazon.com/redshift/latest/mgmt/purchase-reserved-node-instance.html

---

### Q60
**Answer:** B

**Why B:** OpenSearch Dashboards supports SAML authentication with an identity provider and Amazon Cognito authentication (which can federate to corporate identities), so engineers sign in with existing credentials.

**Why not the others:**
- A: IAM access keys are not a login method for Dashboards and should not be distributed this way.
- C: A public domain increases exposure and does not provide user identity.
- D: Presigned URLs grant access to S3 objects, not to Dashboards.

**Ref:** https://docs.aws.amazon.com/opensearch-service/latest/developerguide/saml.html

---

### Q61
**Answer:** C, D

**Why C, D:** Distributing both tables on customer_id co-locates matching rows on the same slices, so joins need little redistribution across nodes. A sort key on event_time lets Redshift use zone maps to skip blocks outside the filter range.

**Why not the others:**
- A: Multi-AZ improves availability, not query performance.
- B: Snapshot frequency has no effect on query speed.
- E: External tables in S3 are generally slower than local tables for hot, frequently queried data.

**Ref:** https://docs.aws.amazon.com/redshift/latest/dg/c_designing-tables-best-practices.html

---

### Q62
**Answer:** A, E

**Why A, E:** IAM access control authenticates and authorizes clients with IAM credentials, so the company manages no passwords or certificates. TLS encryption in transit protects client-broker traffic (IAM access control also requires TLS).

**Why not the others:**
- B: SASL/SCRAM relies on usernames and passwords stored in Secrets Manager, which the company would manage.
- C: Mutual TLS requires issuing and managing client certificates.
- D: PLAINTEXT sends data unencrypted.

**Ref:** https://docs.aws.amazon.com/msk/latest/developerguide/iam-access-control.html

---
