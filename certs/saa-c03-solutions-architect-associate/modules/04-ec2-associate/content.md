# Amazon EC2: Associate (IPs, Placement Groups, ENI, Hibernate)

SAA-C03, Module 04 · builds on Module 03 (EC2 basics: instance types, security groups, purchasing options)

## Exam relevance

- **3.2 High-performing and elastic compute**: choosing a placement strategy for HPC, big data or a
  handful of critical instances; using hibernation to cut boot and warm-up time.
- **3.4 High-performing network architectures**: public vs private addressing, Elastic IPs, ENIs as
  movable network identities, enhanced networking inside cluster placement groups.
- **4.2 Cost-optimized compute**: public IPv4 charges, idle Elastic IPs, stopping or hibernating
  instead of running 24/7.

The exam rarely asks for a raw number on its own. It gives a scenario ("lowest latency between nodes",
"Cassandra across racks", "fail over by moving an IP", "resume in-memory state quickly") and expects
you to map it to the right feature, then rejects options that break a constraint such as "single AZ"
or "maximum 7 instances".

## Core concepts

### IPv4 addressing on EC2

| Address type | Scope | Behaviour on stop/start | Notes |
|---|---|---|---|
| Private IPv4 | Inside the VPC (RFC 1918 ranges such as 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16) | Kept for the life of the ENI | Primary private IP never changes while the ENI exists |
| Auto-assigned public IPv4 | Internet routable, from the Amazon pool | **Released on stop or hibernate**, new one on start | Cannot be moved to another instance |
| Elastic IP (EIP) | Static public IPv4 owned by your account in one Region | Stays allocated until you release it | Can be remapped to another instance or ENI in seconds |
| IPv6 | Globally unique, all public by default (use an egress-only internet gateway for outbound-only) | Kept for the life of the ENI | No charge for IPv6 addresses |

- Internet access with a public IP still needs a route to an internet gateway. Instances in private
  subnets use a NAT gateway for outbound IPv4 (covered in the VPC module).
- **Elastic IP quota**: 5 per Region per account by default (soft limit, can be raised).
- **Public IPv4 is charged** (since 1 February 2024): about USD 0.005 per hour for every public IPv4
  address, in use or idle, including auto-assigned public IPs and EIPs attached to running instances.
  Use IPv6, a load balancer, or a NAT gateway to reduce the count. Amazon VPC IP Address Manager (IPAM)
  Public IP Insights shows where they are used.
- **Bring your own IP (BYOIP)**: you can bring a /24 or larger public IPv4 range you own and allocate
  EIPs from it.
- Design guidance: avoid EIPs where possible. Prefer a DNS name (Route 53) or a load balancer in
  front of instances. EIPs suit legacy clients that whitelist one static IP or a single-instance
  failover pattern.

### Placement groups

Free logical groupings that control how instances are placed on hardware.

| Strategy | Placement | Strength | Limit / weakness | Typical use |
|---|---|---|---|---|
| **Cluster** | Packed close together in **one AZ**, same high-bisection-bandwidth network segment | Lowest latency, highest packets per second, up to 10 Gbps single-flow (vs 5 Gbps outside) with enhanced networking | One AZ, so one AZ failure takes the whole group; capacity errors more likely if you add instances later or mix types | HPC, tightly coupled MPI jobs, big data jobs that must finish fast |
| **Partition** | Up to **7 partitions per AZ**, each partition on its own set of racks; can span AZs in a Region | Rack-level fault isolation for large fleets; partition number visible in instance metadata | Hundreds of instances allowed (account limits only); Dedicated Instances limited to 2 partitions | HDFS, HBase, Cassandra, Kafka (topology-aware apps) |
| **Spread** (rack level) | Every instance on distinct hardware (own rack, network and power); can span AZs | Lowest correlated-failure risk | **Max 7 running instances per AZ per group**; not for Dedicated Instances | A few critical instances, such as primary/secondary nodes or a small quorum |

- Recommended practice for cluster groups: launch all instances in one request, use one instance type,
  and use an On-Demand Capacity Reservation inside the cluster placement group to guarantee capacity.
