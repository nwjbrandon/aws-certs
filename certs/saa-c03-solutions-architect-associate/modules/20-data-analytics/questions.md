# Questions: Data & Analytics

SAA-C03 · Module 20 · 62 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 3.5 · **Difficulty:** easy

A security team stores web server access logs as CSV files in Amazon S3. A few times a month, an analyst needs to run SQL queries to investigate incidents. The team does not want to provision or manage any infrastructure and wants to pay only when queries run. Which service should the team use?

- A. Amazon Redshift provisioned cluster
- B. Amazon Athena
- C. Amazon EMR with Apache Hive
- D. Amazon RDS for PostgreSQL with the aws_s3 extension

---

### Q2
**Task:** 4.3 · **Difficulty:** medium

A company queries 20 TB of JSON clickstream data in Amazon S3 with Amazon Athena. Almost every query filters on event date and selects 4 of the 60 fields, yet each query scans the full dataset and the monthly Athena bill is high. Which combination of changes will MOST reduce cost? (Choose two.)

- A. Move the data to the S3 Standard-Infrequent Access storage class
- B. Convert the data to Apache Parquet with AWS Glue
- C. Enable S3 Transfer Acceleration on the bucket
- D. Partition the data in S3 by event date (for example, year/month/day prefixes)
- E. Increase the number of concurrent Athena queries

---

### Q3
**Task:** 4.3 · **Difficulty:** medium

A fleet of devices writes small JSON files of about 2 KB each into Amazon S3, producing millions of objects per day. Athena queries on this data are slow even though the total volume is only a few gigabytes. What will MOST improve query performance?

- A. Periodically compact the small files into larger files (for example, over 128 MB) in a columnar format
- B. Enable S3 Versioning on the bucket
- C. Store the data in S3 One Zone-Infrequent Access
- D. Increase the Athena query timeout in the workgroup

---

### Q4
**Task:** 3.5 · **Difficulty:** medium

A retailer wants a single SQL query that joins order history in Amazon S3 with current inventory in Amazon DynamoDB and store data in an on-premises MySQL database reachable over AWS Direct Connect. The company does not want to copy the data into another store first. Which solution meets these requirements?

- A. Use AWS Glue to load all three sources into Amazon Redshift every night
- B. Use Amazon Redshift Spectrum with external tables for DynamoDB and MySQL
- C. Use Amazon Athena Federated Query with data source connectors for DynamoDB and MySQL
- D. Use Amazon EMR with Apache Spark to export DynamoDB and MySQL to S3, then query with Athena

---

### Q5
**Task:** 4.3 · **Difficulty:** medium

Several analytics teams share Amazon Athena in one account. Last month a single poorly written query scanned 400 TB of data. Finance wants to cap how much data each team's queries can scan and track costs per team. What should a solutions architect do?

- A. Create a separate S3 bucket per team with a bucket policy limiting GetObject calls
- B. Create an Athena workgroup per team with per-query and per-workgroup data usage limits
- C. Use AWS Budgets to stop Athena when the monthly budget is exceeded
- D. Use Service Quotas to lower the Athena DML query concurrency for each team

---

### Q6
**Task:** 3.5 · **Difficulty:** easy

A company wants to consolidate 300 TB of sales, marketing and supply chain data into a central repository where business analysts can run complex SQL joins and aggregations with consistently fast performance and connect BI tools. Which AWS service is designed for this workload?

- A. Amazon Redshift
- B. Amazon DynamoDB
- C. Amazon Aurora PostgreSQL
- D. Amazon ElastiCache

---

### Q7
**Task:** 3.5 · **Difficulty:** medium

A company has an Amazon Redshift cluster holding the most recent 12 months of sales data. Three years of older sales data is stored as Parquet in Amazon S3. Analysts occasionally need to run queries that join the recent and historical data. The company does not want to load the historical data into the cluster. Which solution meets these requirements?

- A. Use Amazon Athena to query the Redshift tables
- B. Run a nightly COPY command to load the historical data into Redshift
- C. Use Amazon EMR to merge both datasets into a single file
- D. Use Amazon Redshift Spectrum with external tables over the S3 data

---

### Q8
**Task:** 3.5 · **Difficulty:** medium

