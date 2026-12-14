# Answers: Amazon EC2: Associate (IPs, Placement Groups, ENI, Hibernate)

SAA-C03 · Module 04 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** A

**Why A:** A cluster placement group packs instances close together in one Availability Zone on a high-bisection-bandwidth network segment. That gives the lowest latency and highest per-flow throughput, which is exactly what tightly coupled HPC needs. Cross-AZ availability is explicitly not required, so the single-AZ trade-off is acceptable.

**Why not the others:**
- B: Spread groups put each instance on distinct hardware and allow only 7 instances per AZ; 24 nodes across three AZs adds cross-AZ latency.
- C: Partition groups isolate racks for fault tolerance; they do not optimise latency.
- D: Balancing across AZs maximises availability but adds inter-AZ latency, the opposite of the goal.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-strategies.html

---

### Q2
**Answer:** C

**Why C:** Partition placement groups give each partition its own set of racks (up to 7 per AZ) and can span AZs. The partition number is available in instance metadata, so a topology-aware database such as Cassandra can treat it as the rack and place replicas in different partitions.

**Why not the others:**
- A: Cluster groups pack nodes on close hardware in one AZ, increasing correlated-failure risk.
- B: Spread groups are limited to 7 running instances per AZ, far below 90 nodes across three AZs.
- D: Without a placement group there is no rack-isolation guarantee and no rack information for Cassandra.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-strategies.html#placement-groups-partition

---

### Q3
**Answer:** B

**Why B:** A spread placement group places each instance on distinct hardware with its own network and power, and it can span multiple AZs. Four instances is well within the limit of 7 per AZ.

**Why not the others:**
- A: Cluster groups place instances close together, which increases the chance that one failure hits several.
- C: A single Dedicated Host per AZ puts the instances in that AZ on the same physical server.
- D: A partition group with one partition puts all instances on the same set of racks.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-strategies.html#placement-groups-spread

---

### Q4
**Answer:** D

**Why D:** A rack-level spread placement group supports at most 7 running instances per AZ, and this is a fixed rule rather than a quota. AWS recommends using multiple spread placement groups when you need more than seven instances in an AZ. Each group spreads its own instances, which keeps the instances in one AZ near the exchange link.

**Why not the others:**
- A: The 7-per-AZ spread limit is a hard rule, not an adjustable service quota.
- B: A cluster group deliberately places instances close together, the opposite of distinct hardware.
- C: Partition groups allow at most 7 partitions per AZ, and instances within a partition can share racks.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-strategies.html#placement-groups-spread

---

### Q5
**Answer:** A

**Why A:** An Elastic IP address is a static public IPv4 address allocated to the account. It remains associated with the instance through stop and start, so the partner's allow list stays valid.

**Why not the others:**
- B: Auto-assigned public IPs are released on stop, and the instance gets a different one on start.
- C: Private IPv4 addresses are not routable on the internet, so the partner never sees them.
- D: DNS gives a stable name, not a stable IP; the partner's firewall filters on source IP.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html

---

### Q6
**Answer:** D

**Why D:** An auto-assigned public IPv4 address is returned to the Amazon pool when the instance is stopped or hibernated, and a new one is assigned on start. The private IPv4 address belongs to the network interface and is kept.

**Why not the others:**
- A: Changing instance type keeps the primary network interface and its private IP.
- B: Security groups are attached to the network interface and are not reset by stop/start.
- C: Elastic IPs stay associated through stop/start; that is their purpose.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-instance-addressing.html

---

### Q7
**Answer:** B

**Why B:** Every public IPv4 address is billed hourly. Placing the instances in private subnets behind an internet-facing ALB removes the 40 instance addresses; only the load balancer nodes and the NAT gateway use public IPv4. It also improves security and health checking.

**Why not the others:**
- A: Elastic IPs are public IPv4 addresses and are charged at the same rate, so cost does not fall.
- C: Stopping a public website at night breaks the availability requirement.
- D: Secondary private IPs are not internet reachable and do not remove the public addresses.

**Ref:** https://aws.amazon.com/vpc/pricing/

---

### Q8
**Answer:** A, E

**Why A, E:** Unassociated Elastic IPs are charged hourly while providing no value, so releasing them saves money immediately. Instances that only need outbound access do not need public addresses at all; a shared NAT gateway uses one public IPv4 per AZ instead of one per instance.

**Why not the others:**
- B: Auto-assigned public IPv4 addresses are charged the same hourly rate as Elastic IPs.
- C: Elastic IPs cannot be moved between Regions; they are allocated per Region.
- D: An Elastic IP associated with a stopped instance is still charged.

**Ref:** https://aws.amazon.com/vpc/pricing/

---

### Q9
**Answer:** C

