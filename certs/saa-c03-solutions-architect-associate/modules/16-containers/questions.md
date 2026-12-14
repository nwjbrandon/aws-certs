# Questions: Containers on AWS: ECS, Fargate, ECR, EKS

SAA-C03 · Module 16 · 51 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.1 · **Difficulty:** easy

A company is breaking a monolithic application into Docker-based microservices. The operations team is small and does not want to provision, patch or scale any servers for the containers. Which solution requires the LEAST operational overhead?

- A. Amazon ECS with the EC2 launch type.
- B. Amazon EKS with self-managed nodes.
- C. Amazon ECS with AWS Fargate.
- D. EC2 instances in an Auto Scaling group with Docker installed by user data.

---

### Q2
**Task:** 2.1 · **Difficulty:** easy

A company runs its applications on Kubernetes clusters in its own data center and uses Helm charts and kubectl for deployments. It wants to move to AWS while keeping its Kubernetes tooling and manifests. Which service should a solutions architect recommend?

- A. Amazon ECS on AWS Fargate.
- B. Amazon EKS.
- C. AWS Elastic Beanstalk with the Docker platform.
- D. AWS Lambda with container images.

---

### Q3
**Task:** 2.1 · **Difficulty:** easy

An application running as an Amazon ECS task on AWS Fargate must read objects from an Amazon S3 bucket. Each ECS service should have only the permissions it needs. How should the permissions be granted?

- A. Store an IAM user's access keys as environment variables in the task definition.
- B. Add the S3 permissions to the task execution role.
- C. Add the S3 permissions to the EC2 instance profile.
- D. Create an IAM role with the S3 permissions and set it as the task role in the task definition.

---

### Q4
**Task:** 2.1 · **Difficulty:** medium

New Amazon ECS tasks on AWS Fargate fail to start with an error saying the image cannot be pulled from a private Amazon ECR repository because access is denied. The tasks also cannot send logs to Amazon CloudWatch Logs. Which change will fix the problem?

- A. Attach a task execution role with the AmazonECSTaskExecutionRolePolicy managed policy to the task definition.
- B. Add ECR permissions to the task role used by the application code.
- C. Add an ECR lifecycle policy to the repository.
- D. Enable enhanced image scanning on the repository.

---

### Q5
**Task:** 2.1 · **Difficulty:** medium

A content management system runs as an Amazon ECS service on AWS Fargate with tasks in three Availability Zones. All tasks must read and write the same set of uploaded files, and the files must persist when tasks are replaced. Which storage solution meets these requirements?

- A. An Amazon EBS volume attached to each task.
- B. An Amazon EFS file system mounted as a volume in the task definition.
- C. Fargate task ephemeral storage increased to 200 GiB.
- D. EC2 instance store volumes on the container hosts.

---

### Q6
**Task:** 3.2 · **Difficulty:** medium

An Amazon ECS service uses the EC2 launch type. During peaks, ECS Service Auto Scaling raises the desired task count, but the new tasks stay in the PROVISIONING state because the cluster has no free CPU or memory. The team wants the cluster to add and remove EC2 instances automatically to fit the tasks. What should a solutions architect do?

- A. Increase the service's desired count manually before each peak.
- B. Double the CPU and memory in the task definition.
- C. Use an Auto Scaling group capacity provider with managed scaling enabled for the cluster.
- D. Add a target tracking policy on average memory utilization to the ECS service.

---

### Q7
**Task:** 4.2 · **Difficulty:** medium

A company runs nightly image-rendering jobs as containers. The jobs checkpoint their progress and can be restarted if interrupted. The company does not want to manage servers and wants the LOWEST cost. Which option should a solutions architect choose?

- A. Amazon ECS tasks on AWS Fargate.
- B. Amazon ECS on EC2 Reserved Instances.
- C. Amazon ECS on EC2 Dedicated Hosts.
- D. Amazon ECS tasks on Fargate Spot.

