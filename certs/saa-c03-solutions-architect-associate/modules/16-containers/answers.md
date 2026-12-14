# Answers: Containers on AWS: ECS, Fargate, ECR, EKS

SAA-C03 · Module 16 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** With ECS on Fargate there are no instances to provision, patch or scale. You define CPU and memory per task, and AWS runs the tasks. ECS has no control plane charge, so this is the least operational overhead.

**Why not the others:**
- A: The EC2 launch type requires managing the container instances (AMIs, patching, cluster capacity).
- B: Self-managed nodes mean managing EC2 worker nodes and Kubernetes add-ons, which is the most overhead.
- D: Running Docker by hand on EC2 gives no orchestration, service discovery or task replacement, and the servers still need managing.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html

---

### Q2
**Answer:** B

**Why B:** Amazon EKS runs upstream-conformant Kubernetes with a managed control plane, so existing manifests, Helm charts and kubectl work with few changes. It is the natural target for a company that already runs Kubernetes.

**Why not the others:**
- A: ECS uses its own API and task definitions; Kubernetes manifests and Helm charts would have to be rewritten.
- C: Elastic Beanstalk can run Docker containers but does not use the Kubernetes API.
- D: Lambda container images are for functions, not long-running Kubernetes workloads, and need different packaging.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/what-is-eks.html

---

### Q3
**Answer:** D

**Why D:** The task role provides temporary credentials to the containers in the task. Because it is set per task definition, each service gets only its own permissions.

**Why not the others:**
- A: Long-term access keys in environment variables are visible in the task definition and are a security risk.
- B: The task execution role is used by the ECS agent to pull images, send logs and fetch secrets, not by application code. Mixing the two breaks least privilege.
- C: Fargate has no EC2 instance profile you control, and on EC2 an instance profile would give the permissions to every task on the host.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html

---

### Q4
**Answer:** A

**Why A:** The task execution role is what the Fargate agent uses to authenticate to ECR, pull image layers and write to CloudWatch Logs. The AWS managed AmazonECSTaskExecutionRolePolicy grants exactly those permissions.

**Why not the others:**
- B: The task role is assumed by the application after the container starts; it is not used to pull the image.
- C: Lifecycle policies delete old images; they do not grant access.
- D: Image scanning finds vulnerabilities; it does not affect permissions.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_execution_IAM_role.html

---

### Q5
**Answer:** B

**Why B:** Amazon EFS is a regional, multi-AZ file system that many tasks can mount at the same time, on both Fargate and EC2. Data persists independently of the tasks.

**Why not the others:**
- A: An EBS volume attaches to one task in one AZ, so tasks cannot share it.
- C: Ephemeral storage is private to each task and is deleted when the task stops.
- D: Fargate has no host instances you can use, and instance store is temporary and per host.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/efs-volumes.html

---

### Q6
**Answer:** C

**Why C:** Service Auto Scaling changes only the number of tasks. On the EC2 launch type, an Auto Scaling group capacity provider with managed scaling lets ECS scale the instances in the group based on the capacity that pending and running tasks need, and scale in when it is no longer needed.

**Why not the others:**
- A: Manual changes do not add instances, so the new tasks still cannot be placed.
- B: Bigger tasks need even more free capacity and make placement harder.
- D: Another service scaling policy adds more tasks but still no instances.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/asg-capacity-providers.html

---

### Q7
**Answer:** D

**Why D:** Fargate Spot runs tasks on spare capacity at a large discount compared with regular Fargate. Tasks can be stopped with a two-minute warning, which is acceptable because the jobs checkpoint and restart. No servers are managed.

**Why not the others:**
- A: Regular Fargate works but costs more than Fargate Spot for interruption-tolerant work.
- B: Reserved Instances suit steady workloads running all the time, not nightly jobs, and need instance management.
- C: Dedicated Hosts are the most expensive option and are for licensing or compliance needs.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-capacity-providers.html

