# Questions: Amazon RDS, Aurora & ElastiCache

SAA-C03 · Module 07 · 72 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.2 · **Difficulty:** easy

A company runs an order-processing application on a Single-AZ Amazon RDS for MySQL DB instance. The company needs the database to fail over automatically if its Availability Zone becomes unavailable. The application must keep using the same connection endpoint. Which solution meets these requirements?

- A. Create a read replica in a second Availability Zone and point the application at it during an outage.
- B. Modify the DB instance to be a Multi-AZ deployment.
- C. Take automated snapshots every hour and restore the latest snapshot into another Availability Zone when needed.
- D. Create an Aurora MySQL cross-Region read replica of the DB instance.

---

### Q2
**Task:** 3.3 · **Difficulty:** easy

A retailer's Amazon RDS for PostgreSQL DB instance supports its online store. A new business intelligence tool runs long read-only queries every hour, and the store's response times degrade while the queries run. Which solution will remove the impact on the store with the LEAST effort?

- A. Create a read replica and configure the business intelligence tool to use the read replica's endpoint.
- B. Convert the DB instance to Multi-AZ and point the business intelligence tool at the standby instance.
- C. Enable RDS storage auto scaling with a higher maximum storage threshold.
- D. Place an Amazon ElastiCache for Memcached cluster between the business intelligence tool and the database.

---

### Q3
**Task:** 4.3 · **Difficulty:** medium

A company wants to add a readable copy of its Amazon RDS for MySQL database outside the primary instance's Availability Zone to serve read traffic. The copy can lag by a few seconds. The company wants to minimize data transfer charges for replication. Which solution is MOST cost-effective?

- A. Create a cross-Region read replica in the nearest AWS Region.
- B. Enable Multi-AZ and send read queries to the standby instance.
- C. Export a snapshot to Amazon S3 every 15 minutes and restore it to a new instance in another Availability Zone.
- D. Create a read replica in a different Availability Zone in the same AWS Region.

---

### Q4
**Task:** 1.3 · **Difficulty:** medium

A security audit found that a production Amazon RDS for MySQL DB instance was created without encryption at rest. The company must encrypt the database with an AWS KMS key. Which approach meets this requirement?

- A. Modify the DB instance and enable encryption, choosing the KMS key, during the next maintenance window.
- B. Create an encrypted read replica of the instance and promote it.
- C. Take a snapshot of the instance, copy the snapshot with encryption enabled using the KMS key, and restore a new DB instance from the encrypted copy.
- D. Enable encryption on the Amazon EBS volumes that RDS uses by turning on EBS encryption by default for the account.

---

### Q5
**Task:** 3.3 · **Difficulty:** medium

An application uses hundreds of concurrent AWS Lambda invocations that each open a connection to an Amazon Aurora MySQL DB cluster. During traffic spikes the database rejects connections with "too many connections" errors, and CPU usage rises because of connection churn. Which solution resolves the issue with the LEAST operational overhead?

- A. Increase the max_connections parameter and move the writer to a larger instance class.
- B. Create an Amazon RDS Proxy for the cluster and configure the Lambda functions to connect through the proxy endpoint.
- C. Put an Amazon ElastiCache for Valkey cluster in front of the database to cache query results.
- D. Add Aurora Replicas and configure the Lambda functions to connect to the reader endpoint.

---

### Q6
**Task:** 2.2 · **Difficulty:** medium

A company has an Amazon Aurora PostgreSQL DB cluster that contains a single writer instance and no other instances. The company wants the database to recover from an instance or Availability Zone failure in about 30 seconds. Which action should a solutions architect take?

- A. Increase the backup retention period to 35 days.
- B. Enable Backtrack on the cluster.
- C. Add an Aurora Replica in a different Availability Zone.
- D. Convert the cluster to an Aurora global database with a secondary cluster in another AWS Region.

---

### Q7
**Task:** 3.3 · **Difficulty:** medium

An Aurora MySQL DB cluster has six Aurora Replicas. Two replicas use large memory-optimized instance classes and must serve only heavy analytics queries. The other four replicas serve the web application's read traffic. Which solution routes each workload to the correct replicas with the LEAST application complexity?

- A. Create a custom endpoint containing the two large replicas for analytics, and a second custom endpoint containing the other four replicas for the web application.
- B. Have both workloads use the reader endpoint and set failover priority tier 0 on the large replicas.
- C. Have the analytics tool connect to the two large replicas' instance endpoints and rotate between them in application code.
- D. Create an Aurora clone of the cluster each night and run analytics on the clone's writer endpoint.

---

### Q8
**Task:** 4.3 · **Difficulty:** medium

A development team uses an Amazon Aurora PostgreSQL database only during business hours. The database is idle at night and on weekends, but its load is unpredictable during the day. The cluster must keep an Aurora Replica in a second Availability Zone, and the team does not want to write scripts to stop and start it. Which solution is MOST cost-effective?

- A. Purchase a 1-year Reserved Instance for the provisioned writer instance.
- B. Migrate to Aurora Serverless v1 so the cluster pauses automatically when idle.
- C. Use an Amazon EventBridge schedule and AWS Lambda to stop the cluster every evening and start it every morning.
- D. Convert the writer and the reader to Aurora Serverless v2 instances with the lowest supported minimum capacity.

---