---

### Q8
**Task:** 3.2 · **Difficulty:** medium

An Amazon ECS service on AWS Fargate sits behind an Application Load Balancer. Load testing shows that each task handles about 500 requests per minute well. The company wants the number of tasks to follow traffic automatically. Which scaling configuration should be used?

- A. ECS Service Auto Scaling with target tracking on the ALBRequestCountPerTarget metric.
- B. EC2 Auto Scaling with target tracking on average CPU of the container instances.
- C. Scheduled scaling actions at the start and end of each business day.
- D. Enable cross-zone load balancing on the ALB.

---

### Q9
**Task:** 2.1 · **Difficulty:** medium

Every time a video is uploaded to an Amazon S3 bucket, a containerized transcoding job must run. Each job can take up to 45 minutes. The company wants an event-driven design without servers to manage. Which solution meets these requirements?

- A. Configure an S3 event notification that invokes an AWS Lambda function to transcode the video.
- B. Create an Amazon EventBridge rule for S3 Object Created events that runs an Amazon ECS task on AWS Fargate.
- C. Run an ECS service that lists the bucket every minute to look for new videos.
- D. Run a cron job on an EC2 instance that checks the bucket and starts containers.

---

### Q10
**Task:** 2.1 · **Difficulty:** easy

A data team has a containerized report job that must run every hour and finishes in about 10 minutes. The team wants to pay only while the job runs and to avoid managing any servers. Which solution meets these requirements?

- A. An EC2 instance with a cron entry that runs the container.
- B. An Amazon ECS service with a desired count of 1 whose container sleeps between runs.
- C. An Amazon EventBridge Scheduler schedule that runs the job as an Amazon ECS task on AWS Fargate.
- D. An Amazon EKS cluster with a managed node group that runs a Kubernetes CronJob.

---

### Q11
**Task:** 2.1 · **Difficulty:** medium

Administrators want to receive an email whenever a task in a production Amazon ECS cluster stops unexpectedly. The solution must be event-driven and need no custom servers. What should a solutions architect configure?

- A. An AWS CloudTrail trail that emails the administrators about StopTask API calls.
- B. A CloudWatch Container Insights dashboard for the cluster.
- C. Enhanced scanning on the cluster's ECR repositories.
- D. An Amazon EventBridge rule that matches ECS Task State Change events with a STOPPED status and targets an Amazon SNS topic with email subscriptions.

---

### Q12
**Task:** 3.2 · **Difficulty:** medium

An Amazon ECS service on AWS Fargate processes messages from an Amazon SQS queue. During the day the queue sometimes grows to thousands of messages, and at night it is empty. The company wants the number of tasks to match the backlog. What should a solutions architect do?

- A. Configure ECS Service Auto Scaling with a policy based on the queue's ApproximateNumberOfMessagesVisible metric (or a backlog-per-task metric).
- B. Configure an EC2 Auto Scaling group to scale on the queue length.
- C. Configure target tracking on the ALBRequestCountPerTarget metric.
- D. Configure scheduled scaling to run 20 tasks during business hours.

---

### Q13
**Task:** 4.2 · **Difficulty:** medium

A company's Amazon ECR repositories contain thousands of old and untagged images produced by CI builds, and storage costs keep rising. Only the 20 most recent tagged images per repository are ever deployed. Which solution reduces cost with the LEAST ongoing effort?

- A. Move the repositories to the S3 Standard-IA storage class.
- B. Create ECR lifecycle policies that expire untagged images and keep only the 20 most recent tagged images.
- C. Enable tag immutability on the repositories.
- D. Configure replication of the repositories to another Region.

---

### Q14
**Task:** 2.1 · **Difficulty:** medium

A company runs ECS clusters in us-east-1 and, for disaster recovery, in us-west-2. Images are pushed only to an ECR repository in us-east-1. The company wants the same images automatically available in us-west-2 so that tasks there can start even if us-east-1 is unavailable. What should a solutions architect do?

