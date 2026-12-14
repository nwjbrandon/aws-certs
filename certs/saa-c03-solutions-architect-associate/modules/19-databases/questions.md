# Questions: Choosing the Right Database

SAA-C03 · Module 19 · 50 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 3.3 · **Difficulty:** easy

A startup is building a community app where members follow each other, join groups, and react to posts. The product team wants a "people you may know" feature that walks three or four levels of connections between members and returns results in milliseconds. Which database should a solutions architect recommend?

- A. Amazon DynamoDB with a global secondary index on the follower attribute
- B. Amazon Aurora MySQL with self-joins on a followers table
- C. Amazon Neptune
- D. Amazon Redshift with a star schema

---

### Q2
**Task:** 3.3 · **Difficulty:** easy

A company runs a content management application on a self-managed MongoDB replica set in its data center. The company wants to move the database to a fully managed AWS service and keep using its existing MongoDB drivers and queries with as few code changes as possible. Which service meets these requirements?

- A. Amazon DocumentDB (with MongoDB compatibility)
- B. Amazon DynamoDB
- C. Amazon Keyspaces (for Apache Cassandra)
- D. Amazon RDS for PostgreSQL with the JSONB data type

---

### Q3
**Task:** 3.3 · **Difficulty:** easy

A telemetry platform stores device events in a 30-node Apache Cassandra cluster on Amazon EC2. The operations team spends many hours patching and rebalancing nodes. The developers want to keep their Cassandra Query Language (CQL) code and drivers. Which solution has the LEAST operational overhead?

- A. Migrate the data to Amazon DynamoDB and rewrite the data access layer
- B. Place the Cassandra nodes in an EC2 Auto Scaling group across three Availability Zones
- C. Migrate the data to Amazon DocumentDB elastic clusters
- D. Migrate the data to Amazon Keyspaces (for Apache Cassandra)

---

### Q4
**Task:** 3.3 · **Difficulty:** medium

A manufacturing company collects temperature and vibration readings from 50,000 machines every second. Engineers need to run queries such as moving averages and interpolation over the last few hours, while readings older than 30 days should be kept at low cost for yearly trend reports. Which database is the BEST fit?

- A. Amazon RDS for PostgreSQL with monthly table partitions
- B. Amazon Timestream
- C. Amazon ElastiCache (Valkey) with sorted sets
- D. Amazon Neptune

---

### Q5
**Task:** 4.3 · **Difficulty:** medium

A team is launching a new mobile game backend on Amazon DynamoDB. Marketing cannot predict whether the game will have a hundred or a million daily players, and traffic is expected to vary sharply by hour. The team wants to avoid capacity planning and pay only for what is used. Which configuration is MOST cost-effective?

- A. Provisioned capacity sized for the expected peak with DynamoDB reserved capacity
- B. Provisioned capacity with auto scaling and a 90% target utilization
- C. On-demand capacity mode
- D. Provisioned capacity with a DynamoDB Accelerator (DAX) cluster to absorb peaks

---

### Q6
**Task:** 4.3 · **Difficulty:** medium

An inventory service has used a DynamoDB table in on-demand mode for two years. CloudWatch metrics show a smooth, predictable daily pattern of read and write traffic that varies by less than 20% and is expected to continue for several more years. The company wants to reduce the DynamoDB bill. What should a solutions architect do?

- A. Switch the table to provisioned capacity with auto scaling and purchase reserved capacity for the baseline
- B. Keep on-demand mode and add a DynamoDB Accelerator (DAX) cluster
- C. Change the table class to DynamoDB Standard-Infrequent Access
- D. Enable global tables to spread requests across two Regions

---

### Q7
**Task:** 3.3 · **Difficulty:** medium

A retail website stores its product catalog in Amazon DynamoDB. During sales events, the same few thousand items are read millions of times per minute, and the business now requires microsecond read latency for these lookups. Developers want to keep their existing DynamoDB API calls with minimal changes. Which solution meets these requirements?

- A. Add a global secondary index that projects all attributes
- B. Put Amazon ElastiCache (Memcached) in front of the table and add cache-aside logic to the application
- C. Increase the table's provisioned read capacity units
- D. Deploy DynamoDB Accelerator (DAX) and switch the application to the DAX client

