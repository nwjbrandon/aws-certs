# Containers on AWS: ECS, Fargate, ECR, EKS

SAA-C03 · Module 16 · questions in [questions.md](questions.md) · answers in [answers.md](answers.md)

## Exam relevance

| Task | What the exam tests here |
|---|---|
| 2.1 Design scalable and loosely coupled architectures | Migrating applications into containers, microservices behind an ALB, ECS/EKS with SQS and EventBridge, choosing ECS vs EKS |
| 3.2 Design high-performing and elastic compute solutions | ECS Service Auto Scaling vs cluster (EC2) scaling with capacity providers, Fargate vs EC2 vs Managed Instances, EKS node types |
| 4.2 Design cost-optimized compute solutions | Fargate vs EC2 cost trade-offs, Spot capacity (Fargate Spot, Spot in node groups and capacity providers), right-sizing, Savings Plans |

Typical exam signals: "containerize", "without managing servers" (Fargate), "already uses Kubernetes" (EKS),
"run containers on premises with the AWS control plane" (ECS Anywhere / EKS Hybrid Nodes / EKS Anywhere),
"shared persistent storage across AZs" (EFS), "tasks need permissions to S3" (task role), "pull image from
ECR fails" (execution role), "interruption-tolerant" (Spot).

## Core concepts

### Docker and containers

- A container packages an application with its dependencies and runs the same on any host with a container
  runtime. Containers share the host OS kernel, so they are lighter and start faster than VMs; many can run on one host.
- **Dockerfile** -> build -> **image** -> push to a **registry** -> pull -> run as a **container**.
- Registries: **Docker Hub** (public), **Amazon ECR** private repositories, **Amazon ECR Public** (gallery.ecr.aws).

### Amazon ECS (Elastic Container Service)

AWS's own container orchestrator. Free control plane; you pay for the compute.

- **Task definition**: JSON blueprint (image, CPU/memory, ports, environment, volumes, IAM roles, logging).
- **Task**: a running instance of a task definition (one or more containers).
- **Service**: keeps a desired number of tasks running, replaces failed tasks, integrates with load balancers,
  supports rolling, **built-in blue/green, linear and canary** deployments (2025, no CodeDeploy required)
  and the deployment circuit breaker.
- **Cluster**: logical grouping of tasks/services and capacity.

Capacity (launch types / capacity providers):

| Option | You manage | Notes |
|---|---|---|
| **EC2 launch type** | EC2 instances (AMI, patching, scaling) with the ECS agent | Most control; GPUs, specific instance types; pay for instances whether used or not |
| **Fargate** | Nothing below the task | Serverless; pay per vCPU/memory per second; each task isolated; no SSH to hosts |
| **Fargate Spot** | Nothing | Up to ~70% cheaper; tasks can be stopped with a 2-minute warning |
| **ECS Managed Instances** (Sept 2025) | Nothing (AWS patches and scales EC2) | EC2 instance choice (GPU, specific families, Spot since Dec 2025) with Fargate-like operations; EC2 price plus a management fee |
| **EXTERNAL (ECS Anywhere)** | Your on-premises servers/VMs | ECS agent + SSM agent; AWS-managed control plane |

- Fargate ephemeral storage: 20 GiB default, configurable up to **200 GiB**.
- **Capacity providers**: Fargate, Fargate Spot, or an **Auto Scaling group capacity provider** (with managed
  scaling) for the EC2 launch type; a capacity provider strategy can mix them (for example base on Fargate, burst on Fargate Spot).
- **ECS Express Mode** (Nov 2025): give it an image and it creates a Fargate service, ALB with TLS, auto scaling
  and a URL. AWS recommends it as the migration path from **AWS App Runner**, which closed to new customers on 30 April 2026.

### IAM roles for ECS

| Role | Used by | For |
|---|---|---|
| **EC2 instance profile** (EC2 launch type only) | ECS agent on the host | Register the instance, talk to ECS, (and, for EC2, pull images/logs if no execution role) |
| **Task execution role** | ECS / Fargate agent | Pull images from ECR, send logs to CloudWatch Logs, fetch secrets from Secrets Manager / SSM Parameter Store for injection |
| **Task role** | Your application code in the task | Call AWS APIs (S3, DynamoDB, SQS...). Defined per task definition, so each service gets least privilege |

Never put access keys in images or environment variables.

