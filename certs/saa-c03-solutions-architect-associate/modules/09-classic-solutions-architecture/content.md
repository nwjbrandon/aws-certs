# Classic Solutions Architecture and Elastic Beanstalk

SAA-C03 · Module 09

## Exam relevance

This module puts the building blocks from earlier modules together: EC2, ELB, Auto Scaling, RDS/Aurora, ElastiCache, EFS and Route 53. It serves:

- **2.1 Design scalable and loosely coupled architectures.** Stateless web tiers, moving session state out of instances, worker tiers fed by queues.
- **2.2 Design highly available and/or fault-tolerant architectures.** Multi-AZ everything, health checks, removing single points of failure such as one EC2 instance with an Elastic IP.
- **3.2 Design high-performing and elastic compute solutions.** Horizontal vs vertical scaling, Auto Scaling groups, read replicas and caching to offload databases, fast instance bootstrapping.

Typical exam patterns:

- A scenario describes a "lift and shift" web app that loses user sessions or shopping carts when an instance is terminated. The fix is to externalise session state (ElastiCache or DynamoDB) or, as a quick fix, ALB sticky sessions.
- A WordPress-style app stores uploaded files on the instance's EBS volume, so other instances can't see them. The fix is Amazon EFS (shared, Multi-AZ, POSIX).
- "Developers don't want to manage infrastructure, just upload code" for a standard web app: AWS Elastic Beanstalk.
- "Long-running or periodic background jobs decoupled from the web tier": Elastic Beanstalk worker environment (SQS-driven).
- "Deploy with no reduced capacity / with quick rollback / canary testing": pick the right Elastic Beanstalk deployment policy.

## Core concepts

### The evolution of a stateless web app

A stateless app (every request can be answered by any server, no local data) grows in steps. Each step fixes a weakness of the one before.

| Step | Design | Weakness |
|------|--------|----------|
| 1 | One public EC2 instance with an Elastic IP | Single point of failure. Scaling up (bigger instance type) needs a stop/start, so downtime. |
| 2 | Several instances, each with an Elastic IP, Route 53 A records listing all IPs | Clients cache DNS for the TTL. When an instance is removed, clients keep hitting a dead IP. Adding instances means editing records. |
| 3 | Elastic Load Balancer in front, instances in private subnets, Route 53 **alias** record to the ELB | ELB health checks remove bad instances. Security group on instances only allows traffic from the ELB security group. |
| 4 | Auto Scaling group behind the ELB | Capacity follows load automatically. |
| 5 | ELB and ASG spread over **at least 2 (ideally 3) AZs** | Survives an AZ failure. |
| 6 | Buy **Reserved Instances / Savings Plans** for the minimum capacity, On-Demand or Spot for the burst | Cost-optimised. |

Key points:

- **Vertical scaling** (bigger instance) has an upper limit and usually requires a stop/start. **Horizontal scaling** (more instances) is the cloud-native way and needs a load balancer.
- An **Elastic IP** keeps a fixed public IPv4 address for one instance. It does not give high availability. Public IPv4 addresses (including Elastic IPs) are billed per hour since February 2024.
- Use a Route 53 **alias** record for the ELB, because ELB IP addresses change and a zone apex (example.com) can't be a CNAME.

### The stateful web app (shopping cart)

Problem: the app keeps the user's cart in instance memory. When the ALB sends the next request to another instance, the cart is gone. Options, from quickest to best:

1. **ELB sticky sessions (session affinity)**: the ALB sets a cookie and routes the user back to the same instance. Fast to enable, but load can become uneven and the cart is still lost if the instance is terminated (scale-in, failure).
2. **Client-side cookies**: store the cart in the browser. The web tier becomes stateless, but every request carries more data, cookie size is limited (about 4 KB), and the data can be tampered with, so it must be validated server-side.
3. **Server-side session store**: the client only holds a session ID cookie. Session data lives in **Amazon ElastiCache** (Valkey, Redis OSS or Memcached; sub-millisecond) or **Amazon DynamoDB** (serverless, TTL support). This is the standard exam answer for "stateless web tier, sessions survive instance loss".

Storing persistent user data (addresses, orders):

