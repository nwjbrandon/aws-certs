# Answers: Amazon EC2: Basics

SAA-C03 · Module 03 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** Memory optimized instances (R, X and High Memory) have a high memory-to-vCPU ratio and are built for in-memory databases and caches that must hold large data sets in RAM.

**Why not the others:**
- A: Compute optimized instances have relatively little memory per vCPU.
- C: Storage optimized instances focus on local disk I/O, not RAM.
- D: Burstable T instances are small and throttle under sustained load.

**Ref:** https://aws.amazon.com/ec2/instance-types/

---

### Q2
**Answer:** D

**Why D:** Compute optimized C instances give the most CPU performance per dollar for CPU-bound work such as media transcoding, batch processing and HPC.

**Why not the others:**
- A: X instances charge for large amounts of memory the workload does not need.
- B: D instances are for dense local HDD storage.
- C: T instances throttle when sustained CPU use exhausts credits.

**Ref:** https://aws.amazon.com/ec2/instance-types/

---

### Q3
**Answer:** A

**Why A:** Storage optimized I instances have local NVMe SSD instance store with very high random IOPS and low latency, which suits NoSQL databases like Cassandra that replicate data across nodes.

**Why not the others:**
- B: C instances focus on CPU, not local storage performance.
- C: M instances are balanced but lack the high-IOPS local storage.
- D: G instances provide GPUs, which Cassandra does not use.

**Ref:** https://aws.amazon.com/ec2/instance-types/

---

### Q4
**Answer:** C

**Why C:** General purpose M instances balance compute, memory and networking, which suits application servers with steady moderate load.

**Why not the others:**
- A: R instances cost more for memory the workload does not need.
- B: P instances are GPU instances for ML and HPC.
- D: I instances are for high local storage I/O.

**Ref:** https://aws.amazon.com/ec2/instance-types/

---

### Q5
**Answer:** B

**Why B:** Burstable T instances provide a low-cost baseline and earn CPU credits while idle, which they spend during short bursts. This fits low average CPU with occasional spikes.

**Why not the others:**
- A: A C instance would be idle and over-provisioned most of the time.
- C: An R instance pays for memory the wiki does not need.
- D: A Dedicated Host is the most expensive option and is for licensing or compliance.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html

---

### Q6
**Answer:** A

**Why A:** Instance type names are family + generation + optional attributes + size. `m5.2xlarge` is the M (general purpose) family, fifth generation, 2xlarge size.

**Why not the others:**
- B: "m" is general purpose, and the numbers are not memory or vCPU counts.
- C: The name does not describe ENIs or EBS volumes.
- D: The letter is the family and the number is the generation; instance store would be shown by a `d` attribute.

**Ref:** https://docs.aws.amazon.com/ec2/latest/instancetypes/instance-type-names.html

---

### Q7
**Answer:** B, C

**Why B, C:** Compute optimized instances target CPU-bound workloads: batch processing, HPC, scientific modelling, media transcoding, gaming servers and ML inference.

**Why not the others:**
- A: SAP HANA is an in-memory database, a memory optimized workload.
- D: Large local disk throughput is a storage optimized workload.
- E: A mostly idle box fits a burstable T instance.

**Ref:** https://aws.amazon.com/ec2/instance-types/

---

### Q8
**Answer:** D

**Why D:** Graviton (Arm-based) instances give the best price-performance in EC2 for many Linux and container workloads. Interpreted and portable languages like Python and Go usually only need multi-architecture images.

**Why not the others:**
- A: Larger x86 instances do not improve price-performance by themselves.
- B: Dedicated Instances cost more and address isolation, not performance per dollar.
- C: Nothing suggests the services are memory bound.

**Ref:** https://aws.amazon.com/ec2/graviton/

---

### Q9
**Answer:** C

**Why C:** T instances in standard mode earn and spend CPU credits. Under sustained high CPU, credits run out and the instance is held at its baseline (20% for t3.medium), causing slow responses. Unlimited mode allows sustained bursting for a charge; for constant high CPU, an M or C instance is more cost-effective.

**Why not the others:**
- A: Volume size is not related to CPU throttling.
- B: Security groups do not throttle traffic; they only allow or deny.
- D: AZ placement does not affect CPU credit behaviour.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-credits-baseline-concepts.html

---

### Q10
**Answer:** A

**Why A:** User data passes a script that runs as root at first boot, so it can install updates and Apache automatically on every new instance.