### Load balancing

- **ALB**: the default choice. Path/host routing to many services, dynamic host port mapping on EC2, target type `ip` for Fargate (awsvpc).
- **NLB**: very high throughput, TCP/UDP, static IPs, or to expose a service through **AWS PrivateLink**.
- **CLB**: legacy; not supported for Fargate.
- Networking mode **awsvpc** (required on Fargate) gives each task its own ENI and private IP, so security groups apply per task.
- **ECS Service Connect** / service discovery (AWS Cloud Map) for service-to-service calls without an internal load balancer.

### Storage for containers

| Need | Option |
|---|---|
| Shared, persistent, multi-AZ file storage for tasks on EC2 **and Fargate** | **Amazon EFS** volumes |
| Shared file access to data that already lives in an S3 bucket | **Amazon S3 Files** volumes (April 2026; Fargate and ECS Managed Instances, **not** the EC2 launch type) |
| High-performance block storage per task | **Amazon EBS** volume attached at task launch (Jan 2024; one new volume per task, same AZ, EC2 and Fargate) |
| Scratch space | Task ephemeral storage (Fargate up to 200 GiB) or bind mounts |
| Windows shares / Lustre | FSx for Windows File Server (EC2) / FSx for Lustre (EKS via CSI) |

### Scaling

- **ECS Service Auto Scaling** (via Application Auto Scaling) changes the **number of tasks**:
  - Target tracking on `ECSServiceAverageCPUUtilization`, `ECSServiceAverageMemoryUtilization`, or `ALBRequestCountPerTarget`.
  - Step scaling on any CloudWatch alarm (for example SQS queue depth); scheduled scaling for predictable changes; predictive scaling.
- **Cluster scaling (EC2 launch type)**: more tasks need more instances. Use an **ASG capacity provider with
  managed scaling**, which grows/shrinks the ASG based on the capacity the tasks need (CPU, memory, ENIs).
  Plain ASG CPU scaling is the older, less accurate method.
- Fargate needs only service scaling (no instances).

### Event-driven ECS patterns

- **EventBridge rule -> RunTask**: for example an S3 object-created event starts a Fargate task that processes the object
  and writes to DynamoDB (task role grants S3 + DynamoDB).
- **EventBridge Scheduler / scheduled rule -> RunTask**: batch jobs every hour on Fargate.
- **SQS + ECS service**: tasks poll the queue; service auto scaling on queue depth (backlog per task).
- **EventBridge on ECS Task State Change** (for example stopped/exited) -> SNS -> email the administrators.

### Amazon ECR (Elastic Container Registry)

- Private and public registries for OCI/Docker images; data stored durably in S3 behind the scenes.
- Access through IAM (identity policies + repository policies for cross-account pulls). "Access denied when
  pulling" = check the execution role / instance profile / repository policy.
- Features: **image scanning** (basic, and **enhanced** via Amazon Inspector with continuous re-scanning),
  **tag immutability**, **lifecycle policies** (expire old/untagged images to cut cost), **cross-Region and cross-account
  replication**, **pull through cache** (cache Docker Hub, ECR Public, Quay, GitHub, Chainguard and other upstream
  images in your private registry), KMS encryption, **managed signing** (Nov 2025, with AWS Signer).
- Use an **interface VPC endpoint** for ECR API/DKR plus an **S3 gateway endpoint** (image layers) for tasks in private subnets without NAT.

### Amazon EKS (Elastic Kubernetes Service)

Managed Kubernetes control plane (multi-AZ, AWS-operated). Kubernetes is open source and cloud-agnostic, so EKS
fits companies that already run Kubernetes on premises or in another cloud and want portability.

- **Pods** run on nodes in private subnets; Services of type LoadBalancer create ELBs (AWS Load Balancer Controller creates ALB/NLB).
- One cluster per Region; for multi-Region, run a cluster in each Region.
- Monitoring: **CloudWatch Container Insights**.
- Pod permissions: **EKS Pod Identity** (recommended) or IAM roles for service accounts (IRSA).
- Compute options:

