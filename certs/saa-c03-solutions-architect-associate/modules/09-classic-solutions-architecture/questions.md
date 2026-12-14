# Questions: Classic Solutions Architecture and Elastic Beanstalk

SAA-C03 · Module 09 · 36 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.2 · **Difficulty:** easy

A startup runs a stateless public API on a single Amazon EC2 instance that has an Elastic IP address. Traffic is growing, and the company now needs the API to keep working if an instance or an entire Availability Zone fails. Which solution meets these requirements?

- A. Move the instance to a larger instance type and keep the Elastic IP address attached.
- B. Place the instances in an Auto Scaling group that spans at least two Availability Zones behind an Application Load Balancer.
- C. Launch a second instance in the same Availability Zone and remap the Elastic IP address to it with a script when the first instance fails.
- D. Create an AMI of the instance every hour and launch a replacement from the AMI when the instance fails.

---

### Q2
**Task:** 2.1 · **Difficulty:** medium

A company serves a web application from five EC2 instances. An Amazon Route 53 record set contains the five public IP addresses as A records with a TTL of 1 hour. When the operations team terminates an unhealthy instance, some users get connection errors for up to an hour. The team also wants to add and remove instances automatically. What should a solutions architect recommend?

- A. Lower the TTL of the A records to 60 seconds and update the records from a cron job.
- B. Attach Elastic IP addresses to the instances and reuse them when an instance is replaced.
- C. Use a Route 53 multivalue answer routing policy with one record per instance and no health checks.
- D. Put the instances in an Auto Scaling group behind an Application Load Balancer and point a Route 53 alias record at the load balancer.

---

### Q3
**Task:** 2.1 · **Difficulty:** medium

An online retailer runs its storefront on an Auto Scaling group behind an Application Load Balancer. Shopping carts are kept in each instance's memory. When the group scales in, customers lose their carts. The company wants carts to survive any instance being terminated, with sub-millisecond reads, and without managing database servers. Which solution meets these requirements?

- A. Store the session data in an Amazon ElastiCache for Valkey cluster and keep only a session ID in a browser cookie.
- B. Enable duration-based sticky sessions on the Application Load Balancer target group.
- C. Store each user's cart on the instance's Amazon EBS volume and take EBS snapshots every 5 minutes.
- D. Store session files in an Amazon EFS file system mounted on all instances using the Max I/O performance mode.

---

### Q4
**Task:** 2.1 · **Difficulty:** easy

A legacy web application stores user session data in server memory. It is being moved to EC2 instances behind an Application Load Balancer. The team needs a quick fix so that each user keeps hitting the same instance, and they cannot change the application code this month. What should the team do?

- A. Use a Network Load Balancer with cross-zone load balancing turned off.
- B. Configure Route 53 latency-based routing for each instance.
- C. Enable sticky sessions (session affinity) on the ALB target group.
- D. Configure the Auto Scaling group to use the OldestInstance termination policy.

---

### Q5
**Task:** 3.2 · **Difficulty:** medium

A product catalog application uses an Amazon RDS for PostgreSQL DB instance. Read traffic is 90% of the load and keeps growing. The CPU of the DB instance is already high on the largest instance class the company is willing to pay for. The application can tolerate data that is a few seconds old, and the developers can change the database endpoint used for read queries. Which solution scales reads with the LEAST effort?

- A. Convert the DB instance to a Multi-AZ deployment with one standby and send read queries to the standby.
- B. Add an Amazon ElastiCache cluster and rewrite the data access layer to use a write-through caching strategy.
- C. Migrate the database to Amazon DynamoDB and enable DynamoDB Accelerator (DAX).
- D. Create RDS read replicas and send read queries to the replicas.

---

### Q6
**Task:** 2.2 · **Difficulty:** medium

A company runs a WordPress site on three EC2 instances in an Auto Scaling group across three Availability Zones, with an Aurora MySQL database. Images uploaded by editors are saved to each instance's Amazon EBS root volume. Visitors often get broken image links depending on which instance serves them. What should a solutions architect do to fix this with the LEAST operational overhead?

- A. Mount an Amazon EFS file system on all instances and store the uploads directory on it.
- B. Use EBS Multi-Attach to attach one io2 volume to all three instances.
- C. Run a cron job on each instance that uses rsync to copy new images to the other instances every minute.
- D. Store the images in the Aurora database as BLOB columns.

---