- **Amazon RDS / Aurora** for relational data. Add **read replicas** (up to 15 for RDS MySQL/PostgreSQL/MariaDB and Aurora) to scale reads, or put **ElastiCache** in front with a lazy-loading (cache-aside) pattern. Caching requires application code changes; read replicas need the app to send reads to the reader endpoint.
- **Multi-AZ** for the database (RDS Multi-AZ standby, Aurora replicas in other AZs) and for ElastiCache (replication group with automatic failover) to survive an AZ outage.
- Security groups chain the tiers: ALB SG allows 443 from the internet, app SG allows traffic only from the ALB SG, DB/cache SG allows traffic only from the app SG.

### The stateful web app with shared files (WordPress)

- Database: Aurora MySQL (Multi-AZ, read replicas, or Aurora Global Database for global reads).
- Uploaded images: an **EBS volume is attached to one instance in one AZ** (Multi-Attach is only for io1/io2 within one AZ and needs a cluster-aware file system). With several instances, each sees different files.
- **Amazon EFS** is a regional, Multi-AZ, NFS file system mounted by all instances at once through a mount target in each AZ. It grows and shrinks automatically. Use EFS Standard for Multi-AZ resilience. Cost is higher per GB than EBS, so use lifecycle management to EFS Infrequent Access / Archive for older files.
- An alternative is to store media in **Amazon S3** and serve it through CloudFront (needs an app or plugin change).

### Instantiating applications quickly

Installing software and loading data at boot slows scaling. Ways to speed it up:

| Layer | Technique |
|-------|-----------|
| EC2 | **Golden AMI**: pre-install OS packages, the app and its dependencies, then launch from that AMI. **User data** handles only dynamic configuration. A hybrid of both is common (Elastic Beanstalk does this). EC2 Image Builder can automate golden AMI creation. |
| EC2 | **Warm pools** for Auto Scaling groups: keep pre-initialised stopped (or hibernated) instances ready to join the group quickly. |
| RDS | Restore from a **DB snapshot**: schema and data arrive ready, instead of running long inserts. |
| EBS | Restore a volume from a **snapshot**: the disk is already formatted and has data. Use Fast Snapshot Restore to avoid the first-read latency of lazy loading. |

### Typical three-tier architecture

```
Users ─► Route 53 (alias) ─► ALB (public subnets, 3 AZs)
                               │
                               ▼
               Auto Scaling group of EC2 (private subnets, 3 AZs)
                  │                     │                     │
                  ▼                     ▼                     ▼
     ElastiCache (sessions,     RDS/Aurora Multi-AZ      EFS (shared files)
     cached queries)            (+ read replicas)
```

### AWS Elastic Beanstalk

Elastic Beanstalk is a managed platform (PaaS-style) for deploying web applications. You upload code; Beanstalk provisions and manages the EC2 instances, Auto Scaling group, load balancer, security groups, optional RDS instance, CloudWatch monitoring and health reporting. It uses AWS CloudFormation behind the scenes. You keep full access to and control of the underlying resources.

- **Cost:** the service itself is free. You pay for the resources it creates.
- **Components:**
  - **Application**: a collection of components (environments, versions, configurations).
  - **Application version**: a specific labelled iteration of code (a source bundle in S3).
  - **Environment**: the set of AWS resources running one application version. Only one version runs in an environment at a time. You can create several environments (dev, test, prod).
  - **Environment tier**: web server or worker.
- **Supported platforms:** Go, Java SE, Java with Tomcat, .NET on Windows Server (IIS), .NET on Linux, Node.js, PHP, Python, Ruby, Docker (single container on Amazon Linux, and multi-container through Docker Compose on the Docker platform; ECS-based Docker platform also exists). Current platform branches run on Amazon Linux 2023 or Windows Server. A custom platform can be built if your language isn't supported, but that is rare.
- **Environment types:**
  - **Single instance**: one EC2 instance with an Elastic IP, no load balancer. Good for development and testing.
  - **Load-balanced (high availability)**: ALB (or NLB/CLB), Auto Scaling group across multiple AZs. Good for production.
- **Web server tier vs worker tier:**
  - **Web server environment** serves HTTP(S) requests through the load balancer.
  - **Worker environment** has no public endpoint. Beanstalk creates (or uses) an **Amazon SQS queue**, and a daemon on each instance pulls messages and POSTs them to your app on localhost. Scales on queue depth. Periodic tasks are defined in `cron.yaml`. Use it to offload long-running jobs (video encoding, report generation, emails) from the web tier. The web tier pushes messages to the worker tier's SQS queue.