- A. Enable S3 Cross-Region Replication on the bucket that stores the ECR images.
- B. Manually push each image to a repository in us-west-2 after every build.
- C. Configure an ECR replication rule that replicates the repository to us-west-2.
- D. Move the images to Amazon ECR Public.

---

### Q15
**Task:** 2.1 · **Difficulty:** medium

A security team requires that container images in Amazon ECR are scanned for operating system and programming language package vulnerabilities, and re-evaluated automatically when new CVEs are published, not just when an image is pushed. Which solution meets these requirements?

- A. Turn on ECR enhanced scanning, which uses Amazon Inspector for continuous scanning.
- B. Turn on basic scanning with scan on push.
- C. Enable Amazon GuardDuty for the account.
- D. Enable Amazon Macie on the ECR repositories.

---

### Q16
**Task:** 2.1 · **Difficulty:** medium

Several applications run as pods in an Amazon EKS cluster on shared EC2 nodes. Only the billing application's pods may write to a specific DynamoDB table. The company wants least privilege without long-term credentials. What should a solutions architect do?

- A. Add the DynamoDB permissions to the node group's EC2 instance role.
- B. Create an IAM role with the DynamoDB permissions and associate it with the billing application's Kubernetes service account using EKS Pod Identity.
- C. Store an IAM user's access keys in a Kubernetes Secret mounted in the billing pods.
- D. Use security groups for pods to restrict access to DynamoDB.

---

### Q17
**Task:** 3.2 · **Difficulty:** medium

A company runs machine learning inference on Amazon EKS and needs GPU-based EC2 instances. The platform team wants AWS to provision and manage the lifecycle of the EC2 worker nodes, including rolling out new AMI versions with graceful node draining, without building its own node automation. Which option should the team choose?

- A. Self-managed nodes using a custom AMI.
- B. AWS Fargate profiles for all pods.
- C. Managed node groups that use the Amazon EKS optimized accelerated (GPU) AMI.
- D. An EC2 Spot Fleet whose instances join the cluster through a user data bootstrap script.

---

### Q18
**Task:** 3.2 · **Difficulty:** medium

A team runs pods on AWS Fargate in an Amazon EKS cluster. A new workload needs persistent storage that several pods in different Availability Zones can mount at the same time. Which storage option should the team use?

- A. Amazon EFS through the EFS CSI driver.
- B. Amazon EBS through the EBS CSI driver.
- C. EC2 instance store volumes.
- D. Amazon FSx for Lustre through the FSx for Lustre CSI driver.

---

### Q19
**Task:** 2.1 · **Difficulty:** medium

A manufacturer already uses Amazon ECS in AWS. Because of data residency rules, some containerized workloads must run on the company's existing servers in its own data center, which has a stable connection to AWS. The company wants to manage these workloads with the same ECS APIs and console. Which solution meets these requirements?

- A. Register the on-premises servers with an ECS cluster by using Amazon ECS Anywhere (EXTERNAL launch type).
- B. Run the workloads on AWS Fargate in the nearest AWS Region.
- C. Deploy Amazon EKS Anywhere clusters on the servers.
- D. Run the workloads in an AWS Local Zone.

---

### Q20
**Task:** 2.1 · **Difficulty:** medium

A mining company needs to run Kubernetes workloads at remote sites that are often completely disconnected from the internet for days. It wants to use the same Kubernetes distribution that Amazon EKS uses and, when connected, view the clusters in the EKS console. Which solution should a solutions architect recommend?

- A. Amazon EKS Hybrid Nodes.
- B. Amazon ECS Anywhere.
- C. An Amazon EKS cluster in the nearest AWS Region that runs the pods on AWS Fargate.
- D. Amazon EKS Anywhere.

---

### Q21
**Task:** 2.1 · **Difficulty:** medium