### Q7
**Task:** 3.2 · **Difficulty:** medium

An Auto Scaling group launches instances from a base Amazon Linux AMI. A user data script installs about 40 packages, compiles a runtime and downloads the application, so new instances take 15 minutes to pass health checks. During traffic spikes the group can't add capacity fast enough. Which change will MOST reduce the time for new instances to become healthy?

- A. Increase the health check grace period of the Auto Scaling group to 20 minutes.
- B. Switch the launch template to a larger instance type so the script runs faster.
- C. Create a golden AMI that already contains the packages, runtime and application, and keep only environment-specific settings in user data.
- D. Move the user data script into an AWS Systems Manager Run Command document that runs after launch.

---

### Q8
**Task:** 3.2 · **Difficulty:** easy

A development team has built a Python web application. The team wants to deploy it on AWS with load balancing, Auto Scaling and health monitoring handled for them. The developers only want to upload their code, but they still want to be able to see and adjust the underlying EC2 instances if needed. Which service should they use?

- A. AWS CloudFormation
- B. AWS Elastic Beanstalk
- C. Amazon Lightsail
- D. AWS Lambda

---

### Q9
**Task:** 2.1 · **Difficulty:** medium

A media company runs a web application on AWS Elastic Beanstalk. Some user requests trigger video transcoding that takes 5 to 10 minutes, and these requests time out at the load balancer and slow down the rest of the site. The company wants the web tier to stay responsive and the transcoding work to scale on its own. What should a solutions architect recommend?

- A. Increase the load balancer idle timeout to 15 minutes and switch to larger instances.
- B. Publish transcoding requests to an Amazon SNS topic that is subscribed to the web server environment.
- C. Run the transcoding inside the web server environment and use the immutable deployment policy.
- D. Create an Elastic Beanstalk worker environment and have the web tier send transcoding jobs to the worker environment's Amazon SQS queue.

---

### Q10
**Task:** 2.2 · **Difficulty:** medium

A company deploys a new version of its production application on AWS Elastic Beanstalk every week. The environment runs 10 instances. The company requires that the application never runs with fewer than 10 instances in service during a deployment, and it wants to keep additional cost during the deployment as low as possible. Which deployment policy should be used?

- A. Rolling with additional batch
- B. Rolling
- C. All at once
- D. Immutable

---

### Q11
**Task:** 2.2 · **Difficulty:** medium

A financial services company deploys to an AWS Elastic Beanstalk load-balanced environment. A past failed deployment left some instances running a broken version, and the rollback took over an hour. The company now wants every deployment to go to fresh instances, and if the new version fails health checks, the rollback must be as fast as possible. Which deployment policy meets these requirements?

- A. Rolling
- B. All at once
- C. Immutable
- D. Rolling with additional batch

---

### Q12
**Task:** 2.2 · **Difficulty:** medium

A company runs an application on AWS Elastic Beanstalk behind an Application Load Balancer. For each release, the company wants to send 10% of production traffic to the new version for 30 minutes. If the new instances become unhealthy during that time, traffic must return to the old version automatically. Which approach meets these requirements with the LEAST operational overhead?

- A. Create a second environment and use Route 53 weighted records that an engineer adjusts by hand.
- B. Use the traffic-splitting deployment policy with a 10% split and a 30-minute evaluation time.
- C. Use the rolling deployment policy with a batch size of 10%.
- D. Use the immutable deployment policy and add a 30-minute pause in the deployment script.

---

### Q13
**Task:** 2.2 · **Difficulty:** hard

A company runs a production application on an AWS Elastic Beanstalk environment that includes an Amazon RDS DB instance created by Elastic Beanstalk. The company must move to a new platform branch that can't be applied in place. The QA team must test the new environment against the production data before cutover, and the cutover must be reversible within minutes. Which combination of steps should a solutions architect take? (Choose two.)

- A. Use the all-at-once deployment policy to deploy to the existing environment during a maintenance window.
- B. Decouple the database: take a snapshot, restore it as an RDS instance outside Elastic Beanstalk, and point the application at it through environment properties.
- C. Terminate the existing environment and recreate it with the new platform branch.
- D. Enable managed platform updates so that the new platform branch is applied automatically.
- E. Launch a new environment on the new platform branch, test it, and then swap the environment URLs (CNAME swap).

---

### Q14
**Task:** 3.2 · **Difficulty:** easy