---

### Q8
**Answer:** A

**Why A:** ECS Service Auto Scaling (through Application Auto Scaling) supports target tracking on ALBRequestCountPerTarget. Setting the target to about 500 requests per task keeps the task count in line with traffic.

**Why not the others:**
- B: Fargate has no container instances; EC2 Auto Scaling does not change task counts.
- C: Scheduled scaling does not react to actual traffic.
- D: Cross-zone load balancing spreads requests but does not change capacity.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-auto-scaling.html

---

### Q9
**Answer:** B

**Why B:** S3 can send events to Amazon EventBridge, and an EventBridge rule can run an ECS task on Fargate as its target. The task runs as long as needed and stops when done, with no servers to manage.

**Why not the others:**
- A: A Lambda function cannot run a 45-minute job. The maximum timeout was 15 minutes for years and is 30 minutes since November 2026; either way the job is too long.
- C: Polling the bucket wastes compute and adds delay; it is not event-driven.
- D: An EC2 cron host is a server to manage and is not event-driven.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/scheduled_tasks.html

---

### Q10
**Answer:** C

**Why C:** EventBridge Scheduler can start an ECS task on Fargate on a cron or rate schedule. Fargate bills only while the task runs, and there are no servers to manage.

**Why not the others:**
- A: The EC2 instance runs (and is paid for) all the time and must be managed.
- B: A service with a sleeping container pays for the task all hour.
- D: An EKS cluster has a control plane fee plus nodes that run all the time; this is far more overhead for one job.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/scheduled_tasks.html

---

### Q11
**Answer:** D

**Why D:** ECS sends task state change events to EventBridge. A rule that matches lastStatus STOPPED (optionally filtered by stop code) can target an SNS topic, and the email subscriptions notify the administrators. It is serverless and event-driven.

**Why not the others:**
- A: CloudTrail records API calls such as StopTask, but tasks that crash are not stopped by an API call, and CloudTrail does not send email by itself.
- B: A dashboard shows metrics but does not notify anyone.
- C: Image scanning is unrelated to task state.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_cwe_events.html

---

### Q12
**Answer:** A

**Why A:** Service Auto Scaling can use any CloudWatch metric, including the SQS queue depth (with step scaling) or a custom backlog-per-task metric (with target tracking). Task count then follows the number of messages waiting.

**Why not the others:**
- B: Fargate has no EC2 Auto Scaling group to scale; the task count is what must change.
- C: There is no load balancer for a queue worker, so request count does not apply.
- D: Fixed schedules do not match an irregular backlog and waste money when the queue is empty.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-autoscaling-stepscaling.html

---

### Q13
**Answer:** B

**Why B:** ECR lifecycle policies automatically expire images based on rules such as "untagged for more than N days" or "keep only the newest N images with tag prefix X". Once set up, no further effort is needed.

**Why not the others:**
- A: ECR storage is managed by the service; you cannot choose S3 storage classes for it.
- C: Tag immutability stops tags being overwritten; it does not delete anything.
- D: Replication copies images and increases storage cost.

**Ref:** https://docs.aws.amazon.com/AmazonECR/latest/userguide/LifecyclePolicies.html

---

### Q14
**Answer:** C

**Why C:** ECR private registry replication copies images to repositories in other Regions (and other accounts) automatically after each push. The DR Region then has its own copy and does not depend on us-east-1.

**Why not the others:**
- A: The S3 storage behind ECR is managed by AWS and not visible to you.
- B: Manual pushes are error prone and add effort.
- D: Public repositories expose the images to everyone, which is usually unacceptable for private applications.

**Ref:** https://docs.aws.amazon.com/AmazonECR/latest/userguide/replication.html

---

### Q15
**Answer:** A

**Why A:** ECR enhanced scanning integrates with Amazon Inspector to scan OS and language packages, and with continuous scanning it re-evaluates images when new vulnerabilities are published.