### Q9
**Task:** 2.2 · **Difficulty:** hard

A financial services company runs a customer portal on Amazon Aurora PostgreSQL in us-east-1. A disaster recovery plan requires that, if us-east-1 becomes unavailable, the database must be running in eu-west-1 with an RPO of about 1 second and an RTO of under 1 minute. Users in Europe should also get low-latency reads. Which solution meets these requirements?

- A. Enable cross-Region automated backup replication to eu-west-1 and restore the latest backup during a disaster.
- B. Create an Aurora global database with a secondary cluster in eu-west-1.
- C. Create an RDS for PostgreSQL cross-Region read replica in eu-west-1 and promote it during a disaster.
- D. Use AWS Database Migration Service to replicate changes continuously into a separate Aurora cluster in eu-west-1.

---

### Q10
**Task:** 3.3 · **Difficulty:** easy

A mobile game must show a real-time global leaderboard of player scores. Rankings must update immediately when a score changes and must be read with sub-millisecond latency. Which solution is MOST suitable?

- A. An Amazon RDS for MySQL table with an index on the score column
- B. Amazon ElastiCache for Memcached with one key per player
- C. Amazon ElastiCache for Valkey using sorted sets
- D. An Aurora Replica dedicated to leaderboard queries

---

### Q11
**Task:** 3.3 · **Difficulty:** medium

A company is choosing between ElastiCache for Valkey and ElastiCache for Memcached for a new node-based cache. Which capabilities are available with Valkey but NOT with Memcached? (Choose two.)

- A. Replicas with Multi-AZ automatic failover
- B. A multi-threaded architecture that scales on large nodes
- C. Partitioning data across multiple nodes
- D. Data persistence with backup and restore
- E. Sub-millisecond in-memory reads

---

### Q12
**Task:** 1.3 · **Difficulty:** medium

AWS Lambda functions in a VPC connect to an Amazon RDS for PostgreSQL DB instance. The security team does not want any long-lived database passwords stored with the functions or in their configuration. Which solution meets this requirement?

- A. Store the database password in a Lambda environment variable encrypted with an AWS KMS customer managed key.
- B. Allow inbound traffic on the DB security group only from the Lambda functions' security group.
- C. Store the password as a plaintext String parameter in AWS Systems Manager Parameter Store.
- D. Enable IAM database authentication and have the functions generate an authentication token by using their execution role.

---

### Q13
**Task:** 2.2 · **Difficulty:** easy

A company wants to convert a production Single-AZ Amazon RDS for PostgreSQL DB instance into a Multi-AZ deployment. The change must not cause downtime. What happens when the company modifies the instance to Multi-AZ?

- A. RDS takes a snapshot, restores it as a standby in another Availability Zone, and sets up synchronous replication while the primary stays available.
- B. The company must restore a snapshot into a new Multi-AZ instance and then update the application's endpoint.
- C. The instance must be stopped before the Multi-AZ setting can be changed.
- D. RDS creates an asynchronous read replica in another Availability Zone and promotes it automatically on failure.

---

### Q14
**Task:** 4.3 · **Difficulty:** medium

A company has an Amazon RDS for Oracle DB instance for a project that is paused for 6 months. The data must be kept, but nobody will use the database until the project resumes. Which solution is MOST cost-effective?

- A. Stop the DB instance and leave it stopped for 6 months.
- B. Take a manual snapshot, delete the DB instance, and restore from the snapshot when the project resumes.
- C. Change the instance to the smallest instance class and keep it running.
- D. Create a read replica in another Region, then delete the source instance.

---

### Q15
**Task:** 3.3 · **Difficulty:** easy

A startup's Amazon RDS for MariaDB database grows unpredictably as new customers sign up. Twice in the last month the instance ran low on storage and the team had to resize it manually. The team wants to stop managing storage growth while keeping a cap on spend. Which solution meets these requirements?

- A. Create a read replica and move older tables to it.
- B. Switch the storage type from gp3 to io2 Block Express.
- C. Enable RDS storage auto scaling and set a maximum storage threshold.
- D. Create a CloudWatch alarm on FreeStorageSpace that emails the team.

---

### Q16
**Task:** 2.2 · **Difficulty:** medium

At 14:05 an engineer accidentally ran a DELETE statement without a WHERE clause against a production Amazon RDS for PostgreSQL Multi-AZ DB instance. Automated backups are enabled with 7-day retention. The company needs to recover the data as it was just before the mistake. Which solution meets this requirement?

- A. Force a Multi-AZ failover so the standby instance becomes the primary.
- B. Use Backtrack to rewind the DB instance to 14:04.
- C. Promote the instance's read replica to a standalone instance.
- D. Restore the DB instance to a point in time of 14:04 as a new instance and point the application at it.

---

### Q17
**Task:** 3.3 · **Difficulty:** easy

A QA team needs a full copy of a 20 TiB Amazon Aurora MySQL production cluster several times a week to test schema changes. The copy must be ready within minutes, must not affect production performance, and should use as little extra storage as possible. Which solution meets these requirements?

- A. Create an Aurora clone of the production cluster.
- B. Take a manual snapshot and restore it to a new cluster.
- C. Use mysqldump to export the database to Amazon S3 and import it into a new cluster.
- D. Add an Aurora Replica and let the QA team write to it.

---

