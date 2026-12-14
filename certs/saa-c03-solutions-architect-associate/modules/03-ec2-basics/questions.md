# Questions: Amazon EC2: Basics

SAA-C03 · Module 03 · 61 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 3.2 · **Difficulty:** easy

A company self-manages an in-memory key-value database on Amazon EC2. The working data set is 400 GiB and must stay entirely in RAM for low-latency reads. Which instance family is the BEST fit?

- A. Compute optimized (C family)
- B. Memory optimized (R family)
- C. Storage optimized (I family)
- D. Burstable general purpose (T family)

---

### Q2
**Task:** 3.2 · **Difficulty:** easy

A media company transcodes uploaded videos into several formats. The work is CPU-bound and needs little memory per core. Which EC2 instance family should a solutions architect choose for the best performance per dollar?

- A. Memory optimized (X family)
- B. Storage optimized (D family)
- C. Burstable general purpose (T family)
- D. Compute optimized (C family)

---

### Q3
**Task:** 3.2 · **Difficulty:** medium

A team runs an Apache Cassandra cluster on EC2. Each node needs very high random read and write IOPS with low latency to locally attached NVMe storage. Data is replicated across nodes. Which instance family should they use?

- A. Storage optimized (I family)
- B. Compute optimized (C family)
- C. General purpose (M family)
- D. Accelerated computing (G family)

---

### Q4
**Task:** 3.2 · **Difficulty:** easy

A company runs a Java application server with steady, moderate CPU use and a balanced need for memory and networking. Which instance family is MOST appropriate?

- A. Memory optimized (R family)
- B. Accelerated computing (P family)
- C. General purpose (M family)
- D. Storage optimized (I family)

---

### Q5
**Task:** 4.2 · **Difficulty:** easy

An internal wiki gets little traffic most of the day, with short bursts of activity when teams publish updates. Average CPU use is under 10%. Which instance option is the MOST cost-effective?

- A. A compute optimized C instance.
- B. A burstable T instance.
- C. A memory optimized R instance.
- D. A Dedicated Host.

---

### Q6
**Task:** 3.2 · **Difficulty:** easy

What does the instance type name `m5.2xlarge` describe?

- A. Instance family M, generation 5, size 2xlarge.
- B. Memory optimized instance with 5 GiB of RAM and 2 vCPUs.
- C. An instance with 5 network interfaces and 2 extra-large EBS volumes.
- D. Generation M, family 5, with two instance store volumes.

---

### Q7
**Task:** 3.2 · **Difficulty:** medium

Which workloads are good matches for compute optimized EC2 instances? (Choose two.)

- A. An in-memory SAP HANA database.
- B. Batch processing jobs that keep every vCPU busy.
- C. Scientific modelling and high performance computing simulations.
- D. A data warehouse that needs terabytes of local disk throughput.
- E. A developer test box that is idle most of the day.

---

### Q8
**Task:** 4.2 · **Difficulty:** medium

A company runs containerized microservices written in Python and Go on x86 general purpose instances. It wants better price-performance with minimal changes. The services have no x86-only dependencies. What should the solutions architect recommend?

- A. Move to larger x86 instances so fewer instances are needed.
- B. Move to Dedicated Instances.
- C. Move to memory optimized instances.
- D. Rebuild the container images for Arm64 and run them on AWS Graviton-based instances.

---

### Q9
**Task:** 3.2 · **Difficulty:** hard

A reporting server runs on a `t3.medium` instance in standard credit mode. After a new feature launched, CPU use stays near 80% for hours, and response times have become very slow even though the instance is healthy. What is the MOST likely cause and fix?

- A. The EBS volume is too small; increase the volume size.
- B. The security group is throttling traffic; add more inbound rules.
- C. The instance has exhausted its CPU credits and is held at baseline; use unlimited mode or move to a fixed-performance family such as M or C.
- D. The instance is in the wrong Availability Zone; move it to another AZ.

---

### Q10
**Task:** 3.2 · **Difficulty:** easy