A company is moving a monolith to microservices on Amazon ECS. Clients must keep using a single HTTPS hostname, and requests to `/orders/*`, `/users/*` and `/catalog/*` must reach different microservices that scale independently. Which combination of steps meets these requirements? (Choose two.)

- A. Put a Network Load Balancer in front of the services and configure path-based routing on it.
- B. Create an Application Load Balancer with listener rules that route each path to its own target group.
- C. Use a Classic Load Balancer with one listener per microservice.
- D. Package all microservices into a single container image and run it as one ECS service.
- E. Run each microservice as its own ECS service registered with its own target group.

---

### Q22
**Task:** 2.1 · **Difficulty:** medium

A company runs an internal API as an Amazon ECS service. Other business units, in their own AWS accounts and VPCs with overlapping CIDR ranges, must call the API privately without VPC peering or traffic over the internet. Which load balancer should front the ECS service?

- A. An internal Application Load Balancer shared through VPC peering.
- B. A Classic Load Balancer.
- C. A Network Load Balancer exposed as a VPC endpoint service through AWS PrivateLink.
- D. An internet-facing Application Load Balancer protected by AWS WAF.

---

### Q23
**Task:** 2.1 · **Difficulty:** hard

Amazon ECS tasks on AWS Fargate run in private subnets that have no route to the internet and no NAT gateway. The tasks must pull images from a private Amazon ECR repository in the same Region. Which combination of steps is required? (Choose three.)

- A. Attach an internet gateway to the VPC.
- B. Create an interface VPC endpoint for com.amazonaws.region.ecr.dkr.
- C. Assign public IP addresses to the tasks.
- D. Create an interface VPC endpoint for com.amazonaws.region.ecr.api.
- E. Create a gateway VPC endpoint for Amazon DynamoDB.
- F. Create a gateway VPC endpoint for Amazon S3.

---

### Q24
**Task:** 4.2 · **Difficulty:** medium

A company runs several Amazon ECS services on AWS Fargate around the clock. Usage is steady and expected to stay that way for at least 3 years. The services are customer-facing and must not be interrupted. How can the company reduce compute costs the MOST without changing the architecture?

- A. Purchase a Compute Savings Plan.
- B. Purchase EC2 Standard Reserved Instances.
- C. Move all services to Fargate Spot.
- D. Move the services to EC2 Dedicated Hosts.

---

### Q25
**Task:** 4.2 · **Difficulty:** hard

A stateless web service runs on Amazon ECS on Fargate. It needs at least 4 tasks that must never be interrupted, and during busy periods it scales to as many as 40 tasks. The extra tasks can tolerate interruptions. Which approach is the MOST cost-effective?

- A. Run all tasks on Fargate Spot.
- B. Use a capacity provider strategy with a base of 4 tasks on FARGATE and the remaining tasks weighted toward FARGATE_SPOT.
- C. Create two separate clusters, one on Fargate and one on Fargate Spot, behind two load balancers.
- D. Buy EC2 Reserved Instances for 40 tasks and use the EC2 launch type.

---

### Q26
**Task:** 3.2 · **Difficulty:** easy

Which AWS service does Amazon ECS Service Auto Scaling use to adjust the desired task count of a service?

- A. Amazon EC2 Auto Scaling.
- B. AWS Lambda.
- C. AWS Systems Manager Automation.
- D. Application Auto Scaling.

---

### Q27
**Task:** 2.1 · **Difficulty:** medium

A containerized application on Amazon ECS needs a database password that is stored in AWS Secrets Manager. The password must not appear in the container image or in plaintext in the task definition. What should a solutions architect do?

- A. Copy the password into the Dockerfile as an environment variable at build time.
- B. Put the password in the environment section of the task definition.
- C. Reference the secret's ARN in the secrets section of the container definition and allow the task execution role to read the secret.
- D. Store the password in an S3 object and download it with the AWS CLI when the container starts, using an IAM user's keys.

---

### Q28
**Task:** 3.2 · **Difficulty:** medium

