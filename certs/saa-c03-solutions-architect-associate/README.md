# AWS Certified Solutions Architect - Associate (SAA-C03)

Official exam guide v1.1 (2026-10-29): https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html

## Exam format

- 65 questions (50 scored + 15 unscored, not identified), 130 minutes
- Scaled score 100-1000, pass at **720**; compensatory; no penalty for guessing
- Question types: Multiple choice: one correct response and three distractors; Multiple response: two or more correct responses out of five or more options

## Modules

| # | Module | Exam tasks | Question target |
|---|--------|-----------|-----------------|
| 01 | [Getting Started: AWS Global Infrastructure](modules/01-getting-started-global-infrastructure/README.md) | 1.1, 2.2, 4.2 | 20 |
| 02 | [AWS Identity and Access Management (IAM)](modules/02-iam/README.md) | 1.1 | 40 |
| 03 | [Amazon EC2: Basics](modules/03-ec2-basics/README.md) | 3.2, 4.2, 1.2 | 50 |
| 04 | [Amazon EC2: Associate (IPs, Placement Groups, ENI, Hibernate)](modules/04-ec2-associate/README.md) | 3.2, 3.4, 4.2 | 30 |
| 05 | [EC2 Instance Storage: EBS, AMI, Instance Store, EFS](modules/05-ec2-instance-storage/README.md) | 3.1, 4.1, 1.3 | 50 |
| 06 | [High Availability & Scalability: ELB and Auto Scaling](modules/06-high-availability-scalability/README.md) | 2.1, 2.2, 3.2, 3.4, 4.2 | 60 |
| 07 | [Amazon RDS, Aurora & ElastiCache](modules/07-rds-aurora-elasticache/README.md) | 3.3, 2.2, 4.3, 1.3 | 60 |
| 08 | [Amazon Route 53](modules/08-route-53/README.md) | 2.2, 3.4, 4.4 | 45 |
| 09 | [Classic Solutions Architecture and Elastic Beanstalk](modules/09-classic-solutions-architecture/README.md) | 2.1, 2.2, 3.2 | 30 |
| 10 | [Amazon S3: Fundamentals and Storage Classes](modules/10-s3-fundamentals/README.md) | 3.1, 4.1, 1.3, 2.2 | 50 |
| 11 | [Amazon S3: Advanced (Lifecycle, Events, Performance, Batch, Storage Lens)](modules/11-s3-advanced/README.md) | 4.1, 3.1, 2.1 | 40 |
| 12 | [Amazon S3: Security (Encryption, CORS, Object Lock, Access Points)](modules/12-s3-security/README.md) | 1.3, 1.1, 1.2 | 50 |
| 13 | [Amazon CloudFront & AWS Global Accelerator](modules/13-cloudfront-global-accelerator/README.md) | 3.4, 4.4, 1.2, 2.1 | 35 |
| 14 | [Storage Extras: Snow Family, FSx, Storage Gateway, Transfer Family, DataSync](modules/14-storage-extras/README.md) | 3.1, 3.5, 4.1 | 50 |
| 15 | [Integration & Messaging: SQS, SNS, Kinesis, Amazon MQ](modules/15-integration-messaging/README.md) | 2.1, 3.2, 3.5 | 60 |
| 16 | [Containers on AWS: ECS, Fargate, ECR, EKS](modules/16-containers/README.md) | 2.1, 3.2, 4.2 | 40 |
| 17 | [Serverless: Lambda, DynamoDB, API Gateway, Step Functions, Cognito](modules/17-serverless-overview/README.md) | 2.1, 3.2, 3.3, 1.2, 4.2 | 70 |
| 18 | [Serverless Architectures](modules/18-serverless-architectures/README.md) | 2.1, 3.4, 1.2 | 30 |
| 19 | [Choosing the Right Database](modules/19-databases/README.md) | 3.3, 4.3 | 40 |
| 20 | [Data & Analytics](modules/20-data-analytics/README.md) | 3.5, 4.3 | 50 |
| 21 | [Machine Learning Services](modules/21-machine-learning/README.md) | 2.2, 3.5, 2.1 | 30 |
| 22 | [Monitoring, Audit & Performance: CloudWatch, EventBridge, CloudTrail, Config](modules/22-monitoring-audit-performance/README.md) | 2.2, 1.3, 3.2, 1.1 | 50 |
| 23 | [Advanced Identity: Organizations, SCPs, IAM Identity Center, Directory Service, Control Tower](modules/23-advanced-identity/README.md) | 1.1 | 45 |
| 24 | [Security & Encryption: KMS, SSM Parameter Store, Secrets Manager, ACM, CloudHSM, WAF, Shield, GuardDuty, Inspector, Macie](modules/24-security-encryption/README.md) | 1.2, 1.3 | 65 |
| 25 | [Amazon VPC and Hybrid Networking](modules/25-vpc/README.md) | 1.2, 3.4, 4.4 | 80 |
| 26 | [Disaster Recovery & Migrations](modules/26-disaster-recovery-migrations/README.md) | 2.2, 4.1, 4.3, 1.3 | 45 |
| 27 | [More Solutions Architecture: Event Patterns, Caching, IP Blocking, HPC](modules/27-more-solutions-architecture/README.md) | 2.1, 1.2, 3.2, 2.2 | 30 |
| 28 | [Other Services: CloudFormation, SES, Pinpoint, Systems Manager, Cost Explorer, Outposts, Batch, AppFlow, Amplify](modules/28-other-services/README.md) | 2.2, 4.2, 3.2, 4.1 | 40 |
| 29 | [Well-Architected Framework, Trusted Advisor & Whitepapers](modules/29-well-architected-whitepapers/README.md) | 2.2, 4.1, 4.2, 1.1 | 25 |
| 30 | [Exam-Guide Services Not Covered in the Slides](modules/30-exam-guide-gap-services/README.md) | 1.1, 1.2, 2.2, 3.2, 4.1, 4.2, 4.4 | 50 |