---

### Q8
**Task:** 3.3 · **Difficulty:** medium

A reporting application runs the same complex aggregation queries against an Amazon RDS for PostgreSQL database hundreds of times per minute. The query results change only every 10 minutes. The database CPU is at 90% and page loads are slow. Which solution will MOST improve performance?

- A. Enable Multi-AZ on the DB instance
- B. Cache the query results in Amazon ElastiCache (Valkey) with a 10-minute TTL
- C. Move the database to a larger General Purpose SSD (gp3) volume
- D. Migrate the reporting tables to Amazon DynamoDB

---

### Q9
**Task:** 3.3 · **Difficulty:** medium

An order-management system needs a relational database with multi-table joins and ACID transactions. The company wants storage that grows automatically without pre-provisioning, keeps six copies of the data across three Availability Zones, and fails over to a replica typically in under 30 seconds. Which database meets these requirements?

- A. Amazon RDS for MySQL with Multi-AZ and storage auto scaling
- B. Amazon DynamoDB with transactions enabled
- C. Amazon Aurora MySQL with Aurora Replicas in other Availability Zones
- D. Amazon Redshift with a Multi-AZ deployment

---

### Q10
**Task:** 4.3 · **Difficulty:** medium

A development team uses ten Aurora PostgreSQL clusters for feature testing. Each cluster is used for about two hours on weekdays, with load that varies a lot during a test, and is lightly used or idle the rest of the time. The team wants capacity to follow the load automatically without choosing instance classes, wants to pay less while the clusters are lightly used, and does not want to write start and stop scripts. What should a solutions architect recommend?

- A. Convert the clusters to Aurora Serverless v2 with a low minimum capacity setting
- B. Purchase reserved DB instances for all ten clusters
- C. Replace the clusters with Aurora read replicas of the production cluster
- D. Move the clusters to Amazon RDS for PostgreSQL Single-AZ db.t4g instances that run 24/7

---

### Q11
**Task:** 3.3 · **Difficulty:** hard

A financial news company runs a relational application on Aurora MySQL in us-east-1. Readers in Europe and Asia complain about slow page loads. The company needs local read latency in four additional Regions, replication lag of about one second, and the ability to promote a remote Region to read-write within minutes if us-east-1 fails. Which solution meets these requirements with the LEAST operational overhead?

- A. Create cross-Region RDS read replicas using binary log replication in each Region
- B. Take hourly snapshots and copy them to each Region with AWS Backup
- C. Use AWS DMS ongoing replication tasks to four separate Aurora clusters
- D. Convert the cluster to an Aurora Global Database with secondary clusters in the four Regions

---

### Q12
**Task:** 3.3 · **Difficulty:** hard

A payments company stores account balances as key-value items. It must serve reads and writes from three AWS Regions at the same time, with single-digit-millisecond local writes in each Region. If a Region is lost, losing at most a few seconds of writes is acceptable. The application uses DynamoDB transactions to update several items together. Which solution meets these requirements?

- A. DynamoDB global tables using the default multi-Region eventual consistency mode
- B. DynamoDB global tables created with multi-Region strong consistency (MRSC)
- C. Aurora Global Database with write forwarding enabled in secondary Regions
- D. Amazon ElastiCache Global Datastore with a DynamoDB table in one Region

---

### Q13
**Task:** 3.3 · **Difficulty:** medium

A media company stores a knowledge graph of artists, songs and labels in Amazon Neptune. It also maintains an Amazon OpenSearch Service index for keyword search across the same entities. Every change to the graph must appear in the search index within seconds, in the correct order, without full re-indexing. Which solution meets these requirements?

- A. Schedule an AWS Glue job every hour to export the graph and rebuild the index
- B. Enable DynamoDB Streams on the Neptune cluster and subscribe an AWS Lambda function
- C. Enable Neptune Streams and run a poller that reads the change log and updates OpenSearch
- D. Take Neptune snapshots every 5 minutes and restore them into OpenSearch

---

### Q14
**Task:** 3.3 · **Difficulty:** easy

Which statement correctly describes Amazon DocumentDB (with MongoDB compatibility)?