**Why not the others:**
- B: Basic scanning covers OS packages and runs on push or manually; it does not continuously re-evaluate images.
- C: GuardDuty detects threats from activity and runtime behavior; it does not scan stored images for CVEs.
- D: Macie finds sensitive data in S3; it does not scan container images.

**Ref:** https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-enhanced.html

---

### Q16
**Answer:** B

**Why B:** EKS Pod Identity links an IAM role to a Kubernetes service account. Only pods using that service account get temporary credentials for the role, so the billing pods get DynamoDB access and the others do not. (IAM roles for service accounts, IRSA, is the older alternative.)

**Why not the others:**
- A: The node role is available to every pod on the node, which breaks least privilege.
- C: Long-term keys in a Secret must be rotated and can leak.
- D: Security groups control network traffic, not IAM authorization to the DynamoDB API.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html

---

### Q17
**Answer:** C

**Why C:** EKS managed node groups create and manage the EC2 instances (in an Auto Scaling group) for you. They support GPU instance types with the EKS optimized accelerated AMI, and AWS handles node updates: it launches nodes with the new AMI, cordons and drains the old ones, and terminates them. This has been true since 2019. EKS Auto Mode (December 2024) goes further by also managing scaling and core add-ons, but it is not offered here, and managed node groups meet the requirements under both older and current EKS.

**Why not the others:**
- A: Self-managed nodes leave provisioning, AMI updates and draining to the team.
- B: Fargate does not support GPUs.
- D: A Spot Fleet with a bootstrap script is self-managed node automation, and Spot interruptions add more work.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/managed-node-groups.html

---

### Q18
**Answer:** A

**Why A:** Pods on Fargate can mount Amazon EFS through the EFS CSI driver. EFS is multi-AZ and supports concurrent access from many pods.

**Why not the others:**
- B: EBS volumes cannot be mounted by Fargate pods, and an EBS volume is limited to one AZ.
- C: Fargate gives no access to instance store volumes.
- D: The FSx for Lustre CSI driver is not supported for pods on Fargate.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/efs-csi.html

---

### Q19
**Answer:** A

**Why A:** ECS Anywhere registers on-premises servers or VMs (with the ECS agent and SSM agent installed) to an ECS cluster. Tasks run with the EXTERNAL launch type and are managed with the same ECS APIs and console, while the data stays on premises. It needs a stable connection to the Region, which the company has.

**Why not the others:**
- B: Fargate runs in AWS Regions, so the data would leave the data center.
- C: EKS Anywhere runs Kubernetes, not ECS, so the company would change orchestrators.
- D: Local Zones are AWS infrastructure, not the company's own data center.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-anywhere.html

---

### Q20
**Answer:** D

**Why D:** EKS Anywhere creates and runs Kubernetes clusters on customer infrastructure using EKS Distro, and the clusters keep running without a connection to AWS. When connected, the EKS Connector can show them in the EKS console.

**Why not the others:**
- A: EKS Hybrid Nodes rely on a control plane in the AWS Region and are not suited to sites that are disconnected for days.
- B: ECS Anywhere needs a stable connection to the Region and does not run Kubernetes.
- C: A Regional cluster with Fargate would run the workloads in AWS, not at the disconnected sites.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/eks-anywhere.html

---

### Q21
**Answer:** B, E

**Why B, E:** An Application Load Balancer supports path-based listener rules on one hostname, sending each path to a different target group. Running each microservice as its own ECS service with its own target group lets each one deploy and scale independently.

**Why not the others:**
- A: Network Load Balancers work at layer 4 and cannot route on HTTP paths.
- C: Classic Load Balancers have no path-based routing and are a legacy option.
- D: One container for everything keeps the monolith and prevents independent scaling.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/alb.html

---

### Q22
**Answer:** C

**Why C:** AWS PrivateLink endpoint services are fronted by a Network Load Balancer. Consumers in other accounts create interface endpoints in their own VPCs, which works with overlapping CIDRs and keeps traffic private, without peering.