A company's Amazon Redshift provisioned cluster in us-east-1 is encrypted with AWS KMS. The company needs to be able to restore the data warehouse in us-west-2 if us-east-1 becomes unavailable, with an RPO of a few hours. Which solution meets these requirements with the LEAST effort?

- A. Use AWS DMS to replicate the cluster to a second cluster in us-west-2
- B. Run UNLOAD to S3 every hour and enable S3 Cross-Region Replication
- C. Enable cross-Region snapshot copy to us-west-2 and create a snapshot copy grant for a KMS key in us-west-2
- D. Enable Multi-AZ on the cluster

---

### Q9
**Task:** 3.5 · **Difficulty:** medium

Every night, an ETL process writes 500 GB of gzip-compressed CSV files to Amazon S3. The data must be loaded into an Amazon Redshift table as quickly as possible. Which approach is the MOST efficient?

- A. Split the data into multiple files and use a single COPY command that loads them in parallel
- B. Use a Lambda function to run INSERT statements for each row
- C. Use Amazon Data Firehose to read the files from S3 and deliver them to Redshift
- D. Use AWS DMS with S3 as the source and Redshift as the target

---

### Q10
**Task:** 3.5 · **Difficulty:** medium

A company's security policy requires that all traffic between its Amazon Redshift cluster and Amazon S3 during COPY and UNLOAD operations flows through its VPC, so it can be controlled with VPC endpoint policies and monitored with VPC Flow Logs. Which Redshift feature should be enabled?

- A. Redshift Spectrum
- B. Enhanced VPC Routing
- C. Concurrency scaling
- D. Redshift data sharing

---

### Q11
**Task:** 4.3 · **Difficulty:** medium

A marketing team runs data warehouse queries a few hours a week at unpredictable times, with occasional heavy bursts during campaign reviews. The team does not want to choose node types or manage clusters and wants to avoid paying for idle compute. Which option is MOST cost-effective?

- A. Amazon Redshift provisioned RA3 cluster with reserved nodes
- B. Amazon Redshift provisioned cluster that is paused and resumed by a script
- C. Amazon EMR long-running cluster with Presto
- D. Amazon Redshift Serverless

---

### Q12
**Task:** 3.5 · **Difficulty:** hard

An e-commerce company runs its order system on Aurora MySQL. Analysts want to run reports in Amazon Redshift on order data that is no more than a few seconds old. The company does not want to build or maintain ETL pipelines, and the reporting must not add load from custom extraction queries to the Aurora cluster. Which solution meets these requirements?

- A. Schedule an AWS Glue job every 5 minutes to copy new rows from Aurora to Redshift
- B. Use AWS DMS with change data capture to S3 and then COPY into Redshift
- C. Configure an Aurora zero-ETL integration with Amazon Redshift
- D. Use Redshift federated queries against the Aurora writer endpoint for every report

---

### Q13
**Task:** 3.5 · **Difficulty:** hard

A gaming company streams player events into Amazon Kinesis Data Streams. Analysts need the events available in Amazon Redshift tables within seconds of arrival for live dashboards. The company wants to avoid staging the data in Amazon S3 and avoid managing intermediate services. Which solution meets these requirements?

- A. Use Amazon Redshift streaming ingestion with a materialized view on the Kinesis data stream
- B. Use Amazon Data Firehose to deliver the stream to Redshift
- C. Use a Lambda consumer that writes each record with an INSERT statement
- D. Use Amazon Managed Service for Apache Flink to write Parquet files to S3 and query them with Spectrum

---

### Q14
**Task:** 3.5 · **Difficulty:** medium

A company runs a business-critical Amazon Redshift RA3 provisioned cluster. It must continue serving queries if an Availability Zone fails, without waiting to restore from a snapshot. Which solution meets this requirement?

- A. Enable automated snapshots every hour
- B. Enable a Multi-AZ deployment for the cluster
- C. Add more compute nodes to the cluster
- D. Enable concurrency scaling

---

### Q15
**Task:** 3.5 · **Difficulty:** easy

In an Amazon Redshift provisioned cluster, what is the role of the leader node?

- A. It stores all table data and runs every query step itself
- B. It replicates data to a standby cluster in another Region
- C. It caches query results for Amazon Athena
- D. It receives client queries, builds execution plans, coordinates compute nodes and aggregates results

---