A data-processing task on Amazon ECS with AWS Fargate needs fast block storage with configurable IOPS for several hundred GiB of temporary working data. The data is not shared between tasks. Which storage option meets these requirements?

- A. An Amazon EBS volume configured in the service or task and attached to each task at launch.
- B. An Amazon EFS file system shared by all tasks.
- C. A bind mount to the host's root volume.
- D. An Amazon S3 bucket mounted with an S3 VPC gateway endpoint.

---

### Q29
**Task:** 2.1 · **Difficulty:** medium

An Amazon ECS service uses the EC2 launch type with container instances in three Availability Zones. The tasks write user-generated files that all tasks must be able to read and modify through standard POSIX file operations, and the files must survive instance failures. Which solution meets these requirements?

- A. A Docker volume on each container instance's root EBS volume.
- B. An Amazon EFS file system mounted as a volume in the task definition.
- C. An Amazon S3 Files volume in the task definition.
- D. An EBS Multi-Attach io2 volume shared by the instances in all three AZs.

---

### Q30
**Task:** 2.1 · **Difficulty:** medium

A company is containerizing a .NET Framework application that runs in Windows containers on Amazon ECS with the EC2 launch type. The application stores shared documents on an SMB file share that is integrated with Active Directory. Which storage service should the tasks use?

- A. Amazon EFS.
- B. Amazon FSx for Lustre.
- C. Amazon EBS volumes attached to each task.
- D. Amazon FSx for Windows File Server.

---

### Q31
**Task:** 3.2 · **Difficulty:** medium

A team wants to run a GPU-accelerated video analytics container on Amazon ECS. A developer proposes AWS Fargate. Which capacity option should a solutions architect recommend instead, and why?

- A. Fargate Spot, because it offers GPU capacity at a lower price.
- B. AWS Lambda with container images, because it supports any container.
- C. The EC2 launch type with GPU instance types (for example through an Auto Scaling group capacity provider), because Fargate does not support GPUs.
- D. Fargate with the largest task size, because large tasks include a GPU.

---

### Q32
**Task:** 2.1 · **Difficulty:** easy

Which statement correctly describes containers compared with virtual machines?

- A. Each container includes its own full guest operating system.
- B. Containers share the host operating system kernel, so many containers can run on one host with less overhead.
- C. Each container requires its own hypervisor.
- D. Containers can only run on Amazon ECS.

---

### Q33
**Task:** 2.1 · **Difficulty:** medium

During large scale-out events, Amazon ECS tasks fail to start because pulls of public base images from Docker Hub hit rate limits. The company wants to keep using the same upstream images with minimal changes. What should a solutions architect do?

- A. Create an Amazon ECR pull through cache rule for Docker Hub and reference images through the private registry.
- B. Add more NAT gateways so pulls come from more IP addresses.
- C. Configure ECR replication from Docker Hub.
- D. Bake the images into a custom AMI for the container instances.

---

### Q34
**Task:** 2.1 · **Difficulty:** medium

A company runs about 20 microservices as Amazon ECS services. The services call each other over HTTP. The company wants the services to find each other by short names, with traffic metrics and retries, without deploying and managing an internal load balancer for each service. Which solution meets these requirements?

- A. Create an internal Application Load Balancer for each service.
- B. Use Amazon ECS Service Connect.
- C. Hard-code the private IP addresses of the tasks in each service's configuration.
- D. Create an Amazon Route 53 public hosted zone with a record for each task.

---

### Q35
**Task:** 2.1 · **Difficulty:** medium

A company updates an Amazon ECS service behind an Application Load Balancer. It wants the new version to run alongside the current one, be tested with test traffic, then receive all production traffic at once, with a fast rollback if alarms fire. Which deployment approach meets these requirements?

- A. A rolling update with minimum healthy percent set to 100.
- B. Delete the service and create a new one with the new task definition.
- C. Stop all tasks, update the task definition and start the tasks again.
- D. A blue/green deployment for the ECS service.