## Mock exams

6 full-length exams of 65 questions, weighted by domain: [mock-exams/](mock-exams/).

## Content domains (official)

### Domain 1: Design Secure Architectures (30%)

**Task 1.1: Design secure access to AWS resources**

_Knowledge of:_
- Access controls and management across multiple accounts
- AWS federated access and identity services (for example, IAM, AWS IAM Identity Center)
- AWS global infrastructure (for example, Availability Zones, AWS Regions)
- AWS security best practices (for example, the principle of least privilege)
- The AWS shared responsibility model

_Skills in:_
- Applying AWS security best practices to IAM users and root users (for example, MFA)
- Designing a flexible authorization model that includes IAM users, groups, roles, and policies
- Designing a role-based access control strategy (for example, AWS STS, role switching, cross-account access)
- Designing a security strategy for multiple AWS accounts (for example, AWS Control Tower, SCPs)
- Determining the appropriate use of resource policies for AWS services
- Determining when to federate a directory service with IAM roles

**Task 1.2: Design secure workloads and applications**

_Knowledge of:_
- Application configuration and credentials security
- AWS service endpoints
- Control ports, protocols, and network traffic on AWS
- Secure application access
- Security services with appropriate use cases (for example, Amazon Cognito, Amazon GuardDuty, Amazon Macie)
- Threat vectors external to AWS (for example, DDoS, SQL injection)

_Skills in:_
- Designing VPC architectures with security components (for example, security groups, route tables, network ACLs, NAT gateways)
- Determining network segmentation strategies (for example, public subnets and private subnets)
- Integrating AWS services to secure applications (for example, AWS Shield, AWS WAF, IAM Identity Center, AWS Secrets Manager)
- Securing external network connections to and from the AWS Cloud (for example, VPN, AWS Direct Connect)

**Task 1.3: Determine appropriate data security controls**

_Knowledge of:_
- Data access and governance
- Data recovery
- Data retention and classification
- Encryption and appropriate key management

_Skills in:_
- Aligning AWS technologies to meet compliance requirements
- Encrypting data at rest (for example, AWS KMS)
- Encrypting data in transit (for example, ACM using TLS)
- Implementing access policies for encryption keys
- Implementing data backups and replications
- Implementing policies for data access, lifecycle, and protection
- Rotating encryption keys and renewing certificates

### Domain 2: Design Resilient Architectures (26%)

**Task 2.1: Design scalable and loosely coupled architectures**

_Knowledge of:_
- API creation and management (for example, Amazon API Gateway, REST API)
- AWS managed services with appropriate use cases (for example, AWS Transfer Family, Amazon SQS, AWS Secrets Manager)
- Caching strategies
- Design principles for microservices (stateless compared with stateful workloads)
- Event-driven architectures
- Horizontal scaling and vertical scaling
- How to appropriately use edge accelerators (for example, CDN)
- How to migrate applications into containers
- Load balancing concepts (for example, ALB)
- Multi-tier architectures
- Queuing and messaging concepts (for example, publish/subscribe)
- Serverless technologies and patterns (for example, AWS Fargate, AWS Lambda)
- Storage types with associated characteristics (object, file, block)
- The orchestration of containers (for example, Amazon ECS, Amazon EKS)
- When to use read replicas
- Workflow orchestration (for example, AWS Step Functions)