A solutions architect wants every new EC2 web server to install the latest security updates and the Apache web server automatically when it is first launched, with no manual steps. What should the architect use?

- A. A user data script supplied at launch.
- B. A security group rule.
- C. An Elastic IP address.
- D. An IAM password policy.

---

### Q11
**Task:** 3.2 · **Difficulty:** medium

An engineer stops an instance, edits its user data to install an extra package, and starts it again. The package is not installed. The script itself is correct. Why?

- A. User data scripts run only on Windows instances.
- B. User data cannot be edited once an instance exists.
- C. The engineer needed `sudo` in the script because user data runs as a normal user.
- D. By default, user data runs only during the first boot of the instance.

---

### Q12
**Task:** 1.2 · **Difficulty:** medium

A security group allows inbound HTTPS (443) from 0.0.0.0/0. An engineer deletes all outbound rules from the security group. Clients can still load the website. Why?

- A. Outbound rules are ignored for HTTPS traffic.
- B. Security groups are stateful, so response traffic for allowed inbound connections is allowed automatically.
- C. The default network ACL overrides the security group.
- D. Deleting outbound rules takes 24 hours to take effect.

---

### Q13
**Task:** 1.2 · **Difficulty:** medium

A public web application on EC2 is receiving abusive traffic from one IP address. The security team wants to block that IP while still allowing everyone else. The instance's security group allows HTTP and HTTPS from 0.0.0.0/0. What should they do?

- A. Add a Deny rule for the IP address to the security group.
- B. Remove the 0.0.0.0/0 rules and add an Allow rule for every legitimate client.
- C. Add a Deny rule for the IP address to the subnet's network ACL.
- D. Change the instance type to a larger size to absorb the traffic.

---

### Q14
**Task:** 1.2 · **Difficulty:** medium

A three-tier application runs web instances in an Auto Scaling group and application instances in another. The application tier must accept traffic on port 8080 only from the web tier. Web instance IP addresses change as the group scales. What is the MOST maintainable way to configure this?

- A. Allow port 8080 in the app tier security group with the web tier's security group as the source.
- B. Allow port 8080 from the VPC CIDR range in the app tier security group.
- C. Update the app tier security group with each web instance's IP address from a scheduled script.
- D. Put both tiers in one security group that allows all traffic from 0.0.0.0/0.

---

### Q15
**Task:** 1.2 · **Difficulty:** medium

An engineer tries to SSH into a new Linux instance and gets "Connection timed out". A colleague on the same network gets "Connection refused" when connecting to a different instance on port 8080. What are the MOST likely causes?

- A. Both are caused by missing IAM permissions.
- B. The first instance's application has crashed; the second instance's security group blocks the port.
- C. Both instances have the wrong key pair.
- D. The first instance's security group (or network path) blocks port 22; on the second instance, traffic arrives but nothing is listening on 8080.

---

### Q16
**Task:** 1.2 · **Difficulty:** easy

A public website runs on a single EC2 instance. Users must reach it over HTTP and HTTPS from anywhere. Which inbound security group rules are required? (Choose two.)

- A. TCP 80 from 0.0.0.0/0
- B. TCP 22 from 0.0.0.0/0
- C. TCP 443 from 0.0.0.0/0
- D. TCP 3389 from 0.0.0.0/0
- E. TCP 3306 from 0.0.0.0/0

---

### Q17
**Task:** 1.2 · **Difficulty:** easy

Administrators need to manage a Windows Server EC2 instance with Remote Desktop from the corporate network (203.0.113.0/24). Which security group rule follows least privilege?

- A. Allow TCP 22 from 203.0.113.0/24.
- B. Allow TCP 3389 from 203.0.113.0/24.
- C. Allow TCP 3389 from 0.0.0.0/0.
- D. Allow all traffic from 203.0.113.0/24.

---

### Q18
**Task:** 1.2 · **Difficulty:** medium

A team created a carefully tuned security group in a VPC in us-east-1. It tries to attach the same security group to a new instance in eu-west-1 and cannot find it. What explains this?