- **Databases:** Beanstalk can create an RDS instance inside the environment, but then the database's lifecycle is tied to the environment (terminate the environment, lose the DB unless you snapshot). For production, create RDS separately and pass connection details through environment properties or Secrets Manager.
- **Configuration:** `.ebextensions` config files or saved configurations customise resources. Managed platform updates apply patch/minor platform updates in a maintenance window.
- **Monitoring:** enhanced health reporting, CloudWatch metrics and logs. Since 2026 the console can use Amazon Bedrock to analyse environment health issues for environments with enhanced health.

#### Deployment policies

| Policy | How it works | Capacity during deploy | Downtime | Rollback | Extra cost |
|--------|--------------|------------------------|----------|----------|------------|
| **All at once** (default) | Deploy new version to all instances simultaneously | Zero while deploying | Yes, short outage | Redeploy old version (manual) | None |
| **Rolling** | Update one batch at a time (batch taken out of service) | Reduced by batch size | No | Redeploy (manual) | None |
| **Rolling with additional batch** | Launch an extra batch first, then roll | Full capacity maintained | No | Redeploy (manual) | Small (one extra batch) |
| **Immutable** | Launch a full new set of instances in a temporary ASG, then swap them in and terminate the old | Full (double during deploy) | No | Quick: terminate the new instances | High temporarily |
| **Traffic splitting** | Like immutable, but send a percentage of traffic to the new instances for an evaluation period (canary) | Full (double) | No | Quick, automatic if health checks fail | High temporarily |
| **Blue/green** (not a policy; a technique) | Create a second environment with the new version, test, then **swap environment URLs (CNAME swap)** or use Route 53 weighted records | Full | No | Swap URLs back | Two full environments |

Notes:
- Rolling with additional batch, immutable and traffic splitting need a load-balanced environment (traffic splitting needs an ALB).
- If the database must remain the same across blue/green environments, it must be decoupled from the environment (created outside Beanstalk).

## Decision tables

### Scaling and statelessness

| Scenario says | Pick |
|---------------|------|
| One instance, need fixed IP, can tolerate downtime | EC2 + Elastic IP |
| Instances are added/removed, clients still hit dead IPs | ELB + Route 53 alias instead of A records with instance IPs |
| Must survive AZ failure | ASG + ELB across at least 2 AZs, Multi-AZ DB |
| Lose sessions when an instance is replaced | ElastiCache or DynamoDB session store |
| Quick fix, sessions stick to one instance, no code change | ALB sticky sessions (duration-based cookie) |
| Store small non-sensitive state without a server-side store | Client cookies (validate server-side) |
| Heavy repeated reads on RDS, sub-ms latency | ElastiCache (cache-aside) |
| Heavy reads, no app caching logic wanted | RDS / Aurora read replicas (reader endpoint) |
| Shared files across instances in several AZs | Amazon EFS |
| Shared files, one AZ, high IOPS block storage | EBS io2 Multi-Attach (rare) |
| Static assets/images at scale, global users | S3 + CloudFront |
| Instances take too long to boot | Golden AMI (+ minimal user data), ASG warm pools |
| DB must be pre-populated fast | Restore RDS from snapshot |

### Elastic Beanstalk deployment choice

| Requirement | Policy |
|-------------|--------|
| Fastest, dev environment, downtime acceptable | All at once |
| No downtime, no extra cost, reduced capacity acceptable | Rolling |
| No downtime and full capacity, minimal extra cost | Rolling with additional batch |
| No downtime, full capacity, fastest and safest rollback, no mixed-version instances on old servers | Immutable |
| Canary: send 10% of traffic to the new version and auto-roll back | Traffic splitting |
| Test new version (or new platform) in a separate environment, instant cutover | Blue/green with CNAME swap |

### Beanstalk vs other ways to run a web app

| Need | Pick |
|------|------|
| Upload code, managed EC2-based infrastructure, full control of underlying resources | Elastic Beanstalk |
| Infrastructure as code you author yourself | AWS CloudFormation |
| Containers with orchestration control | Amazon ECS / EKS (Fargate for serverless) |
| Event-driven functions, no servers | AWS Lambda |

## Architecture patterns

### Web tier plus worker tier (Elastic Beanstalk)

```
Users ─► ALB ─► Web server environment (ASG) ──SendMessage──► SQS queue
                                                                   │
                                                 Worker environment (ASG, sqsd daemon)
                                                 POST localhost ─► app processes job
                                                 cron.yaml ─► periodic tasks
```

### Session store pattern

```
Browser (cookie: session_id) ─► ALB ─► any EC2 instance ─► ElastiCache / DynamoDB
                                                           (session_id → cart)
```