A developer wants a low-cost AWS Elastic Beanstalk environment for testing feature branches. High availability is not needed, and the developer doesn't want to pay for a load balancer. Which environment type should the developer choose?

- A. A load-balanced environment with a minimum of one instance
- B. A worker environment
- C. A load-balanced environment that uses a Network Load Balancer
- D. A single-instance environment

---

### Q15
**Task:** 2.2 · **Difficulty:** medium

A three-tier application has an Application Load Balancer, EC2 instances in an Auto Scaling group, and an Amazon RDS for MySQL database. Each tier has its own security group. Which inbound rule should the database security group contain to follow least privilege while still allowing new instances launched by Auto Scaling to connect?

- A. Allow TCP 3306 from 0.0.0.0/0.
- B. Allow TCP 3306 from the security group of the Application Load Balancer.
- C. Allow TCP 3306 from the security group of the application instances.
- D. Allow TCP 3306 from each application instance's private IP address, updated by a lifecycle hook.

---

### Q16
**Task:** 3.2 · **Difficulty:** medium

A web application runs on an Auto Scaling group across three Availability Zones. Monitoring for the past year shows that at least 6 instances are always running, and the group scales up to 20 instances during daytime peaks. The application is expected to run for at least 3 more years. Which purchasing approach is the MOST cost-effective while keeping the elasticity?

- A. Cover the 6-instance baseline with a Savings Plan or Reserved Instances and use On-Demand Instances for the rest.
- B. Buy Reserved Instances for 20 instances to cover the peak.
- C. Use only Spot Instances for all capacity, including the baseline.
- D. Use Dedicated Hosts for the baseline and On-Demand Instances for the peak.

---

### Q17
**Task:** 3.2 · **Difficulty:** medium

An application runs on a single EC2 instance. The team has already resized it twice, and it is now on the largest instance type in its family. Every resize caused several minutes of downtime. The application is stateless. What should a solutions architect recommend to handle future growth?

- A. Move to a larger instance family and schedule the resize during a maintenance window.
- B. Scale horizontally by running the application in an Auto Scaling group behind a load balancer.
- C. Add an Elastic IP address so that the resize no longer causes downtime.
- D. Attach additional EBS volumes with Provisioned IOPS to increase capacity.

---

### Q18
**Task:** 3.2 · **Difficulty:** easy

Which AWS service does AWS Elastic Beanstalk use behind the scenes to provision and manage the resources of an environment?

- A. AWS OpsWorks
- B. AWS Systems Manager
- C. AWS Service Catalog
- D. AWS CloudFormation

---

### Q19
**Task:** 2.1 · **Difficulty:** medium

A company uses an AWS Elastic Beanstalk worker environment to process jobs from an Amazon SQS queue. The company also needs to generate a report every night at 02:00 UTC, using the same code base and instances. What is the simplest way to schedule this job?

- A. Create an Amazon EventBridge rule that invokes an AWS Lambda function, which SSHs into a worker instance.
- B. Add a crontab entry to the worker instances through user data.
- C. Add a cron.yaml file to the source bundle that defines the periodic task.
- D. Create a second worker environment with a single instance that runs the report in a loop.

---

### Q20
**Task:** 2.1 · **Difficulty:** hard

A company is refactoring a web application so that the web tier is fully stateless. User sessions must survive the loss of any EC2 instance and must be readable by every instance in the Auto Scaling group. Which services could store the session data? (Choose two.)

- A. An Amazon EBS gp3 volume attached to the first instance in the group
- B. Amazon ElastiCache for Valkey with Multi-AZ replication
- C. The instance store of each EC2 instance
- D. Amazon DynamoDB with Time to Live (TTL) enabled on a session expiry attribute
- E. Application Load Balancer sticky sessions with an application-based cookie

---

### Q21
**Task:** 2.2 · **Difficulty:** medium

A company's AWS Elastic Beanstalk production environment uses the default deployment policy, and every release causes a short outage. The company wants to remove the outage without paying for any additional instances during deployments. Running with fewer instances for a short time is acceptable. Which deployment policy should be used?

- A. Rolling
- B. Immutable
- C. Traffic splitting
- D. All at once

---

### Q22
**Task:** 2.1 · **Difficulty:** easy

A team wants to make its web tier stateless without deploying a server-side session store, so it plans to keep each user's shopping cart in browser cookies. Which consideration applies to this design?