- A. Its storage is replicated six ways across three Availability Zones and grows automatically, similar to Aurora.
- B. It is a serverless key-value store that uses partition keys and sort keys, similar to DynamoDB.
- C. It is queried with the Cassandra Query Language (CQL).
- D. It is an in-memory store that cannot persist data to disk.

---

### Q15
**Task:** 4.3 · **Difficulty:** medium

A web application stores user session data that must survive application server restarts and expire automatically 30 minutes after the last activity. Traffic is highly variable. The company wants a serverless solution with no capacity planning and no cleanup jobs, at the lowest cost. Which solution meets these requirements?

- A. Amazon ElastiCache (Memcached) cluster sized for peak load
- B. Amazon RDS for MySQL with a scheduled event that deletes expired rows
- C. An Amazon S3 bucket with a lifecycle rule that expires objects after 1 day
- D. Amazon DynamoDB in on-demand mode with Time to Live (TTL) on an expiry attribute

---

### Q16
**Task:** 3.3 · **Difficulty:** medium

An online game must display a real-time global leaderboard of the top 100 players out of 20 million, updated whenever a score changes, with sub-millisecond response times. Which solution is the BEST fit?

- A. Amazon Redshift with a materialized view refreshed every minute
- B. Amazon ElastiCache (Valkey or Redis OSS) using sorted sets
- C. Amazon Aurora with an index on the score column
- D. Amazon Neptune with a score property on each player vertex

---

### Q17
**Task:** 3.3 · **Difficulty:** easy

A real-estate company stores listing photos (5-25 MB each) and needs to look up listing details such as price, address and agent by listing ID with low latency. Which storage design is MOST appropriate?

- A. Store photos in Amazon S3 and store listing details plus the S3 object keys in Amazon DynamoDB
- B. Store photos and details together as items in Amazon DynamoDB
- C. Store photos as BLOBs in Amazon RDS for MySQL and add read replicas
- D. Store photos and details in Amazon ElastiCache (Valkey) with persistence enabled

---

### Q18
**Task:** 4.3 · **Difficulty:** medium

A company runs a custom-built application on Amazon RDS for Oracle Enterprise Edition. The application uses standard SQL and stored procedures but no Oracle-specific options. Licence costs are the largest line in the database budget. Which approach will MOST reduce costs while keeping a managed relational database?

- A. Move the database to Oracle on Amazon EC2 with Bring Your Own License
- B. Switch to RDS for Oracle Standard Edition 2 on a larger instance
- C. Migrate to Amazon Aurora PostgreSQL by using AWS Schema Conversion Tool and AWS DMS
- D. Migrate to Amazon DynamoDB by using AWS DMS

---

### Q19
**Task:** 3.3 · **Difficulty:** medium

A retailer wants business analysts to run complex aggregations and joins across five years of sales history (40 TB) and power BI dashboards. The current Amazon RDS for MySQL OLTP database becomes slow whenever these reports run. Which service should the company use for the analytics workload?

- A. A larger RDS for MySQL instance with Provisioned IOPS storage
- B. Amazon DynamoDB with parallel scans
- C. Amazon ElastiCache (Redis OSS) with cluster mode enabled
- D. Amazon Redshift

---

### Q20
**Task:** 3.3 · **Difficulty:** medium

An e-commerce company stores its product catalog in Amazon DynamoDB. Customers now need to search product descriptions using free text, partial words and relevance ranking. The company wants the search data to stay in sync with the table without writing custom ETL code. Which solution meets these requirements?

- A. Add a global secondary index on the description attribute and use the Query API with begins_with
- B. Use the DynamoDB zero-ETL integration with Amazon OpenSearch Service
- C. Run Scan operations with a FilterExpression using contains()
- D. Export the table to Amazon S3 nightly and query it with Amazon Athena

---

### Q21
**Task:** 3.3 · **Difficulty:** hard

A bank wants to detect fraud rings: groups of accounts that share phone numbers, devices or addresses, sometimes through four or five intermediate links. It also needs to record each money transfer with full ACID guarantees and run SQL reports joining customers, accounts and transfers. Which combination of databases should a solutions architect recommend? (Choose two.)