### Q18
**Task:** 1.3 · **Difficulty:** medium

A company stores payment data in an Amazon RDS for PostgreSQL DB instance. Requirements: all client connections must be encrypted in transit, and only the application tier's EC2 instances may reach the database over the network. Which combination of steps meets these requirements? (Choose two.)

- A. Set the rds.force_ssl parameter to 1 in the DB instance's parameter group.
- B. Allow inbound PostgreSQL traffic in the DB security group only from the application tier's security group.
- C. Attach an IAM policy that denies SQL statements that do not use TLS.
- D. Place the database in a public subnet and restrict access with a network ACL.
- E. Enable Multi-AZ so that traffic between the client and the database is encrypted.

---

### Q19
**Task:** 3.3 · **Difficulty:** medium

A company runs a vendor application on Microsoft SQL Server. The vendor requires a monitoring agent to be installed on the database host's operating system. The company wants AWS to handle automated backups and other routine database management where possible. Which solution meets these requirements?

- A. Amazon RDS for SQL Server with Multi-AZ
- B. Amazon RDS Custom for SQL Server
- C. Babelfish for Aurora PostgreSQL
- D. Amazon Aurora Serverless v2

---

### Q20
**Task:** 3.3 · **Difficulty:** medium

A company wants to move a Microsoft SQL Server application to an open-source-compatible managed database to reduce licensing costs. The application uses T-SQL and the SQL Server client driver, and the team wants to make as few code changes as possible. Which solution meets these requirements?

- A. Amazon RDS for SQL Server Express Edition
- B. Amazon RDS for MySQL with AWS Schema Conversion Tool
- C. Amazon Aurora PostgreSQL with Babelfish turned on
- D. Amazon RDS Custom for SQL Server

---

### Q21
**Task:** 2.2 · **Difficulty:** medium

A solutions architect is explaining why Amazon Aurora storage is highly durable. Which statement correctly describes the Aurora storage layer?

- A. Each Aurora instance has its own EBS volume, and the writer synchronously mirrors it to one standby in another Availability Zone.
- B. Data is stored in Amazon S3 and loaded into instance memory when the cluster starts.
- C. Aurora keeps two copies of data in one Availability Zone and backs them up to a second Availability Zone every 5 minutes.
- D. The cluster volume keeps six copies of the data across three Availability Zones and can still accept writes if two copies are lost.

---

### Q22
**Task:** 3.3 · **Difficulty:** medium

An e-commerce company runs Amazon Aurora MySQL with two Aurora Replicas. During flash sales, read traffic increases unpredictably for a few hours and replica CPU exceeds 90%. The company wants read capacity to grow and shrink automatically. Which solution meets these requirements?

- A. Configure Aurora Auto Scaling with a target tracking policy on average Aurora Replica CPU utilization.
- B. Put the Aurora Replicas in an Amazon EC2 Auto Scaling group behind a Network Load Balancer.
- C. Enable RDS storage auto scaling on the cluster.
- D. Schedule a Lambda function to create a read replica every morning and delete it every night.

---

### Q23
**Task:** 3.3 · **Difficulty:** medium

An online store caches product data in Amazon ElastiCache for Valkey in front of Amazon RDS. The application currently uses lazy loading. After price updates, customers sometimes see old prices for several minutes. The business requires that prices shown are always current, while unpopular products should not stay in memory forever. Which caching approach meets these requirements?

- A. Keep lazy loading and increase the cache node size.
- B. Use write-through to update the cache whenever a price is written to the database, and set a TTL on keys.
- C. Use lazy loading with a longer TTL on all keys.
- D. Replace ElastiCache with an RDS read replica for product reads.

---

### Q24
**Task:** 3.3 · **Difficulty:** medium

A web application runs on EC2 instances in an Auto Scaling group behind an Application Load Balancer. Session data is stored in instance memory, so users are logged out when scale-in terminates an instance. The company wants the web tier to be stateless and session reads to have sub-millisecond latency. Which solution meets these requirements?

- A. Enable sticky sessions on the ALB target group.
- B. Store session data on an Amazon EBS volume attached to each instance.
- C. Store session data in Amazon ElastiCache for Valkey with a TTL on each session key.
- D. Store session data on each instance's instance store volume.

---

### Q25
**Task:** 1.3 · **Difficulty:** medium

A company must rotate the master user password of its Amazon RDS for MySQL DB instance automatically and must not store the password in application code. The company wants the LEAST operational overhead. Which solution meets these requirements?

- A. Store the password in AWS Systems Manager Parameter Store as a SecureString and write a Lambda function to change it every 30 days.
- B. Store the password in an encrypted Amazon S3 object and rotate it with a scheduled script.
- C. Enable IAM policies that force password changes for the master user.
- D. Configure RDS to manage the master user password in AWS Secrets Manager with automatic rotation, and have applications retrieve it from Secrets Manager.

---

### Q26
**Task:** 2.2 · **Difficulty:** hard

A company runs a write-heavy application on Amazon RDS for PostgreSQL. It needs automatic failover that typically completes in under 35 seconds, and it wants its standby capacity to also serve read queries through a reader endpoint. The company wants to stay on RDS for PostgreSQL. Which deployment option meets these requirements?

