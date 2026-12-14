# Questions: Amazon EC2: Associate (IPs, Placement Groups, ENI, Hibernate)

SAA-C03 · Module 04 · 37 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 3.2 · **Difficulty:** easy

A research lab runs a tightly coupled computational fluid dynamics simulation on 24 EC2 instances. The nodes exchange messages constantly, and the job runtime is dominated by inter-node network latency. Availability across Availability Zones is not a requirement. Which deployment option gives the BEST network performance between the nodes?

- A. Launch the instances into a cluster placement group in a single Availability Zone.
- B. Launch the instances into a spread placement group across three Availability Zones.
- C. Launch the instances into a partition placement group with seven partitions.
- D. Launch the instances in an Auto Scaling group that balances them across all Availability Zones in the Region.

---

### Q2
**Task:** 3.2 · **Difficulty:** medium

A company is deploying a 90-node Apache Cassandra cluster on EC2 across three Availability Zones. The database is topology aware and must place replicas so that a single rack failure cannot take out more than one replica of any row. Which placement strategy should a solutions architect use?

- A. A cluster placement group in each Availability Zone
- B. A spread placement group that spans the three Availability Zones
- C. A partition placement group, exposing the partition number to Cassandra as the rack
- D. No placement group, with instances distributed by an Auto Scaling group

---

### Q3
**Task:** 3.2 · **Difficulty:** easy

An application has four critical license-server instances. The company wants to minimize the chance that a single hardware failure affects more than one of these instances, and the instances should run in two Availability Zones. Which solution meets these requirements?

- A. Place the instances in a cluster placement group.
- B. Place the instances in a spread placement group.
- C. Place the instances on a single Dedicated Host in each Availability Zone.
- D. Place the instances in a partition placement group with one partition.

---

### Q4
**Task:** 3.2 · **Difficulty:** hard

A trading company needs 12 instances in a single Availability Zone, because of a low-latency link to an exchange. Each instance must run on distinct underlying hardware from every other instance where possible. A launch into one spread placement group fails after the seventh instance. What should the solutions architect do?

- A. Request a service quota increase for the number of instances per spread placement group.
- B. Use a cluster placement group with the same instance type for all 12 instances.
- C. Use a partition placement group with 12 partitions in the Availability Zone.
- D. Create two spread placement groups in the Availability Zone and launch six instances in each.

---

### Q5
**Task:** 3.4 · **Difficulty:** easy

A company runs a single EC2 instance that sends files to a partner's SFTP server. The partner allows connections only from a fixed public IP address. The instance is stopped every night and started every morning to save cost. Which solution keeps the source address constant?

- A. Allocate an Elastic IP address and associate it with the instance.
- B. Enable auto-assign public IPv4 address on the subnet.
- C. Assign a secondary private IPv4 address to the instance's network interface.
- D. Create a Route 53 public hosted zone record that points to the instance's public DNS name.

---

### Q6
**Task:** 3.4 · **Difficulty:** easy

An operations engineer stopped an EC2 instance in a public subnet to change its instance type. After starting it again, external users could no longer reach it at its previous public IPv4 address, although the private IPv4 address was unchanged. What is the reason?

- A. Changing the instance type always replaces the primary network interface.
- B. The security group rules were reset when the instance was stopped.
- C. Elastic IP addresses are released when an instance is stopped.
- D. Auto-assigned public IPv4 addresses are released on stop and a new one is assigned on start.

---

### Q7
**Task:** 4.2 · **Difficulty:** medium

A company runs 40 web servers in public subnets, each with an auto-assigned public IPv4 address, and uses Route 53 weighted records to spread traffic across them. The finance team notices a growing line item for public IPv4 addresses. Which change will MOST reduce this cost while keeping the website reachable from the internet?

- A. Replace every auto-assigned public IPv4 address with an Elastic IP address.
- B. Move the instances to private subnets behind an internet-facing Application Load Balancer and use a NAT gateway for outbound updates.
- C. Stop the instances at night and start them in the morning.
- D. Assign a secondary private IPv4 address to each instance and update the Route 53 records.

---

### Q8
**Task:** 4.2 · **Difficulty:** medium