**Why not the others:**
- A: VPC peering does not work with overlapping CIDR ranges, and the company wants to avoid peering.
- B: Classic Load Balancers cannot back a PrivateLink endpoint service and are legacy.
- D: An internet-facing load balancer sends traffic over the internet, which is not allowed.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/nlb.html

---

### Q23
**Answer:** B, D, F

**Why B, D, F:** To pull from ECR privately, tasks need the ecr.api endpoint (authentication and API calls) and the ecr.dkr endpoint (Docker registry calls). Image layers are stored in Amazon S3, so an S3 gateway endpoint is also required. (A CloudWatch Logs interface endpoint is also needed if the tasks use awslogs.)

**Why not the others:**
- A: An internet gateway gives internet access, which the design must avoid; it also does not help private subnets without a route.
- C: Public IPs need an internet gateway and route, and the requirement is private access.
- E: ECR does not use DynamoDB for image pulls.

**Ref:** https://docs.aws.amazon.com/AmazonECR/latest/userguide/vpc-endpoints.html

---

### Q24
**Answer:** A

**Why A:** Compute Savings Plans apply to AWS Fargate (as well as EC2 and Lambda) in exchange for a 1- or 3-year spend commitment. For steady usage, a 3-year plan gives the biggest discount with no change to the architecture.

**Why not the others:**
- B: EC2 Reserved Instances do not apply to Fargate usage.
- C: Fargate Spot can interrupt tasks, which is unacceptable for customer-facing services.
- D: Dedicated Hosts change the architecture and cost more.

**Ref:** https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html

---

### Q25
**Answer:** B

**Why B:** A capacity provider strategy can set a base number of tasks on one provider and split the rest by weight. A base of 4 on FARGATE guarantees uninterrupted baseline capacity, and putting additional tasks mostly on FARGATE_SPOT gives the lowest cost for burst capacity.

**Why not the others:**
- A: All-Spot means the baseline could be interrupted.
- C: Two clusters and load balancers add cost and management for no benefit.
- D: Reserving for the peak of 40 tasks wastes money most of the time and adds instance management.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-capacity-providers.html

---

### Q26
**Answer:** D

**Why D:** ECS Service Auto Scaling is built on Application Auto Scaling, which adjusts the desired count of the ECS service using target tracking, step or scheduled policies.

**Why not the others:**
- A: EC2 Auto Scaling scales EC2 instances, not ECS tasks.
- B: Lambda is not used by ECS to scale services.
- C: Systems Manager Automation runs runbooks; it is not the ECS scaling engine.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-auto-scaling.html

---

### Q27
**Answer:** C

**Why C:** The `secrets` section of a container definition references a Secrets Manager secret (or Parameter Store parameter). ECS retrieves the value at task start using the task execution role and injects it as an environment variable, so it never appears in the image or the task definition.

**Why not the others:**
- A: Anyone with the image can read the password.
- B: Values in the environment section are stored in plaintext in the task definition.
- D: Long-term IAM user keys and a plain S3 object add risk and work compared with the native integration.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data-secrets.html

---

### Q28
**Answer:** A

**Why A:** ECS can create and attach a new Amazon EBS volume to each task at launch, on Fargate and EC2, with chosen volume type, size, IOPS and throughput. It gives fast block storage per task, and the volume can be deleted when the task ends.

**Why not the others:**
- B: EFS is shared network file storage; it is not needed for unshared data and does not offer configurable IOPS like EBS.
- C: Fargate does not give access to the host's root volume.
- D: S3 is object storage; a gateway endpoint provides network access, not a mounted block device.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-volumes.html

---

### Q29
**Answer:** B

**Why B:** EFS provides a POSIX file system that tasks on container instances in all Availability Zones can mount concurrently. Data is stored redundantly across AZs and survives instance failures.