_Skills in:_
- Designing event-driven, microservice, and/or multi-tier architectures based on requirements
- Determining scaling strategies for components used in an architecture design
- Determining the AWS services required to achieve loose coupling based on requirements
- Determining when to use containers
- Determining when to use serverless technologies and patterns
- Recommending appropriate compute, storage, networking, and database technologies based on requirements
- Using purpose-built AWS services for workloads

**Task 2.2: Design highly available and/or fault-tolerant architectures**

_Knowledge of:_
- AWS global infrastructure (Availability Zones, Regions, Amazon Route 53)
- AWS managed services with appropriate use cases (for example, Amazon Comprehend, Amazon Polly)
- Basic networking concepts (for example, route tables)
- DR strategies (backup and restore, pilot light, warm standby, active-active failover, RPO, RTO)
- Distributed design patterns
- Failover strategies
- Immutable infrastructure
- Load balancing concepts (for example, ALB)
- Proxy concepts (for example, Amazon RDS Proxy)
- Service quotas and throttling (for example, configuring service quotas for a workload in a standby environment)
- Storage options and characteristics (durability, replication)
- Workload visibility (for example, AWS X-Ray)

_Skills in:_
- Determining automation strategies to ensure infrastructure integrity
- Determining the AWS services required to provide a highly available and/or fault-tolerant architecture across Regions or AZs
- Identifying metrics based on business requirements to deliver a highly available solution
- Implementing designs to mitigate single points of failure
- Implementing strategies to ensure the durability and availability of data (for example, backups)
- Selecting an appropriate DR strategy to meet business requirements
- Using AWS services that improve the reliability of legacy applications and applications not built for the cloud
- Using purpose-built AWS services for workloads

### Domain 3: Design High-Performing Architectures (24%)

**Task 3.1: Determine high-performing and/or scalable storage solutions**

_Knowledge of:_
- Hybrid storage solutions to meet business requirements
- Storage services with appropriate use cases (for example, Amazon S3, Amazon EFS, Amazon EBS)
- Storage types with associated characteristics (object, file, block)

_Skills in:_
- Determining storage services and configurations that meet performance demands
- Determining storage services that can scale to accommodate future needs

**Task 3.2: Design high-performing and elastic compute solutions**

_Knowledge of:_
- AWS compute services with appropriate use cases (for example, AWS Batch, Amazon EMR, AWS Fargate)
- Distributed computing concepts supported by AWS global infrastructure and edge services
- Queuing and messaging concepts (for example, publish/subscribe)
- Scalability capabilities with appropriate use cases (Amazon EC2 Auto Scaling, AWS Auto Scaling)
- Serverless technologies and patterns (AWS Lambda, Fargate)
- The orchestration of containers (Amazon ECS, Amazon EKS)

_Skills in:_
- Decoupling workloads so that components can scale independently
- Identifying metrics and conditions to perform scaling actions
- Selecting the appropriate compute options and features (for example, EC2 instance types)
- Selecting the appropriate resource type and size (for example, the amount of Lambda memory)

**Task 3.3: Determine high-performing database solutions**

_Knowledge of:_
- AWS global infrastructure (AZs, Regions)
- Caching strategies and services (for example, Amazon ElastiCache)
- Data access patterns (read-intensive compared with write-intensive)
- Database capacity planning (capacity units, instance types, Provisioned IOPS)
- Database connections and proxies
- Database engines with appropriate use cases (heterogeneous and homogeneous migrations)
- Database replication (for example, read replicas)
- Database types and services (serverless, relational compared with non-relational, in-memory)

_Skills in:_
- Configuring read replicas to meet business requirements
- Designing database architectures
- Determining an appropriate database engine (for example, MySQL compared with PostgreSQL)
- Determining an appropriate database type (for example, Amazon Aurora, Amazon DynamoDB)
- Integrating caching to meet business requirements

**Task 3.4: Determine high-performing and/or scalable network architectures**

_Knowledge of:_
- Edge networking services with appropriate use cases (Amazon CloudFront, AWS Global Accelerator)
- How to design network architecture (subnet tiers, routing, IP addressing)
- Load balancing concepts (for example, ALB)
- Network connection options (AWS VPN, AWS Direct Connect, AWS PrivateLink)

_Skills in:_
- Creating a network topology for various architectures (global, hybrid, multi-tier)
- Determining network configurations that can scale to accommodate future needs
- Determining the appropriate placement of resources to meet business requirements
- Selecting the appropriate load balancing strategy

**Task 3.5: Determine high-performing data ingestion and transformation solutions**