A cost review of an AWS account shows 30 Elastic IP addresses. Twelve are not associated with any resource. The remaining addresses are attached to running instances that only need outbound access to download patches. Which actions will reduce cost? (Choose two.)

- A. Release the 12 Elastic IP addresses that are not associated with any resource.
- B. Convert the Elastic IP addresses to auto-assigned public IPv4 addresses, which have no hourly charge.
- C. Move the Elastic IP addresses to a different AWS Region with lower prices.
- D. Associate the unused Elastic IP addresses with stopped instances so they are not idle.
- E. Remove the public addresses from the patch-only instances, place them in private subnets, and route outbound traffic through a shared NAT gateway.

---

### Q9
**Task:** 3.4 · **Difficulty:** medium

A vendor application is licensed against a specific MAC address. The company wants a standby instance in the same Availability Zone that can take over quickly if the primary instance fails, without requesting a new license. Which approach meets this requirement?

- A. Create an AMI of the primary instance and launch the standby from it.
- B. Associate the primary instance's Elastic IP address with the standby instance.
- C. Attach a secondary elastic network interface to the primary, license against its MAC address, and move that interface to the standby during failover.
- D. Configure the standby instance with the same private IPv4 address as the primary.

---

### Q10
**Task:** 3.4 · **Difficulty:** medium

A legacy application runs on a single EC2 instance in Availability Zone A. Clients connect to it using its Elastic IP address. The company keeps a pre-configured standby instance in Availability Zone B. During a test, an engineer tried to move the primary's secondary network interface to the standby and failed. Which failover method works with the LEAST change for clients?

- A. Detach the root EBS volume and attach it to the standby instance.
- B. Disassociate the Elastic IP address from the primary and associate it with the standby instance.
- C. Copy the network interface to Availability Zone B with the EC2 copy-network-interface API.
- D. Change the subnet of the existing network interface to a subnet in Availability Zone B.

---

### Q11
**Task:** 3.4 · **Difficulty:** medium

A security team requires that administrative SSH traffic to a set of application servers arrive on a separate management subnet with its own security group, isolated from the application traffic subnet. Both subnets are in the same Availability Zone. What should the solutions architect do?

- A. Add a second security group to the primary network interface.
- B. Add a secondary private IPv4 address from the management subnet to the primary network interface.
- C. Launch a second instance in the management subnet to act as a proxy.
- D. Attach a second elastic network interface from the management subnet, with its own security group, to each server.

---

### Q12
**Task:** 3.2 · **Difficulty:** easy

A data scientist runs an analysis on an EC2 instance that loads a 60 GiB in-memory model, which takes 40 minutes to build. The scientist wants to pause the instance over the weekend to stop paying for compute, and continue on Monday with the model still in memory. What should be done?

- A. Launch the instance with hibernation enabled and an encrypted EBS root volume, then hibernate it on Friday.
- B. Stop the instance on Friday; EC2 keeps RAM contents for stopped instances for up to 7 days.
- C. Create an AMI with the no-reboot option on Friday and launch from it on Monday.
- D. Reboot the instance on Monday so that the operating system reloads the model from cache.

---

### Q13
**Task:** 3.2 · **Difficulty:** medium

A team wants to use EC2 hibernation for a Linux application server. Which requirements must be met? (Choose two.)

- A. The root volume must be an instance store volume so RAM can be written locally.
- B. The root volume must be an encrypted EBS volume large enough to hold the RAM contents.
- C. Hibernation can be turned on for an instance that is already running from the console.
- D. The instance must have less than 150 GiB of RAM.
- E. The instance must run on a Dedicated Host.

---

### Q14
**Task:** 3.2 · **Difficulty:** medium

An instance has been running for months without hibernation enabled. The company now wants to hibernate it each night. The root volume is already an encrypted gp3 volume and the instance type supports hibernation. What must the solutions architect do?

- A. Stop the instance, enable hibernation in the instance attributes, and start it.
- B. Modify the instance metadata options to allow hibernation.
- C. Create an AMI from the instance and launch a replacement instance with hibernation enabled.
- D. Change the root volume type to io2 so that hibernation is supported.

---