- A. Security groups are global but take an hour to replicate.
- B. The instance must be stopped before any security group can be attached.
- C. Security groups are scoped to a single VPC in a single Region; a new group must be created in eu-west-1.
- D. Security groups can be attached only at launch time.

---

### Q19
**Task:** 1.2 · **Difficulty:** easy

An administrator creates a new custom security group and adds no rules. What traffic does it allow for an instance that uses only this group?

- A. No inbound traffic, and all outbound traffic.
- B. All inbound traffic, and no outbound traffic.
- C. No inbound or outbound traffic.
- D. Inbound SSH and all outbound traffic.

---

### Q20
**Task:** 1.2 · **Difficulty:** medium

Which statements about EC2 security groups are correct? (Choose two.)

- A. They support both allow and deny rules.
- B. They are applied at the subnet level.
- C. Rules are evaluated in ascending rule-number order.
- D. They are stateful.
- E. A rule can use another security group as its source.

---

### Q21
**Task:** 1.2 · **Difficulty:** easy

A developer on macOS downloads a key pair file and runs `ssh -i mykey.pem ec2-user@<public-ip>`. SSH refuses to use the key and reports "UNPROTECTED PRIVATE KEY FILE". What should the developer do?

- A. Open port 22 to 0.0.0.0/0 in the security group.
- B. Restrict the key file's permissions with `chmod 400 mykey.pem`.
- C. Convert the key to `.ppk` format.
- D. Create a new key pair and relaunch the instance.

---

### Q22
**Task:** 1.2 · **Difficulty:** easy

A support team wants to open SSH sessions to Amazon Linux instances from the EC2 console in a browser. The team does not want to distribute or store long-term private keys. Which feature meets this need?

- A. AWS CloudShell
- B. An Elastic IP address
- C. EC2 Instance Connect
- D. EC2 user data

---

### Q23
**Task:** 1.2 · **Difficulty:** hard

A public Amazon Linux instance has a security group that allows TCP 22 only from the administrator's office IP address. The administrator can SSH from the office with a terminal, but connecting with EC2 Instance Connect from the EC2 console fails. IAM permissions are correct. What should be changed?

- A. Add the `AmazonSSMManagedInstanceCore` policy to the instance role.
- B. Replace the key pair on the instance.
- C. Allow TCP 3389 from the office IP address.
- D. Allow TCP 22 from the EC2 Instance Connect service prefix list for the Region.

---

### Q24
**Task:** 1.2 · **Difficulty:** medium

Linux instances run in private subnets with no public IP addresses. Engineers need SSH access for troubleshooting. The security team does not want to run or patch a bastion host or assign public IPs. Which solution meets these requirements?

- A. Create an EC2 Instance Connect Endpoint in the VPC and allow SSH from it in the instances' security group.
- B. Launch a bastion host in a public subnet with port 22 open to 0.0.0.0/0.
- C. Attach Elastic IP addresses to the instances during troubleshooting.
- D. Move the instances to public subnets with port 22 restricted by IP.

---

### Q25
**Task:** 1.2 · **Difficulty:** medium

A regulated company wants shell access to EC2 instances with no inbound ports open at all, no SSH keys, and a full log of every session. Which solution should the solutions architect recommend?

- A. EC2 Instance Connect with port 22 open from the corporate network.
- B. A bastion host with session recording software.
- C. AWS Systems Manager Session Manager with session logging to Amazon S3 or CloudWatch Logs.
- D. SSH with key pairs stored in AWS Secrets Manager.

---

### Q26
**Task:** 4.2 · **Difficulty:** medium

A company spends a steady amount on compute every hour. Over the next three years it plans to move workloads between instance families and Regions, and to move some services to AWS Fargate and AWS Lambda. Which option gives the largest savings while keeping this flexibility?

- A. Standard Reserved Instances for the current instance types.
- B. EC2 Instance Savings Plans.
- C. Spot Instances for all workloads.
- D. Compute Savings Plans.

---

### Q27
**Task:** 4.2 · **Difficulty:** medium