**Why not the others:**
- B: Security groups filter network traffic; they do not configure software.
- C: An Elastic IP gives a static public address.
- D: Password policies apply to IAM users.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html

---

### Q11
**Answer:** D

**Why D:** By default, cloud-init runs user data scripts only on the first boot. Edited user data is not re-run on later starts unless the script is set to run on every boot.

**Why not the others:**
- A: User data works on Linux and Windows.
- B: User data can be changed while the instance is stopped; it just does not re-run by default.
- C: User data scripts run as root.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html

---

### Q12
**Answer:** B

**Why B:** Security groups are stateful. When an inbound connection is allowed, the return traffic is allowed regardless of outbound rules.

**Why not the others:**
- A: Outbound rules apply to all protocols; they just do not affect return traffic.
- C: Network ACLs are a separate layer and do not override security groups.
- D: Security group changes take effect quickly.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html

---

### Q13
**Answer:** C

**Why C:** Network ACLs support explicit Deny rules at the subnet level, evaluated in rule-number order, so a Deny for the abusive IP placed before the Allow blocks it.

**Why not the others:**
- A: Security groups support only Allow rules.
- B: Listing every legitimate client is impossible for a public website.
- D: Scaling up does not block the traffic.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html

---

### Q14
**Answer:** A

**Why A:** A security group rule can reference another security group. Any instance with the web tier SG is allowed, whatever its IP, so scaling needs no rule changes.

**Why not the others:**
- B: The whole VPC CIDR is broader than needed.
- C: Scripts that track IPs are fragile and add overhead.
- D: Opening everything to the internet breaks least privilege.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules.html

---

### Q15
**Answer:** D

**Why D:** A timeout means packets were dropped before reaching a listener, usually because a security group (or NACL/route) blocks the port. "Connection refused" means the instance answered but no process is listening on that port or the app rejected it.

**Why not the others:**
- A: IAM does not control network connections to an instance.
- B: The causes are reversed.
- C: A wrong key gives an authentication error after the connection is made, not a timeout or refusal.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/TroubleshootingInstancesConnecting.html

---

### Q16
**Answer:** A, C

**Why A, C:** HTTP uses TCP 80 and HTTPS uses TCP 443. Allowing both from 0.0.0.0/0 lets anyone reach the website.

**Why not the others:**
- B: SSH is for administration and should never be open to the whole internet.
- D: RDP (3389) is for Windows administration, not web traffic.
- E: 3306 is MySQL and must not be publicly exposed.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html

---

### Q17
**Answer:** B

**Why B:** Remote Desktop Protocol uses TCP 3389. Limiting the source to the corporate CIDR follows least privilege.

**Why not the others:**
- A: Port 22 is SSH, not RDP.
- C: Opening RDP to the internet invites brute-force attacks.
- D: All traffic is broader than needed.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html

---

### Q18
**Answer:** C

**Why C:** A security group belongs to one VPC, and VPCs are Regional. To use the same rules in eu-west-1, create a new group there (for example from infrastructure as code).

**Why not the others:**
- A: Security groups are not global.
- B: Security groups can be changed on running instances.
- D: Security groups can be added or removed after launch.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html

---

### Q19
**Answer:** A

**Why A:** A new custom security group has no inbound rules (all inbound denied) and an outbound rule allowing all traffic.

**Why not the others:**
- B: The defaults are the other way round.
- C: Outbound traffic is allowed by default.
- D: No inbound rule exists until you add one (the launch wizard may add SSH, but a group created by hand has none).

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html

---

### Q20
**Answer:** D, E

**Why D, E:** Security groups are stateful, and rules can reference other security groups as sources or destinations.

**Why not the others:**
- A: Security groups only have Allow rules; network ACLs have Deny rules.
- B: They apply to network interfaces (instances), not subnets; NACLs work at the subnet level.
- C: All security group rules are evaluated together; numbered order is a NACL feature.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html

---

### Q21
**Answer:** B

**Why B:** OpenSSH refuses private keys that other users can read. `chmod 400` makes the file readable only by its owner.

**Why not the others:**
- A: The connection already reaches the instance; the error is on the local key file. Opening 22 to the world is insecure.
- C: `.ppk` is PuTTY's format, not used by OpenSSH on macOS.
- D: The key is valid; only its file permissions are wrong.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/TroubleshootingInstancesConnecting.html

---

### Q22
**Answer:** C

**Why C:** EC2 Instance Connect pushes a short-lived public key to the instance metadata and opens a browser-based SSH session from the console, so no long-term key needs to be shared. Access is controlled through IAM.