### Q16
**Task:** 3.5 · **Difficulty:** medium

An online bookstore keeps its catalog in Amazon RDS for PostgreSQL. Customers want a search box that finds books by any word in the title, author or description, tolerates typos and partial words, and ranks results by relevance. Which solution meets these requirements?

- A. Add B-tree indexes on the title, author and description columns
- B. Add an RDS read replica dedicated to search queries
- C. Index the catalog in Amazon OpenSearch Service and serve search requests from it
- D. Export the catalog to S3 and query it with Amazon Athena

---

### Q17
**Task:** 3.5 · **Difficulty:** medium

A company runs applications in 40 AWS accounts that write logs to Amazon CloudWatch Logs. The security team wants to search and visualize all logs centrally in near real time with keyword searches and dashboards, while minimizing custom code. Which solution meets these requirements?

- A. Create CloudWatch Logs subscription filters that send logs to Amazon Data Firehose, which delivers them to an Amazon OpenSearch Service domain with OpenSearch Dashboards
- B. Export CloudWatch Logs to S3 once a day and query them with Athena
- C. Use CloudWatch Logs Insights in each account separately
- D. Stream the logs to Amazon Redshift using JDBC inserts from Lambda

---

### Q18
**Task:** 4.3 · **Difficulty:** medium

A SaaS company needs full-text search for an internal knowledge base. Usage is light and unpredictable, and the team does not want to choose instance types, manage shards or size clusters. Which option meets these requirements with the LEAST operational overhead?

- A. A three-node Amazon OpenSearch Service domain with dedicated master nodes
- B. A self-managed OpenSearch cluster on EC2 Spot Instances
- C. Amazon Kendra Enterprise Edition
- D. An Amazon OpenSearch Serverless search collection

---

### Q19
**Task:** 4.3 · **Difficulty:** medium

An Amazon OpenSearch Service domain stores application logs. Logs from the last 7 days are searched constantly, but compliance requires 12 months of logs to remain searchable, and storage costs on the hot data nodes are growing rapidly. What is the MOST cost-effective solution?

- A. Add more hot data nodes with larger EBS volumes
- B. Move indexes older than 7 days to UltraWarm and then to cold storage using Index State Management
- C. Delete indexes older than 7 days and restore from manual snapshots on request
- D. Move the logs to Amazon DynamoDB with TTL

---

### Q20
**Task:** 3.5 · **Difficulty:** easy

A research institute runs Apache Spark and Apache Hive jobs on an on-premises Hadoop cluster to process 200 TB of genomics data. It wants AWS to handle provisioning and configuring the cluster while keeping the same frameworks. Which service should it use?

- A. AWS Glue DataBrew
- B. Amazon Athena
- C. Amazon EMR
- D. Amazon Redshift

---

### Q21
**Task:** 4.3 · **Difficulty:** medium

A data engineering team runs a long-lived Amazon EMR cluster with On-Demand primary and core nodes. Processing demand doubles for a few hours every afternoon. The team wants to add processing capacity for those hours at the lowest cost without risking HDFS data. What should it do?

- A. Add task nodes that use Spot Instances during the afternoon peak
- B. Add core nodes that use Spot Instances during the afternoon peak
- C. Replace the primary node with a larger On-Demand instance
- D. Buy Reserved Instances for twice the current number of core nodes

---

### Q22
**Task:** 4.3 · **Difficulty:** hard

An EMR cluster runs 24/7, but its only job is a 3-hour nightly Spark batch that reads input from Amazon S3 and writes results back to S3. Intermediate data is stored in HDFS only during the job. The company wants to cut costs significantly without changing the Spark code. What should a solutions architect recommend?

- A. Convert all nodes to Reserved Instances for 3 years
- B. Move the job to an Amazon Redshift provisioned cluster
- C. Keep the cluster running but scale core nodes to one outside the job window
- D. Launch a transient EMR cluster for each nightly run that terminates after the job completes

---

### Q23
**Task:** 3.5 · **Difficulty:** medium

Which statements about Amazon EMR node types are correct? (Choose two.)

- A. Task nodes store HDFS data and must run on On-Demand Instances.
- B. The primary node runs all data processing tasks so that core nodes can stay idle.
- C. Core nodes run tasks and store data in HDFS on the cluster.
- D. A cluster must always have at least one task node.
- E. Task nodes only run tasks, do not store HDFS data, and are well suited to Spot Instances.