- A. Amazon Neptune for the relationship analysis between accounts, devices and addresses
- B. Amazon Aurora PostgreSQL for the transfer records and relational reporting
- C. Amazon Redshift as the transactional store for transfers
- D. Amazon ElastiCache (Memcached) as the system of record for account links
- E. Amazon Keyspaces for the multi-hop relationship queries

---

### Q22
**Task:** 4.3 · **Difficulty:** medium

A company wants to run monthly ad hoc SQL analytics on a full copy of a 3 TB production DynamoDB table. The analysis must not consume the table's read capacity or affect production latency, and the company wants to avoid managing servers. Which combination of steps meets these requirements MOST cost-effectively? (Choose two.)

- A. Use the DynamoDB export to Amazon S3 feature (based on point-in-time recovery data)
- B. Query the exported data in place with Amazon Athena
- C. Run a parallel Scan from an AWS Lambda function and write results to Amazon RDS
- D. Add a DynamoDB Accelerator (DAX) cluster and run the analytics against DAX
- E. Create a global table replica in another Region and scan the replica

---

### Q23
**Task:** 4.3 · **Difficulty:** medium

A company has 600 GB of customer records in CSV files in Amazon S3. It needs to load them into a new DynamoDB table as quickly and cheaply as possible, without writing loader code and without paying for write capacity during the load. What should a solutions architect do?

- A. Use DynamoDB import from S3 to create the new table
- B. Write an AWS Glue job that calls BatchWriteItem on an on-demand table
- C. Use AWS DMS with the S3 bucket as source and DynamoDB as target
- D. Create the table in provisioned mode with high WCUs and use the AWS CLI put-item command in a loop

---

### Q24
**Task:** 3.3 · **Difficulty:** medium

A SaaS application uses Amazon RDS for MySQL. During business hours, a set of read-only dashboards issues heavy SELECT queries that slow down order writes. The dashboards can tolerate a few seconds of replication lag. Which solution resolves the problem with the LEAST application change?

- A. Enable Multi-AZ and point the dashboards at the standby instance
- B. Move the database to a larger instance class
- C. Migrate the dashboards' tables to Amazon DynamoDB
- D. Create an RDS read replica and point the dashboards' connection string at it

---

### Q25
**Task:** 3.3 · **Difficulty:** medium

A vendor-supplied application requires Microsoft SQL Server and needs a monitoring agent installed on the database host operating system and custom OS-level settings. The company wants AWS to handle backups and as much automation as possible. Which option meets these requirements?

- A. Amazon RDS for SQL Server with a custom parameter group
- B. Amazon RDS Custom for SQL Server
- C. Amazon Aurora PostgreSQL with Babelfish to accept T-SQL
- D. SQL Server on Amazon EC2 managed entirely by the company

---

### Q26
**Task:** 4.3 · **Difficulty:** hard

A DynamoDB table holds 4 TB of order history. Storage is now the largest part of the table's cost. Items older than 12 months are almost never read but must be kept for 7 years for audits, and auditors are happy to query them with SQL when needed. Which combination of actions will reduce cost while meeting these requirements? (Choose two.)

- A. Add a DynamoDB Accelerator (DAX) cluster to reduce read costs
- B. Set a Time to Live (TTL) attribute so that items are deleted 12 months after creation
- C. Convert the table to a global table so that storage is spread across Regions
- D. Increase provisioned read capacity so that old items can be scanned faster
- E. Use DynamoDB Streams with AWS Lambda (or Amazon Data Firehose) to archive TTL-deleted items to Amazon S3 and query them with Athena

---

### Q27
**Task:** 3.3 · **Difficulty:** easy

A pharmaceutical research team has built a knowledge graph of genes, proteins and diseases using the RDF data model, and its existing queries are written in SPARQL. The team wants a fully managed AWS database that can run these queries without rewriting them. Which service should it choose?

- A. Amazon DocumentDB
- B. Amazon Keyspaces (for Apache Cassandra)
- C. Amazon Neptune
- D. Amazon Aurora PostgreSQL

---

### Q28
**Task:** 3.3 · **Difficulty:** medium

A DevOps team already collects infrastructure metrics with Telegraf and stores them in a self-managed open-source InfluxDB server. They want a managed AWS time series database that keeps their InfluxDB APIs and dashboards working. Which option should they choose?