- A. A Multi-AZ DB instance deployment with one standby
- B. A Multi-AZ DB cluster deployment with two readable standby instances
- C. An Aurora global database with one secondary Region
- D. A Single-AZ DB instance with two read replicas in other Availability Zones

---

### Q27
**Task:** 4.3 · **Difficulty:** medium

A company's Amazon Aurora PostgreSQL cluster runs an I/O-intensive workload. Cost reports show that I/O charges are about 40% of the cluster's total monthly Aurora cost, and the amount varies widely month to month. The company wants lower and more predictable costs without changing the application. Which solution meets these requirements?

- A. Purchase Reserved Instances for the Aurora instances.
- B. Migrate the database to Amazon RDS for PostgreSQL on gp3 storage.
- C. Change the cluster storage configuration to Aurora I/O-Optimized.
- D. Add Aurora Replicas to spread the I/O load.

---

### Q28
**Task:** 2.2 · **Difficulty:** medium

A developer ran a faulty UPDATE against a production Amazon Aurora MySQL DB cluster 10 minutes ago. Backtrack is enabled with a 24-hour window. The company wants to return the database to its earlier state as quickly as possible without creating a new cluster or changing endpoints. Which solution meets these requirements?

- A. Backtrack the DB cluster to a time just before the UPDATE.
- B. Restore the cluster to a point in time before the UPDATE.
- C. Create an Aurora clone and point the application at it.
- D. Fail over to an Aurora Replica.

---

### Q29
**Task:** 3.3 · **Difficulty:** easy

A company stores product reviews in an Amazon Aurora MySQL database. Analysts want to classify each review's sentiment directly from SQL queries. The company has no machine learning expertise. Which solution meets these requirements with the LEAST effort?

- A. Export the reviews to Amazon S3 nightly and train a custom model in Amazon SageMaker AI.
- B. Use Aurora machine learning to call Amazon Comprehend from SQL.
- C. Write a stored procedure that scores reviews using keyword lists.
- D. Stream changes to Amazon OpenSearch Service and use its sentiment plugin.

---

### Q30
**Task:** 1.3 · **Difficulty:** medium

A regulated company must keep backups of its Amazon Aurora PostgreSQL database for 7 years and wants backup schedules and retention to be managed centrally with other AWS resources. Which solution meets these requirements?

- A. Set the Aurora automated backup retention period to 7 years.
- B. Enable Backtrack with a 7-year window.
- C. Create an Aurora Replica in another Region and keep it running for 7 years.
- D. Create an AWS Backup plan that takes Aurora snapshots on a schedule with a 7-year retention rule.

---

### Q31
**Task:** 3.3 · **Difficulty:** hard

An Amazon RDS for MySQL DB instance runs at 90% CPU, almost entirely from read queries. Most reads request the same few thousand product pages, which change only a few times per day. The remaining reads are varied reporting queries that can tolerate a few seconds of lag. The company wants to lower latency and DB load without upsizing the instance. Which combination of actions meets these requirements? (Choose two.)

- A. Cache product page query results in Amazon ElastiCache using lazy loading with a TTL.
- B. Create a read replica and send the reporting queries to it.
- C. Convert the instance to Multi-AZ so the standby shares the read load.
- D. Place Amazon RDS Proxy in front of the instance to cache query results.
- E. Increase provisioned IOPS on the instance's storage.

---

### Q32
**Task:** 1.3 · **Difficulty:** medium

A company stores session tokens in an Amazon ElastiCache for Valkey cluster. A compliance review requires that clients authenticate to the cache and that data is encrypted between clients and the cache. Which solution meets these requirements?

- A. Enable in-transit encryption (TLS) and require authentication with an AUTH token or RBAC users.
- B. Attach an IAM policy that denies elasticache:* to everyone except the application role.
- C. Restrict the cache's security group to the application's security group.
- D. Enable encryption at rest with an AWS KMS key.

---

### Q33
**Task:** 2.2 · **Difficulty:** medium

A company runs Amazon RDS for MySQL in us-west-2. For disaster recovery it needs a copy of the database in us-east-1 that can be promoted to a standalone writable database. An RPO of a few minutes is acceptable, and the copy should serve local reads in us-east-1 in the meantime. Which solution is MOST cost-effective?

- A. Migrate to Amazon Aurora and create an Aurora global database.
- B. Copy manual snapshots to us-east-1 every hour.
- C. Create a cross-Region read replica in us-east-1 and promote it during a disaster.
- D. Enable Multi-AZ with the standby in us-east-1.

---

### Q34
**Task:** 3.3 · **Difficulty:** easy

An application writes a user's profile update to an Amazon RDS for PostgreSQL primary instance and immediately reads the profile back from a read replica. Occasionally the read returns the old profile. What is the cause?

- A. The read replica uses a different storage type from the primary.
- B. Read replicas use asynchronous replication, so reads can be eventually consistent.
- C. Read replicas cache query results for 60 seconds.
- D. Multi-AZ is not enabled on the primary instance.

---

### Q35
**Task:** 2.2 · **Difficulty:** hard

An application connects to an Amazon RDS for MySQL Multi-AZ DB instance. During failover tests the application keeps trying the old primary for more than a minute because of DNS caching in its connection library. The company wants faster recovery with no application code changes beyond the connection endpoint. Which solution meets these requirements?