A company will run M-family instances in eu-west-1 for the next three years. It may change instance sizes and switch some instances from Windows to Linux, but will stay with the M family in that Region. It wants the highest discount with this flexibility. Which purchasing option fits BEST?

- A. EC2 Instance Savings Plan for the M family in eu-west-1.
- B. Compute Savings Plan.
- C. On-Demand Instances with a Capacity Reservation.
- D. Dedicated Hosts.

---

### Q28
**Task:** 4.2 · **Difficulty:** medium

A company wants Reserved Instance pricing for a 3-year workload. Its architects expect to move from the current instance family to a newer generation halfway through the term. Which Reserved Instance type should it buy?

- A. Standard Reserved Instances, sold on the RI Marketplace when the family changes.
- B. Convertible Reserved Instances.
- C. Zonal Standard Reserved Instances.
- D. Spot Instances with a high maximum price.

---

### Q29
**Task:** 4.2 · **Difficulty:** easy

A team needs extra instances for a two-week data migration. The workload must not be interrupted, and the team does not know exactly how many instances it will need. Which purchasing option is the MOST cost-effective?

- A. 1-year Standard Reserved Instances.
- B. Spot Instances.
- C. On-Demand Instances.
- D. A 1-year Compute Savings Plan.

---

### Q30
**Task:** 4.2 · **Difficulty:** easy

A research group runs thousands of independent image-analysis jobs each week. Jobs can be retried if an instance disappears, and results are not needed urgently. Which purchasing option minimises cost?

- A. On-Demand Instances.
- B. Dedicated Instances.
- C. Standard Reserved Instances.
- D. Spot Instances.

---

### Q31
**Task:** 4.2 · **Difficulty:** medium

A company wants to move a database server to EC2 and bring its existing software licenses, which are priced per physical CPU socket. The licensing auditor requires visibility of the sockets and cores the instances run on. Which option meets this requirement?

- A. Dedicated Hosts.
- B. Dedicated Instances.
- C. On-Demand Instances with default tenancy.
- D. A Compute Savings Plan.

---

### Q32
**Task:** 4.2 · **Difficulty:** medium

A compliance policy states that the company's EC2 instances must run on hardware that is not shared with other AWS customers. There is no per-socket licensing and no need to control which physical server is used. Which option meets the requirement with the LEAST management effort?

- A. Dedicated Hosts with host affinity.
- B. Dedicated Instances.
- C. Spot Instances in a single Availability Zone.
- D. Default tenancy instances in a separate VPC.

---

### Q33
**Task:** 4.2 · **Difficulty:** medium

An online retailer expects a large sales event for three days next month and must be certain it can launch 200 instances of a specific type in one Availability Zone during the event. The company does not want any long-term commitment. What should it use?

- A. 1-year Zonal Reserved Instances.
- B. A Compute Savings Plan.
- C. An On-Demand Capacity Reservation for the event period.
- D. Spot Instances with a maximum price equal to On-Demand.

---

### Q34
**Task:** 4.2 · **Difficulty:** hard

A company runs a critical application on 10 instances of a fixed type in one Availability Zone and will do so for at least a year. It wants both a capacity reservation in that AZ and a billing discount, with a single purchase. Which option meets this?

- A. A Compute Savings Plan.
- B. Regional Standard Reserved Instances.
- C. Spot Instances.
- D. Zonal Standard Reserved Instances in that Availability Zone.

---

### Q35
**Task:** 4.2 · **Difficulty:** medium

A team is moving a video rendering pipeline to Spot Instances. Which statements should the team design around? (Choose two.)

- A. Spot Instances run for at least 24 hours before they can be interrupted.
- B. EC2 gives a two-minute interruption notice before reclaiming a Spot Instance.
- C. Setting a high maximum price guarantees that the instance is never interrupted.
- D. Reclaimed Spot Instances automatically continue at the On-Demand rate.
- E. The jobs should save progress (checkpoint) regularly, for example to Amazon S3, so they can resume elsewhere.

---

### Q36
**Task:** 4.2 · **Difficulty:** medium