### Q15
**Task:** 3.2 · **Difficulty:** easy

Which statement about EC2 hibernation is correct?

- A. A hibernated instance continues to be billed at the instance's hourly rate.
- B. AWS does not support keeping an instance in the hibernated state for more than 60 days.
- C. Hibernation preserves data on instance store volumes.
- D. A hibernated instance keeps its auto-assigned public IPv4 address.

---

### Q16
**Task:** 3.2 · **Difficulty:** medium

An analytics instance uses an encrypted EBS root volume and a large NVMe instance store volume for temporary sort files. It is launched with hibernation enabled. What happens to the data when the instance is hibernated and later started?

- A. Both the RAM contents and the instance store data are restored.
- B. Neither the RAM contents nor the instance store data are restored.
- C. The instance store data is copied to the EBS root volume and restored.
- D. The RAM contents are restored from the EBS root volume, but the instance store data is lost.

---

### Q17
**Task:** 3.2 · **Difficulty:** medium

A company launches 16 instances into a cluster placement group for a weekly HPC job. Recently, adding four more instances of the same type to the running group failed with an insufficient capacity error. The company needs to be sure the full set of 20 instances can launch every week. What should the solutions architect recommend?

- A. Create an On-Demand Capacity Reservation in the cluster placement group for 20 instances.
- B. Purchase zonal Reserved Instances for 20 instances in the Availability Zone.
- C. Change to a spread placement group so capacity comes from more racks.
- D. Mix several instance types in the cluster placement group to widen the capacity pool.

---

### Q18
**Task:** 3.2 · **Difficulty:** medium

A weather-modelling application uses MPI and needs the lowest possible inter-node latency with operating-system bypass for its network traffic. It runs on Linux. Which combination should the solutions architect use?

- A. A spread placement group with instances that use the Elastic Network Adapter
- B. A partition placement group with multiple elastic network interfaces per instance
- C. A cluster placement group with instances that support Elastic Fabric Adapter
- D. A cluster placement group with an Elastic IP address on every instance

---

### Q19
**Task:** 3.4 · **Difficulty:** medium

A big data job runs on 10 instances in one Availability Zone and shuffles terabytes of data between nodes. The company wants to raise per-flow throughput and lower latency between the nodes. Which actions should the solutions architect take? (Choose two.)

- A. Launch the instances in a spread placement group.
- B. Launch the instances in a cluster placement group.
- C. Associate an Elastic IP address with each instance and send traffic between the public addresses.
- D. Use an instance type that supports enhanced networking with the Elastic Network Adapter.
- E. Place the instances in a partition placement group with one instance per partition.

---

### Q20
**Task:** 3.2 · **Difficulty:** medium

A company placed its stateless web tier of 8 instances in a cluster placement group to reduce latency to a cache. An Availability Zone outage took the whole web tier offline. The latency gain was small. What should the solutions architect change to improve availability?

- A. Move the instances to a larger cluster placement group.
- B. Remove the cluster placement group and run the web tier in an Auto Scaling group across multiple Availability Zones behind a load balancer.
- C. Use a partition placement group with seven partitions in the same Availability Zone.
- D. Enable hibernation so the instances restart faster after an outage.

---

### Q21
**Task:** 3.2 · **Difficulty:** medium

A team runs Apache Kafka brokers on EC2. They want brokers spread across isolated racks, and the Kafka rack-awareness feature needs to know which rack each broker is on. How can each broker discover this information with the LEAST effort?

- A. Use a spread placement group and tag each instance with a rack number.
- B. Use a cluster placement group and read the host ID from the instance metadata.
- C. Use Dedicated Hosts and map each host ID to a rack manually.
- D. Use a partition placement group and read the partition number from the instance metadata.

---

### Q22
**Task:** 3.4 · **Difficulty:** easy

A company needs 8 static public IPv4 addresses in us-east-1 for a set of appliances. Allocating the sixth Elastic IP address fails. What should the solutions architect do?

- A. Request an increase to the Elastic IP address quota for the Region.
- B. Allocate the remaining Elastic IP addresses in us-west-2 and associate them with the appliances.
- C. Enable auto-assign public IPv4 addresses on the subnet instead.
- D. Create a second VPC in us-east-1, because the Elastic IP quota applies per VPC.