_Knowledge of:_
- Data analytics and visualization services (Amazon Athena, AWS Lake Formation, Amazon Quick)
- Data ingestion patterns (for example, frequency)
- Data transfer services (AWS DataSync, AWS Storage Gateway)
- Data transformation services (for example, AWS Glue)
- Secure access to ingestion access points
- Sizes and speeds needed to meet business requirements
- Streaming data services (for example, Amazon Kinesis)

_Skills in:_
- Building and securing data lakes
- Designing data streaming architectures
- Designing data transfer solutions
- Implementing visualization strategies
- Selecting appropriate compute options for data processing (for example, Amazon EMR)
- Selecting appropriate configurations for ingestion
- Transforming data between formats (for example, .csv to .parquet)

### Domain 4: Design Cost-Optimized Architectures (20%)

**Task 4.1: Design cost-optimized storage solutions**

_Knowledge of:_
- Access options (for example, S3 Requester Pays)
- AWS cost management service features (cost allocation tags, multi-account billing)
- AWS cost management tools (AWS Cost Explorer, AWS Budgets, AWS Cost and Usage Report)
- AWS storage services (Amazon FSx, Amazon EFS, Amazon S3, Amazon EBS)
- Backup strategies
- Block storage options (HDD and SSD volume types)
- Data lifecycles
- Hybrid storage options (AWS DataSync, AWS Transfer Family, AWS Storage Gateway)
- Storage access patterns
- Storage tiering (for example, cold tiering for object storage)
- Storage types (object, file, block)

_Skills in:_
- Designing appropriate storage strategies (batch uploads to S3 compared with individual uploads)
- Determining the correct storage size for a workload
- Determining the lowest cost method of transferring data for a workload to AWS storage
- Determining when storage auto scaling is required
- Managing S3 object lifecycles
- Selecting the appropriate backup and/or archival solution
- Selecting the appropriate service for data migration to storage services
- Selecting the appropriate storage tier
- Selecting the correct data lifecycle for storage
- Selecting the most cost-effective storage service for a workload

**Task 4.2: Design cost-optimized compute solutions**

_Knowledge of:_
- AWS cost management service features (cost allocation tags, multi-account billing)
- AWS cost management tools (Cost Explorer, Budgets, Cost and Usage Report)
- AWS global infrastructure (AZs, Regions)
- AWS purchasing options (Spot Instances, Reserved Instances, Savings Plans)
- Distributed compute strategies (for example, edge processing)
- Hybrid compute options (for example, AWS Outposts)
- Instance types, families, and sizes (memory optimized, compute optimized, virtualization)
- Optimization of compute utilization (containers, serverless computing, microservices)
- Scaling strategies (auto scaling, hibernation)

_Skills in:_
- Determining an appropriate load balancing strategy (ALB Layer 7 compared with NLB Layer 4 compared with Gateway Load Balancer)
- Determining appropriate scaling methods and strategies for elastic workloads (horizontal compared with vertical, EC2 hibernation)
- Determining cost-effective AWS compute services (AWS Lambda, Amazon EC2, AWS Fargate)
- Determining the required availability for different classes of workloads (production, non-production)
- Selecting the appropriate instance family for a workload
- Selecting the appropriate instance size for a workload

**Task 4.3: Design cost-optimized database solutions**

_Knowledge of:_
- AWS cost management service features
- AWS cost management tools
- Caching strategies
- Data retention policies
- Database capacity planning (for example, capacity units)
- Database connections and proxies
- Database engines (heterogeneous and homogeneous migrations)
- Database replication (for example, read replicas)
- Database types and services (relational compared with non-relational, Amazon Aurora, Amazon DynamoDB)

_Skills in:_
- Designing appropriate backup and retention policies (for example, snapshot frequency)
- Determining an appropriate database engine (MySQL compared with PostgreSQL)
- Determining cost-effective AWS database services (DynamoDB compared with Amazon RDS, serverless)
- Determining cost-effective AWS database types (time series format, columnar format)
- Migrating database schemas and data to different locations and/or different database engines

**Task 4.4: Design cost-optimized network architectures**

_Knowledge of:_
- AWS cost management service features
- AWS cost management tools
- Load balancing concepts (for example, ALB)
- NAT gateways (NAT instance costs compared with NAT gateway costs)
- Network connectivity (private lines, dedicated lines, VPNs)
- Network routing, topology, and peering (AWS Transit Gateway, VPC peering)
- Network services with appropriate use cases (for example, DNS)