- A. Amazon Timestream for InfluxDB
- B. Amazon Keyspaces with a time-based clustering key
- C. Amazon RDS for PostgreSQL with the TimescaleDB extension on EC2
- D. Amazon DynamoDB with a timestamp sort key

---

### Q29
**Task:** 3.3 · **Difficulty:** medium

A logistics company uses Cassandra-based code to record parcel scan events at very high write rates. It is moving to AWS and wants a serverless database that keeps CQL compatibility and allows the application in two Regions to write locally, with replication between the Regions. Which solution meets these requirements?

- A. Self-managed Cassandra on EC2 with a multi-datacenter configuration
- B. Amazon DynamoDB global tables accessed through the Cassandra drivers
- C. Amazon DocumentDB global clusters
- D. Amazon Keyspaces with multi-Region replication

---

### Q30
**Task:** 4.3 · **Difficulty:** medium

A ticketing website uses a DynamoDB table in provisioned mode with auto scaling. When concert tickets go on sale, traffic jumps 50 times within seconds, and requests are throttled before auto scaling can react. Between sales, traffic is very low. Which change will MOST cost-effectively prevent throttling?

- A. Raise the minimum provisioned capacity to the peak level permanently
- B. Switch the table to on-demand capacity mode
- C. Add a DynamoDB Accelerator (DAX) cluster in front of the table
- D. Shorten the auto scaling cooldown period to 10 seconds

---

### Q31
**Task:** 3.3 · **Difficulty:** medium

An Aurora MySQL cluster has a writer and four Aurora Replicas. Two of the replicas are large memory-optimized instances intended for long-running analytics queries, and the other two serve the web application's short read queries. Analytics queries are currently being sent to all replicas through the reader endpoint and slow down the web application. What should a solutions architect do?

- A. Point the analytics tool at the cluster writer endpoint
- B. Enable Aurora Serverless v2 for the analytics instances
- C. Create a custom endpoint that includes only the two large replicas and use it for analytics
- D. Create a cross-Region read replica for analytics

---

### Q32
**Task:** 4.3 · **Difficulty:** easy

A QA team needs a full copy of a 6 TB production Aurora PostgreSQL database every Monday to test schema changes. The copy must be ready within minutes and should not double the storage bill. Which approach meets these requirements?

- A. Create an Aurora clone of the production cluster
- B. Restore the latest automated snapshot to a new cluster
- C. Use AWS DMS to replicate production into a new cluster
- D. Export the cluster to Amazon S3 and import it into a new cluster

---

### Q33
**Task:** 3.3 · **Difficulty:** medium

A hotel chain stores guest reviews in an Aurora MySQL table. Analysts want to add a sentiment score (positive, negative, neutral) to each review directly from SQL queries, without building an ML pipeline or moving the data. Which solution meets these requirements?

- A. Export the table to Amazon S3 and run Amazon Rekognition on the files
- B. Load the reviews into Amazon Redshift and use window functions
- C. Write a Lambda function that scans the table and calls Amazon Polly
- D. Use Aurora machine learning integration with Amazon Comprehend and call it from SQL

---

### Q34
**Task:** 3.3 · **Difficulty:** hard

An application uses Amazon ElastiCache (Valkey) with a lazy-loading (cache-aside) pattern in front of Aurora. Users report that after they update their profile, the old values sometimes keep appearing for hours. Which combination of changes will reduce stale reads? (Choose two.)

- A. Switch the cache engine to Memcached for multi-threading
- B. Add Aurora Replicas and read profiles from the reader endpoint
- C. Update or invalidate the cached profile entry whenever the application writes the profile to Aurora (write-through)
- D. Set a TTL on cached profile entries
- E. Increase the ElastiCache node size

---

### Q35
**Task:** 3.3 · **Difficulty:** medium

An e-commerce site stores shopping-cart session state in a single-node Amazon ElastiCache (Redis OSS) cluster. When the node failed last month, all carts were lost and the site was degraded for 20 minutes. The company wants the cache to survive a node or Availability Zone failure. What should a solutions architect do?