An engineer terminated several Spot Instances, but new Spot Instances keep appearing a few minutes later. The instances were launched by a persistent Spot request. How should the engineer stop them for good?

- A. Cancel the persistent Spot request first, then terminate the instances.
- B. Terminate the instances again; the request closes after two terminations.
- C. Lower the request's maximum price to zero.
- D. Delete the security group used by the instances.

---

### Q37
**Task:** 4.2 · **Difficulty:** medium

A company configures a Spot Fleet for stateless batch processing across many instance types and Availability Zones. It wants low cost and a low chance of interruption. Which allocation strategy does AWS recommend for most such workloads?

- A. `lowestPrice`
- B. `priceCapacityOptimized`
- C. `diversified`
- D. `capacityOptimizedPrioritized` with all instance types at the same priority

---

### Q38
**Task:** 4.2 · **Difficulty:** hard

A deep learning team uses Spot Instances for training runs that take many hours and cannot be checkpointed. The instance types they use have similar prices. An interruption wastes many hours of work, so avoiding interruptions matters more than small price differences. Which Spot Fleet allocation strategy is MOST suitable?

- A. `lowestPrice`
- B. `diversified`
- C. `capacityOptimized`
- D. `lowestPrice` with `InstancePoolsToUseCount` set to 1

---

### Q39
**Task:** 4.2 · **Difficulty:** medium

A batch platform must always have 20 instances running so a service-level agreement is met, and can use up to 100 more instances when cheap capacity exists. Which approach meets this with one request?

- A. A Spot Fleet with only Spot capacity and a target of 120.
- B. 120 Dedicated Instances.
- C. 20 Standard Reserved Instances and no extra capacity.
- D. A Spot Fleet (or EC2 Fleet) with an On-Demand target of 20 and additional Spot capacity up to 100.

---

### Q40
**Task:** 4.2 · **Difficulty:** medium

A company bought 3-year Standard Reserved Instances but migrated the workload to containers after one year. The RIs are no longer used. How can the company recover some of the cost?

- A. Sell the remaining term on the Reserved Instance Marketplace.
- B. Ask AWS to convert them into Spot credits.
- C. Exchange them for Convertible RIs of any value.
- D. Cancel them in the Billing console for a pro-rated refund.

---

### Q41
**Task:** 4.2 · **Difficulty:** medium

A company wants to cut EC2 costs by moving workloads to Spot Instances. Which workloads are NOT good candidates for Spot? (Choose two.)

- A. A single-instance production database that serves the company's checkout system.
- B. Continuous integration build jobs that can be retried.
- C. A queue-driven thumbnail generation service with many workers.
- D. A long-running stateful process that cannot save its progress and must not be restarted.
- E. A Spark analytics job that checkpoints its intermediate results to Amazon S3.

---

### Q42
**Task:** 4.2 · **Difficulty:** hard

A company's platform has three parts: a web tier that needs 10 instances around the clock, extra web capacity during unpredictable daytime peaks that customers depend on, and a nightly batch job that can be interrupted and retried. Which combination of purchasing options is the MOST cost-effective? (Choose three.)

- A. Dedicated Hosts for the 10 baseline instances.
- B. A Savings Plan (or Reserved Instances) covering the 10 baseline instances.
- C. Spot Instances for the nightly batch job.
- D. 3-year All Upfront Reserved Instances for the peak capacity.
- E. On-Demand Instances for the nightly batch job.
- F. On-Demand Instances for the daytime peak capacity.

---

### Q43
**Task:** 4.2 · **Difficulty:** easy

Which EC2 purchasing option can offer the deepest discount compared with On-Demand pricing, up to about 90%?

- A. Compute Savings Plans
- B. Spot Instances
- C. Convertible Reserved Instances
- D. Dedicated Hosts

---

### Q44
**Task:** 4.2 · **Difficulty:** easy

A Linux On-Demand instance runs for 10 minutes and 30 seconds and is then terminated. How is the compute time billed?

- A. As one full hour.
- B. Rounded up to 11 minutes.
- C. Per second, for 630 seconds (with a 60-second minimum).
- D. Not at all, because the first 15 minutes are free.

