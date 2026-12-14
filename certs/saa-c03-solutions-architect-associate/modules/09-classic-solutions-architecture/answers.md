# Answers: Classic Solutions Architecture and Elastic Beanstalk

SAA-C03 · Module 09 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** An Auto Scaling group spread over at least two AZs replaces failed instances and keeps capacity in the surviving AZ. The Application Load Balancer health-checks the instances and only sends traffic to healthy ones, which removes the single point of failure.

**Why not the others:**
- A: Vertical scaling still leaves one instance in one AZ, and resizing needs a stop/start, so this adds downtime rather than removing it.
- C: Both instances are in the same AZ, so an AZ failure takes both down. Scripted Elastic IP remapping is also slow and fragile.
- D: Relaunching from an AMI after a failure is a manual recovery with downtime, not high availability.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/auto-scaling-benefits.html

---

### Q2
**Answer:** D

**Why D:** A load balancer gives clients one stable DNS name, and its health checks stop sending traffic to terminated or unhealthy instances right away. The Auto Scaling group adds and removes instances and registers them with the target group. A Route 53 alias record follows the ALB's changing IP addresses.

**Why not the others:**
- A: Clients and resolvers can still cache the old answers, and managing records from cron is fragile. It also doesn't add instances automatically.
- B: Elastic IPs keep addresses stable but don't remove dead instances from DNS answers or add capacity. They also add public IPv4 charges.
- C: Multivalue answer routing without health checks still returns IPs of terminated instances.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-to-elb-load-balancer.html

---

### Q3
**Answer:** A

**Why A:** Keeping session data in ElastiCache makes the web tier stateless: any instance can read the cart by session ID, so scale-in no longer loses data. ElastiCache is a managed in-memory store with sub-millisecond latency, so no database servers have to be managed.

**Why not the others:**
- B: Sticky sessions route a user to the same instance, but the cart is still lost when that instance is terminated.
- C: An EBS volume is attached to one instance, so other instances can't read the cart, and snapshots don't make the data available in real time.
- D: EFS is shared, but file-based sessions have higher latency than an in-memory store and don't meet the sub-millisecond requirement. Max I/O mode adds even more latency.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html

---

### Q4
**Answer:** C

**Why C:** ALB sticky sessions use a cookie to route each user's requests to the same target for a set duration. It is a configuration change on the target group and needs no code change, which fits a quick fix.

**Why not the others:**
- A: Turning off cross-zone load balancing on an NLB changes how traffic is spread across AZs. It doesn't bind a user to an instance.
- B: Latency-based routing chooses a Region, not an individual instance for a user.
- D: The termination policy decides which instance is removed on scale-in. It has nothing to do with routing requests.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html#sticky-sessions

---

### Q5
**Answer:** D

**Why D:** Read replicas use asynchronous replication, which is fine because a few seconds of staleness is acceptable. Each replica adds read capacity, and the only change is sending reads to the replica endpoints. This is less effort than adding a caching layer or migrating databases.

**Why not the others:**
- A: The standby of a classic Multi-AZ DB instance deployment can't serve reads. It exists only for failover.
- B: ElastiCache works but needs a rewrite of the data access layer, which is more effort than pointing reads at replicas.
- C: Migrating from PostgreSQL to DynamoDB is a major redesign of the data model and application.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html

---

### Q6
**Answer:** A

**Why A:** Amazon EFS is a managed NFS file system that many instances in different AZs can mount at the same time, so every instance sees the same uploads. It scales automatically and needs no servers to run.

**Why not the others:**
- B: EBS Multi-Attach works only within one AZ, only with io1/io2, and needs a cluster-aware file system. It can't span three AZs.
- C: An rsync mesh is custom, fragile and only eventually consistent. It adds operational overhead.
- D: Storing images as BLOBs bloats the database and adds load. It also needs WordPress changes.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html

---

### Q7
**Answer:** C

**Why C:** A golden AMI moves the slow installation work to build time. New instances start with everything installed, and user data only applies dynamic settings, which cuts boot time from minutes to seconds.