- A. Switch to ElastiCache (Memcached) with three nodes in different Availability Zones
- B. Add replicas in other Availability Zones and enable Multi-AZ with automatic failover
- C. Take hourly snapshots of the node to Amazon S3
- D. Put the cache behind an Application Load Balancer

---

### Q36
**Task:** 4.3 · **Difficulty:** medium

A news site wants to add a cache in front of its API. Traffic varies from a few hundred requests per minute overnight to hundreds of thousands during breaking news, and the team has no experience sizing cache nodes or shards. Which option meets these requirements with the LEAST operational effort?

- A. ElastiCache (Redis OSS) cluster mode with the largest node type
- B. ElastiCache (Memcached) with Auto Discovery and 20 nodes
- C. Amazon ElastiCache Serverless (Valkey)
- D. DynamoDB Accelerator (DAX) in front of the API

---

### Q37
**Task:** 3.3 · **Difficulty:** medium

A team is designing a point-of-sale backend that processes thousands of small inserts and updates per second with strict transactional consistency. A developer proposes Amazon Redshift because "it is based on PostgreSQL". Which database should the solutions architect recommend instead?

- A. Amazon Redshift Serverless, because it scales automatically
- B. Amazon Athena on data stored in Amazon S3
- C. Amazon EMR with Apache HBase
- D. Amazon Aurora PostgreSQL

---

### Q38
**Task:** 3.3 · **Difficulty:** medium

A fintech wallet stores each user's balance as an item in DynamoDB. A transfer must debit one user and credit another so that either both changes succeed or neither does. Which approach meets this requirement?

- A. Use a DynamoDB TransactWriteItems request containing both updates
- B. Use two UpdateItem calls with conditional expressions and retry on failure
- C. Use BatchWriteItem with both items
- D. Enable DynamoDB Streams and apply the credit in a Lambda function

---

### Q39
**Task:** 3.3 · **Difficulty:** medium

A company runs a recommendation graph in Amazon Neptune in eu-west-1. It needs low-latency read access to the graph from us-east-1 and the ability to promote that Region if eu-west-1 becomes unavailable, using a managed replication feature. Which solution meets these requirements?

- A. Copy manual Neptune snapshots to us-east-1 every night
- B. Use Neptune Global Database with a secondary cluster in us-east-1
- C. Add more Neptune read replicas in eu-west-1
- D. Use DynamoDB global tables to store the graph edges

---

### Q40
**Task:** 4.3 · **Difficulty:** easy

How does Amazon Timestream for LiveAnalytics keep storage costs low for large volumes of time series data?

- A. It compresses all data into Amazon S3 Glacier Deep Archive immediately after ingestion
- B. It stores every record in memory for its entire retention period
- C. It keeps recent data in a memory store and automatically moves older data to a lower-cost magnetic store based on retention settings
- D. It requires users to provision EBS volumes and archive them manually

---

### Q41
**Task:** 4.3 · **Difficulty:** medium

A company runs a DynamoDB table in provisioned capacity mode in one Region. Its read and write capacity has been steady for two years and is expected to stay the same for at least the next three years. Finance wants the largest commitment discount for this table. Which purchasing option meets these requirements?

- A. RDS Reserved Instances sized to the table's throughput
- B. DynamoDB reserved capacity with a 3-year term
- C. Compute Savings Plans
- D. Database Savings Plans

---

### Q42
**Task:** 3.3 · **Difficulty:** hard

A ride-hailing company is designing its data tier. Which pairings of requirement and service are appropriate? (Choose three.)

- A. Social "friends who also rode with this driver" graph → Amazon Keyspaces
- B. Trip payments with ACID transactions and relational reports → Amazon Aurora
- C. Scanned receipt images of 5-10 MB each → Amazon DynamoDB items
- D. Real-time nearby-driver lookups using geospatial commands with sub-millisecond latency → Amazon ElastiCache (Valkey)
- E. Free-text search across rider reviews → Amazon Neptune
- F. Multi-year trip history analytics for BI dashboards → Amazon Redshift

---

### Q43
**Task:** 3.3 · **Difficulty:** medium

A DynamoDB table of support tickets uses ticket_id as its partition key. A new feature must list all tickets for a given customer_email sorted by creation date, with low latency and without scanning the table. What should the solutions architect do?