---

### Q36
**Task:** 3.2 · **Difficulty:** medium

In an Amazon EKS cluster with managed node groups, the Horizontal Pod Autoscaler adds pods during peaks, but many new pods stay Pending because the nodes are full. What should a solutions architect add so that nodes are added automatically?

- A. A larger value for the Horizontal Pod Autoscaler's maximum replicas.
- B. A CloudWatch alarm that reboots the nodes.
- C. Higher CPU requests on the pods.
- D. A node autoscaler such as Karpenter or the Kubernetes Cluster Autoscaler.

---

### Q37
**Task:** 2.1 · **Difficulty:** medium

A company runs an application on Amazon EKS in us-east-1 and wants an active-active deployment in eu-west-1 as well. How should the Kubernetes infrastructure be designed?

- A. Create a separate EKS cluster in each Region and route users with Amazon Route 53 or AWS Global Accelerator.
- B. Stretch a single EKS cluster's control plane across both Regions.
- C. Add a node group in eu-west-1 to the existing us-east-1 cluster.
- D. Use EKS Anywhere to join the two Regions into one cluster.

---

### Q38
**Task:** 3.2 · **Difficulty:** medium

An operations team wants CPU, memory, network and disk metrics, plus diagnostic information, at the cluster, service, task and pod level for its Amazon ECS and Amazon EKS workloads, with minimal setup. Which service should it use?

- A. AWS CloudTrail.
- B. AWS Config.
- C. Amazon CloudWatch Container Insights.
- D. AWS Trusted Advisor.

---

### Q39
**Task:** 4.2 · **Difficulty:** medium

A company runs stateless, fault-tolerant batch workers on Amazon EKS managed node groups using x86 On-Demand Instances. The container images can be rebuilt for ARM. Which changes will reduce compute cost? (Choose two.)

- A. Move the nodes to Dedicated Hosts.
- B. Use fewer but much larger nodes that run all the time.
- C. Use Spot Instances in the managed node groups.
- D. Attach Provisioned IOPS io2 volumes to every node.
- E. Use AWS Graviton-based instance types.

---

### Q40
**Task:** 2.1 · **Difficulty:** medium

A security team requires that each Amazon ECS task on EC2 instances has its own security group and its own private IP address in the VPC. Which task networking mode should be used?

- A. bridge
- B. host
- C. awsvpc
- D. none

---

### Q41
**Task:** 2.1 · **Difficulty:** medium

A company wants to run self-managed Kubernetes on its own hardware using exactly the same Kubernetes versions and components that Amazon EKS uses, with security patches tracked by AWS. It does not want an AWS-managed control plane or an AWS support subscription. What should it use?

- A. Amazon EKS Distro.
- B. Amazon ECS Anywhere.
- C. Amazon EKS Auto Mode.
- D. AWS Fargate.

---

### Q42
**Task:** 2.1 · **Difficulty:** medium

A company runs Amazon EKS in AWS. It also has GPU servers in its own data center, connected to the VPC with a reliable AWS Direct Connect link. It wants those servers to run pods managed by the same AWS-managed EKS control plane. Which solution meets this requirement?

- A. Amazon EKS Anywhere on the data center servers.
- B. Amazon EKS Hybrid Nodes.
- C. Amazon ECS Anywhere.
- D. AWS Fargate profiles for the on-premises servers.

---

### Q43
**Task:** 2.1 · **Difficulty:** hard

A company is setting up Amazon ECS Anywhere for servers in its data center. Which are requirements for this setup? (Choose two.)

- A. The servers must run the AWS Fargate platform.
- B. The Amazon ECS agent and the AWS Systems Manager agent must be installed on each server.
- C. Each service must be fronted by an Application Load Balancer.
- D. The servers need a stable connection to the AWS Region.
- E. The servers must be part of an AWS Outposts rack.

---