- A. Lower the TTL of the RDS endpoint record in Amazon Route 53.
- B. Convert the Multi-AZ deployment to a read replica configuration.
- C. Use the IP address of the primary instance instead of its DNS name.
- D. Connect the application through Amazon RDS Proxy.

---

### Q36
**Task:** 1.3 · **Difficulty:** easy

A team is planning to use Amazon RDS Proxy. Which statement about RDS Proxy is correct?

- A. A proxy can be reached only from within a VPC or from networks connected to that VPC; it cannot be made publicly accessible.
- B. A proxy can be made public with an internet-facing endpoint for clients on the internet.
- C. A proxy caches query results to reduce reads on the database.
- D. A proxy supports every RDS engine, including RDS for Oracle and RDS for Db2.

---

### Q37
**Task:** 4.3 · **Difficulty:** medium

A ticketing company's Aurora MySQL writer is sized for a peak that happens a few times per month when concerts go on sale. The rest of the time CPU stays below 10%. Load spikes arrive with little warning. The company wants to reduce cost without risking performance during spikes. Which solution is MOST cost-effective?

- A. Downsize the provisioned writer and scale it up manually before each sale.
- B. Purchase Reserved Instances for the current peak-sized instance.
- C. Change the writer to an Aurora Serverless v2 instance with a maximum capacity that covers the peak.
- D. Add three Aurora Replicas to absorb the spikes.

---

### Q38
**Task:** 2.2 · **Difficulty:** medium

An Aurora PostgreSQL cluster has four Aurora Replicas of different sizes. The company wants a specific large replica in another Availability Zone to be promoted first if the writer fails. How can a solutions architect achieve this?

- A. Add the large replica to a custom endpoint named "failover".
- B. Assign the large replica the highest-priority failover tier (tier 0) and the others lower-priority tiers.
- C. Delete the other replicas so only the large one can be promoted.
- D. Enable Aurora Auto Scaling for the replicas.

---

### Q39
**Task:** 3.3 · **Difficulty:** hard

A company uses an Aurora MySQL global database with its primary cluster in us-east-1 and a secondary cluster in ap-southeast-2. An application in ap-southeast-2 reads locally but occasionally needs to write a small amount of data. The company does not want to manage a separate connection to us-east-1. Which solution meets these requirements with the LEAST application change?

- A. Promote the secondary cluster so that both Regions accept writes.
- B. Create an Aurora Replica in ap-southeast-2 and send writes to it.
- C. Use AWS DMS to replicate writes from ap-southeast-2 to us-east-1.
- D. Enable write forwarding on the secondary cluster so that it forwards writes to the primary.

---

### Q40
**Task:** 3.3 · **Difficulty:** medium

A company is migrating a 4 TB on-premises MySQL database to Amazon Aurora MySQL. The team has created a physical backup of the database with Percona XtraBackup. The company wants the fastest way to create the Aurora cluster from this backup. Which solution meets these requirements?

- A. Upload the XtraBackup files to Amazon S3 and restore a new Aurora MySQL DB cluster from the S3 bucket.
- B. Copy the backup files to an EBS volume and attach it to the Aurora writer instance.
- C. Use mysqldump to create a logical export and import it through the writer endpoint.
- D. Restore the backup onto an RDS for MySQL instance and enable Multi-AZ.

---

### Q41
**Task:** 2.2 · **Difficulty:** easy

A company runs Amazon RDS for MySQL in a Multi-AZ DB instance deployment. Which events cause RDS to fail over automatically to the standby? (Choose two.)

- A. The Availability Zone of the primary instance becomes unavailable.
- B. The primary instance's underlying host or storage fails.
- C. Replica lag on a cross-Region read replica exceeds 60 seconds.
- D. A long-running query blocks other sessions.
- E. Average CPU utilization on the primary exceeds 80%.

---

### Q42
**Task:** 3.3 · **Difficulty:** medium

A company is launching a new API whose traffic is hard to predict. It needs an in-memory cache with Multi-AZ availability, and the team does not want to choose node types, shard counts, or scale the cache manually. Which solution meets these requirements with the LEAST operational overhead?

- A. A node-based ElastiCache for Memcached cluster with Auto Discovery
- B. A node-based ElastiCache for Valkey cluster with cluster mode enabled and manual resharding
- C. Amazon ElastiCache Serverless for Valkey
- D. A self-managed Valkey cluster on EC2 instances in an Auto Scaling group

---

### Q43
**Task:** 4.3 · **Difficulty:** medium

A company runs several node-based Amazon ElastiCache for Redis OSS clusters 24/7 with a steady load. Change control requires the clusters to keep the same engine, engine version and node types for at least the next 3 years. The finance team asks for lower cache costs. Which solution is MOST cost-effective?

- A. Replace the caches with Amazon RDS for MySQL read replicas.
- B. Move the caches to ElastiCache for Memcached.
- C. Purchase 3-year ElastiCache reserved nodes for the current node types.
- D. Upgrade the clusters to ElastiCache for Valkey.

---

### Q44
**Task:** 2.2 · **Difficulty:** medium

An application uses a three-node ElastiCache for Memcached cluster to cache database queries. When a node failed last week, cached data on that node was lost and a surge of cache misses overloaded the database. The company wants the cache to survive a node or Availability Zone failure. Which solution meets these requirements?