**Why not the others:**
- A: CloudShell is a shell for running AWS CLI commands, not an SSH session into the instance by itself (you would still need keys or Instance Connect).
- B: An Elastic IP is a static address, not an access method.
- D: User data configures an instance at boot.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-linux-inst-eic.html

---

### Q23
**Answer:** D

**Why D:** When connecting through the EC2 console, the SSH traffic comes from the EC2 Instance Connect service, not from the administrator's IP. The security group must allow port 22 from the Region's EC2 Instance Connect managed prefix list.

**Why not the others:**
- A: That policy is for Systems Manager, a different access method.
- B: Instance Connect pushes its own temporary key; the existing key pair does not matter.
- C: 3389 is RDP, used for Windows.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-connect-prerequisites.html

---

### Q24
**Answer:** A

**Why A:** EC2 Instance Connect Endpoint creates a private connection into the VPC, so SSH (or RDP) reaches instances that have no public IP, with no bastion host to run.

**Why not the others:**
- B: A bastion is the overhead the team wants to avoid, and 0.0.0.0/0 on port 22 is insecure.
- C: Public IPs are explicitly not wanted.
- D: Moving to public subnets increases exposure and changes the architecture.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-with-ec2-instance-connect-endpoint.html

---

### Q25
**Answer:** C

**Why C:** Session Manager connects through the SSM Agent over outbound HTTPS, so no inbound ports, bastions or SSH keys are needed. Access is controlled by IAM and sessions can be logged to S3 or CloudWatch Logs.

**Why not the others:**
- A: Instance Connect still needs inbound port 22.
- B: A bastion needs an open inbound port and its own management.
- D: Keys remain SSH keys over an open port 22, even if stored in Secrets Manager.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html

---

### Q26
**Answer:** D

**Why D:** Compute Savings Plans apply to EC2 usage in any family, size, OS, tenancy and Region, and also to Fargate and Lambda, in exchange for a $/hour commitment for 1 or 3 years.

**Why not the others:**
- A: Standard RIs are tied to instance attributes and do not cover Fargate or Lambda.
- B: EC2 Instance Savings Plans are locked to one family in one Region and do not cover Fargate or Lambda.
- C: Spot is not suitable for every workload and does not apply to Lambda.

**Ref:** https://docs.aws.amazon.com/savingsplans/latest/userguide/plan-types.html

---

### Q27
**Answer:** A

**Why A:** EC2 Instance Savings Plans give the highest Savings Plans discount (up to about 72%) for a commitment to one instance family in one Region, while allowing any size, OS and tenancy within it.

**Why not the others:**
- B: Compute Savings Plans are more flexible but give a smaller discount (up to about 66%); the extra flexibility is not needed.
- C: A Capacity Reservation alone gives no discount.
- D: Dedicated Hosts are for licensing or compliance and cost more.

**Ref:** https://docs.aws.amazon.com/savingsplans/latest/userguide/plan-types.html

---

### Q28
**Answer:** B

**Why B:** Convertible RIs can be exchanged during the term for other RIs with a different family, OS or tenancy, as long as the new reservation is of equal or greater value.

**Why not the others:**
- A: Standard RIs cannot change family, and selling them depends on finding a buyer.
- C: Zonal scope adds a capacity reservation but no flexibility to change family.
- D: Spot is not a reservation and may be interrupted.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-convertible-exchange.html

---

### Q29
**Answer:** C

**Why C:** On-Demand has no commitment and is not interrupted by AWS, which suits a short workload of unknown size that must not stop.

**Why not the others:**
- A: A 1-year commitment for two weeks of use wastes money.
- B: Spot can be interrupted, which the migration cannot tolerate.
- D: A 1-year Savings Plan commitment would mostly go unused.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html

---

### Q30
**Answer:** D

**Why D:** Spot Instances use spare EC2 capacity at up to 90% off On-Demand. Independent, retryable jobs with flexible deadlines tolerate interruptions well.

**Why not the others:**
- A: On-Demand works but costs much more.
- B: Dedicated Instances cost more and add nothing here.
- C: Reserved Instances need a 1- or 3-year commitment for steady usage; weekly bursts do not fit.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances.html

---

### Q31
**Answer:** A

**Why A:** Dedicated Hosts give you a whole physical server with visibility of sockets and physical cores, so per-socket or per-core licenses can be used (BYOL) and audited.