---

### Q23
**Task:** 3.4 · **Difficulty:** medium

A company exposes a TCP-based service from an Auto Scaling group of EC2 instances. Large enterprise customers must add the service's IP addresses to their firewall allow lists, and the addresses must not change as instances are replaced. Which solution has the LEAST operational overhead?

- A. Assign an Elastic IP address to each instance at launch with a user data script.
- B. Use an Application Load Balancer and give customers its current IP addresses.
- C. Use a Network Load Balancer with an Elastic IP address in each enabled subnet.
- D. Use a Classic Load Balancer and give customers its DNS name.

---

### Q24
**Task:** 3.4 · **Difficulty:** medium

Application servers in private subnets call a partner API over the internet. The partner allows requests only from a fixed list of source IP addresses. The servers must not be reachable from the internet. Which solution meets these requirements?

- A. Associate an Elastic IP address with each application server.
- B. Route outbound traffic through a NAT gateway that uses an Elastic IP address, and give that address to the partner.
- C. Attach an internet gateway to the private subnets' route table.
- D. Use an egress-only internet gateway and give the partner the IPv4 address range of the VPC.

---

### Q25
**Task:** 3.4 · **Difficulty:** medium

A secondary elastic network interface is detached from instance A and attached to instance B in the same Availability Zone. Which attributes move with the network interface? (Choose three.)

- A. Its private IPv4 addresses
- B. Instance A's IAM instance profile
- C. Its security groups
- D. Instance A's EBS data volumes
- E. Its MAC address
- F. Instance A's user data

---

### Q26
**Task:** 3.4 · **Difficulty:** medium

A company runs a third-party firewall appliance on EC2. Route tables send traffic from application subnets through the appliance's network interface, but the appliance drops all forwarded packets that are not addressed to itself. What should the solutions architect change?

- A. Attach an Elastic IP address to the appliance's network interface.
- B. Place the appliance in a cluster placement group.
- C. Add the application subnets' CIDR ranges to the appliance's security group outbound rules.
- D. Disable the source/destination check on the appliance's network interface.

---

### Q27
**Task:** 3.2 · **Difficulty:** hard

A company wants to hibernate Windows Server instances used for a desktop-style application. The current instances have 32 GiB of RAM, an encrypted gp3 root volume, a supported AMI, and hibernation enabled at launch failed validation. What is the MOST likely cause?

- A. Windows instances must have 16 GiB of RAM or less to use hibernation.
- B. Windows instances can only hibernate when the root volume is io2.
- C. Hibernation is supported only for Linux instances.
- D. The root volume must be unencrypted for Windows hibernation.

---

### Q28
**Task:** 4.2 · **Difficulty:** medium

A batch job runs on Spot Instances and builds a large in-memory index over several hours. When a Spot interruption happens, the company wants the job to continue later from the same in-memory state instead of starting over. Which configuration should be used?

- A. A one-time Spot request with the interruption behavior set to terminate
- B. A Spot Fleet with the capacity-optimized allocation strategy and an Application Load Balancer
- C. A persistent Spot request with the interruption behavior set to hibernate, on a hibernation-capable instance with an encrypted EBS root volume
- D. Spot Instances with an instance store root volume large enough to hold RAM

---

### Q29
**Task:** 4.2 · **Difficulty:** hard

An Auto Scaling group runs a Java application that takes 10 minutes to load reference data into memory after boot. Scale-out events during traffic spikes are too slow. The company wants faster scale-out without paying for idle running instances. Which solution meets these requirements MOST cost-effectively?

- A. Raise the group's minimum capacity so extra instances are always running.
- B. Add a warm pool to the Auto Scaling group with instances kept in the Hibernated state.
- C. Add a warm pool to the Auto Scaling group with instances kept in the Running state.
- D. Use a scheduled scaling action that adds instances every hour.

---

### Q30
**Task:** 4.2 · **Difficulty:** medium

To avoid public IPv4 charges, a company moves a fleet to IPv6. The instances must download software updates from IPv6 internet repositories but must not accept inbound connections initiated from the internet. Which component should be added?