**Why not the others:**
- A: Docker volumes on an instance's root volume are local to that instance and are lost with it.
- C: S3 Files volumes (launched April 2026) are supported for Fargate and ECS Managed Instances but not for the EC2 launch type. Before that launch, no such volume type existed.
- D: EBS Multi-Attach works only within one AZ and needs a cluster-aware file system.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/efs-volumes.html

---

### Q30
**Answer:** D

**Why D:** FSx for Windows File Server provides fully managed SMB shares integrated with Active Directory. ECS Windows containers on the EC2 launch type can use FSx for Windows File Server volumes in the task definition.

**Why not the others:**
- A: EFS uses NFS and is supported for Linux, not Windows containers.
- B: FSx for Lustre is a high-performance Linux file system, not an SMB share.
- C: EBS volumes are per task and not shared, and they do not provide an AD-integrated SMB share.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/wfsx-volumes.html

---

### Q31
**Answer:** C

**Why C:** Fargate does not provide GPUs. GPU workloads on ECS need EC2 capacity with GPU instance types, for example through an Auto Scaling group capacity provider using the ECS GPU-optimized AMI. (Since September 2025, ECS Managed Instances can also provide GPU EC2 capacity with AWS handling the instances.)

**Why not the others:**
- A: Fargate Spot has the same lack of GPU support as Fargate.
- B: Lambda does not offer GPUs and limits run time.
- D: No Fargate task size includes a GPU.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-gpu.html

---

### Q32
**Answer:** B

**Why B:** Containers are isolated processes that share the host's OS kernel. Without a guest OS per workload they are smaller and start faster, and one host can run many of them.

**Why not the others:**
- A: A full guest OS per workload describes virtual machines.
- C: Hypervisors run VMs; containers use a container runtime on one host OS.
- D: Containers run on any compatible runtime: laptops, on-premises servers, ECS, EKS and other platforms.

**Ref:** https://aws.amazon.com/what-is/containerization/

---

### Q33
**Answer:** A

**Why A:** An ECR pull through cache rule caches images from upstream registries such as Docker Hub in your private registry. After the first pull, tasks pull from ECR, avoiding Docker Hub rate limits, and ECR keeps the cache in sync with the upstream.

**Why not the others:**
- B: More NAT gateways do not reliably avoid rate limits and add cost.
- C: ECR replication copies between ECR registries; it cannot replicate from Docker Hub.
- D: Custom AMIs only help the EC2 launch type and require rebuilding AMIs for every image change.

**Ref:** https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html

---

### Q34
**Answer:** B

**Why B:** ECS Service Connect gives each service a short name in a namespace (AWS Cloud Map) and adds a managed proxy to each task for service-to-service traffic, with retries and connection metrics, without internal load balancers.

**Why not the others:**
- A: Twenty internal load balancers add cost and management, which the company wants to avoid.
- C: Task IP addresses change whenever tasks are replaced.
- D: A public hosted zone exposes internal names, and maintaining a record per task by hand does not work as tasks change.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html

---

### Q35
**Answer:** D

**Why D:** A blue/green deployment starts the new (green) revision alongside the current (blue) one, can route test traffic to green through a test listener, shifts production traffic in one step, and rolls back quickly by sending traffic back to blue. ECS supports this through AWS CodeDeploy and, since July 2025, as a built-in ECS deployment strategy; either way the approach is blue/green.

**Why not the others:**
- A: A rolling update replaces tasks gradually and does not provide a separate test phase or an all-at-once switch.
- B: Recreating the service causes downtime and has no quick rollback.
- C: Stopping all tasks causes an outage.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-blue-green.html

---

### Q36
**Answer:** D

**Why D:** The Horizontal Pod Autoscaler adds pods; a node autoscaler such as Karpenter or the Cluster Autoscaler adds nodes when pods are Pending because of insufficient capacity, and removes nodes that are underused.