- A. Migrate to ElastiCache for Valkey with replicas in multiple Availability Zones and automatic failover enabled.
- B. Add two more Memcached nodes to the cluster.
- C. Enable Memcached Auto Discovery in the client.
- D. Enable encryption at rest on the Memcached cluster.

---

### Q45
**Task:** 3.3 · **Difficulty:** medium

An application connects to an Amazon Aurora PostgreSQL cluster with three Aurora Replicas. Aurora Auto Scaling sometimes adds more replicas. The application must spread read connections across all available replicas, including new ones, without code changes when replicas are added. Which endpoint should the application use for reads?

- A. The cluster (writer) endpoint
- B. The reader endpoint
- C. The instance endpoint of each replica
- D. A custom endpoint that lists the three original replicas as static members

---

### Q46
**Task:** 1.3 · **Difficulty:** hard

A company has an Amazon RDS for PostgreSQL DB instance in us-east-1 that is encrypted with an AWS KMS customer managed key. The company wants to create a cross-Region read replica in eu-central-1. Which statements about the replica's encryption are correct? (Choose two.)

- A. The company must specify a KMS key that exists in eu-central-1 for the replica.
- B. The replica can be created unencrypted to reduce cost.
- C. The replica will be encrypted.
- D. The replica uses the us-east-1 key directly by referencing its ARN.
- E. Encryption must be turned off on the source before a cross-Region replica can be created.

---

### Q47
**Task:** 2.2 · **Difficulty:** hard

A company runs an Aurora global database with its primary cluster in us-east-1 and a secondary cluster in us-west-2. For a planned maintenance exercise, the company wants to make us-west-2 the primary Region with no data loss and keep the global database topology intact. Which action meets these requirements?

- A. Remove the secondary cluster from the global database and promote it to a standalone cluster.
- B. Perform a global database failover to us-west-2.
- C. Perform a global database switchover to us-west-2.
- D. Take a snapshot in us-east-1, copy it to us-west-2, and restore it.

---

### Q48
**Task:** 3.3 · **Difficulty:** medium

A company is designing a MySQL-compatible database that is expected to grow beyond 100 TiB. It needs up to 15 read replicas with replication lag usually well under 100 ms, and it does not want each replica to hold its own separate copy of storage. Which solution meets these requirements?

- A. Amazon RDS for MySQL with 15 read replicas
- B. Amazon RDS for MySQL Multi-AZ DB cluster
- C. MySQL on EC2 instances with EBS io2 Block Express volumes
- D. Amazon Aurora MySQL

---

### Q49
**Task:** 4.3 · **Difficulty:** easy

A company runs a production Amazon RDS for PostgreSQL Multi-AZ DB instance 24 hours a day with steady load. The company expects to keep it for at least 3 years and will not change the instance class. Which purchasing option is MOST cost-effective?

- A. Reserved DB instances for a 3-year term
- B. On-Demand DB instances
- C. A Database Savings Plan with a 1-year term, renewed each year
- D. Spot Instances

---

### Q50
**Task:** 1.3 · **Difficulty:** hard

A company's AWS Lambda functions connect to an Amazon Aurora MySQL cluster. The security team requires IAM-based authentication for all database connections, and database credentials must never be stored in Lambda code or configuration. The functions also suffer from connection exhaustion. Which solution meets all requirements?

- A. Enable IAM database authentication on the cluster and increase max_connections.
- B. Create an RDS Proxy that requires IAM authentication and retrieves the database credentials from AWS Secrets Manager.
- C. Store the credentials in Lambda environment variables and connect through the reader endpoint.
- D. Cache the credentials in ElastiCache and connect directly to the writer endpoint.

---

### Q51
**Task:** 2.2 · **Difficulty:** hard

A company uses an Amazon RDS for MySQL read replica to serve a business-critical reporting application. The reporting application must stay available even if the Availability Zone hosting the read replica fails, without anyone promoting or recreating instances. Which solution meets these requirements?

- A. Create a second read replica in the same Availability Zone as the first.
- B. Enable Multi-AZ on the source DB instance.
- C. Enable Multi-AZ on the read replica.
- D. Enable automated backups on the read replica.

---

### Q52
**Task:** 1.3 · **Difficulty:** medium

An auditor requires a record of which database users ran which SQL statements against an Amazon RDS for MySQL DB instance, retained for 1 year and searchable. Which solution meets these requirements?

- A. Enable AWS CloudTrail for Amazon RDS.
- B. Enable VPC Flow Logs on the DB subnet.
- C. Enable Enhanced Monitoring on the DB instance.
- D. Enable the MariaDB Audit Plugin through an option group and publish the audit log to Amazon CloudWatch Logs with 1-year retention.

---

### Q53
**Task:** 2.2 · **Difficulty:** medium

A global media application uses ElastiCache for Valkey in us-east-1. Users in Europe see high latency on cache reads, and the company wants the cache to be recoverable in another Region if us-east-1 fails. Which solution meets these requirements with the LEAST operational overhead?

- A. Use an ElastiCache Global Datastore with a secondary cluster in eu-west-1.
- B. Create a separate cache in eu-west-1 and have the application write every item to both caches.
- C. Take daily ElastiCache backups and copy them to eu-west-1.
- D. Put the cache behind a Network Load Balancer and use Global Accelerator.

---

### Q54
**Task:** 2.2 · **Difficulty:** hard