- A. A NAT gateway with an Elastic IP address
- B. An internet gateway route for 0.0.0.0/0
- C. A Gateway Load Balancer endpoint
- D. An egress-only internet gateway with a route for ::/0

---

### Q31
**Task:** 3.2 · **Difficulty:** medium

An existing EC2 instance must be moved into a cluster placement group with other instances. What is the correct process?

- A. Stop the instance, change its placement group with the AWS CLI or SDK, and start it again.
- B. Modify the placement group of the running instance from the console; it moves live.
- C. Terminate the instance; existing instances can never join a placement group.
- D. Create an Elastic IP address in the placement group and associate it with the instance.

---

### Q32
**Task:** 4.2 · **Difficulty:** medium

Developers use EC2 instances with long-running IDE sessions and local in-memory caches from 08:00 to 19:00 on weekdays. The company wants to stop paying for compute outside those hours while letting developers resume exactly where they left off. Which solution is MOST cost-effective?

- A. Keep the instances running and buy a Compute Savings Plan.
- B. Launch the instances with hibernation enabled and use a scheduler to hibernate them at 19:00 and start them at 08:00.
- C. Stop the instances at 19:00 and create an AMI each night to preserve the session state.
- D. Use Spot Instances so that AWS stops them when not in use.

---

### Q33
**Task:** 3.4 · **Difficulty:** easy

Which statement about Elastic IP addresses is correct?

- A. An Elastic IP address is tied to one Availability Zone and cannot be used in another.
- B. An Elastic IP address can be associated with several instances at the same time for load balancing.
- C. An Elastic IP address is free while it is associated with a running instance.
- D. An Elastic IP address belongs to a Region and can be remapped to an instance or network interface in any Availability Zone of that Region.

---

### Q34
**Task:** 3.2 · **Difficulty:** hard

A streaming platform runs a 3-node Apache ZooKeeper ensemble and a 60-broker Kafka cluster in one Region with three Availability Zones. The ZooKeeper nodes must never share hardware. The Kafka brokers must be isolated by rack and the brokers need to know their rack. Which placement choices meet these requirements? (Choose two.)

- A. Put the ZooKeeper nodes in a cluster placement group.
- B. Put the ZooKeeper nodes in a spread placement group across the three Availability Zones.
- C. Put the Kafka brokers in a spread placement group across the three Availability Zones.
- D. Put the Kafka brokers in a cluster placement group in each Availability Zone.
- E. Put the Kafka brokers in a partition placement group across the three Availability Zones.

---

### Q35
**Task:** 3.2 · **Difficulty:** medium

A team's golden AMI has an unencrypted root snapshot. They now need to launch instances from it with hibernation enabled, with the LEAST operational effort and no change to the existing AMI. What should they do?

- A. Launch from the AMI with an instance store root volume and enable hibernation.
- B. Use the AMI as is, because hibernation encrypts RAM contents on its own.
- C. Enable EBS encryption by default in the Region (or set encryption in the launch request), then launch with hibernation enabled.
- D. Attach a second encrypted EBS volume and configure it as the hibernation target.

---

### Q36
**Task:** 3.2 · **Difficulty:** medium

A team tries to launch t3.large instances into a cluster placement group for a latency-sensitive test and the launch is rejected. What is the cause, and what should they do?

- A. Burstable performance instances are not supported in cluster placement groups; use a supported current-generation type such as c7i.
- B. Cluster placement groups require Dedicated Instances; change the tenancy.
- C. Cluster placement groups must span at least two Availability Zones; add another subnet.
- D. The placement group needs an Elastic IP address before instances can launch.

---

### Q37
**Task:** 4.2 · **Difficulty:** medium

Two EC2 instances in the same VPC and Availability Zone exchange large amounts of data. The application is configured to connect to the other instance's public IPv4 address, and the company sees unexpected data transfer charges. Which change reduces cost with the LEAST effort?

- A. Attach Elastic IP addresses to both instances.
- B. Move both instances into a cluster placement group.
- C. Configure the application to use the instances' private IPv4 addresses.
- D. Add a second elastic network interface to each instance.

---