### Blue/green with Elastic Beanstalk

```
app.example.com ─► CNAME ─► env-blue (v1)        env-green (v2) being tested
            Swap environment URLs ─► app.example.com now points to env-green
            RDS created outside both environments
```

## Recent changes

- **Public IPv4 charges (Feb 2024):** every public IPv4 address, including attached Elastic IPs, costs about $0.005/hour. A design that gives every web instance a public IP costs more than one behind a load balancer in private subnets.
- **ElastiCache for Valkey (Oct 2024):** ElastiCache now supports Valkey (an open-source Redis OSS fork) alongside Redis OSS and Memcached, at a lower price. "ElastiCache for Redis" is now written as Redis OSS.
- **Elastic Beanstalk platforms:** current platform branches run on Amazon Linux 2023; older Amazon Linux AMI (AL1) platforms were retired. Recent releases (2026) added new .NET and Tomcat branches.
- **Elastic Beanstalk AI-assisted health analysis (2026):** environments with enhanced health can use Amazon Bedrock to analyse health issues and suggest fixes; deployment logs are visible from the console's Deployments tab.
- **Auto Scaling warm pools** support hibernated instances and instance reuse on scale-in, which speeds up the "instantiate quickly" pattern.

## Exam traps

- **Elastic IP is not high availability.** It just keeps an address stable. Remapping it after failure is manual or scripted.
- **Sticky sessions do not survive instance termination.** They also unbalance load. If the requirement is "sessions must not be lost", choose ElastiCache or DynamoDB.
- **EBS is single-AZ.** Shared uploaded files across AZs means EFS (or S3), not EBS snapshots or Multi-Attach.
- **Read replicas are for reads, Multi-AZ is for availability.** RDS Multi-AZ standby instances (classic single standby) do not serve reads.
- **ElastiCache needs application changes**; read replicas need connection-string changes. "Minimal code changes" tends to favour read replicas or RDS Proxy over adding a cache.
- **Beanstalk worker tier** is SQS-based, not SNS or Kinesis. Long tasks in the web tier cause timeouts; move them to the worker tier.
- **Immutable vs rolling with additional batch:** both keep full capacity. Immutable is safer (new instances, quick rollback by terminating them) but costs more during the deployment.
- **Traffic splitting vs blue/green:** traffic splitting happens inside one environment and rolls back automatically; blue/green uses two environments and a URL swap.
- **RDS inside a Beanstalk environment** is deleted with the environment. For production or blue/green, decouple it.
- **Beanstalk is free;** "Beanstalk adds licensing cost" is a wrong distractor.
- **Route 53 alias vs CNAME:** an alias works at the zone apex and has no query charge for AWS targets.

## Key takeaways

- Start small, then remove single points of failure: ELB + ASG + Multi-AZ.
- Scale horizontally for elasticity; vertical scaling causes downtime and hits a ceiling.
- Point DNS at the load balancer with a Route 53 alias, never at instance IPs.
- Security groups reference each other tier to tier (ALB SG → app SG → DB SG).
- Reserve the baseline (RIs/Savings Plans), use On-Demand/Spot for bursts.
- Stateless web tier: sessions in ElastiCache or DynamoDB, client keeps only a session ID.
- Sticky sessions are a quick fix that loses data on instance termination.
- Scale database reads with read replicas or ElastiCache; protect with Multi-AZ.
- Shared files between instances in multiple AZs: EFS.
- Fast boot: golden AMI + small user data; RDS and EBS from snapshots; ASG warm pools.
- Elastic Beanstalk = upload code; it manages EC2, ASG, ELB, monitoring via CloudFormation; free service.
- Beanstalk components: application, application version, environment (web or worker tier).
- Single-instance environment for dev, load-balanced for prod.
- Worker tier pulls jobs from SQS; `cron.yaml` for scheduled tasks.
- Deploy policies: all at once (downtime), rolling (less capacity), rolling + extra batch (full capacity), immutable (safest rollback), traffic splitting (canary).
- Blue/green = separate environment + swap environment URLs; keep RDS outside the environment.

## Further reading

- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/Welcome.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/concepts.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.rolling-version-deploy.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features-managing-env-tiers.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.CNAMESwap.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.RDS.html
- https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html#sticky-sessions
- https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html
- https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html
- https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html
- https://docs.aws.amazon.com/wellarchitected/latest/framework/reliability.html