---

### Q24
**Task:** 3.5 · **Difficulty:** easy

A company wants to give 2,000 business users interactive dashboards built on data from Amazon Redshift and Amazon Athena, and embed some dashboards into its customer portal. It wants a serverless BI service with no servers to manage. Which service should it choose?

- A. Amazon OpenSearch Dashboards
- B. Amazon Quick (Quick Sight)
- C. Amazon Managed Grafana
- D. Amazon EMR Studio

---

### Q25
**Task:** 3.5 · **Difficulty:** medium

A company publishes a sales dashboard in Amazon Quick Sight. Each regional manager must see only the rows for their own region, while executives see all regions, using a single dashboard. What should a solutions architect configure?

- A. A separate dataset and dashboard for each region
- B. IAM policies that deny access to rows in Amazon S3
- C. Row-level security on the dataset using a permissions dataset that maps users or groups to regions
- D. Lake Formation LF-Tags on the dashboard

---

### Q26
**Task:** 3.5 · **Difficulty:** medium

An analyst built an analysis in Amazon Quick Sight with filters, parameters and controls. Two hundred executives need read-only access to it with the same configuration, but must not be able to edit the analysis. What should the analyst do?

- A. Publish the analysis as a dashboard and share the dashboard with a Quick group that contains the executives
- B. Share the analysis with each executive as a co-owner
- C. Export the analysis to PDF and email it weekly
- D. Create IAM users for the executives and grant them quicksight:UpdateAnalysis

---

### Q27
**Task:** 3.5 · **Difficulty:** medium

A Quick Sight dashboard queries Amazon Athena directly. It is opened hundreds of times a day, loads slowly, and each view triggers new Athena scans. The underlying data changes once a day. How can the company improve performance and reduce Athena cost?

- A. Enable Athena query result reuse for 1 minute
- B. Move the data to Amazon RDS and point the dashboard at it
- C. Increase the Athena workgroup's data usage limit
- D. Import the dataset into SPICE and schedule a daily refresh

---

### Q28
**Task:** 3.5 · **Difficulty:** easy

New datasets in several formats land in Amazon S3 every week. A data team wants their schemas detected automatically and registered as tables so analysts can query them in Amazon Athena right away. Which solution meets these requirements?

- A. Create Amazon S3 Inventory reports for each bucket
- B. Use Amazon Macie to classify the objects
- C. Run an AWS Glue crawler that populates the AWS Glue Data Catalog
- D. Use Amazon EMR to run a Hive CREATE TABLE statement manually for each dataset

---

### Q29
**Task:** 3.5 · **Difficulty:** medium

A partner uploads CSV files to an S3 bucket throughout the day. Each file must be converted to Apache Parquet and written to a curated bucket shortly after it arrives, using serverless services only. Which solution meets these requirements?

- A. Run an Amazon EMR cluster continuously that polls the bucket every minute
- B. Use an S3 event notification (directly or through EventBridge) to invoke a Lambda function that starts an AWS Glue ETL job for the new file
- C. Use S3 Batch Operations to convert the files nightly
- D. Use S3 Object Lambda to convert the files when they are read

---

### Q30
**Task:** 3.5 · **Difficulty:** medium

An AWS Glue ETL job runs every night against a growing S3 prefix. It reprocesses every file each time, so run time and cost grow daily, and duplicates appear in the output. What is the simplest fix?

- A. Enable job bookmarks on the Glue job
- B. Run the Glue crawler more often
- C. Increase the number of Glue DPUs
- D. Enable S3 Versioning on the source bucket

---

### Q31
**Task:** 3.5 · **Difficulty:** medium

Business analysts with no programming experience need to clean and normalize customer data (fix date formats, remove duplicates, standardize country names) before it is analyzed. They want a visual interface with ready-made transformations. Which AWS service should they use?

- A. AWS Glue Studio with custom PySpark scripts
- B. Amazon EMR Notebooks
- C. Amazon Athena CTAS statements
- D. AWS Glue DataBrew

---

### Q32
**Task:** 3.5 · **Difficulty:** hard