Which statements correctly describe Amazon Aurora Global Database? (Choose three.)

- A. Secondary clusters serve low-latency reads to applications in their own Regions.
- B. Each secondary cluster natively accepts writes and resolves conflicts with the primary.
- C. Replication uses the storage layer and typically lags by less than 1 second.
- D. A global database can have up to 15 secondary Regions.
- E. A secondary Region can be promoted, typically with an RTO of under 1 minute.
- F. Replication requires an AWS DMS task for each secondary Region.

---

### Q55
**Task:** 2.2 · **Difficulty:** easy

A team is comparing backup behavior between Amazon RDS for MySQL and Amazon Aurora MySQL. Which statement about Aurora automated backups is correct?

- A. Aurora automated backups can be turned off by setting the retention period to 0.
- B. Aurora automated backups are always on, with a retention period from 1 to 35 days.
- C. Aurora automated backups are kept until the cluster is deleted, with no retention limit.
- D. Aurora takes automated backups only during the backup window and cannot restore to a point in time.

---

### Q56
**Task:** 4.3 · **Difficulty:** medium

A company runs an Amazon Aurora PostgreSQL cluster with a provisioned writer. Heavy reporting runs only during the last three days of each month. The rest of the month, read traffic is very low. The company wants a reader that handles month-end reporting automatically while costing as little as possible the rest of the month. Which solution meets these requirements?

- A. Add a large provisioned Aurora Replica and keep it running all month.
- B. Create a cross-Region read replica for reporting.
- C. Add an Aurora Serverless v2 reader instance to the existing provisioned cluster.
- D. Convert the writer to a larger provisioned instance class at month end.

---

### Q57
**Task:** 3.3 · **Difficulty:** medium

A company wants to cache rendered HTML fragments for its website. The cache will run on large multi-core nodes, losing cached data on node failure is acceptable, and the company wants the simplest key-value cache with no replication or persistence features. Which solution is MOST appropriate?

- A. ElastiCache for Valkey with cluster mode enabled and two replicas per shard
- B. Amazon RDS for MySQL with the MEMORY storage engine
- C. ElastiCache for Redis OSS with AOF persistence
- D. ElastiCache for Memcached

---

### Q58
**Task:** 1.3 · **Difficulty:** medium

A company is creating an Amazon RDS for PostgreSQL DB instance for an internal application that runs on EC2 instances in the same VPC. The database must not be reachable from the internet. Which configuration meets this requirement?

- A. Use a DB subnet group with private subnets only and set Publicly accessible to No.
- B. Use public subnets and set Publicly accessible to Yes, protected by a strong master password.
- C. Use public subnets and enable IAM database authentication.
- D. Use private subnets and attach an Elastic IP address to the DB instance.

---

### Q59
**Task:** 2.2 · **Difficulty:** medium

A company must perform a major engine version upgrade of its Amazon RDS for MySQL production database. It wants to test the upgraded version against a copy that stays in sync with production and then switch over with downtime typically under a minute, without changing the application's endpoint. Which solution meets these requirements?

- A. Create a read replica, upgrade it, promote it, and update the application's connection string.
- B. Use an Amazon RDS Blue/Green Deployment, upgrade the green environment, test it, and switch over.
- C. Modify the production instance with Apply immediately to upgrade the engine version.
- D. Take a snapshot, restore it, upgrade the restored instance, and update DNS records manually.

---

### Q60
**Task:** 3.3 · **Difficulty:** medium

A company's PostgreSQL application depends on a custom-compiled PostgreSQL extension that is not on the list of extensions supported by Amazon RDS. The team needs root access to the operating system to install it. Which solution meets these requirements?

- A. Amazon RDS for PostgreSQL with a custom parameter group
- B. Amazon RDS Custom for PostgreSQL
- C. PostgreSQL installed on Amazon EC2 instances managed by the team
- D. Amazon Aurora PostgreSQL with Babelfish

---

### Q61
**Task:** 4.3 · **Difficulty:** hard

A company runs Amazon RDS for MySQL on db.r6g instances in one AWS Region. The workload is steady 24/7, and the company will keep the same engine, instance family and Region for at least the next 3 years. It wants the largest commitment-based discount. Which purchasing option meets these requirements?

- A. A Database Savings Plan with a 1-year hourly commitment
- B. Compute Savings Plans
- C. On-Demand pricing with Aurora Serverless v2 scale to zero
- D. 3-year RDS Reserved Instances for the current instance family

---

### Q62
**Task:** 2.2 · **Difficulty:** medium

A company is moving a read-heavy application to Amazon RDS for MySQL. The database must fail over automatically within the Region without application changes, and read capacity must scale beyond what one instance provides. Which combination of features meets these requirements? (Choose two.)

- A. Increase the automated backup retention period to 35 days.
- B. Enable storage auto scaling.
- C. Enable a Multi-AZ deployment.
- D. Create read replicas and send read queries to them.
- E. Add an ElastiCache for Memcached cluster to provide database failover.

---

### Q63
**Task:** 1.3 · **Difficulty:** easy

Which statements about Amazon RDS encryption at rest are correct? (Choose two.)

- A. Encryption can be enabled on an existing DB instance at any time by modifying it.
- B. It encrypts the underlying storage, automated backups, snapshots and read replicas.
- C. Applications must be changed to decrypt data returned by queries.
- D. It is available only for Amazon Aurora.
- E. It uses AWS KMS keys.