| Option | Who manages nodes | Notes |
|---|---|---|
| **Managed node groups** | EKS creates and updates EC2 nodes in an ASG | On-Demand or Spot; EKS-optimized AMIs |
| **Self-managed nodes** | You (your ASG, your AMI, your updates) | Most control, custom AMIs |
| **AWS Fargate** | Nobody (one pod per micro-VM) | No DaemonSets, no EBS; EFS supported |
| **EKS Auto Mode** (Dec 2024) | AWS (Karpenter-based provisioning, patching, core add-ons) | Least node management while keeping EC2 choice |
| **EKS Hybrid Nodes** (Dec 2024) | You (your on-premises hardware) | Joins on-premises servers to an EKS control plane in the cloud; needs reliable connectivity |

- Storage via **CSI drivers** and a StorageClass: **EBS** (not on Fargate), **EFS** (works with Fargate), **FSx for Lustre**,
  **FSx for NetApp ONTAP**, and S3 (Mountpoint for S3 CSI driver).
- Kubernetes version support: about 14 months standard support, then 12 months of paid extended support.

### Running containers outside AWS Regions

| Option | What it is | When |
|---|---|---|
| **ECS Anywhere** | EXTERNAL launch type: your servers register to an ECS cluster (ECS agent + SSM agent); AWS-managed control plane | Need stable connectivity to the Region; compliance, latency, data residency, on-prem processing |
| **EKS Hybrid Nodes** | On-premises nodes joined to a cloud EKS cluster | Kubernetes users with reliable connectivity |
| **EKS Anywhere** | Kubernetes clusters fully on your infrastructure, built on **EKS Distro**; optional **EKS Connector** to view in the EKS console | Disconnected or air-gapped sites; you run the control plane |
| **EKS Distro** | The open-source Kubernetes distribution that EKS uses | Self-managed Kubernetes anywhere with the same versions as EKS |

## Decision tables

| Scenario says | Pick |
|---|---|
| Run containers, no servers to manage, pay per task | ECS on Fargate |
| Already using Kubernetes / need Kubernetes API, portability across clouds | EKS |
| Need specific EC2 instance types or GPUs but no instance management | ECS Managed Instances or EKS Auto Mode |
| Need full control of hosts (custom AMI, daemons, host access) | ECS EC2 launch type or EKS self-managed nodes |
| Fault-tolerant batch containers at lowest cost | Fargate Spot or Spot capacity in a capacity provider / node group |
| Simple web app from an image with least setup | ECS Express Mode (App Runner is closed to new customers) |
| Task must read S3 | Task role (not instance profile, not keys) |
| Task cannot pull image or write logs | Task execution role |
| Persistent shared files across AZs, also on Fargate | EFS |
| Containers need file access to data already in S3 | S3 Files volume (Fargate / Managed Instances) |
| Run tasks on new S3 objects or on a schedule | EventBridge rule / Scheduler -> ECS RunTask |
| Containers on premises, AWS control plane | ECS Anywhere (ECS) or EKS Hybrid Nodes (Kubernetes) |
| Kubernetes on premises, possibly disconnected | EKS Anywhere |
| Remove old images automatically | ECR lifecycle policy |
| Image available in another Region | ECR replication |
| Avoid Docker Hub rate limits | ECR pull through cache |

### ECS service scaling vs cluster scaling

| | ECS Service Auto Scaling | ASG capacity provider (managed scaling) |
|---|---|---|
| Scales | Number of tasks | Number of EC2 instances |
| Engine | Application Auto Scaling | EC2 Auto Scaling driven by ECS |
| Needed on Fargate? | Yes | No |

## Architecture patterns

```
Users -> ALB (path /api, /web) -> ECS service A (Fargate, tasks in 3 AZs, task role -> DynamoDB)
                              -> ECS service B (Fargate) -> EFS (shared files)
ECS Service Auto Scaling: target tracking on CPU or ALBRequestCountPerTarget
```

```
S3 upload --event--> EventBridge rule --RunTask--> Fargate task (task role: S3 read, DynamoDB write)
EventBridge Scheduler (hourly) --RunTask--> Fargate batch task
ECS Task State Change (STOPPED) --> EventBridge rule --> SNS --> email
```

```
Producers -> SQS -> ECS service (tasks poll) ; step scaling on ApproximateNumberOfMessagesVisible
```

```
Corporate DC servers (ECS agent + SSM agent) --register--> ECS cluster (Region)   [ECS Anywhere]
On-prem Kubernetes (EKS Distro) --EKS Connector--> EKS console                  [EKS Anywhere]
```

## Recent changes