**Why not the others:**
- A: A longer grace period stops instances being marked unhealthy too early, but it doesn't make them ready any faster.
- B: A bigger instance might shave a little time off compiling, but downloads and installs still dominate, and it raises cost.
- D: Run Command just moves the same installation work to after launch. The instance still isn't ready until it finishes.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIs.html

---

### Q8
**Answer:** B

**Why B:** Elastic Beanstalk deploys web applications from uploaded code and handles capacity provisioning, load balancing, Auto Scaling and health monitoring. The team still has full access to the EC2 instances and other resources it creates.

**Why not the others:**
- A: CloudFormation is infrastructure as code. The team would have to write and maintain the templates for every resource themselves.
- C: Lightsail offers simple VPS bundles, but it is not the managed, upload-your-code service with Auto Scaling that the scenario describes.
- D: Lambda runs functions, not a traditional web application on EC2 instances that the team can inspect and adjust.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/Welcome.html

---

### Q9
**Answer:** D

**Why D:** An Elastic Beanstalk worker environment pulls jobs from an Amazon SQS queue, and its daemon posts each message to the application. The web tier just enqueues the job and returns quickly, and the worker environment scales independently.

**Why not the others:**
- A: A longer timeout keeps connections open and web instances busy. The web tier still slows down and the work stays tightly coupled.
- B: SNS pushes messages. It doesn't give a durable queue the worker can pull from, and sending jobs back to the web server environment doesn't offload anything.
- C: The deployment policy controls releases, not how requests are processed.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features-managing-env-tiers.html

---

### Q10
**Answer:** A

**Why A:** Rolling with additional batch launches one extra batch of instances before taking any batch out of service. This keeps full capacity throughout. The only extra cost is one batch for the length of the deployment.

**Why not the others:**
- B: Rolling takes each batch out of service, so capacity drops below 10 instances.
- C: All at once updates every instance together and causes a short outage.
- D: Immutable also keeps full capacity, but it launches a full second set of 10 instances, so it costs more than one extra batch.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.rolling-version-deploy.html

---

### Q11
**Answer:** C

**Why C:** An immutable deployment launches the new version on a fresh set of instances in a temporary Auto Scaling group. If they fail health checks, Elastic Beanstalk terminates them and the original instances are never touched, so rollback is fast.

**Why not the others:**
- A: Rolling deploys onto existing instances, so a failure leaves mixed versions, and rollback is a second rolling deployment.
- B: All at once updates existing instances and causes downtime. Rollback means redeploying.
- D: Rolling with additional batch also updates existing instances after the first batch, so rollback is a redeployment.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environmentmgmt-updates-immutable.html

---

### Q12
**Answer:** B

**Why B:** The traffic-splitting policy launches new instances and sends a set percentage of client traffic to them for an evaluation period. If they become unhealthy, Elastic Beanstalk moves all traffic back and terminates the new instances, with no manual steps.

**Why not the others:**
- A: Weighted records with manual changes are more work and give no automatic rollback.
- C: A rolling batch of 10% isn't a canary. Instances are switched one batch after another, and there is no automatic return of traffic.
- D: Immutable deployments don't send a percentage of traffic to the new version during an evaluation period. A scripted pause adds overhead.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environmentmgmt-updates-immutable.html

---

### Q13
**Answer:** B, E

**Why B and E:** A database created by Elastic Beanstalk is tied to the environment's lifecycle, so blue/green needs it decoupled first: restore a snapshot outside the environment and share it between both environments (B). Then a new environment on the new platform branch can be tested against production data, and a CNAME swap moves traffic over and can swap it back in minutes (E).

**Why not the others:**
- A: The scenario says the platform change can't be applied in place, and all at once causes downtime with no fast rollback.
- C: Terminating the environment would also delete the coupled database and cause an outage.
- D: Managed platform updates only apply patch and minor updates within a platform branch, not a move to a new branch.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.CNAMESwap.html

---