A company is building a data lake on Amazon S3. Data scientists use Amazon EMR, analysts use Athena, and finance uses Redshift Spectrum. Some tables contain PII columns that only the HR group may read, and some rows must be visible only to the team that owns them. The company wants to manage these permissions centrally instead of in each tool. Which solution meets these requirements?

- A. Write S3 bucket policies that restrict access to prefixes containing PII
- B. Register the data lake with AWS Lake Formation and use column-level and row-level (data filter) permissions
- C. Create separate copies of each table without PII for every team
- D. Use AWS Glue crawlers to exclude the PII columns from the Data Catalog

---

### Q33
**Task:** 3.5 · **Difficulty:** hard

A central data platform account manages an S3 data lake governed by AWS Lake Formation. A business unit in another AWS account needs to query some of the tables with Athena, with only specific columns visible, and the company does not want to copy the data. What should a solutions architect do?

- A. Copy the tables to the other account with S3 Cross-Region Replication
- B. Make the S3 bucket public and share the object URLs
- C. Use Lake Formation cross-account sharing to grant table and column permissions to the other account
- D. Share the IAM user credentials of a data platform analyst with the business unit

---

### Q34
**Task:** 3.5 · **Difficulty:** medium

A company wants to set up a data lake within days. It needs to ingest data from an Amazon RDS for MySQL database and an on-premises SQL Server database into Amazon S3 with built-in, repeatable workflows rather than hand-written ETL. Which solution meets these requirements?

- A. Use AWS Lake Formation blueprints to create ingestion workflows
- B. Use Amazon Kinesis Data Streams producers on each database server
- C. Use Amazon Quick datasets to copy the data to S3
- D. Use Amazon Athena CTAS statements against each database

---

### Q35
**Task:** 3.5 · **Difficulty:** medium

A payments company streams card transactions into Amazon Kinesis Data Streams. It has an existing Java Apache Flink application that computes per-card spending over 5-minute sliding windows and flags anomalies in real time. The company wants to run this application on AWS without managing servers. Which service should it use?

- A. AWS Glue DataBrew
- B. Amazon EMR on EC2 with a long-running cluster
- C. Amazon Athena
- D. Amazon Managed Service for Apache Flink

---

### Q36
**Task:** 3.5 · **Difficulty:** hard

A proposed design sends IoT telemetry into Amazon Data Firehose and configures an Amazon Managed Service for Apache Flink application to read from the Firehose stream to detect anomalies in real time. What change is required for the design to work?

- A. Replace the Flink application with Amazon Athena
- B. Enable Firehose dynamic partitioning so that Flink can read from it
- C. Ingest the data into Amazon Kinesis Data Streams (or Amazon MSK) and use that as the Flink source
- D. Configure Firehose to buffer for 900 seconds so Flink receives larger batches

---

### Q37
**Task:** 3.5 · **Difficulty:** easy

A company runs Apache Kafka on premises with dozens of producers and consumers that use Kafka client libraries and Kafka Connect. It wants to move to a managed service on AWS without changing application code. Which service should it choose?

- A. Amazon Kinesis Data Streams
- B. Amazon MSK
- C. Amazon SQS
- D. Amazon MQ

---

### Q38
**Task:** 4.3 · **Difficulty:** medium

A startup uses Kafka APIs for event streaming, but its throughput is unpredictable and it has no expertise in sizing brokers or storage. It wants to pay for what it uses and avoid capacity management. Which option meets these requirements?

- A. Amazon MSK Serverless
- B. Amazon MSK Provisioned with Standard brokers sized for peak
- C. Apache Kafka on EC2 in an Auto Scaling group
- D. Amazon Kinesis Data Streams in provisioned mode with 100 shards

---

### Q39
**Task:** 3.5 · **Difficulty:** medium

An application uses the Amazon Kinesis Data Streams API. A new feature produces occasional payloads of 40-60 MB (high-resolution sensor snapshots) that must be processed by the same consumers in order with the other events. The team wants to keep using Kinesis Data Streams. What should it do?

- A. Switch the stream to on-demand capacity mode
- B. Raise the stream's maximum record size setting so the payloads fit in a single record
- C. Send the large payloads through Amazon SQS instead and merge them in the consumer
- D. Store each large payload in Amazon S3 and put a small record containing the S3 object key into the stream

---