_Skills in:_
- Configuring appropriate NAT gateway types (a single shared NAT gateway compared with NAT gateways for each AZ)
- Configuring appropriate network connections (Direct Connect compared with VPN compared with internet)
- Configuring network routes to minimize network transfer costs (Region to Region, AZ to AZ, private to public, Global Accelerator, VPC endpoints)
- Determining strategic needs for CDNs and edge caching
- Reviewing existing workloads for network optimizations
- Selecting an appropriate throttling strategy
- Selecting the appropriate bandwidth allocation for a network device (single VPN compared with multiple VPNs, Direct Connect speed)

## In-scope services (official, non-exhaustive)

- **Analytics:** Amazon Athena, AWS Data Exchange, AWS Data Pipeline, Amazon EMR, AWS Glue, Amazon Kinesis, AWS Lake Formation, Amazon MSK, Amazon OpenSearch Service, Amazon Quick, Amazon Redshift
- **Application Integration:** Amazon AppFlow, Amazon EventBridge, Amazon MQ, Amazon SNS, Amazon SQS, AWS Step Functions
- **AWS Cost Management:** AWS Budgets, AWS Cost and Usage Report, AWS Cost Explorer, Savings Plans
- **Compute:** AWS Batch, Amazon EC2, Amazon EC2 Auto Scaling, AWS Elastic Beanstalk, AWS Outposts, AWS Serverless Application Repository, VMware Cloud on AWS, AWS Wavelength
- **Containers:** Amazon ECR, Amazon ECS, Amazon ECS Anywhere, Amazon EKS, Amazon EKS Anywhere, Amazon EKS Distro
- **Database:** Amazon Aurora, Amazon Aurora Serverless, Amazon DocumentDB, Amazon DynamoDB, Amazon ElastiCache, Amazon Keyspaces, Amazon Neptune, Amazon RDS, Amazon Redshift
- **Developer Tools:** AWS X-Ray
- **Front-End Web and Mobile:** AWS Amplify, Amazon API Gateway, AWS Device Farm
- **Machine Learning:** Amazon Comprehend, Amazon Lex, Amazon Polly, Amazon Rekognition, Amazon SageMaker AI, Amazon Textract, Amazon Transcribe, Amazon Translate
- **Management and Governance:** AWS Auto Scaling, AWS CLI, AWS CloudFormation, AWS CloudTrail, Amazon CloudWatch, AWS Compute Optimizer, AWS Config, AWS Control Tower, AWS Health Dashboard, AWS License Manager, Amazon Managed Grafana, Amazon Managed Service for Prometheus, AWS Management Console, AWS Organizations, AWS Proton, AWS Service Catalog, AWS Systems Manager, AWS Well-Architected Tool
- **Media Services:** Amazon Kinesis Video Streams
- **Migration and Transfer:** AWS Application Discovery Service, AWS Application Migration Service, AWS DataSync, AWS DMS, AWS Snow Family, AWS Transfer Family
- **Networking and Content Delivery:** AWS Client VPN, Amazon CloudFront, AWS Direct Connect, Elastic Load Balancing, AWS Global Accelerator, AWS PrivateLink, Amazon Route 53, AWS Site-to-Site VPN, AWS Transit Gateway, Amazon VPC
- **Security, Identity, and Compliance:** AWS Artifact, AWS Certificate Manager, AWS CloudHSM, Amazon Cognito, Amazon Detective, AWS Directory Service, AWS Firewall Manager, Amazon GuardDuty, AWS IAM Identity Center, Amazon Inspector, AWS KMS, Amazon Macie, AWS Network Firewall, AWS Resource Access Manager, AWS Secrets Manager, AWS Security Hub, AWS Shield, AWS WAF, IAM
- **Serverless:** AWS Fargate, AWS Lambda
- **Storage:** AWS Backup, Amazon EBS, Amazon EFS, Amazon FSx (all types), Amazon S3, Amazon S3 Glacier, AWS Storage Gateway

## Out of scope (official, notable)

Amazon MWAA, Amazon Lightsail, Amazon RDS on VMware, AWS CDK, AWS CloudShell, AWS CodeArtifact, AWS CodeBuild, AWS CodeCommit, AWS CodeDeploy, Amazon Corretto, AWS Fault Injection Service, AWS Tools and SDKs, Amazon Location Service, Amazon GameLift, All IoT services, Apache MXNet on AWS, AWS Deep Learning AMIs, AWS Deep Learning Containers, Amazon HealthLake, AWS Inferentia, Amazon Personalize, PyTorch on AWS, TensorFlow on AWS, AWS Console Mobile Application, AWS Distro for OpenTelemetry, AWS Elemental (all), Amazon IVS, Migration Evaluator, AWS Cloud Map, Amazon Braket, AWS Ground Station