### Q14
**Answer:** D

**Why D:** A single-instance environment runs one EC2 instance with an Elastic IP and no load balancer. This is the cheapest option and is intended for development and testing.

**Why not the others:**
- A: A load-balanced environment always includes a load balancer, which is what the developer wants to avoid.
- B: A worker environment processes SQS messages. It doesn't serve the web application to testers.
- C: A Network Load Balancer is still a load balancer with an hourly cost.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features-managing-env-types.html

---

### Q15
**Answer:** C

**Why C:** Referencing the application tier's security group allows any instance that has that group, including new Auto Scaling instances, to reach the database, and nothing else. It is least privilege and needs no updates as instances change.

**Why not the others:**
- A: 0.0.0.0/0 opens the database port to every address.
- B: The ALB doesn't connect to the database. Only the application instances do.
- D: Tracking individual IP addresses with lifecycle hooks is fragile and unnecessary when security group references solve the problem.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html

---

### Q16
**Answer:** A

**Why A:** The 6 instances that always run are a steady baseline, so a Savings Plan or Reserved Instances give the biggest discount for them. The peak capacity runs only part of the day, so On-Demand keeps that part elastic without paying for idle commitments.

**Why not the others:**
- B: Reserving 20 instances means paying for 14 instances that sit idle outside peak hours.
- C: Spot can be interrupted. Running the whole baseline on Spot puts availability at risk.
- D: Dedicated Hosts cost more and are for licensing or compliance needs that the scenario doesn't have.

**Ref:** https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html

---

### Q17
**Answer:** B

**Why B:** Vertical scaling has a ceiling and needs a stop/start for each resize. A stateless application can scale horizontally: an Auto Scaling group adds instances behind a load balancer with no downtime and no upper size limit.

**Why not the others:**
- A: A larger family just moves the ceiling and still causes downtime for each resize.
- C: An Elastic IP keeps the address the same but doesn't stop the downtime of the resize.
- D: More disk IOPS doesn't help if the bottleneck is compute, and it doesn't remove the single point of failure.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/auto-scaling-benefits.html

---

### Q18
**Answer:** D

**Why D:** Elastic Beanstalk uses AWS CloudFormation stacks to create and update the resources in an environment, such as the Auto Scaling group, load balancer and security groups.

**Why not the others:**
- A: OpsWorks was a Chef/Puppet configuration management service and has reached end of life. Beanstalk never depended on it.
- B: Systems Manager manages and patches instances but doesn't provision Beanstalk environments.
- C: Service Catalog publishes approved product templates for users. It isn't the Beanstalk provisioning engine.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/concepts.html

---

### Q19
**Answer:** C

**Why C:** Worker environments support periodic tasks defined in a cron.yaml file in the source bundle. Elastic Beanstalk sends a message to the queue on the schedule, and the leader instance makes sure the job runs only once.

**Why not the others:**
- A: Using Lambda to SSH into an instance is complex and fragile and adds new components.
- B: A crontab on every instance runs the report once per instance, so it would run many times, and it doesn't survive instance replacement unless managed carefully.
- D: A second environment that loops is extra cost and doesn't run on a reliable schedule.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features-managing-env-tiers.html#worker-periodictasks

---

### Q20
**Answer:** B, D

**Why B and D:** Both are external, shared stores that every instance can read, and both survive instance loss. ElastiCache for Valkey gives sub-millisecond access, and Multi-AZ replication protects it against node or AZ failure. DynamoDB is serverless and durable, and TTL removes expired sessions automatically.

**Why not the others:**
- A: An EBS gp3 volume attaches to one instance, and that instance can be terminated.
- C: Instance store data is lost when the instance stops or terminates, and other instances can't read it.
- E: Sticky sessions keep the state on one instance, which loses it on termination.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html

---

### Q21
**Answer:** A

**Why A:** A rolling deployment updates one batch at a time while the other batches keep serving, so there is no outage. It doesn't launch extra instances, so it adds no cost. The temporary drop in capacity is acceptable here.