**Why not the others:**
- B: Dedicated Instances run on single-tenant hardware but do not expose sockets and cores or allow host placement control.
- C: Default tenancy shares hardware and gives no socket visibility.
- D: Savings Plans are a billing discount and say nothing about hardware.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-overview.html

---

### Q32
**Answer:** B

**Why B:** Dedicated Instances run on hardware dedicated to a single customer, which meets the isolation requirement with no host management.

**Why not the others:**
- A: Dedicated Hosts also isolate hardware but add host management (capacity, placement) that is not needed.
- C: Spot Instances use shared tenancy by default.
- D: A separate VPC isolates the network, not the physical hardware.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-instance.html

---

### Q33
**Answer:** C

**Why C:** On-Demand Capacity Reservations reserve capacity for a specific instance type in a specific AZ for any duration, with no term commitment. They can be created for the event and then cancelled.

**Why not the others:**
- A: Zonal RIs reserve capacity but need a 1-year commitment.
- B: Savings Plans discount usage but never reserve capacity.
- D: Spot capacity is not guaranteed.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-reservations.html

---

### Q34
**Answer:** D

**Why D:** A zonal Reserved Instance gives both a billing discount and a capacity reservation for that instance type in the chosen AZ, in one purchase.

**Why not the others:**
- A: Savings Plans give a discount but no capacity reservation.
- B: Regional RIs apply the discount across AZs but do not reserve capacity.
- C: Spot provides neither guaranteed capacity nor suitability for a critical app.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/reserved-instances-scope.html

---

### Q35
**Answer:** B, E

**Why B, E:** EC2 sends a Spot interruption notice two minutes before reclaiming the instance (through instance metadata and EventBridge). Checkpointing lets the work resume on another instance instead of starting over.

**Why not the others:**
- A: There is no minimum runtime; Spot blocks with defined durations were retired.
- C: Interruptions also happen when EC2 needs the capacity back, regardless of maximum price.
- D: Interrupted instances are terminated, stopped or hibernated; they do not switch to On-Demand.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-instance-termination-notices.html

---

### Q36
**Answer:** A

**Why A:** A persistent request keeps relaunching instances to maintain its count. Cancelling the request stops replacements; cancelling does not terminate running instances, so they must then be terminated.

**Why not the others:**
- B: A persistent request does not close after a number of terminations; it stays open until cancelled or expired.
- C: You cannot set the maximum price to zero, and changing price does not close the request.
- D: Security groups do not control whether instances are launched.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances-cancel.html

---

### Q37
**Answer:** B

**Why B:** `priceCapacityOptimized` picks the pools with the most available capacity and then the lowest price among them. AWS recommends it for most Spot workloads, including batch and stateless applications.

**Why not the others:**
- A: `lowestPrice` ignores capacity and has the highest interruption risk; AWS does not recommend it.
- C: `diversified` spreads across all pools, including expensive or low-capacity ones; it fits very large, long-running fleets.
- D: Prioritized capacity optimization is for when instance-type preference matters, and it ignores price.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-allocation-strategy.html

---

### Q38
**Answer:** C

**Why C:** `capacityOptimized` launches into the pools with the most spare capacity, reducing the chance of interruption. AWS suggests it when the cost of interruption is high and the instance types have similar prices.

**Why not the others:**
- A: `lowestPrice` has the highest interruption risk.
- B: `diversified` limits the blast radius but does not favour the most stable pools.
- D: Concentrating in the single cheapest pool maximises interruption risk.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-allocation-strategy.html

---

### Q39
**Answer:** D

**Why D:** Spot Fleet and EC2 Fleet can combine an On-Demand target capacity (guaranteed baseline) with Spot capacity on top, in a single request.

**Why not the others:**
- A: All-Spot capacity could drop below 20 during interruptions, breaking the SLA.
- B: Dedicated Instances are expensive and not "cheap capacity".
- C: Twenty RIs cover the baseline but provide no extra capacity.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-fleet.html

---

### Q40
**Answer:** A

**Why A:** Standard RIs can be listed on the Reserved Instance Marketplace, where other customers buy the remaining term.

**Why not the others:**
- B: There are no Spot credits for unused RIs.
- C: Standard RIs cannot be exchanged (only Convertible RIs can, and only for equal or greater value).
- D: RIs cannot be cancelled for a refund.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-general.html

---

### Q41
**Answer:** A, D

**Why A, D:** Spot Instances can be reclaimed with a two-minute notice. A single production database and a stateful process that cannot checkpoint or restart would suffer outages or lost work.