---

### Q64
**Task:** 2.2 · **Difficulty:** medium

A company uses an Aurora global database. After each switchover between Regions, application teams must update their connection strings to the new primary cluster's writer endpoint, which slows recovery. Which solution removes this manual step?

- A. Configure applications to use the global database's global writer endpoint.
- B. Configure applications to use the reader endpoint of the secondary cluster.
- C. Create an Aurora custom endpoint that includes the writers of both Regions.
- D. Place an Application Load Balancer in front of both clusters.

---

### Q65
**Task:** 3.3 · **Difficulty:** easy

A team is sizing an Aurora Serverless v2 database. What does one Aurora capacity unit (ACU) represent?

- A. One provisioned vCPU with no memory allocation
- B. Approximately 2 GiB of memory with corresponding CPU and networking
- C. 1 million I/O requests per month
- D. 10 GiB of cluster storage

---

### Q66
**Task:** 3.3 · **Difficulty:** medium

A company must move its Amazon RDS for PostgreSQL Multi-AZ DB instance to a larger instance class because of growing CPU use. The company wants to minimize downtime. Which statement describes how RDS handles this change?

- A. RDS cannot change the instance class; the company must migrate to a new instance with AWS DMS.
- B. RDS adds CPU without restarting by enabling storage auto scaling.
- C. RDS modifies the standby first, fails over to it, and then modifies the old primary, so downtime is limited to the failover.
- D. RDS requires a snapshot restore into the new instance class and a new endpoint.

---

### Q67
**Task:** 3.3 · **Difficulty:** medium

A developer is evaluating the lazy loading (cache-aside) strategy for Amazon ElastiCache. Which statements about lazy loading are correct? (Choose three.)

- A. Only data that the application actually requests is stored in the cache.
- B. A cache miss adds latency because the application must query the database and then write to the cache.
- C. Cached data can never be stale.
- D. Every database write also updates the cache.
- E. If a cache node fails, the application still works and repopulates the cache from the database on misses.
- F. It requires database triggers to populate the cache.

---

### Q68
**Task:** 4.3 · **Difficulty:** medium

An Amazon RDS for PostgreSQL db.r6g.4xlarge instance is CPU-bound. Analysis shows that 70% of queries are identical lookups of reference data that changes once a day. The team proposes doubling the instance size. Which solution is MOST cost-effective?

- A. Change to db.r6g.8xlarge.
- B. Change storage to Provisioned IOPS SSD.
- C. Enable Multi-AZ to spread the load across two instances.
- D. Cache the reference data in Amazon ElastiCache with lazy loading and a TTL, and keep the current instance size.

---

### Q69
**Task:** 1.3 · **Difficulty:** medium

Containers on Amazon ECS use task IAM roles. They need to connect to an Amazon ElastiCache for Valkey cache. The security team wants the containers to authenticate with their IAM identities rather than shared passwords. Which solution meets this requirement?

- A. Enable in-transit encryption, create an ElastiCache user with IAM authentication mode, and have the containers generate IAM auth tokens using their task roles.
- B. Attach an IAM policy to the task role that allows elasticache:DescribeCacheClusters.
- C. Store an AUTH token in AWS Secrets Manager and grant the task role access to it.
- D. Restrict the cache security group to the ECS tasks' security group.

---

### Q70
**Task:** 2.2 · **Difficulty:** easy

A company restores an Amazon RDS for MySQL DB instance from a manual snapshot after data corruption. What must the company do so that the application uses the restored data?

- A. Nothing; the restore overwrites the original instance in place and keeps its endpoint.
- B. Point the application at the new DB instance's endpoint (or rename instances so the new one takes the old identifier).
- C. Promote the restored instance to primary in the Multi-AZ configuration.
- D. Attach the restored EBS volume to the original DB instance.

---

### Q71
**Task:** 2.2 · **Difficulty:** hard

A company runs Amazon RDS for PostgreSQL in eu-west-1. It needs a disaster recovery plan for eu-north-1 with an RPO of minutes, but it does not want to pay for a running DB instance in eu-north-1 until a disaster happens. Which combination of steps meets these requirements? (Choose two.)

- A. Enable cross-Region automated backup replication to eu-north-1.
- B. Create a cross-Region read replica in eu-north-1.
- C. During a disaster, perform a point-in-time restore in eu-north-1 from the replicated backups.
- D. Enable Multi-AZ on the eu-west-1 instance.
- E. Migrate to an Aurora global database with a secondary cluster in eu-north-1.

---

### Q72
**Task:** 3.3 · **Difficulty:** hard

An order service writes to an Amazon Aurora MySQL cluster. During flash sales, write bursts exceed what the largest writer instance class can absorb, and requests time out. Outside these bursts, the write load is moderate. Reads are already offloaded to Aurora Replicas, and the business accepts orders being written to the database within a few minutes. Which solution handles the bursts MOST cost-effectively?

- A. Add more Aurora Replicas and use the reader endpoint.
- B. Create an Aurora global database and use write forwarding from the secondary Regions.
- C. Send incoming orders to an Amazon SQS queue and have consumers write them to Aurora at a rate the writer can sustain.
- D. Place Amazon RDS Proxy in front of the writer.

---