### Q40
**Task:** 3.5 · **Difficulty:** medium

A company wants to process messages from a topic in an Amazon MSK cluster with serverless code, scaling automatically with the number of partitions, and without running consumer instances. Which solution meets these requirements?

- A. Amazon Data Firehose polling the MSK topic and invoking a Lambda transform
- B. An AWS Lambda function with an Amazon MSK event source mapping
- C. An Amazon SQS queue subscribed to the MSK topic
- D. Amazon EventBridge Scheduler calling the Kafka API every minute

---

### Q41
**Task:** 3.5 · **Difficulty:** hard

A smart-home company wants a fully serverless pipeline: collect readings from millions of IoT devices in real time, transform the records, store them durably, query them with SQL, and save report outputs to Amazon S3. Which architecture meets these requirements with the LEAST operational overhead?

- A. AWS IoT Core → Amazon Kinesis Data Streams → Amazon Data Firehose with a Lambda transform → Amazon S3 → Amazon Athena with results in S3
- B. AWS IoT Core → Amazon EC2 Kafka cluster → Amazon EMR → Amazon RDS
- C. AWS IoT Core → Amazon SQS → Amazon EC2 workers → Amazon Redshift provisioned cluster
- D. AWS IoT Core → Amazon DynamoDB → nightly AWS Data Pipeline export → Amazon EMR Hive

---

### Q42
**Task:** 3.5 · **Difficulty:** medium

An Amazon Data Firehose stream delivers JSON events to Amazon S3. Analysts query the data with Athena and want it stored as Parquet to cut scan costs. The company wants to avoid writing transformation code. What should a solutions architect do?

- A. Add an EMR step that converts the files every hour
- B. Write a Lambda transform function that serializes records to Parquet
- C. Enable record format conversion on the Firehose stream, using a table schema from the AWS Glue Data Catalog
- D. Set the Firehose buffer to 900 seconds

---

### Q43
**Task:** 3.5 · **Difficulty:** medium

Which capabilities does AWS Lake Formation provide for a data lake on Amazon S3? (Choose two.)

- A. Fine-grained access control at the database, table, column, row and cell level
- B. A managed Apache Kafka cluster to ingest data into the lake
- C. Automatic conversion of S3 Standard objects to S3 Glacier Deep Archive
- D. Tag-based access control using LF-Tags that scales permissions across many tables
- E. An in-memory BI engine for dashboards

---

### Q44
**Task:** 3.5 · **Difficulty:** hard

A company collects application logs through Amazon Kinesis Data Streams. Operations engineers need to search the logs by keyword within about a minute of arrival. Auditors need every raw log retained for 7 years at the lowest cost and queried occasionally with SQL. Which combination of steps meets these requirements? (Choose two.)

- A. Store all 7 years of logs on OpenSearch Service hot nodes
- B. Use Amazon Data Firehose to deliver the stream to Amazon OpenSearch Service and back up all records to Amazon S3
- C. Load all logs into an Amazon Redshift provisioned cluster for 7 years
- D. Store the logs in Amazon ElastiCache with persistence enabled
- E. Apply S3 lifecycle rules to the backup data and query it with Amazon Athena when auditors need it

---

### Q45
**Task:** 3.5 · **Difficulty:** medium

At month-end, hundreds of analysts run dashboards against an Amazon Redshift provisioned cluster at the same time. Queries wait in queues for minutes, but the cluster is lightly used for the rest of the month. Which feature addresses this with the LEAST cost?

- A. Resize the cluster to twice as many nodes permanently
- B. Create a second cluster and split users manually
- C. Enable Multi-AZ
- D. Enable concurrency scaling for the affected queues

---

### Q46
**Task:** 3.5 · **Difficulty:** medium

The finance team's Amazon Redshift cluster holds curated revenue tables. The marketing team has its own Redshift Serverless workgroup in another AWS account and needs read access to the live, up-to-date tables without copying or unloading data. Which solution meets these requirements?

- A. UNLOAD the tables to S3 every hour and COPY them into the marketing workgroup
- B. Take snapshots and share them with the marketing account
- C. Use Redshift data sharing to share the tables with the marketing account
- D. Replicate the tables with AWS DMS

---

### Q47
**Task:** 3.5 · **Difficulty:** medium