---

### Q45
**Task:** 4.2 · **Difficulty:** hard

A company owns Regional Standard Reserved Instances for two `m5.xlarge` Linux instances with default tenancy in us-east-1. It replaces those instances with a single `m5.2xlarge` Linux instance in the same Region. What happens to the RI discount?

- A. The RIs no longer apply because the instance size changed.
- B. Only half of the `m5.2xlarge` usage gets the discount.
- C. The RIs apply only if the new instance is in the same Availability Zone as before.
- D. The RIs fully cover the `m5.2xlarge`, because Regional Linux RIs are size-flexible within the instance family.

---

### Q46
**Task:** 4.2 · **Difficulty:** medium

A company will run a database on the same EC2 instance type 24/7 for the next three years. The finance team has cash available and wants the largest possible discount. Which option should it buy?

- A. 3-year Standard Reserved Instances with All Upfront payment.
- B. 1-year Standard Reserved Instances with No Upfront payment.
- C. 3-year Convertible Reserved Instances with No Upfront payment.
- D. On-Demand Capacity Reservations.

---

### Q47
**Task:** 4.2 · **Difficulty:** easy

How is the commitment for an AWS Savings Plan expressed?

- A. A number of instances per Availability Zone.
- B. A consistent amount of compute spend in dollars per hour, for a 1-year or 3-year term.
- C. A number of vCPUs per month.
- D. A number of GB-months of storage.

---

### Q48
**Task:** 4.2 · **Difficulty:** hard

A company already has a Compute Savings Plan that covers its steady EC2 spend. For a product launch, it must be sure that 50 instances of a specific type can be launched in one Availability Zone for a week. What should the solutions architect do?

- A. Buy an additional EC2 Instance Savings Plan, which reserves capacity.
- B. Do nothing; the existing Savings Plan already reserves capacity.
- C. Create an On-Demand Capacity Reservation for the week; the existing Savings Plan discount can apply to the reserved usage.
- D. Request Spot Instances with a high maximum price.

---

### Q49
**Task:** 4.2 · **Difficulty:** medium

Which statement about EC2 On-Demand Capacity Reservations is correct?

- A. They give up to a 72% discount compared with On-Demand.
- B. They require a 1-year or 3-year term.
- C. They can be used only by Spot Instances.
- D. They are billed at the On-Demand rate whether or not instances run in them, and Regional RIs or Savings Plans can reduce that charge.

---

### Q50
**Task:** 4.2 · **Difficulty:** medium

A team runs Spot Instances whose root EBS volumes hold work in progress. When EC2 reclaims capacity, the team wants the instances to keep their EBS data and resume later rather than be deleted. What should the team configure?

- A. Keep the default interruption behaviour of terminate.
- B. Set the interruption behaviour to stop (or hibernate) using a persistent Spot request or a fleet that maintains capacity.
- C. Store the work in progress on instance store volumes.
- D. Use a one-time Spot request.

---

### Q51
**Task:** 4.2 · **Difficulty:** medium

A finance analyst asks how Spot pricing works. Which statement is correct?

- A. You pay the current Spot price, which AWS adjusts gradually based on long-term supply and demand, not the maximum price you set.
- B. You always pay the maximum price you set in the request.
- C. Spot prices are set by a real-time auction and change every second.
- D. Spot prices are fixed for one year at purchase time.

---

### Q52
**Task:** 4.2 · **Difficulty:** hard

A company is deciding between Dedicated Hosts and Dedicated Instances. Which capabilities are available ONLY with Dedicated Hosts? (Choose two.)

- A. Running on hardware not shared with other AWS customers.
- B. Per-second billing for Linux instances.
- C. Visibility of the number of sockets and physical cores on the server.
- D. Automatic patching of the guest operating system by AWS.
- E. Control over instance placement on a specific server, including host affinity.

---

### Q53
**Task:** 1.2 · **Difficulty:** medium

An engineer tightened a security group by replacing the default outbound rule with a single rule allowing TCP 3306 to the database security group. Now the instance cannot download operating system updates from the internet, even though its subnet has a route to a NAT gateway. What should be done?