**Why not the others:**
- B: Immutable launches a full new set of instances, which adds cost during the deployment.
- C: Traffic splitting also launches a full new set of instances, so it adds cost.
- D: All at once is the default policy that causes the outage.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.rolling-version-deploy.html

---

### Q22
**Answer:** D

**Why D:** Data in client-side cookies comes back with every request, so it can be altered by the user and has to be validated on the server. Browsers also limit cookie size to about 4 KB, and large cookies increase request size.

**Why not the others:**
- A: The ALB doesn't encrypt application cookies. Server-side validation is still needed.
- B: Cookies are stored in the browser, not in CloudFront.
- C: With state in the cookie, any instance can serve the request, so sticky sessions aren't needed. That is the point of the design.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html

---

### Q23
**Answer:** B

**Why B:** The same queries repeat and data can be 60 seconds stale, so a cache with a 60-second TTL serves almost all reads from memory with sub-millisecond latency. This removes most of the load from the database. The developers are willing to make the code change that caching needs.

**Why not the others:**
- A: The standby of an RDS Multi-AZ DB instance deployment can't serve reads.
- C: More web instances send even more queries to the overloaded database.
- D: Storage IOPS don't help when the database is CPU-bound by repeated queries.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html

---

### Q24
**Answer:** C

**Why C:** RDS Multi-AZ keeps a synchronous standby in another AZ and fails over automatically. The DB endpoint's DNS name stays the same and points to the new primary, so the connection string doesn't change.

**Why not the others:**
- A: Promoting a cross-Region replica is manual, gives a new endpoint and can lose recent writes.
- B: Restoring from hourly snapshots is manual, slow and loses up to an hour of data.
- D: A cache doesn't take writes for the database and doesn't provide failover.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZSingleStandby.html

---

### Q25
**Answer:** A

**Why A:** Restoring a DB instance from a snapshot creates a database that already contains the schema and data. This is much faster than replaying 4 hours of inserts for every environment.

**Why not the others:**
- B: Running the same scripts from EC2 still takes about 4 hours.
- C: RDS can't mount an EFS file system as its storage.
- D: A larger instance may speed up the load somewhat, but it is still slow and costs more every time.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_RestoreFromSnapshot.html

---

### Q26
**Answer:** A, C, E

**Why A, C and E:** Aurora with a replica in another AZ fails over automatically if the writer's AZ is lost (A). EFS with mount targets in each AZ gives every web server the same uploaded media (C). An ALB and an Auto Scaling group across AZs provide scale-out and remove the single web server (E).

**Why not the others:**
- B: EBS Multi-Attach works only inside one AZ, so it can't serve web servers in several AZs.
- D: One instance is a single point of failure and can't scale out.
- F: Instance store is local and temporary, so uploads would differ per server and be lost on stop or termination.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html

---

### Q27
**Answer:** D

**Why D:** A warm pool keeps instances that have already run their startup work in a stopped (or hibernated) state. When the group scales out, these instances start and join quickly, and stopped instances cost only for their EBS storage, not compute.

**Why not the others:**
- A: Permanently running enough instances for the largest spike pays for idle capacity all day.
- B: Scheduled scaling helps for predictable patterns, but these spikes are unpredictable.
- C: A shorter grace period could mark instances unhealthy while they still load the model. It doesn't make them ready sooner.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html

---

### Q28
**Answer:** B

**Why B:** The Docker platform runs any application that can be packaged as a container, and Elastic Beanstalk still provides the load balancer, Auto Scaling and health monitoring. This is far less work than a rewrite.

**Why not the others:**
- A: Rewriting the application is the most effort.
- C: Elastic Beanstalk doesn't sit in front of Lambda functions. That combination doesn't exist.
- D: Worker environments use the same platforms as web environments, so they don't add language support.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create_deploy_docker.html

---

### Q29
**Answer:** C

**Why C:** There is no extra charge for Elastic Beanstalk. Customers pay only for the resources it creates, such as EC2 instances, load balancers, EBS volumes and any RDS database.