**Why not the others:**
- A: More replicas only create more Pending pods.
- B: Rebooting nodes does not add capacity.
- C: Higher requests make each pod harder to place.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/autoscaling.html

---

### Q37
**Answer:** A

**Why A:** An EKS cluster and its control plane are Regional. For multi-Region, run a cluster in each Region, deploy the application to both, and route users with Route 53 (latency or failover routing) or Global Accelerator.

**Why not the others:**
- B: An EKS control plane cannot span Regions.
- C: Node groups must be in the cluster's Region.
- D: EKS Anywhere is for customer-managed infrastructure; it does not merge AWS Regions into one cluster.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/what-is-eks.html

---

### Q38
**Answer:** C

**Why C:** CloudWatch Container Insights collects, aggregates and summarizes metrics and logs from ECS and EKS (and Kubernetes on EC2) at cluster, node, service, task and pod level, with ready-made dashboards.

**Why not the others:**
- A: CloudTrail records API calls, not resource utilization.
- B: AWS Config records configuration changes and compliance, not performance metrics.
- D: Trusted Advisor gives best-practice checks, not detailed container metrics.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContainerInsights.html

---

### Q39
**Answer:** C, E

**Why C, E:** Managed node groups support Spot Instances, which suit stateless, fault-tolerant workers at a large discount. Graviton (ARM) instances give better price performance than comparable x86 instances, and the images can be rebuilt for ARM.

**Why not the others:**
- A: Dedicated Hosts cost more; they are for licensing or compliance.
- B: Large nodes running all the time waste capacity when load is low.
- D: io2 volumes add cost and do nothing for compute.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/managed-node-groups.html

---

### Q40
**Answer:** C

**Why C:** In awsvpc mode, each task gets its own elastic network interface with a private IP address from the subnet, and security groups are applied to that ENI, so each task can have its own security group. Fargate always uses awsvpc.

**Why not the others:**
- A: Bridge mode uses Docker's virtual network on the host; tasks share the instance's ENI and security groups.
- B: Host mode maps container ports directly to the host's network interface, so tasks share it.
- D: none gives the containers no external networking.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-networking-awsvpc.html

---

### Q41
**Answer:** A

**Why A:** Amazon EKS Distro is the open-source Kubernetes distribution used by EKS, with the same versions and patched dependencies. Customers can run it anywhere and manage it themselves, with no managed control plane.

**Why not the others:**
- B: ECS Anywhere runs ECS, not Kubernetes.
- C: EKS Auto Mode is a feature of the managed EKS service in AWS Regions.
- D: Fargate is a serverless compute engine in AWS Regions.

**Ref:** https://aws.amazon.com/eks/eks-distro/

---

### Q42
**Answer:** B

**Why B:** EKS Hybrid Nodes join on-premises servers as nodes to an EKS cluster whose control plane runs in the AWS Region. They need reliable connectivity, which Direct Connect provides, and the same cluster manages cloud and on-premises pods.

**Why not the others:**
- A: EKS Anywhere runs a separate, customer-managed cluster on premises, not the same AWS-managed control plane.
- C: ECS Anywhere is for ECS, not Kubernetes pods.
- D: Fargate runs only in AWS infrastructure.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/hybrid-nodes-overview.html

---

### Q43
**Answer:** B, D

**Why B, D:** Each ECS Anywhere server needs the SSM agent (registered with a Systems Manager hybrid activation) and the ECS agent. The control plane stays in the Region, so the servers need a stable connection to it.

**Why not the others:**
- A: Fargate is not available on customer servers; tasks use the EXTERNAL launch type.
- C: Elastic Load Balancing is not supported for ECS Anywhere tasks.
- E: Outposts is a different offering; ECS Anywhere uses your own servers or VMs.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-anywhere.html

---

### Q44
**Answer:** C

**Why C:** Managed node groups create EC2 nodes in an EKS-managed Auto Scaling group, support On-Demand and Spot capacity, and let you update node versions through the EKS API with graceful draining.