**Why C:** A secondary ENI has its own MAC address that stays with it when it is detached and attached to another instance in the same AZ. Licensing against that ENI's MAC lets the standby take over the license by moving the interface.

**Why not the others:**
- A: A new instance launched from an AMI gets new network interfaces with new MAC addresses.
- B: An Elastic IP moves the public address, not the MAC address the license checks.
- D: Two interfaces cannot use the same private IP at once, and the MAC address would still differ.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html

---

### Q10
**Answer:** B

**Why B:** Elastic IPs are Regional, so the address can be re-associated with an instance in any AZ of the Region. Clients keep using the same IP address, so no client change is needed.

**Why not the others:**
- A: EBS volumes are AZ-scoped and cannot be attached to an instance in another AZ.
- C: There is no API that copies a network interface to another AZ.
- D: A network interface's subnet cannot be changed; ENIs are bound to the subnet and AZ in which they were created.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html

---

### Q11
**Answer:** D

**Why D:** Each ENI belongs to one subnet and has its own security groups. Attaching a second ENI from the management subnet makes the instance dual-homed, with management traffic isolated on its own interface and filtered by its own security group.

**Why not the others:**
- A: Extra security groups on the primary ENI still apply to traffic arriving on the application subnet.
- B: Secondary private IPs must come from the same subnet as the ENI.
- C: A proxy instance adds cost and management without isolating the servers' own interfaces.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/scenarios-enis.html

---

### Q12
**Answer:** A

**Why A:** Hibernation writes RAM to the encrypted EBS root volume and stops the instance, so compute billing stops. On start, RAM is restored and processes continue with the model still loaded. Hibernation must be enabled at launch.

**Why not the others:**
- B: A normal stop discards RAM; there is no 7-day memory retention.
- C: An AMI captures disks, not memory, and launching a new instance means rebuilding the model.
- D: A reboot clears RAM, and it does not stop compute billing over the weekend.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html

---

### Q13
**Answer:** B, D

**Why B, D:** Hibernation stores RAM on the root volume, so the root must be an EBS volume, encrypted, and big enough for the RAM. Linux instances must have less than 150 GiB of RAM.

**Why not the others:**
- A: Instance store root volumes are not supported for hibernation.
- C: Hibernation can be enabled only at launch, not on an existing instance.
- E: Hibernation works on shared tenancy; Dedicated Hosts are not required.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html

---

### Q14
**Answer:** C

**Why C:** Hibernation cannot be enabled on an existing instance, whether running or stopped. The way forward is to create an AMI and launch a new instance with hibernation enabled.

**Why not the others:**
- A: The hibernation option is not a modifiable attribute after launch.
- B: Instance metadata options control IMDS access, not hibernation.
- D: gp3 is already a supported root volume type for hibernation.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html

---

### Q15
**Answer:** B

**Why B:** AWS does not support keeping an instance hibernated for more than 60 days. To keep it longer, start it, then stop and start it again.

**Why not the others:**
- A: A hibernated instance is not billed for instance hours; you pay for EBS storage and any Elastic IP.
- C: Instance store data is not preserved through hibernation.
- D: Auto-assigned public IPs are released on hibernation just as they are on stop.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-hibernate-overview.html

---

### Q16
**Answer:** D

**Why D:** Hibernation saves RAM to the encrypted EBS root volume and restores it on start. Instance store is ephemeral storage on the host; when the instance stops or hibernates, that data is lost.

**Why not the others:**
- A: Instance store contents do not survive a stop or hibernate.
- B: RAM is restored; that is the purpose of hibernation.
- C: EC2 does not copy instance store data to EBS during hibernation.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-hibernate-overview.html

---

### Q17
**Answer:** A

**Why A:** AWS recommends an On-Demand Capacity Reservation targeted at the cluster placement group to reserve capacity explicitly. That guarantees all 20 instances can launch close together each week.

**Why not the others:**
- B: Zonal Reserved Instances cannot reserve capacity in a placement group.
- C: Spread groups give distinct hardware and limit instances to 7 per AZ, losing the latency benefit.
- D: Mixing instance types in a cluster group reduces the chance of getting capacity.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cr-cpg.html

---

### Q18
**Answer:** C

**Why C:** Elastic Fabric Adapter provides OS-bypass networking for MPI and HPC on Linux, and a cluster placement group keeps instances on low-latency, high-bandwidth network segments. This is the standard HPC pairing.

**Why not the others:**
- A: Spread groups maximise separation, not proximity, and ENA does not provide OS-bypass.
- B: Partition groups target fault isolation; more ENIs do not lower latency.
- D: Public IPs add a longer path; EIPs do nothing for latency.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/efa.html

---

### Q19
**Answer:** B, D