- Host-level spread placement groups exist only on AWS Outposts.
- You can move an existing (stopped) instance into or out of a placement group with the CLI.
- A newer **precision time placement group** gives access to the enhanced Amazon Time Sync Service
  for microsecond-accurate clocks. Treat it as background knowledge only.

### Elastic Network Interfaces (ENI)

- A virtual network card in a VPC, bound to **one Availability Zone** (its subnet's AZ).
- Carries: a primary private IPv4, optional secondary private IPv4s, one EIP per private IPv4,
  one public IPv4, IPv6 addresses, **one or more security groups**, a MAC address, and the
  source/destination check flag.
- The primary ENI (eth0) cannot be detached. Secondary ENIs can be created independently and
  attached, detached and moved between instances in the **same AZ** (hot, warm or cold attach).
- Uses: low-budget failover (move the ENI and its private IP and MAC to a standby instance),
  dual-homed instances (management network plus data network), network appliances, software
  licenses tied to a MAC address.
- The number of ENIs and IPs per ENI depends on the instance type.
- Related: **Enhanced networking** with the Elastic Network Adapter (ENA) gives up to 100+ Gbps and
  higher PPS. **Elastic Fabric Adapter (EFA)** adds OS-bypass for MPI/HPC on Linux. Both go well with
  cluster placement groups. EFA is the HPC answer; ENA is the default high-bandwidth answer.

### EC2 Hibernate

- Stop with hibernate saves the **contents of RAM to the encrypted EBS root volume**, then stops the
  instance. On start the RAM is restored, processes resume, and the OS does not reboot. Boot is much
  faster and caches stay warm.
- You pay for EBS storage (and any EIP) while hibernated, not for instance hours.
- Prerequisites (current docs):
  - Must be enabled **at launch**. You cannot enable it on an existing instance.
  - Root volume must be **EBS** (not instance store), **encrypted**, and large enough to hold RAM.
    EBS volume types gp2, gp3, io1, io2.
  - RAM **under 150 GiB** for Linux; **16 GiB or less** for Windows.
  - Supported instance families (C, M, R, T, I and many Graviton families); bare metal not supported.
  - Works for **On-Demand and Spot** instances (Spot needs a persistent request). Reserved Instances
    and Savings Plans are only billing discounts on On-Demand usage, so those instances qualify too.
- An instance **cannot stay hibernated more than 60 days**. To keep it longer, start it, then stop and
  start it again.
- Data on instance store volumes is not preserved. The auto-assigned public IP is released.
- Use cases: long-running processes you want to pause, apps with slow initialisation (large caches,
  JVM warm-up), saving RAM state. EC2 Auto Scaling **warm pools** can keep instances in the
  `Hibernated` state for faster scale-out.

## Decision tables

| Scenario says... | Pick |
|---|---|
| Lowest network latency / highest throughput between nodes, HPC, tightly coupled | Cluster placement group (+ ENA/EFA, same instance type, one launch request) |
| Large distributed data store aware of rack topology (HDFS, Cassandra, Kafka) | Partition placement group |
| Small number of critical instances that must never share hardware | Spread placement group (max 7 per AZ) |
| More than 7 instances per AZ that must be isolated | Partition placement group, or several spread groups |
| Fixed public IP that a partner whitelists, single instance | Elastic IP |
| Many instances behind one stable endpoint | Load balancer (NLB gives static IPs/EIP per AZ) rather than EIPs |
| Move a private IP and MAC address to a standby in the same AZ | Secondary ENI moved between instances |
| Instance needs to be in two subnets (management + data) | Attach a second ENI in another subnet of the same AZ |
| Keep in-memory state and skip a slow boot | Hibernate (encrypted EBS root, RAM < 150 GiB) |
| Cut public IPv4 charges | Remove idle EIPs, use IPv6, put instances in private subnets behind ALB/NLB/NAT |

### Stop vs hibernate vs terminate

| Action | RAM | EBS root | Instance store | Public IP | Compute billing |
|---|---|---|---|---|---|
| Reboot | Lost (OS restarts) | Kept | Kept | Kept | Continues |
| Stop | Lost | Kept | **Lost** | Released (EIP kept) | Stops |
| Hibernate | Saved to EBS root | Kept | **Lost** | Released (EIP kept) | Stops |
| Terminate | Lost | Deleted if DeleteOnTermination = true (root default) | Lost | Released | Stops |

## Architecture patterns

**Single-instance failover with an ENI**

```
        AZ a  (subnet 10.0.1.0/24)
  +-------------------+      +-------------------+
  | Primary EC2       |      | Standby EC2       |
  | eth0 10.0.1.10    |      | eth0 10.0.1.20    |
  | eth1 10.0.1.50 <--+------+-> (move eth1 here) |
  +-------------------+      +-------------------+
   Clients and DNS use 10.0.1.50 (and its EIP, if any)
```

Works only inside one AZ. For multi-AZ high availability use a load balancer and Auto Scaling group
(Module 06) instead.

**HPC cluster**: one AZ, cluster placement group, single instance type, EFA-enabled instances,
an On-Demand Capacity Reservation targeted at the group, shared data on FSx for Lustre.

**Kafka/Cassandra**: partition placement group with partitions mapped to racks, replicas placed in
different partitions, optionally spanning three AZs.

## Recent changes

Exam items lag behind launches. Practice-question answer keys in this module do not depend on any
change listed here; where a number changed, explanations give both the old and new value.

- **Public IPv4 pricing (Feb 2024)**: all public IPv4 addresses, including EIPs attached to running
  instances, cost about USD 0.005 per hour. Earlier course material says "attached EIPs are free".
- **EC2 Instance Connect Endpoint (2023)** lets you SSH/RDP to instances with no public IP at all,
  another reason to avoid public addresses.
- **Hibernation** now covers many Graviton families (M7g, C8g, R8g and others), AL2023 and Windows
  Server 2022. Spot hibernation needs a persistent request.
- **Precision time placement groups**: a fourth placement strategy for microsecond clock accuracy.
- **Cluster placement groups** can span peered VPCs in the same Region (still one AZ).

## Exam traps

- "Spread" is limited to **7 running instances per AZ per group**. If the scenario needs 20 isolated
  instances in one AZ, spread fails; use partition.
- Cluster placement groups are **single-AZ**. Any "highly available" requirement rules them out.
- Auto-assigned public IPs change after stop/start. Only an EIP keeps the address.
- An ENI cannot move across AZs. Cross-AZ failover is done with a load balancer, Route 53 or by
  re-associating an EIP to an instance in another AZ (EIPs are Regional).
- Hibernation must be chosen at launch and needs an **encrypted** root volume. You cannot hibernate
  an instance store-backed instance.
- Hibernate is not the same as "stop": RAM is preserved, but you still lose instance store data.
- EFA is for HPC/MPI; ENA is general enhanced networking. Neither is a placement group.
- An EIP attached to a running instance is **no longer free**. Idle EIPs have always been charged.

## Key takeaways

- Private IP stays; public IP changes on stop/start; EIP stays until released.
- 5 EIPs per Region by default; every public IPv4 now costs money.
- Prefer DNS or a load balancer over EIPs.
- Cluster = one AZ, lowest latency, 10 Gbps single flow; risky for availability.
- Partition = up to 7 partitions per AZ, hundreds of instances, for HDFS/Cassandra/Kafka.
- Spread = distinct hardware, max 7 instances per AZ per group, for critical few.
- Placement groups are free.
- ENI is AZ-bound; secondary ENIs can move between instances in the same AZ.
- ENI carries IPs, MAC address and security groups.
- Hibernate keeps RAM on the encrypted EBS root; enable at launch; RAM < 150 GiB (Linux).
- Max 60 days hibernated; instance store data is lost.
- Warm pools can hold hibernated instances for fast Auto Scaling scale-out.
- For HPC: cluster placement group + EFA + Capacity Reservation.

## Further reading

- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-instance-addressing.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html
- https://aws.amazon.com/vpc/pricing/
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-strategies.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/efa.html