**Why not the others:**
- A: Self-managed nodes are launched and updated by you.
- B: Fargate has no EC2 nodes for you to see or manage.
- D: Hybrid Nodes are your own on-premises machines, not EC2 instances.

**Ref:** https://docs.aws.amazon.com/eks/latest/userguide/managed-node-groups.html

---

### Q45
**Answer:** D

**Why D:** Fargate bills for the vCPU and memory each task requests, for as long as it runs, so idle headroom on instances disappears. AWS manages the underlying hosts, so there is nothing to patch.

**Why not the others:**
- A: Reserved Instances lower the price of capacity that stays 80% idle and keep host management.
- B: Larger instances still need patching and still sit mostly idle.
- C: A spread strategy lowers packing density, which increases the instances needed.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html

---

### Q46
**Answer:** A

**Why A:** ECR repository policies are resource-based policies. Allowing account B (or a specific role) the pull actions (ecr:BatchGetImage, ecr:GetDownloadUrlForLayer, ecr:BatchCheckLayerAvailability), together with matching IAM permissions in account B, enables cross-account pulls while keeping the repository private.

**Why not the others:**
- B: A public repository exposes the images to everyone.
- C: Manual copying is error prone and delayed.
- D: The storage behind ECR is managed by AWS and is not accessible to customers.

**Ref:** https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policies.html

---

### Q47
**Answer:** B

**Why B:** Fargate tasks get 20 GiB of ephemeral storage by default, and the ephemeralStorage parameter raises it to as much as 200 GiB. 150 GiB fits, and the storage is discarded when the task stops.

**Why not the others:**
- A: Fargate supports up to 200 GiB, so moving off Fargate is unnecessary.
- C: EFS adds a persistent shared file system that is not needed for scratch data.
- D: Fargate gives no access to host instance store.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-task-storage.html

---

### Q48
**Answer:** C

**Why C:** The ECS deployment circuit breaker detects a deployment that cannot reach a steady state (for example tasks that keep failing health checks). With rollback enabled, ECS returns the service to the last completed deployment.

**Why not the others:**
- A: A minimum healthy percent of 0 allows all old tasks to stop, risking a full outage.
- B: Tag immutability prevents overwriting image tags; it does not detect failed deployments.
- D: A longer grace period only delays the detection of unhealthy tasks.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-circuit-breaker.html

---

### Q49
**Answer:** A, E

**Why A, E:** The task execution role is used by the ECS agent (or Fargate) on your behalf to pull images from private ECR repositories and to send logs to CloudWatch Logs with the awslogs driver. It is also used to fetch secrets for injection.

**Why not the others:**
- B: Application calls to S3 use the task role.
- C: Registering container instances uses the EC2 instance profile on the host.
- D: Application calls to DynamoDB use the task role.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_execution_IAM_role.html

---

### Q50
**Answer:** C, E

**Why C, E:** Service Auto Scaling adjusts the number of tasks with load. An Auto Scaling group capacity provider with managed scaling makes the cluster add instances when tasks need capacity and remove them when they do not. Together they scale both layers with no custom code.

**Why not the others:**
- A: Manual changes are operational overhead and do not follow load.
- B: A custom Lambda function duplicates what managed scaling already does.
- D: Scheduled actions alone do not react to actual demand.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cluster-auto-scaling.html

---

### Q51
**Answer:** A, D

**Why A, D:** Linux tasks on Fargate can mount Amazon EFS file systems and can have an Amazon EBS volume attached at launch (platform version 1.4.0 or later). They also get ephemeral storage and, since 2026, S3 Files volumes.

**Why not the others:**
- B: FSx for Windows File Server volumes are supported for Windows containers on the EC2 launch type, not Linux Fargate.
- C: Third-party Docker volume plugins need access to the host, which Fargate does not provide.
- E: Fargate gives no access to instance store.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_data_volumes.html

---