**Why not the others:**
- B: CI jobs are short and retryable, a classic Spot use case.
- C: Queue-driven workers can pick up messages again if a worker is lost.
- E: Checkpointing to S3 makes analytics jobs interruption tolerant.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html

---

### Q42
**Answer:** B, C, F

**Why B, C, F:** Commitments (Savings Plans or RIs) give the biggest saving for usage that runs 24/7. Unpredictable peaks that customers depend on need capacity that will not be reclaimed and no commitment, so On-Demand fits. Interruptible nightly batch is ideal for Spot.

**Why not the others:**
- A: Dedicated Hosts cost more and are only needed for licensing or compliance.
- D: Long commitments for capacity used only some hours of the day waste money.
- E: On-Demand works for batch but costs much more than Spot for an interruptible job.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html

---

### Q43
**Answer:** B

**Why B:** Spot Instances use spare EC2 capacity and can be up to 90% cheaper than On-Demand.

**Why not the others:**
- A: Compute Savings Plans give up to about 66%.
- C: Convertible RIs give up to about 66%.
- D: Dedicated Hosts are priced per host and are not a discount option.

**Ref:** https://aws.amazon.com/ec2/spot/

---

### Q44
**Answer:** C

**Why C:** Linux and Windows On-Demand instances are billed per second, with a minimum of 60 seconds, so 630 seconds are billed.

**Why not the others:**
- A: Hourly billing applies only to certain other operating systems and options.
- B: There is no rounding up to the next minute.
- D: There is no free period for On-Demand (apart from the Free Tier allowance, which is separate).

**Ref:** https://aws.amazon.com/ec2/pricing/on-demand/

---

### Q45
**Answer:** D

**Why D:** Regional RIs for Linux/Unix with default tenancy are size-flexible within a family, using normalisation factors. An xlarge is 8 units and a 2xlarge is 16, so two `m5.xlarge` RIs (16 units) fully cover one `m5.2xlarge`.

**Why not the others:**
- A: Size flexibility exists exactly for this case.
- B: The normalised units match, so coverage is full.
- C: Regional RIs apply in any AZ of the Region; only zonal RIs are tied to one AZ.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/apply_ri.html

---

### Q46
**Answer:** A

**Why A:** The largest Reserved Instance discount comes from Standard (not Convertible) RIs, on the 3-year term, paid All Upfront.

**Why not the others:**
- B: A 1-year No Upfront term gives the smallest RI discount.
- C: Convertible RIs and No Upfront both lower the discount.
- D: Capacity Reservations alone provide no discount.

**Ref:** https://aws.amazon.com/ec2/pricing/reserved-instances/

---

### Q47
**Answer:** B

**Why B:** A Savings Plan is a commitment to a consistent amount of usage measured in $/hour for 1 or 3 years. Usage above the commitment is charged at On-Demand rates.

**Why not the others:**
- A: Instance counts per AZ describe Capacity Reservations, not Savings Plans.
- C: The commitment is not in vCPUs.
- D: Savings Plans cover compute (and some other services), not storage GB-months.

**Ref:** https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html

---

### Q48
**Answer:** C

**Why C:** Savings Plans never reserve capacity. An On-Demand Capacity Reservation guarantees the 50 instances in the AZ for as long as needed. Reserved capacity is billed as On-Demand usage, so the existing Savings Plan can discount it.

**Why not the others:**
- A: EC2 Instance Savings Plans also do not reserve capacity.
- B: The existing plan gives only a discount.
- D: Spot capacity is never guaranteed.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-pricing-billing.html

---

### Q49
**Answer:** D

**Why D:** Capacity Reservations are charged at the On-Demand rate for the reserved capacity whether or not instances run in it. Regional RIs and Savings Plans apply their discounts to that usage.

**Why not the others:**
- A: A Capacity Reservation by itself gives no discount.
- B: They have no term commitment; they can be created and cancelled at any time.
- C: They are for On-Demand Instances.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-pricing-billing.html

---

### Q50
**Answer:** B

**Why B:** Spot interruption behaviour can be terminate (default), stop or hibernate. Stop keeps the EBS volumes so the instance can resume when capacity returns; hibernate also saves memory. These options need a persistent request or a fleet of type maintain.

**Why not the others:**
- A: Terminate deletes the instance (and, by default, the root volume).
- C: Instance store data is lost when the instance stops or terminates.
- D: A one-time request does not support stop or hibernate behaviour.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/interruption-behavior.html