**Why not the others:**
- A: There is no hourly environment fee.
- B: Deployments aren't billed.
- D: Application versions are stored in S3, and only the S3 storage is billed. There is no Beanstalk version fee.

**Ref:** https://aws.amazon.com/elasticbeanstalk/pricing/

---

### Q30
**Answer:** A

**Why A:** A Route 53 alias record can be created at the zone apex and resolves to the ALB's current IP addresses automatically. Alias queries to AWS resources such as ELB are free.

**Why not the others:**
- B: DNS doesn't allow a CNAME at the zone apex.
- C: The ALB's IP addresses change, so a static A record would break.
- D: MX records are for mail servers, not web traffic.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-choosing-alias-non-alias.html

---

### Q31
**Answer:** D

**Why D:** A dead-letter queue takes messages that have been received more than the maximum receive count. The poisoned messages leave the main queue, workers move on, and the failed messages are kept in the DLQ for investigation. Elastic Beanstalk worker environments support DLQ configuration.

**Why not the others:**
- A: A FIFO queue keeps order but would block the message group behind the failing message, which makes it worse.
- B: A longer visibility timeout only delays the retries. The messages are still never removed.
- C: The deployment policy has nothing to do with message processing.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features-managing-env-tiers.html#worker-deadletter

---

### Q32
**Answer:** B

**Why B:** A load-balanced environment uses an Auto Scaling group across multiple AZs behind a load balancer. With at least two instances, it survives the loss of an instance or an AZ.

**Why not the others:**
- A: A single instance is a single point of failure. Instance recovery doesn't help if the AZ is down.
- C: A worker environment doesn't serve web requests to customers.
- D: Two single-instance environments in different Regions is more complex, and each Region still depends on one instance. Multi-AZ in one Region already meets the requirement.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features-managing-env-types.html

---

### Q33
**Answer:** C

**Why C:** Aurora Auto Scaling adds and removes Aurora Replicas based on a target metric such as average reader CPU. The reader endpoint load-balances connections across the replicas, so the application only needs to use that endpoint.

**Why not the others:**
- A: A cache needs application code changes for caching logic, which the scenario rules out.
- B: RDS Proxy pools connections. It doesn't add read capacity.
- D: Resizing the writer takes time, has a ceiling and doesn't react to spikes within minutes.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Integrating.AutoScaling.html

---

### Q34
**Answer:** A

**Why A:** An internet-facing ALB needs subnets in at least two AZs, and those must be public subnets. The instances sit in private subnets in the same AZs, and their security group allows traffic only from the ALB.

**Why not the others:**
- B: Public subnets and Elastic IPs make the instances directly reachable from the internet.
- C: An internet-facing ALB can't be placed in private subnets, and the instances would be exposed.
- D: An ALB must have subnets in at least two AZs, and one AZ would be a single point of failure.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/application-load-balancers.html

---

### Q35
**Answer:** C

**Why C:** A blue/green deployment runs the new version in a separate environment that QA can test before any customer traffic reaches it. Swapping the environment URLs moves all traffic at once, and swapping back restores the old version within minutes. The external database works with both environments.

**Why not the others:**
- A: Traffic splitting sends real customer traffic to the new version immediately, which breaks the "test before any customer traffic" requirement.
- B: Rolling with additional batch updates the live environment, and rollback means another full deployment.
- D: Immutable deployments terminate the old instances after success, and they don't give QA a separate environment to test first.

**Ref:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.CNAMESwap.html

---

### Q36
**Answer:** A, D

**Why A and D:** A golden AMI removes install time from the boot process (A). A warm pool keeps instances that have already been initialised and can join the group quickly (D). Both shorten the time from scale-out to serving traffic.

**Why not the others:**
- B: Installing everything in user data is what makes boot slow.
- C: A longer cooldown delays further scaling activities. It slows scaling down rather than speeding it up.
- E: A longer grace period delays health checks. It doesn't make instances ready sooner.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html

---