**Why B, D:** A cluster placement group raises the single-flow limit (up to 10 Gbps versus 5 Gbps) and lowers latency between instances. Enhanced networking with ENA gives higher bandwidth and packets per second, and is required to get the most from cluster groups.

**Why not the others:**
- A: Spread groups separate instances onto different racks, increasing distance.
- C: Routing through public IPs adds hops and data transfer cost.
- E: Partition groups isolate racks; one instance per partition is the opposite of packing them close.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-strategies.html#placement-groups-cluster

---

### Q20
**Answer:** B

**Why B:** A stateless web tier should run in an Auto Scaling group spread over multiple AZs behind a load balancer. An AZ failure then removes only part of the capacity, and the group replaces it in healthy AZs.

**Why not the others:**
- A: Any cluster placement group is limited to one AZ, so the same single point of failure remains.
- C: Partition groups in one AZ protect against rack failure, not AZ failure.
- D: Hibernation does nothing when the AZ itself is unavailable.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/auto-scaling-benefits.html

---

### Q21
**Answer:** D

**Why D:** Partition placement groups expose the partition number through instance metadata (placement/partition-number). Brokers can read it at startup and set it as the Kafka rack ID with no manual mapping.

**Why not the others:**
- A: Spread groups do not have partitions, and manual tags are extra effort.
- B: Cluster groups pack instances together, which defeats rack isolation.
- C: Dedicated Hosts add cost and manual mapping work.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-strategies.html#placement-groups-partition

---

### Q22
**Answer:** A

**Why A:** The default quota is 5 Elastic IP addresses per Region per account. It is an adjustable quota, so request an increase through Service Quotas.

**Why not the others:**
- B: Elastic IPs are Regional and cannot be associated with resources in another Region.
- C: Auto-assigned public IPs are not static; they change on stop/start.
- D: The quota is per Region per account, not per VPC.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html

---

### Q23
**Answer:** C

**Why C:** A Network Load Balancer has one static IP per enabled AZ and lets you assign an Elastic IP to each subnet. Customers allow-list those few addresses, and instances can be replaced freely behind the NLB.

**Why not the others:**
- A: Scripts that reassign EIPs as instances churn are fragile and need many addresses.
- B: ALB IP addresses change over time; ALB does not support static IPs on its own.
- D: Classic Load Balancers do not offer static IPs either, and a DNS name does not help an IP allow list.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/network/introduction.html

---

### Q24
**Answer:** B

**Why B:** A NAT gateway in a public subnet with an Elastic IP translates outbound traffic from private instances to one fixed public address. Inbound connections from the internet cannot be initiated to the private instances.

**Why not the others:**
- A: Public addresses on the servers would make them reachable from the internet (subject to security groups) and require public subnets.
- C: A route to an internet gateway makes the subnet public, and instances without public IPs still cannot reach the internet that way.
- D: Egress-only internet gateways handle IPv6 only, and the VPC's private IPv4 range is not visible to the partner.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html

---

### Q25
**Answer:** A, C, E

**Why A, C, E:** An ENI is an independent resource that carries its own private IPv4 addresses (and any associated Elastic IPs), its security groups and its MAC address. When it is attached to another instance, those attributes follow it.

**Why not the others:**
- B: The IAM instance profile is associated with the instance, not the network interface.
- D: EBS volumes are separate resources that stay attached to instance A unless detached.
- F: User data is an instance attribute.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html

---

### Q26
**Answer:** D

**Why D:** By default, each ENI performs a source/destination check and drops traffic not addressed to or from the instance. Appliances that route or forward traffic (firewalls, NAT instances) need this check disabled.

**Why not the others:**
- A: A public address has no effect on forwarding of private traffic.
- B: Placement groups affect hardware placement, not packet forwarding.
- C: Security groups were not the problem; the source/destination check drops forwarded packets regardless.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/VPC_NAT_Instance.html

---

### Q27
**Answer:** A

**Why A:** The hibernation prerequisites state that Windows instances must have 16 GiB of RAM or less (Linux must have less than 150 GiB). A 32 GiB Windows instance fails this check.

**Why not the others:**
- B: gp2, gp3, io1 and io2 are all supported root volume types.
- C: Windows Server AMIs from 2012 through 2022 support hibernation.
- D: The root volume must be encrypted for all operating systems.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html

---

### Q28
**Answer:** C

**Why C:** Spot Instances can be configured to hibernate on interruption. The request must be persistent so EC2 can resume the instance when capacity returns, and the normal hibernation prerequisites (supported type, encrypted EBS root) apply. RAM is restored, so the in-memory index survives.

**Why not the others:**
- A: Terminate discards the instance and all memory state.
- B: Allocation strategy and a load balancer do not preserve memory across an interruption.
- D: Instance store root volumes cannot be used for hibernation and are lost on interruption.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html