### Q44
**Task:** 3.2 · **Difficulty:** easy

Which Amazon EKS compute option creates and manages EC2 worker nodes for you in an Auto Scaling group, supports both On-Demand and Spot Instances, and handles node updates through the EKS API?

- A. Self-managed nodes.
- B. AWS Fargate.
- C. Managed node groups.
- D. EKS Hybrid Nodes.

---

### Q45
**Task:** 4.2 · **Difficulty:** hard

A company runs 30 small, spiky ECS services on the EC2 launch type. Average cluster utilization is 20%, but the team keeps extra instances to absorb spikes and spends time patching them. The company wants to pay only for the resources its tasks request and to eliminate host management. Which change should a solutions architect recommend?

- A. Buy Reserved Instances for the current container instances.
- B. Replace the instances with fewer, larger instances.
- C. Change the task placement strategy to spread across instances.
- D. Move the services to AWS Fargate.

---

### Q46
**Task:** 2.1 · **Difficulty:** medium

ECS tasks in account B must pull images from a private Amazon ECR repository in account A. Which configuration allows this while keeping the repository private?

- A. Add a repository policy in account A that allows account B (or its task execution role) the ECR pull actions, and grant those actions in the execution role's IAM policy in account B.
- B. Make the repository public in Amazon ECR Public.
- C. Copy the images manually into account B every week.
- D. Add a bucket policy to the S3 bucket that stores the images.

---

### Q47
**Task:** 3.2 · **Difficulty:** easy

An ECS task on AWS Fargate needs 150 GiB of temporary scratch space while it runs. The data does not need to persist after the task stops. What is the simplest solution?

- A. It is not possible on Fargate; move the task to the EC2 launch type.
- B. Set the ephemeralStorage parameter in the task definition to 150 GiB.
- C. Mount an Amazon EFS file system.
- D. Use a bind mount to the host's instance store.

---

### Q48
**Task:** 2.1 · **Difficulty:** medium

A rolling deployment of a new ECS service revision fails because the new tasks keep failing health checks, and the service keeps trying to start them. The team wants ECS to detect such failed deployments and return to the last working revision automatically. What should they enable?

- A. Set the minimum healthy percent to 0.
- B. Enable tag immutability on the ECR repository.
- C. Enable the ECS deployment circuit breaker with rollback.
- D. Increase the health check grace period to the maximum.

---

### Q49
**Task:** 2.1 · **Difficulty:** medium

Which actions are performed with the permissions of the Amazon ECS task execution role? (Choose two.)

- A. Pulling the container image from a private Amazon ECR repository.
- B. The application reading objects from Amazon S3.
- C. Registering an EC2 container instance with the cluster.
- D. The application writing items to Amazon DynamoDB.
- E. Sending container logs to Amazon CloudWatch Logs with the awslogs log driver.

---

### Q50
**Task:** 3.2 · **Difficulty:** hard

An Amazon ECS service runs on the EC2 launch type. The company wants both the number of tasks and the number of EC2 instances to scale automatically with load, with the least operational overhead. Which combination of steps meets these requirements? (Choose two.)

- A. Adjust the Auto Scaling group's desired capacity by hand each morning.
- B. Write an AWS Lambda function that starts instances when tasks are pending.
- C. Configure ECS Service Auto Scaling with a target tracking policy for the service.
- D. Configure only scheduled scaling actions on the Auto Scaling group.
- E. Associate the Auto Scaling group with the cluster as a capacity provider with managed scaling enabled.

---

### Q51
**Task:** 2.1 · **Difficulty:** medium

Which volume types can be used by Amazon ECS tasks that run on AWS Linux Fargate? (Choose two.)

- A. Amazon EFS file systems.
- B. Amazon FSx for Windows File Server file shares.
- C. Docker volumes that use third-party volume driver plugins.
- D. Amazon EBS volumes attached at task launch.
- E. EC2 instance store volumes.

---