- A. Cookies are encrypted by the Application Load Balancer, so no server-side validation is needed.
- B. Cookies are stored in Amazon CloudFront, which adds latency to every request.
- C. Cookies require sticky sessions to be enabled on the load balancer.
- D. Cookie data can be modified by the client and is limited in size, so the server must validate it and keep it small.

---

### Q23
**Task:** 3.2 · **Difficulty:** hard

A news website runs on EC2 instances in an Auto Scaling group with an Amazon RDS for MySQL database. During breaking news, the same article queries run thousands of times per second, and database CPU reaches 100%. The editors accept that an article may be up to 60 seconds stale. The developers are willing to change the data access code. Which solution provides the lowest read latency and the biggest reduction in database load?

- A. Enable RDS Multi-AZ and route reads to the standby instance.
- B. Add Amazon ElastiCache and use a lazy-loading (cache-aside) pattern with a 60-second TTL.
- C. Increase the Auto Scaling group's maximum size so more instances can query the database.
- D. Enable RDS storage autoscaling and switch to Provisioned IOPS storage.

---

### Q24
**Task:** 2.2 · **Difficulty:** medium

An e-commerce company runs its order database on a Single-AZ Amazon RDS for PostgreSQL DB instance. The company needs the database to fail over automatically if its Availability Zone becomes unavailable, without any changes to the application's connection string. What should a solutions architect do?

- A. Create a cross-Region read replica and promote it manually during an outage.
- B. Take automated snapshots every hour and restore them in another Availability Zone.
- C. Modify the DB instance to a Multi-AZ deployment.
- D. Put Amazon ElastiCache in front of the database to serve reads during an outage.

---

### Q25
**Task:** 3.2 · **Difficulty:** medium

A company creates short-lived test environments several times a day. Each environment needs an Amazon RDS database that holds a 300 GB reference dataset. Loading the dataset with SQL scripts takes 4 hours. How can the company create ready-to-use databases MOST quickly?

- A. Keep a snapshot of a database that has the dataset loaded and restore new DB instances from that snapshot.
- B. Store the SQL scripts in Amazon S3 and run them from EC2 user data.
- C. Create an Amazon EFS file system with the data files and mount it on the RDS instance.
- D. Use a larger DB instance class so that the SQL scripts finish faster.

---

### Q26
**Task:** 2.2 · **Difficulty:** hard

A publisher is moving a WordPress site from one on-premises server to AWS. The site must keep running if an Availability Zone fails, must scale out during traffic spikes, and all web servers must see the same uploaded media files. Which combination of components should a solutions architect include? (Choose three.)

- A. An Amazon Aurora MySQL DB cluster with a replica in a different Availability Zone
- B. An Amazon EBS io2 volume with Multi-Attach shared by all web servers
- C. An Amazon EFS file system with mount targets in each Availability Zone for the wp-content uploads directory
- D. A single EC2 instance with an Elastic IP address and automatic instance recovery
- E. An Application Load Balancer and an Auto Scaling group that span multiple Availability Zones
- F. Instance store volumes on each web server for the uploads directory

---

### Q27
**Task:** 3.2 · **Difficulty:** medium

An Auto Scaling group already launches instances from a golden AMI, but the application still spends 8 minutes loading a large in-memory model at startup before it can serve traffic. The company wants to scale out faster during unpredictable spikes without paying for running idle capacity all day. What should a solutions architect do?

- A. Increase the desired capacity permanently to cover the largest spike.
- B. Use a scheduled scaling action every morning.
- C. Lower the health check grace period to 60 seconds.
- D. Configure a warm pool of pre-initialized stopped instances for the Auto Scaling group.

---

### Q28
**Task:** 3.2 · **Difficulty:** medium

A company has a web application written in a language and framework that AWS Elastic Beanstalk does not provide a managed platform for. The company still wants Elastic Beanstalk to manage capacity, load balancing and health monitoring. What should the company do with the LEAST effort?

- A. Rewrite the application in Java so that it can run on the Tomcat platform.
- B. Package the application as a container image and deploy it with the Elastic Beanstalk Docker platform.
- C. Deploy the application to AWS Lambda with a custom runtime and put it behind Elastic Beanstalk.
- D. Use the Elastic Beanstalk worker tier, which supports any language.

---

### Q29
**Task:** 3.2 · **Difficulty:** easy

A manager asks how AWS Elastic Beanstalk is billed. Which statement is correct?