---

### Q29
**Answer:** B

**Why B:** A warm pool keeps pre-initialised instances ready. In the Hibernated state, memory is already loaded and you pay only for EBS and any Elastic IPs, not compute. Scale-out resumes them far faster than a cold boot plus 10 minutes of loading.

**Why not the others:**
- A: A higher minimum keeps instances running and billed all the time.
- C: Running warm pool instances are billed as running instances, so this costs more.
- D: Scheduled scaling does not fit unpredictable spikes and still boots cold instances.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html

---

### Q30
**Answer:** D

**Why D:** An egress-only internet gateway allows IPv6 traffic out to the internet and blocks connections initiated from the internet. It is the IPv6 equivalent of a NAT gateway for outbound-only access.

**Why not the others:**
- A: NAT gateways are for IPv4 (and NAT64), and they use public IPv4 addresses that are charged.
- B: 0.0.0.0/0 is an IPv4 route, and an internet gateway allows inbound connections too.
- C: Gateway Load Balancer endpoints send traffic to inspection appliances; they do not provide internet egress.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/egress-only-internet-gateway.html

---

### Q31
**Answer:** A

**Why A:** To change the placement group of an existing instance, stop it, then use the AWS CLI (modify-instance-placement) or an SDK to set the placement group, and start it again.

**Why not the others:**
- B: The instance must be in the stopped state; there is no live migration between placement groups.
- C: Existing instances can join a placement group once stopped.
- D: Elastic IPs are not associated with placement groups.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/change-instance-placement-group.html

---

### Q32
**Answer:** B

**Why B:** Hibernating the instances outside working hours stops compute billing while keeping RAM state, so developers resume their sessions. A scheduler (for example, EventBridge Scheduler or Instance Scheduler on AWS) automates it. Hibernation must be enabled at launch.

**Why not the others:**
- A: Savings Plans discount 24x7 running, but running 13 idle hours a day still costs more than not running.
- C: A stop discards RAM, and AMIs capture disks, not memory.
- D: Spot interruptions are driven by AWS capacity, not by working hours, and are unpredictable.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html

---

### Q33
**Answer:** D

**Why D:** An Elastic IP is allocated in a Region and can be associated with an instance or ENI in any AZ of that Region, and remapped quickly.

**Why not the others:**
- A: Elastic IPs are Regional, not AZ-scoped.
- B: An Elastic IP is associated with one private IP at a time.
- C: Since February 2024 all public IPv4 addresses, including attached Elastic IPs, are charged.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html

---

### Q34
**Answer:** B, E

**Why B, E:** Three critical ZooKeeper nodes fit a spread placement group (7 per AZ limit) and each lands on distinct hardware. Sixty Kafka brokers need rack isolation at scale with topology awareness, which partition placement groups provide through the partition number in metadata.

**Why not the others:**
- A: Cluster groups put the ZooKeeper nodes close together, increasing correlated-failure risk.
- C: 60 brokers exceeds the spread limit of 21 instances across three AZs.
- D: Cluster groups give no rack isolation.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-strategies.html

---

### Q35
**Answer:** C

**Why C:** EC2 validates that the root volume is encrypted before launching a hibernation-enabled instance. Enabling EBS encryption by default, or requesting encryption in the launch request, creates an encrypted root volume from the unencrypted AMI in one step without changing the AMI.

**Why not the others:**
- A: Instance store roots cannot be used for hibernation, and this AMI is EBS-backed.
- B: Hibernation requires an encrypted root volume; it does not encrypt it for you.
- D: RAM is always written to the root volume; another volume cannot be the hibernation target.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html#hibernation-prereqs-ebs-root-volume-encryption

---

### Q36
**Answer:** A

**Why A:** Cluster placement groups support current-generation instances except burstable performance types (T2, T3 and so on), Mac1 and M7i-flex. Switching to a supported type such as a compute optimised instance fixes the launch.

**Why not the others:**
- B: Cluster placement groups do not require dedicated tenancy.
- C: A cluster placement group cannot span Availability Zones.
- D: Placement groups have no IP addresses.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-strategies.html#placement-groups-cluster

---

### Q37
**Answer:** C

**Why C:** Traffic between instances in the same AZ over private IPv4 addresses is free. Sending it to public or Elastic IP addresses is billed as data transfer. Changing the application to use private addresses is a simple configuration change.

**Why not the others:**
- A: Elastic IPs are still public addresses, so the traffic is still billed, and EIPs add hourly charges.
- B: A placement group improves latency but the traffic path through public IPs is still billed.
- D: Additional ENIs do not change which address the application targets.

**Ref:** https://aws.amazon.com/ec2/pricing/on-demand/#Data_Transfer_within_the_same_AWS_Region

---