A team has existing Apache Spark code that transforms events from an Amazon MSK topic into Parquet files in Amazon S3. It wants to run the job continuously on a serverless service with no clusters to manage. Which option meets these requirements?

- A. An AWS Glue streaming ETL job
- B. An Amazon Athena scheduled query
- C. Amazon Quick SPICE refresh
- D. An Amazon EMR on EC2 long-running cluster

---

### Q48
**Task:** 3.5 · **Difficulty:** easy

Which statement about Amazon Athena is correct?

- A. Athena requires you to load data into Athena-managed storage before querying it.
- B. Athena writes query results to an Amazon S3 location.
- C. Athena is billed per hour for each cluster node.
- D. Athena supports only CSV files.

---

### Q49
**Task:** 4.3 · **Difficulty:** medium

A company keeps 5 years of archived application logs in Amazon S3 in Parquet format. Auditors run about ten SQL queries per quarter on them. Which option is the MOST cost-effective way to support these queries?

- A. Load the logs into an Amazon Redshift provisioned cluster
- B. Run a long-running Amazon EMR cluster with Presto
- C. Import the logs into Amazon RDS for MySQL
- D. Query the logs in place with Amazon Athena

---

### Q50
**Task:** 3.5 · **Difficulty:** hard

A mobile gaming company receives millions of JSON events per hour from its apps. It wants a serverless design that stores the events in Amazon S3 in an analytics-friendly format, lets analysts run ad hoc SQL, and powers BI dashboards. Which components should the solutions architect include? (Choose three.)

- A. A self-managed Apache Kafka cluster on Amazon EC2 to receive the events
- B. Amazon Data Firehose with record format conversion to Parquet delivering to S3
- C. An AWS Glue Data Catalog table describing the event schema
- D. An Amazon EMR cluster running 24/7 to convert JSON to Parquet
- E. An Amazon Redshift provisioned cluster with reserved nodes for ad hoc queries
- F. Amazon Athena for SQL queries and Amazon Quick for dashboards

---

### Q51
**Task:** 3.5 · **Difficulty:** medium

Application events already flow into an Amazon Kinesis data stream. The company now wants the same events indexed in Amazon OpenSearch Service for search, with automatic batching and retries, and without writing or running consumer code. Which solution meets these requirements?

- A. Write a Kinesis Client Library application on EC2 that calls the OpenSearch bulk API
- B. Create an Amazon Data Firehose stream with the Kinesis data stream as its source and OpenSearch Service as its destination
- C. Enable DynamoDB Streams on the Kinesis data stream
- D. Configure Amazon Managed Service for Apache Flink to read from OpenSearch

---

### Q52
**Task:** 3.5 · **Difficulty:** medium

A team needs to run a few simple daily jobs that join two CSV datasets in S3, filter rows and write the output as Parquet. The team has no Hadoop experience and wants to avoid provisioning, patching or sizing clusters. Which service is the BEST fit?

- A. Amazon EMR on EC2 with instance fleets
- B. Amazon Redshift provisioned cluster with stored procedures
- C. AWS Glue ETL jobs
- D. Amazon Kinesis Data Streams

---

### Q53
**Task:** 3.5 · **Difficulty:** hard

An Athena table over S3 is partitioned by date and device ID, creating hundreds of thousands of partitions. Queries filter on these columns, but query planning is slow because Athena must retrieve partition metadata from the Data Catalog, and new partitions must be added constantly with MSCK REPAIR TABLE. What should a solutions architect recommend?

- A. Configure partition projection on the table so Athena calculates partitions from configured ranges and patterns
- B. Remove partitioning and rely on Parquet column statistics
- C. Run the Glue crawler every minute
- D. Move the data to S3 Glacier Flexible Retrieval

---

### Q54
**Task:** 3.5 · **Difficulty:** medium

A data lake on Amazon S3 needs to support row-level updates and deletes (for example, to honor customer erasure requests), time travel queries, and ACID transactions, while analysts continue to use serverless SQL. Which solution meets these requirements?

- A. Store the data as CSV and rewrite whole files with S3 Batch Operations
- B. Load the data into Amazon DynamoDB and query it with PartiQL
- C. Use Amazon EMR with HDFS-only storage
- D. Store the data as Apache Iceberg tables and query and modify them with Amazon Athena

---