- **EBS volumes for ECS tasks** on Fargate and EC2 (Jan 2024).
- **EKS Auto Mode** and **EKS Hybrid Nodes** (re:Invent, Dec 2024). **EKS Pod Identity** (Nov 2023) is the
  simpler way to give pods IAM roles.
- **ECS built-in blue/green** (Jul 2025) and **linear/canary** (Oct 2025) deployments without CodeDeploy.
- **ECS Managed Instances** (Sept 2025): AWS-managed EC2 capacity for ECS; Spot support (Dec 2025).
- **ECS Express Mode** (Nov 2025). **AWS App Runner** closed to new customers on 30 April 2026.
- **Amazon S3 Files** (April 2026) can be mounted as ECS volumes on Fargate and Managed Instances, not on the EC2 launch type.
  The slide on S3 Files is current.
- **AWS Lambda maximum timeout** rose from 15 to 30 minutes (Nov 2026). Long container jobs (for example
  45 minutes or more) still need ECS/Fargate or AWS Batch under either limit.
- Exam-lag note: features from roughly mid-2026 on, and S3 Files (April 2026), are listed for awareness. No answer
  key in this module depends on them; S3 Files appears only as a distractor that is wrong under old and new behaviour.
- **ECR**: managed signing (Nov 2025), Clair basic scanning replaced with AWS-native basic scanning (2025-26),
  pull through cache for more upstreams including Chainguard (2026).

## Exam traps

- **Task role vs task execution role**: app code permissions = task role; pulling images, logs and secrets = execution role.
- **ECS Service Auto Scaling does not add EC2 instances**. On the EC2 launch type you also need cluster capacity (capacity provider).
- **Fargate** cannot use EBS-backed Kubernetes PersistentVolumes on EKS (use EFS), cannot run DaemonSets, and gives no host access.
- **EFS** works with Fargate on ECS and EKS; **EBS** is single-AZ.
- **S3 Files** volumes are not supported on the ECS EC2 launch type.
- **ECS Anywhere** needs a stable connection to the Region; for disconnected Kubernetes use **EKS Anywhere**.
- **CLB** is not supported with Fargate; use ALB or NLB.
- ECS vs EKS: if the scenario does not mention Kubernetes, ECS (often Fargate) is usually the lower-overhead answer.
- Spot (Fargate Spot, Spot node groups) only for interruption-tolerant workloads.
- Elastic Beanstalk can run Docker too, but questions about orchestration and microservices expect ECS/EKS.

## Key takeaways

- Containers share the host kernel; images live in ECR (private/public) or Docker Hub.
- ECS = AWS orchestrator; EKS = managed Kubernetes. Both run on EC2 or Fargate.
- Fargate = serverless containers, pay per task vCPU/memory; Fargate Spot for interruptible work.
- ECS Managed Instances / EKS Auto Mode = EC2 choice without node management.
- Task role for app permissions; execution role for ECR pull, logs, secrets; instance profile for the EC2 host agent.
- ALB for most ECS services; NLB for extreme performance or PrivateLink; awsvpc gives each task an ENI.
- EFS for shared persistent storage across AZs (EC2 and Fargate); EBS per task for block storage.
- ECS Service Auto Scaling scales tasks (CPU, memory, ALB requests); capacity providers scale EC2 instances.
- EventBridge can start ECS tasks on events or schedules and react to task state changes.
- ECR: scanning (enhanced = Inspector), lifecycle policies, replication, pull through cache, immutability.
- EKS node types: managed node groups, self-managed nodes, Fargate, Auto Mode, Hybrid Nodes.
- EKS storage through CSI drivers: EBS, EFS, FSx for Lustre, FSx for NetApp ONTAP.
- ECS Anywhere = EXTERNAL launch type with ECS + SSM agents; EKS Anywhere = on-prem clusters built on EKS Distro.

## Further reading

- ECS Developer Guide: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/Welcome.html
- Fargate for ECS: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html
- ECS task IAM role: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html
- ECS task execution role: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_execution_IAM_role.html
- ECS service auto scaling: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-auto-scaling.html
- ECS Managed Instances: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ManagedInstances.html
- ECS Anywhere: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-anywhere.html
- ECR User Guide: https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html
- EKS User Guide: https://docs.aws.amazon.com/eks/latest/userguide/what-is-eks.html
- EKS Anywhere: https://anywhere.eks.amazonaws.com/docs/