- A. Elastic Beanstalk charges an hourly fee per environment plus the cost of the underlying resources.
- B. Elastic Beanstalk charges per deployment.
- C. There is no additional charge for Elastic Beanstalk; you pay for the AWS resources it creates, such as EC2 instances and load balancers.
- D. Elastic Beanstalk is billed per application version stored.

---

### Q30
**Task:** 2.2 · **Difficulty:** medium

A company hosts its site on an Application Load Balancer. Users must reach the site at the zone apex, example.com, which is hosted in Amazon Route 53. The ALB's IP addresses change over time. Which record should be created?

- A. An alias A record for example.com that targets the Application Load Balancer
- B. A CNAME record for example.com that points to the ALB DNS name
- C. An A record for example.com that lists the current IP addresses of the ALB
- D. An MX record that points to the ALB DNS name

---

### Q31
**Task:** 2.1 · **Difficulty:** hard

A company uses an AWS Elastic Beanstalk worker environment to process order messages. A few malformed messages cause the application to return HTTP 500 every time. These messages keep being retried, consume worker capacity and are never removed. The company wants failed messages kept for investigation without blocking other work. What should a solutions architect do?

- A. Switch the worker environment's queue to an SQS FIFO queue.
- B. Increase the visibility timeout of the queue to 12 hours.
- C. Change the deployment policy of the worker environment to immutable.
- D. Configure a dead-letter queue for the worker environment's SQS queue with a maximum receive count.

---

### Q32
**Task:** 2.2 · **Difficulty:** medium

A company is moving its customer portal from an Elastic Beanstalk single-instance test environment to production. Production must tolerate the failure of an instance or an Availability Zone. Which configuration should the company use?

- A. A single-instance environment with an Elastic IP address and automatic instance recovery
- B. A load-balanced environment with an Auto Scaling group of at least two instances spread across multiple Availability Zones
- C. A worker environment with an SQS queue in front of the application
- D. A single-instance environment in each of two Regions with Route 53 failover

---

### Q33
**Task:** 3.2 · **Difficulty:** hard

An application uses an Amazon Aurora MySQL cluster. Read traffic is unpredictable: it can triple within minutes and drop back. The company wants read capacity to follow the load automatically, with no change to the application other than using the cluster's reader endpoint. Which solution meets these requirements?

- A. Add an Amazon ElastiCache for Memcached cluster with Auto Discovery.
- B. Create an RDS Proxy in front of the writer instance.
- C. Configure Aurora Auto Scaling for Aurora Replicas with a target-tracking policy on average CPU utilization.
- D. Scale the writer instance vertically with a scheduled AWS Lambda function.

---

### Q34
**Task:** 2.2 · **Difficulty:** medium

A solutions architect is designing the network layout for a public web application that uses an Application Load Balancer and an Auto Scaling group of EC2 instances. The instances must not be reachable directly from the internet. Where should the components be placed?

- A. The ALB in public subnets in multiple Availability Zones, and the EC2 instances in private subnets in the same Availability Zones
- B. The ALB and the EC2 instances in public subnets, with Elastic IP addresses on the instances
- C. The ALB in private subnets and the EC2 instances in public subnets
- D. The ALB in a single public subnet, and the EC2 instances in private subnets in multiple Availability Zones

---

### Q35
**Task:** 2.2 · **Difficulty:** hard

A company is releasing a major rewrite of an application that runs on AWS Elastic Beanstalk. The QA team must run a full test suite against the new version in a production-like environment before any customer traffic reaches it. After cutover, the company must be able to return all traffic to the old version within minutes. The database is already hosted outside Elastic Beanstalk. Which approach should a solutions architect recommend?

- A. Use the traffic-splitting deployment policy with a 50% split.
- B. Use the rolling with additional batch deployment policy and redeploy the old version if needed.
- C. Deploy the new version to a separate environment, test it, and swap the environment URLs; swap back if problems occur.
- D. Use the immutable deployment policy and configure the Auto Scaling group to keep the old instances.

---

### Q36
**Task:** 3.2 · **Difficulty:** medium

An Auto Scaling group takes too long to add healthy instances during traffic surges. Which actions will reduce the time it takes for new instances to start serving traffic? (Choose two.)

- A. Bake the application and its dependencies into a golden AMI used by the launch template.
- B. Move all software installation into the user data script.
- C. Increase the cooldown period of the simple scaling policy.
- D. Add a warm pool of pre-initialized instances to the Auto Scaling group.
- E. Increase the health check grace period.

---