- A. Run a Scan with a FilterExpression on customer_email
- B. Add DAX to cache Scan results
- C. Create a global secondary index with customer_email as the partition key and created_at as the sort key
- D. Create a local secondary index on customer_email on the existing table

---

### Q44
**Task:** 4.3 · **Difficulty:** medium

An Amazon RDS for PostgreSQL database stores uploaded documents' metadata. Its storage use grows in unpredictable bursts, and twice the instance ran out of space and stopped accepting writes. The company does not want to over-allocate storage up front. What should a solutions architect do?

- A. Enable RDS storage autoscaling with a maximum storage threshold
- B. Create a read replica with more storage
- C. Schedule a Lambda function to take a snapshot when storage is 80% used
- D. Convert the instance to Multi-AZ

---

### Q45
**Task:** 3.3 · **Difficulty:** hard

A gaming company uses Amazon DocumentDB for player inventories. It expects to grow to several million writes per second and petabytes of data, which exceeds what a single writer instance can handle. The company wants to keep MongoDB API compatibility and avoid building sharding logic in the application. Which solution meets these requirements?

- A. Add the maximum number of DocumentDB replica instances
- B. Migrate to Amazon DocumentDB elastic clusters
- C. Move to a self-managed sharded MongoDB cluster on EC2
- D. Enable DocumentDB global clusters with secondary Regions

---

### Q46
**Task:** 3.3 · **Difficulty:** medium

When a new order item is written to a DynamoDB table, the company wants to send a confirmation email within seconds. The solution should be event-driven and serverless, with no polling code to maintain. Which solution meets these requirements?

- A. Schedule an Amazon EventBridge rule every minute to scan the table for new items
- B. Use DynamoDB export to S3 with S3 Event Notifications
- C. Enable Neptune Streams on the table
- D. Enable DynamoDB Streams and configure an AWS Lambda function as an event source mapping that sends the email via Amazon SES

---

### Q47
**Task:** 4.3 · **Difficulty:** medium

A company runs an Amazon DocumentDB 5.0 cluster for an internal app whose load swings between almost nothing at night and heavy bursts during monthly reporting. The provisioned instances are sized for the bursts and are idle most of the month. Which change MOST reduces cost with minimal migration effort?

- A. Migrate the data to Amazon DynamoDB on-demand
- B. Replace the instances with smaller burstable instances and accept throttling during reporting
- C. Change the cluster's instances to DocumentDB Serverless
- D. Purchase reserved capacity for the burst-sized instances

---

### Q48
**Task:** 3.3 · **Difficulty:** hard

A global retailer uses Amazon ElastiCache (Valkey) to cache product prices in us-east-1. Its application now also runs in ap-southeast-2, where cache reads must be local and fast. If us-east-1 fails, the ap-southeast-2 cache must be promotable to primary. Which solution meets these requirements with the LEAST effort?

- A. Use ElastiCache Global Datastore with a secondary cluster in ap-southeast-2
- B. Create a separate ElastiCache cluster in ap-southeast-2 and warm it with a nightly job
- C. Replace ElastiCache with DynamoDB Accelerator (DAX) clusters in each Region
- D. Use Route 53 latency routing to send all cache reads to us-east-1

---

### Q49
**Task:** 3.3 · **Difficulty:** easy

A marketplace sells products from thousands of sellers. Every product category has different attributes (shoe size, voltage, ISBN) and new attributes are added weekly. Lookups are always by product ID, and the team wants a serverless database that does not require schema migrations. Which database is the BEST fit?

- A. Amazon RDS for MySQL with one column per attribute
- B. Amazon DynamoDB
- C. Amazon Redshift
- D. Amazon Neptune

---

### Q50
**Task:** 3.3 · **Difficulty:** medium

Which statements about Amazon Keyspaces (for Apache Cassandra) are correct? (Choose two.)

- A. Applications use the Cassandra Query Language (CQL) and existing Apache Cassandra drivers.
- B. Customers must choose and patch the number of nodes in the cluster.
- C. Tables can use on-demand capacity mode or provisioned capacity mode with auto scaling.
- D. Graph traversals are written in Gremlin.
- E. Data is stored in a single Availability Zone unless Multi-AZ is enabled.

---