---

### Q51
**Answer:** A

**Why A:** You pay the Spot price in effect for the period the instance runs. AWS adjusts Spot prices gradually based on long-term supply and demand trends; your maximum price only caps what you are willing to pay.

**Why not the others:**
- B: The maximum price is a limit, not what you are charged.
- C: Spot no longer uses a real-time bidding auction.
- D: Spot prices are not locked for a term.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances.html

---

### Q52
**Answer:** C, E

**Why C, E:** Dedicated Hosts expose sockets and physical cores for license compliance and let you control which host instances run on (host affinity, targeted placement).

**Why not the others:**
- A: Dedicated Instances also run on hardware dedicated to one customer.
- B: Per-second billing is not specific to Dedicated Hosts.
- D: AWS does not patch the guest OS for either option; that is the customer's job.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-overview.html

---

### Q53
**Answer:** D

**Why D:** Outbound rules control connections that the instance starts. Package repositories are reached over HTTPS (and sometimes HTTP), so an outbound rule for those ports is needed.

**Why not the others:**
- A: Inbound rules do not affect connections the instance starts.
- B: The instance reaches the internet through the NAT gateway; the security group is what blocks it.
- C: Port 22 is SSH, not used by package repositories.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html

---

### Q54
**Answer:** B

**Why B:** SFTP runs over SSH on TCP 22 and encrypts the transfer.

**Why not the others:**
- A: Plain FTP on port 21 is not encrypted.
- C: HTTP is unencrypted web traffic.
- D: 3389 is RDP for Windows remote desktop.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html

---

### Q55
**Answer:** A

**Why A:** When several security groups are attached, their rules are combined into one set of allow rules, so both SSH from the CIDR and HTTPS from anywhere are allowed.

**Why not the others:**
- B: There is no priority between security groups.
- C: Rules are combined, not replaced by the most permissive group.
- D: Allow rules cannot conflict because security groups have no deny rules.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html

---

### Q56
**Answer:** C

**Why C:** MySQL listens on TCP 3306. Using `sg-app` as the source allows only instances in that group, which is least privilege.

**Why not the others:**
- A: Opens the database to the internet.
- B: All traffic is broader than needed.
- D: 5432 is PostgreSQL's port.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html

---

### Q57
**Answer:** D

**Why D:** To change the instance type of an EBS-backed instance you stop it, modify the type, and start it. The EBS volumes and data are kept.

**Why not the others:**
- A: The instance type cannot be changed while the instance is running.
- B: Security groups have nothing to do with instance size.
- C: Moving the volume to Spot adds interruption risk and does not resize the instance.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-resize.html

---

### Q58
**Answer:** B

**Why B:** `diversified` spreads Spot Instances across all specified pools, so a price or capacity change in one pool affects only a fraction of a large, long-running fleet.

**Why not the others:**
- A: `lowestPrice` concentrates in the cheapest pools and has high interruption risk.
- C: Prioritized capacity optimization concentrates on preferred, high-capacity pools rather than spreading evenly.
- D: A single instance type limits the number of pools to spread across.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-allocation-strategy.html

---

### Q59
**Answer:** C

**Why C:** A VPC's instance tenancy attribute set to dedicated makes every instance launched in it a Dedicated Instance, whatever tenancy the launch request specifies.

**Why not the others:**
- A: Security groups filter traffic; they cannot control tenancy.
- B: Owning Dedicated Hosts does not force engineers to use them.
- D: Savings Plans are billing constructs and cannot be scoped to a VPC.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-instance.html

---

### Q60
**Answer:** D

**Why D:** The instances run about 50 of 168 hours a week (about 30%). Stopping them outside working hours means paying On-Demand rates for only the hours used, which is cheaper than a commitment billed for every hour.

**Why not the others:**
- A: RIs are charged for every hour of the term, whether the instance runs or not; at about 30% use the discount does not make up for that.
- B: Spot can be interrupted, which the team cannot accept during working hours.
- C: A Savings Plan sized for 24/7 use would leave most of the commitment unused.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html

---

### Q61
**Answer:** B, D

**Why B, D:** Zonal Reserved Instances and On-Demand Capacity Reservations both reserve capacity for an instance type in a specific AZ.

**Why not the others:**
- A: Savings Plans are billing discounts only.
- C: Regional RIs give a discount across AZs but no capacity reservation.
- E: Spot uses spare capacity that can be reclaimed.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/reserved-instances-scope.html

---