### Q55
**Task:** 3.5 · **Difficulty:** medium

A developer accidentally dropped a single table from a large Amazon Redshift provisioned cluster. The cluster has automated snapshots from 6 hours ago. The company wants to recover the table without restoring the entire cluster. What should it do?

- A. Restore the snapshot to a new cluster and switch all applications to it
- B. Use the restore table from snapshot feature to restore that table into the existing cluster
- C. Use Redshift Spectrum to read the snapshot from S3
- D. Recover the table from the Multi-AZ standby

---

### Q56
**Task:** 3.5 · **Difficulty:** medium

Which statements correctly compare Amazon Kinesis Data Streams and Amazon MSK? (Choose two.)

- A. Kinesis Data Streams scales by splitting and merging shards (or with on-demand mode); MSK topics scale by adding partitions.
- B. Partitions in an MSK topic can be removed to scale in.
- C. Kinesis Data Streams uses the open-source Apache Kafka protocol.
- D. Amazon MSK supports Kafka client APIs and runs brokers in the customer's VPC.
- E. Neither service supports encryption at rest.

---

### Q57
**Task:** 3.5 · **Difficulty:** medium

A Quick Sight author needs to build a dataset from an Amazon RDS for PostgreSQL instance that is in a private subnet with no public access. Security does not allow opening the database to the internet. What should be configured?

- A. A public IP address on the RDS instance with a security group allowing Quick IP ranges
- B. An S3 export of the database every hour
- C. A Quick VPC connection that reaches the database through the VPC's private network
- D. An IAM user with rds:DescribeDBInstances for Quick

---

### Q58
**Task:** 3.5 · **Difficulty:** medium

A company uses Amazon EMR for Spark ETL and Amazon Athena for ad hoc SQL on the same S3 datasets. Today each tool has its own table definitions, which drift apart. The company wants one shared, managed metadata store. What should it use?

- A. The AWS Glue Data Catalog as the metastore for both EMR and Athena
- B. A Hive metastore on an RDS instance used only by EMR
- C. S3 object tags describing each column
- D. Amazon DynamoDB tables that store the schema JSON

---

### Q59
**Task:** 4.3 · **Difficulty:** medium

A company's Amazon Redshift RA3 cluster runs at a steady, high utilization 24 hours a day and is expected to stay the same size for the next 3 years. Which option will MOST reduce its cost?

- A. Migrate to Amazon Redshift Serverless
- B. Pause the cluster every night
- C. Move the data to Amazon Athena on S3
- D. Purchase reserved nodes for the cluster

---

### Q60
**Task:** 3.5 · **Difficulty:** easy

A company's support engineers need to log in to OpenSearch Dashboards for an Amazon OpenSearch Service domain using their existing corporate identities, rather than shared credentials. Which approach meets this requirement?

- A. Create an IAM access key for each engineer and paste it into the Dashboards login page
- B. Configure SAML authentication (or Amazon Cognito federation) for OpenSearch Dashboards
- C. Make the domain public and rely on security groups
- D. Use S3 presigned URLs to share the dashboards

---

### Q61
**Task:** 3.5 · **Difficulty:** medium

Queries on a large Amazon Redshift fact table usually filter by event_time and join to a customer table on customer_id. Queries are slow because large amounts of data are redistributed between nodes and many blocks are scanned. Which changes will improve query performance? (Choose two.)

- A. Enable Multi-AZ on the cluster
- B. Increase the automated snapshot frequency
- C. Use customer_id as the distribution key on both tables so joined rows are co-located
- D. Use event_time as a sort key on the fact table so blocks outside the filter range are skipped
- E. Move the fact table to Redshift Spectrum external tables

---

### Q62
**Task:** 3.5 · **Difficulty:** hard

A company is setting up an Amazon MSK cluster. Clients must authenticate without the company managing passwords or client certificates, and all data between clients and brokers must be encrypted in transit. Which combination of settings meets these requirements? (Choose two.)

- A. Enable IAM access control for client authentication
- B. Enable SASL/SCRAM authentication with credentials in AWS Secrets Manager
- C. Enable mutual TLS authentication with certificates from AWS Private CA
- D. Enable the PLAINTEXT listener for client-broker traffic
- E. Enable TLS encryption in transit between clients and brokers

---