- A. Add an inbound rule allowing TCP 443 from 0.0.0.0/0.
- B. Assign an Elastic IP address to the instance.
- C. Add an outbound rule for TCP 22 to 0.0.0.0/0.
- D. Add an outbound rule allowing TCP 443 (and 80 if the repositories need it) to the required destinations.

---

### Q54
**Task:** 1.2 · **Difficulty:** easy

A partner must upload files to a Linux EC2 instance over an encrypted file transfer protocol. Which port must the instance's security group allow from the partner's IP range?

- A. TCP 21 (FTP)
- B. TCP 22 (SFTP over SSH)
- C. TCP 80 (HTTP)
- D. TCP 3389 (RDP)

---

### Q55
**Task:** 1.2 · **Difficulty:** medium

An instance has two security groups. Group 1 allows TCP 22 from 198.51.100.0/24. Group 2 allows TCP 443 from 0.0.0.0/0. What inbound traffic is allowed?

- A. SSH from 198.51.100.0/24 and HTTPS from anywhere.
- B. Only SSH from 198.51.100.0/24, because the first group takes priority.
- C. Only HTTPS from anywhere, because the most permissive group wins.
- D. Nothing, because conflicting groups cancel each other.

---

### Q56
**Task:** 1.2 · **Difficulty:** medium

A MySQL database runs on an EC2 instance. Only the application servers, which share the security group `sg-app`, may connect to it. What inbound rule should the database instance's security group have?

- A. TCP 3306 from 0.0.0.0/0.
- B. All traffic from `sg-app`.
- C. TCP 3306 from `sg-app`.
- D. TCP 5432 from `sg-app`.

---

### Q57
**Task:** 3.2 · **Difficulty:** medium

An EBS-backed EC2 instance running a monolithic application needs more memory. The team wants to move from `r6i.large` to `r6i.2xlarge` while keeping the same root volume and data. What is the correct process?

- A. Change the instance type while the instance is running; EC2 resizes it live.
- B. Create a new security group with a larger size limit.
- C. Detach the root volume and attach it to a Spot Instance.
- D. Stop the instance, change the instance type, and start it again.

---

### Q58
**Task:** 4.2 · **Difficulty:** medium

A company runs a large Spot Fleet of hundreds of instances for months at a time. It wants to limit how much capacity a single pool's price or capacity change can remove at once by spreading instances across all its pools. Which allocation strategy matches this goal?

- A. `lowestPrice`
- B. `diversified`
- C. `capacityOptimizedPrioritized`
- D. `priceCapacityOptimized` with one instance type

---

### Q59
**Task:** 1.2 · **Difficulty:** hard

A regulator requires that every EC2 instance launched in a particular VPC runs on single-tenant hardware, even if an engineer forgets to choose dedicated tenancy at launch. What is the simplest way to enforce this?

- A. Attach a security group that blocks default tenancy.
- B. Buy Dedicated Host reservations for the account.
- C. Create the VPC with instance tenancy set to dedicated, so all instances in it launch as Dedicated Instances.
- D. Use a Compute Savings Plan restricted to that VPC.

---

### Q60
**Task:** 4.2 · **Difficulty:** hard

A development team uses 12 instances only from 08:00 to 18:00 on weekdays (about 50 hours a week). The instances must not be interrupted during working hours. Which approach is the MOST cost-effective?

- A. Buy 3-year Standard Reserved Instances for the 12 instances.
- B. Use Spot Instances during working hours.
- C. Buy a Compute Savings Plan sized for the 12 instances running all the time.
- D. Use On-Demand Instances and stop them automatically outside working hours.

---

### Q61
**Task:** 4.2 · **Difficulty:** medium

Which purchasing options reserve EC2 capacity in a specific Availability Zone? (Choose two.)

- A. Compute Savings Plans
- B. Zonal Reserved Instances
- C. Regional Reserved Instances
- D. On-Demand Capacity Reservations
- E. Spot Instances

---
