# Answers: Amazon VPC and Hybrid Networking

SAA-C03 · Module 25 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** A /26 has 64 addresses. AWS reserves 5 addresses in every subnet (the network address, the VPC router, the DNS server, one reserved for future use and the last address), so 59 are usable. That covers 29 instances and is the smallest size that does.

**Why not the others:**
- A: A /28 has 16 addresses, and AWS reserves 5 in every subnet, leaving 11 usable. That is far too few.
- B: A /27 has 32 addresses. After AWS reserves 5, only 27 are usable, which is 2 short of the 29 needed.
- D: A /25 (128 addresses, 123 usable) works but is larger than needed, so it is not the smallest subnet that meets the requirement.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html

---

### Q2
**Answer:** A

**Why A:** AWS reserves the first four addresses and the last address of every subnet: the network address (.0), the VPC router (.1), the Amazon DNS server (.2, by convention base of VPC plus two), an address reserved for future use (.3) and the network broadcast address (.255), even though broadcast is not supported in a VPC.

**Why not the others:**
- B: AWS reserves the first four and the last one, not the last two. An internet gateway is attached to the VPC and does not consume a subnet address.
- C: The reserved block includes the network address .0 and the last address .255. It is not five consecutive addresses starting from .1.
- D: Only the network and broadcast addresses would be reserved on a traditional network. AWS reserves .1, .2 and .3 as well, and a NAT gateway only takes an address if you create one in that subnet.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html

---

### Q3
**Answer:** D

**Why D:** Splitting a /16 into four equal parts gives four /18 blocks of 16,384 addresses each. Each /18 covers 64 values of the third octet, so they start at 0, 64, 128 and 192 and together cover the whole /16 with no overlap.

**Why not the others:**
- A: A /17 covers 128 values of the third octet. 10.20.0.0/17 already contains 10.20.64.0, so these blocks overlap, and 10.20.64.0 is not a valid /17 boundary.
- B: These are valid non-overlapping /20 blocks, but four of them only cover 10.20.0.0 to 10.20.63.255, a quarter of the VPC.
- C: These start every 32 values, which is the spacing for /19 blocks. As /18 blocks they overlap, and the range from 10.20.128.0 upward is unused.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cidr-blocks.html

---

### Q4
**Answer:** A

**Why A:** A VPC IPv4 CIDR block (primary or secondary) must be between a /16 netmask (65,536 addresses) and a /28 (16 addresses). You can associate secondary CIDR blocks to grow the VPC, up to 5 by default and up to 50 with a quota increase.

**Why not the others:**
- B: A VPC CIDR block cannot be larger than /16. The /8 is an RFC 1918 range, not an allowed VPC block size.
- C: /16 is only the maximum. Subnets can be any size from /16 to /28 as long as they fit within a VPC CIDR.
- D: The smallest VPC or subnet CIDR is /28. A /32 is a single address and is not allowed.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cidr-blocks.html

---

### Q5
**Answer:** B

**Why B:** Peering, VPN and Direct Connect routing all require non-overlapping address space. 172.16.0.0/16 is in RFC 1918 private space and does not overlap 10.0.0.0/8, so it can later be routed to both the VPC and on premises.

**Why not the others:**
- A: 100.64.0.0/10 is shared address space, and a /8 is larger than the /16 maximum for a VPC CIDR block. It also does not solve the requirement better than an RFC 1918 block.
- C: VPC peering cannot be created between VPCs with matching or overlapping IPv4 CIDR blocks, and routing to on premises would be ambiguous.
- D: 10.1.0.0/16 falls inside the on-premises 10.0.0.0/8 range. Overlapping CIDRs break routing for hybrid connectivity.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cidr-blocks.html

---

### Q6
**Answer:** C

**Why C:** You can associate secondary IPv4 CIDR blocks with an existing VPC (5 per VPC by default, adjustable to 50). A /20 provides 4,096 addresses. Existing subnets and resources are untouched, and the local route for the new block is added automatically.

**Why not the others:**
- A: This works but requires a migration, which the requirement rules out, and it is far more effort.
- B: A subnet CIDR block cannot be modified after creation. You would have to delete and recreate it.
- D: You cannot change the size of an existing VPC CIDR block, and /15 is larger than the /16 maximum.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cidr-blocks.html

---

### Q7
**Answer:** B

**Why B:** A subnet is public only when its route table sends internet-bound traffic to an internet gateway. With an IGW attached and a public IP on the instance, the missing piece is the 0.0.0.0/0 route to the IGW (plus security group and NACL rules that allow the traffic).

**Why not the others:**
- A: An Elastic IP is still a public IPv4 address. Without a route to the IGW, the instance remains unreachable.
- C: A NAT gateway allows outbound-only connections for private resources. It does not allow inbound connections from the internet to the instance.
- D: Only one internet gateway can be attached to a VPC at a time, and the existing one is fine. The problem is routing.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html

---

### Q8
**Answer:** D

**Why D:** AWS defines a public subnet as one with a direct route to an internet gateway. Private subnets have no such route and may reach the internet only through a NAT device.

**Why not the others:**
- A: There is no "public" flag on a subnet. Auto-assign public IP is a separate setting, and it does not make a subnet public by itself.
- B: NACLs filter traffic but do not provide a path to the internet.
- C: Security groups filter traffic at the instance level and have nothing to do with whether the subnet has an internet path.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html

---

### Q9
**Answer:** A

**Why A:** NAT gateways are managed and allow only outbound-initiated connections. One per AZ with per-AZ routes means an AZ failure affects only that AZ. Since November 2025, a regional NAT gateway can provide the same multi-AZ behaviour with a single NAT gateway ID and no public subnets, which is an equally valid way to meet this requirement.

**Why not the others:**
- B: A zonal NAT gateway is redundant only within its AZ. If that AZ fails, the other AZ's servers lose internet access, and cross-AZ traffic adds data transfer charges.
- C: NAT instances work but are self-managed: you handle patching, scaling, failover scripts and security groups. That is more overhead.
- D: Security groups cannot deny, and moving servers into public subnets with public IPs breaks the design of private subnets.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html

---

### Q10
**Answer:** D

**Why D:** A zonal NAT gateway is redundant only within its own AZ. To be AZ-independent, deploy one per AZ and use per-AZ route tables. This also avoids cross-AZ data transfer charges.

**Why not the others:**
- A: This is possible but adds management overhead and still requires failover route updates. It does not meet the requirement to keep using NAT gateways.
- B: Cross-zone load balancing is a load balancer feature. NAT gateways have no such setting.
- C: More IP addresses add connection capacity but the gateway still lives in one AZ.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html

---

### Q11
**Answer:** A

**Why A:** For tiny, non-critical workloads a small NAT instance can cost less than a NAT gateway's hourly plus per-GB processing charge. The trade-off is that you must manage it (patching, the disabled source/destination check, security groups) and it is not highly available, which the scenario accepts.

**Why not the others:**
- B: A regional NAT gateway is managed and highly available, but it is charged per hour and per GB like a NAT gateway, so it is not the cheapest option for a tiny dev workload.
- C: Two NAT gateways double the hourly charge, and HA is not required.
- D: Interface endpoints only reach AWS services and PrivateLink endpoint services, not arbitrary internet package repositories.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-comparison.html

---

### Q12
**Answer:** A

**Why A:** EC2 drops traffic whose source or destination is not the instance itself unless the source/destination check is disabled. A NAT instance forwards traffic for other hosts, so the check must be turned off (and IP forwarding and masquerading configured in the OS).

**Why not the others:**
- B: A NAT instance must be in a public subnet with a route to the internet gateway.
- C: NAT instances translate IPv4. IPv6 outbound-only access uses an egress-only internet gateway instead.
- D: Instances behind a NAT device do not need public IPs. That is the point of NAT.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/work-with-nat-instances.html

---

### Q13
**Answer:** A

**Why A:** A NAT gateway is managed by AWS. It supports 5 Gbps and automatically scales up to 100 Gbps, with no instance sizing to manage.

**Why not the others:**
- B: A zonal NAT gateway is redundant only inside its AZ. For AZ resilience you need one per AZ, or a regional NAT gateway.
- C: A NAT gateway is a managed service with no OS access. A NAT instance could double as a bastion, a NAT gateway cannot.
- D: You cannot associate a security group with a NAT gateway. Control access with the security groups of the instances and with NACLs.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html

---

### Q14
**Answer:** A

**Why A:** ErrorPortAllocation means the NAT gateway ran out of source ports. Each IP supports up to 55,000 simultaneous connections to a unique destination (IP, port and protocol). Adding secondary IPs (up to 8 per zonal NAT gateway) multiplies that limit.

**Why not the others:**
- B: NAT gateway bandwidth scales automatically and has no setting. The problem is ports per destination, not bandwidth.
- C: NAT instances are bound by instance bandwidth and need management. It is not the least change, and port exhaustion would still apply per IP.
- D: Interface endpoints only connect to services published through PrivateLink. A public third-party API that is not offered as an endpoint service cannot be reached that way.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-troubleshooting.html

---

### Q15
**Answer:** C

**Why C:** Session Manager needs no inbound ports or SSH keys, uses IAM for access control, and can log every session. Private instances reach Systems Manager through a NAT device or through interface VPC endpoints.

**Why not the others:**
- A: This makes the instances public and opens SSH, which defeats the purpose of private subnets.
- B: This opens port 22 to the internet and still requires key management.
- D: A restricted bastion is better than an open one but still exposes a host with an open inbound port and needs key management and its own patching.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html

---

### Q16
**Answer:** A

**Why A:** The bastion security group should allow SSH only from a restricted source, such as the corporate public CIDR. The private instances' security groups then allow SSH from the bastion's security group or private IP.

**Why not the others:**
- B: Traffic flows from administrators to the bastion and then to the private instances. The private instances do not connect to the bastion.
- C: This exposes SSH to the whole internet.
- D: The bastion needs inbound SSH from administrators, not all traffic from inside the VPC.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-best-practices.html

---

### Q17
**Answer:** A

**Why A:** Security groups operate at the network interface (instance) level, are stateful, and only have allow rules. NACLs operate at the subnet level, are stateless (return traffic must be explicitly allowed), support allow and deny rules, and are evaluated in rule-number order.

**Why not the others:**
- B: NACLs are stateless.
- C: This reverses the two.
- D: This reverses the scope of each.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html

---

### Q18
**Answer:** D

**Why D:** NACL rules are evaluated from the lowest number up, and the first matching rule decides. Rule 100 matches HTTPS from any source, so the client is allowed before rule 110 is checked. To block the client, its deny rule needs a lower number than the allow rule.

**Why not the others:**
- A: The * rule only applies if no numbered rule matches.
- B: Security groups cannot contain deny rules.
- C: NACLs do not give deny rules priority. They evaluate rules in ascending number order and apply the first match.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/nacl-rules.html

---

### Q19
**Answer:** C

**Why C:** NACLs are stateless. Responses to clients go to the client's ephemeral source port (typically somewhere in 1024-65535 depending on the OS), so the outbound NACL must allow that range. Allowing only outbound 443 blocks the replies.

**Why not the others:**
- A: Inbound ephemeral ports would be needed for responses to connections that the server starts, not for replies to inbound requests.
- B: Security groups are stateful, and by default allow all outbound traffic. Response traffic is allowed automatically.
- D: The default NACL allows all traffic. A deny-all would block everything.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/custom-network-acl.html

---

### Q20
**Answer:** D

**Why D:** The default NACL that comes with a VPC allows all traffic, but a custom NACL you create starts with only the * deny rules. You must add allow rules (including ephemeral port ranges) before associating it.

**Why not the others:**
- A: NACL association has no effect on security groups.
- B: There is no such default.
- C: Any subnet can be associated with one NACL, default or custom.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/custom-network-acl.html

---

### Q21
**Answer:** C

**Why C:** Referencing a security group as the source allows traffic from any network interface that has that security group, whatever its IP. New app servers launched with the group are allowed automatically.

**Why not the others:**
- A: Security groups do not support deny rules.
- B: Being private limits internet reachability but would allow any resource in the VPC or connected networks to connect, which fails the requirement.
- D: Individual IP rules must be updated every time an instance launches or terminates, and NACLs also need ephemeral return rules.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html

---

### Q22
**Answer:** B

**Why B:** NACLs support explicit deny rules at the subnet boundary. Giving the deny a lower number than the allow ensures it is evaluated first.

**Why not the others:**
- A: Flow logs only record traffic. They cannot block it.
- C: Security groups support allow rules only.
- D: This cuts off all internet clients.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html

---

### Q23
**Answer:** A

**Why A:** Traffic cannot transit through VPC B to reach VPC C. Each pair of VPCs that must talk needs its own peering connection and route table entries on both sides. Alternatively, a transit gateway can provide transitive routing at scale.

**Why not the others:**
- B: Route tables do not have an IP forwarding option, and edge-to-edge routing through a peering connection is not supported.
- C: VPC peering works across accounts and Regions.
- D: 10.0.0.0/16 and 10.2.0.0/16 do not overlap.

**Ref:** https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-basics.html

---

### Q24
**Answer:** A

**Why A:** Accepting a peering connection does not create routes. Each VPC's relevant route tables must have a route to the other VPC's CIDR with the pcx- connection as the target.

**Why not the others:**
- B: A peering connection works without a transit gateway.
- C: Peered traffic stays on the AWS network and does not use an IGW.
- D: DNS settings affect name resolution, not IP connectivity.

**Ref:** https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-routing.html

---

### Q25
**Answer:** B

**Why B:** Within the same Region, a security group rule can reference a security group in a peered VPC, including one in another account. This keeps the rule valid as instances scale.

**Why not the others:**
- A: NACLs only accept CIDR ranges, not security groups.
- C: Cross-account security group references are supported over same-Region peering, and a firewall is unnecessary.
- D: This works but allows every resource in VPC A, not only the app servers.

**Ref:** https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-security-groups.html

---

### Q26
**Answer:** B

**Why B:** A transit gateway is a regional hub that supports transitive routing between thousands of attachments (VPCs, VPN, Direct Connect gateway, peering). Sharing it with AWS RAM lets other accounts attach their VPCs, and a single VPN attachment serves all VPCs.

**Why not the others:**
- A: A 40-VPC full mesh needs 780 peering connections plus route updates, and peering cannot carry traffic to on premises through another VPC.
- C: A Direct Connect gateway does not route VPC-to-VPC traffic.
- D: CloudHub connects multiple customer sites to one virtual private gateway. It does not connect VPCs to each other.

**Ref:** https://docs.aws.amazon.com/vpc/latest/tgw/what-is-transit-gateway.html

---

### Q27
**Answer:** D

**Why D:** VPC peering has no hourly or data-processing charge. Within the same AZ, data transfer across a peering connection is free, and cross-AZ traffic is billed at standard inter-AZ rates. For two VPCs this is the cheapest option.

**Why not the others:**
- A: Running VPN appliances and paying for internet data transfer costs more and gives lower performance.
- B: A transit gateway charges per attachment hour and per GB processed, which adds cost for a simple two-VPC case.
- C: PrivateLink exposes one service, not full network connectivity, and adds NLB and endpoint hourly and per-GB charges.

**Ref:** https://docs.aws.amazon.com/vpc/latest/peering/what-is-vpc-peering.html

---

### Q28
**Answer:** D

**Why D:** Gateway endpoints for S3 and DynamoDB add a prefix-list route to the route table and have no hourly or data processing charge. Traffic stays on the AWS network and no longer goes through the NAT gateway.

**Why not the others:**
- A: The traffic would then leave through the internet gateway, and the servers would become exposed.
- B: Transfer Acceleration uses edge locations for long-distance transfers over the internet and costs more.
- C: An interface endpoint keeps traffic private but is billed per hour per AZ and per GB. The gateway endpoint is free.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html

---

### Q29
**Answer:** C

**Why C:** Interface endpoints are ENIs with private IP addresses in your subnets, so they are reachable from on premises over Direct Connect or VPN (and from peered VPCs). This is the documented reason to choose an interface endpoint over a gateway endpoint for S3.

**Why not the others:**
- A: Transfer Acceleration uses public edge endpoints over the internet.
- B: NAT gateways translate outbound traffic from inside the VPC. Traffic from on premises would still exit to the public S3 endpoint, and this is not a supported private path.
- D: Gateway endpoints are a route-table target used only by resources inside the VPC. They cannot be reached from on premises, peered VPCs or a transit gateway.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/privatelink-interface-endpoints.html

---

### Q30
**Answer:** D

**Why D:** A DynamoDB gateway endpoint is free and keeps traffic private. Lambda functions in a VPC use the subnet route tables like any other ENI, and IAM still controls table access.

**Why not the others:**
- A: DAX is a cache, and it still needs to reach DynamoDB. It adds cost and does not provide private connectivity on its own.
- B: This creates an internet path and adds hourly and per-GB NAT charges.
- C: A Lambda function outside the VPC can reach DynamoDB but loses access to private VPC resources, which the design presumably needs. It also does not meet the no-internet-path requirement for traffic to DynamoDB.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-ddb.html

---

### Q31
**Answer:** C

**Why C:** Interface endpoints (AWS PrivateLink) exist for SQS, KMS, CloudWatch Logs and many other services. With private DNS enabled, the default public hostnames resolve to the endpoint's private IPs, so no code change is needed. The VPC attributes enableDnsSupport and enableDnsHostnames must both be true.

**Why not the others:**
- A: You cannot peer with AWS service VPCs. PrivateLink is the supported mechanism.
- B: Code changes are not allowed, and the public IPs would not route privately.
- D: Gateway endpoints exist only for Amazon S3 and DynamoDB.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html

---

### Q32
**Answer:** D

**Why D:** Interface endpoint ENIs have security groups. If they do not allow inbound 443 from the clients, connections time out even though DNS resolves correctly.

**Why not the others:**
- A: Interface endpoints remove the need for NAT for that service.
- B: An endpoint policy restricts IAM actions and would return access-denied errors, not timeouts. The default policy allows full access.
- C: Interface endpoints are ENIs inside the subnet, reached through the local route. No extra route is needed.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/interface-endpoints.html

---

### Q33
**Answer:** C

**Why C:** A bucket policy with a Deny statement and a StringNotEquals condition on aws:SourceVpce blocks any request not routed through that endpoint, even from authorized principals. Take care not to lock out administrators who manage the bucket from outside the VPC.

**Why not the others:**
- A: An endpoint policy limits what can be accessed through the endpoint, but it does not stop access to the bucket from other paths such as the internet.
- B: When traffic comes through a VPC endpoint, aws:SourceIp is not the VPC's private CIDR in the way people expect. AWS documents that aws:SourceIp cannot be used to restrict requests that arrive via VPC endpoints. Use aws:SourceVpce or aws:SourceVpc.
- D: Block Public Access stops public grants. It does not restrict access by network path for authenticated IAM principals.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html

---

### Q34
**Answer:** A

**Why A:** PrivateLink publishes a single service to consumer VPCs through interface endpoints. Traffic is one-way to the service only, there is no routing between the networks, and overlapping CIDRs are not a problem. The provider can require acceptance of connection requests.

**Why not the others:**
- B: Peering does not support overlapping CIDRs and does not scale to hundreds of customers.
- C: Transit gateway routing also needs non-overlapping CIDRs, and it would give customers network-level access to the provider VPC.
- D: This sends traffic over the internet, which fails the private-connectivity requirement.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-share-your-services.html

---

### Q35
**Answer:** C, D

**Why C, D:** Gateway endpoints exist for Amazon S3 and Amazon DynamoDB only. Gateway endpoints exist for Amazon S3 and Amazon DynamoDB only.

**Why not the others:**
- A: Kinesis Data Streams uses an interface endpoint.
- B: Systems Manager uses interface endpoints (ssm, ssmmessages, ec2messages).
- E: SQS is reached privately through an interface endpoint.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html

---

### Q36
**Answer:** A

**Why A:** Interface endpoints are billed per endpoint per AZ per hour. Centralizing them in one hub VPC and reaching them through the transit gateway removes 19 copies of each endpoint. Private hosted zones (or Route 53 Resolver rules) make the default service names resolve to the central endpoint IPs.

**Why not the others:**
- B: Gateway endpoints exist only for S3 and DynamoDB, and they cannot be used across a transit gateway.
- C: NAT gateways send traffic out to public service endpoints and have their own hourly and per-GB costs.
- D: Peering would also work for reaching endpoints, but the cost saving comes from centralizing the endpoints, not from changing the transport. Replacing a working transit gateway with 20 peering connections adds work and does not reduce endpoint cost by itself.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/centralized-access-to-vpc-private-endpoints.html

---

### Q37
**Answer:** C

**Why C:** VPC Flow Logs capture metadata (source and destination IPs and ports, protocol, bytes, action ACCEPT or REJECT) for a VPC, subnet or ENI. Publishing to S3 and querying with Athena is the standard low-overhead pattern.

**Why not the others:**
- A: Traffic Mirroring copies full packets for deep inspection by appliances. It is more complex and costly, and it does not write queryable flow records to S3.
- B: CloudTrail records API calls, not network packets or flows.
- D: This works only for instances, misses other ENIs and adds a lot of operational effort.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html

---

### Q38
**Answer:** C

**Why C:** Inbound ACCEPT plus outbound REJECT for the response points to a stateless control. Because security groups are stateful, the NACL is the culprit: it needs an outbound rule allowing the client's ephemeral ports.

**Why not the others:**
- A: A missing route would not produce a REJECT flow log action. REJECT records come from security group or NACL decisions.
- B: Security groups are stateful. If inbound traffic was accepted, the response is allowed automatically regardless of outbound rules.
- D: If the security group blocked inbound SSH, the inbound record would be REJECT.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-records-examples.html

---

### Q39
**Answer:** A, D, F

**Why A, D, F:** Flow logs can be published to CloudWatch Logs, Amazon S3 or Amazon Data Firehose (Kinesis Data Firehose). Flow logs can be published to CloudWatch Logs, Amazon S3 or Amazon Data Firehose (Kinesis Data Firehose). Flow logs can be published to CloudWatch Logs, Amazon S3 or Amazon Data Firehose (Kinesis Data Firehose).

**Why not the others:**
- B: Flow logs cannot write directly to Kinesis Data Streams.
- C: CloudTrail is an API audit service, not a flow log destination.
- E: OpenSearch can be reached through Firehose or by subscribing from CloudWatch Logs, but it is not a direct destination.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html

---

### Q40
**Answer:** C

**Why C:** To publish to CloudWatch Logs, the flow log service assumes an IAM role. The role must trust the vpc-flow-logs.amazonaws.com service principal and have permission to create log groups and streams and put log events.

**Why not the others:**
- A: Flow log delivery is handled by AWS and does not travel through your VPC.
- B: Flow logs work for any VPC, subnet or ENI.
- D: A flow log on the VPC covers all ENIs in it.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-iam-role.html

---

### Q41
**Answer:** A

**Why A:** Flow logs do not capture some traffic, including traffic to the Amazon DNS server, instance metadata (169.254.169.254) requests, Amazon Time Sync Service requests, DHCP traffic and Windows license activation traffic. Use Route 53 Resolver query logging for DNS queries.

**Why not the others:**
- B: This is captured.
- C: Rejected traffic is captured with action REJECT.
- D: Load balancer ENIs are captured like other ENIs.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-limitations.html

---

### Q42
**Answer:** B

**Why B:** Site-to-Site VPN creates IPsec-encrypted tunnels over the internet and can be set up in minutes to hours. AWS provides two tunnels per connection for redundancy.

**Why not the others:**
- A: PrivateLink exposes services to VPCs. It does not connect a data center by itself.
- C: VPC peering connects VPCs only.
- D: A dedicated connection usually takes weeks or longer to provision and is not encrypted by default.

**Ref:** https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html

---

### Q43
**Answer:** A, E

**Why A, E:** Security groups must allow traffic from the on-premises range. ICMP is not allowed by default, so ping tests fail even when routing is correct. The VPC route tables must know to send on-premises CIDRs to the virtual private gateway. Route propagation adds BGP-learned routes automatically.

**Why not the others:**
- B: NAT is for outbound internet access, not VPN routing.
- C: The source/destination check is enabled by default, and it only matters for instances that forward traffic.
- D: VPN traffic arrives through the virtual private gateway, not the internet gateway.

**Ref:** https://docs.aws.amazon.com/vpn/latest/s2svpn/SetUpVPNConnections.html

---

### Q44
**Answer:** B

**Why B:** VPN CloudHub is a hub-and-spoke model in which the virtual private gateway re-advertises each site's routes to the others, letting branches talk to each other over the VPN connections. Traffic goes over the public internet but is encrypted.

**Why not the others:**
- A: Branch offices are not VPCs and cannot be peered.
- C: Direct Connect is expensive and slow to provision, and it is not needed to connect branches to each other.
- D: Client VPN is for individual users' devices, not site-to-site routing.

**Ref:** https://docs.aws.amazon.com/vpn/latest/s2svpn/VPN_CloudHub.html

---

### Q45
**Answer:** A

**Why A:** Direct Connect provides a dedicated private network connection with consistent performance. Dedicated connections come in 1, 10, 100 and 400 Gbps. Provisioning often takes weeks, which the company accepts.

**Why not the others:**
- B: A standard VPN tunnel is limited to about 1.25 Gbps, and internet paths do not give consistent latency.
- C: DataSync is a transfer service and still depends on the underlying network path. It does not provide private connectivity.
- D: AWS Global Accelerator improves the path, but it still runs over IPsec with per-tunnel limits and does not provide a dedicated private line.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html

---

### Q46
**Answer:** C

**Why C:** A public VIF reaches all AWS public IP addresses (such as S3 and DynamoDB public endpoints) over Direct Connect instead of the internet.

**Why not the others:**
- A: There is no such interface type.
- B: A transit VIF connects to one or more transit gateways through a Direct Connect gateway.
- D: A private VIF connects to a VPC through a virtual private gateway or Direct Connect gateway, using private IPs.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/WorkingWithVirtualInterfaces.html

---

### Q47
**Answer:** C

**Why C:** A Direct Connect gateway is a global resource that connects a VIF to virtual private gateways (or transit gateways) in any commercial Region except China. It does not route traffic between the associated VPCs, which the scenario does not need.

**Why not the others:**
- A: That adds cost and lead time. A single connection can reach VPCs in any Region through a Direct Connect gateway.
- B: Peering is not transitive, so on-premises traffic cannot pass through the us-east-1 VPC to the peers.
- D: A public VIF reaches public AWS endpoints, not private VPC addresses.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-gateways-intro.html

---

### Q48
**Answer:** B

**Why B:** MACsec provides Layer 2 encryption at line rate on supported dedicated connections (10, 100 and 400 Gbps), so it encrypts without the throughput limits of IPsec tunnels.

**Why not the others:**
- A: Direct Connect traffic is not encrypted by default.
- C: This abandons the dedicated link and limits each tunnel to well under 10 Gbps.
- D: The Direct Connect gateway has no TLS feature. TLS is configured in applications.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html

---

### Q49
**Answer:** B

**Why B:** Private IP VPN runs IPsec over Direct Connect with private IP addresses on the transit gateway side. This encrypts traffic end to end without needing public IPs or a public VIF.

**Why not the others:**
- A: PrivateLink does not encrypt network links.
- C: MACsec is supported on certain dedicated connections, not on hosted connections, and it is Layer 2 encryption rather than IPsec.
- D: A public VIF plus VPN encrypts traffic over Direct Connect, but it uses public IP addresses for the VPN endpoints, which fails the requirement.

**Ref:** https://docs.aws.amazon.com/vpn/latest/s2svpn/private-ip-dx.html

---

### Q50
**Answer:** A

**Why A:** The Direct Connect Resiliency Toolkit describes maximum resiliency as two connections at each of two locations, terminating on separate devices, which survives device, connection and location failure.

**Why not the others:**
- B: A VPN backup is low-cost resilience, not maximum resiliency, and it provides lower bandwidth during failover.
- C: This protects against a device or connection failure but not against the loss of the whole location.
- D: This is the "high resiliency" model. It survives a location failure but not an additional device failure at the remaining location.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/resiliency_toolkit.html

---

### Q51
**Answer:** B

**Why B:** A VPN over the internet is the cheapest backup. With BGP, AWS prefers Direct Connect routes over VPN routes for the same prefix, so the VPN carries traffic only when Direct Connect fails.

**Why not the others:**
- A: Snowball is offline data transfer and is no longer available to new customers.
- C: Global Accelerator improves internet routing for application endpoints. It is not a hybrid network link.
- D: This is more resilient but much more expensive than a VPN.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/resiliency_toolkit.html

---

### Q52
**Answer:** D

**Why D:** A transit gateway supports ECMP across VPN tunnels and connections, so traffic is spread over several tunnels to raise aggregate bandwidth. With standard tunnels this means several VPN connections. Since November 2025, large bandwidth tunnels (up to 5 Gbps each, transit gateway or Cloud WAN only) reduce the number of tunnels needed, but the transit gateway is the required termination point either way.

**Why not the others:**
- A: Accelerated VPN is only available with a transit gateway, and it improves the network path rather than raising the per-tunnel bandwidth limit.
- B: Client VPN is for individual users, not site-to-site bandwidth.
- C: A virtual private gateway does not aggregate bandwidth across VPN connections with ECMP, and it does not support large bandwidth tunnels.

**Ref:** https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNTunnels.html

---

### Q53
**Answer:** A

**Why A:** A transit VIF lets one Direct Connect connection reach transit gateways through a Direct Connect gateway. The transit gateways handle VPC-to-VPC routing, and inter-Region transit gateway peering joins the two Regions.

**Why not the others:**
- B: This gives on-premises access, but a Direct Connect gateway does not route traffic between the associated VPCs.
- C: A public VIF does not reach private VPC addresses, and 30 peered VPCs would be a large mesh.
- D: CloudHub connects customer sites to one virtual private gateway and does not provide VPC-to-VPC routing or use Direct Connect.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-transit-gateways.html

---

### Q54
**Answer:** B

**Why B:** Transit gateway route tables control which attachments can reach which. Associating dev and prod attachments with different route tables and propagating only shared-services and on-premises routes into each isolates the environments.

**Why not the others:**
- A: There are no NACLs on a transit gateway itself, although subnet NACLs apply in the VPCs.
- C: VPCs connect to a transit gateway through attachments, not peering.
- D: Transit gateway attachments do not have security groups.

**Ref:** https://docs.aws.amazon.com/vpc/latest/tgw/tgw-route-tables.html

---

### Q55
**Answer:** A

**Why A:** Transit Gateway supports IP multicast domains, which lets you route multicast traffic between attached subnets.

**Why not the others:**
- B: VPC peering does not support multicast.
- C: NLB supports TCP and UDP unicast, not multicast.
- D: A Direct Connect gateway does not provide multicast routing between VPCs.

**Ref:** https://docs.aws.amazon.com/vpc/latest/tgw/tgw-multicast-overview.html

---

### Q56
**Answer:** B

**Why B:** Security group referencing for Transit Gateway lets inbound rules refer to security groups in other VPCs attached to the same transit gateway in the same Region. It must be enabled at both the transit gateway level and the attachment level, and it is not supported for outbound rules.

**Why not the others:**
- A: Route tables hold CIDR routes and attachment targets, not security group IDs.
- C: Since September 2024, transit gateways support security group referencing for VPC attachments in the same Region.
- D: NACLs cannot reference security groups.

**Ref:** https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html

---

### Q57
**Answer:** B

**Why B:** The Direct Connect gateway plus transit gateway pattern needs only one transit VIF. Accounts attach their VPCs to the shared transit gateway and get access to on premises.

**Why not the others:**
- A: The supported sharing model for multi-account connectivity is sharing the transit gateway. Multi-account Direct Connect gateway associations exist, but the requirement to minimize VIFs while reaching many VPCs is best met by the transit gateway pattern.
- C: Peering is not transitive, so on-premises traffic cannot reach the peered VPCs through the central VPC.
- D: Private VIFs are limited per connection, and managing one per VPC does not scale.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/aws-vpc-connectivity-options/aws-direct-connect-aws-transit-gateway.html

---

### Q58
**Answer:** B

**Why B:** Traffic Mirroring copies inbound and outbound traffic from Nitro-based ENIs to a target ENI, NLB or Gateway Load Balancer endpoint, with optional filters for the traffic of interest. No agents are needed.

**Why not the others:**
- A: Alert logs record rule matches. They do not mirror full packet streams to a custom appliance.
- C: Flow logs capture flow metadata, not packet contents.
- D: GuardDuty analyzes logs (such as flow logs and DNS logs) for threats. It does not deliver raw packets to your appliances.

**Ref:** https://docs.aws.amazon.com/vpc/latest/mirroring/what-is-traffic-mirroring.html

---

### Q59
**Answer:** B

**Why B:** An egress-only internet gateway is stateful for IPv6. It allows outbound IPv6 connections and their responses while blocking connections started from the internet.

**Why not the others:**
- A: An internet gateway allows inbound IPv6 connections as well, unless blocked by other controls.
- C: NACLs are stateless. Denying all inbound IPv6 would also block the responses to outbound connections.
- D: A NAT gateway translates IPv4. IPv6 addresses are globally unique and need no NAT for outbound access (NAT64 is a separate, special case).

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/egress-only-internet-gateway.html

---

### Q60
**Answer:** B

**Why B:** In dual-stack subnets, instances get both an IPv4 and an IPv6 address. If the subnet's IPv4 range is exhausted, launches fail regardless of IPv6 space. The fix is more IPv4 space, for example a new subnet from a new IPv4 CIDR.

**Why not the others:**
- A: IPv6 is not the problem, and disabling it would not add IPv4 capacity.
- C: Elastic IPs are public IPv4 addresses and do not give the subnet more private IPv4 addresses.
- D: The error concerns subnet address availability, not the number of VPC CIDR blocks.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-migrate-ipv6.html

---

### Q61
**Answer:** A

**Why A:** Amazon-provided IPv6 CIDRs are public. You can run dual-stack or IPv6-only subnets, but the VPC itself always has a primary IPv4 CIDR block, which cannot be removed.

**Why not the others:**
- B: Security groups and NACLs support IPv6 rules, which are separate from IPv4 rules.
- C: Amazon-provided IPv6 addresses are globally unique (public). They reach the internet directly through an internet gateway when routing allows.
- D: Amazon-provided IPv6 VPC blocks are /56 (BYOIP or IPAM can allow other sizes), and subnets are typically /64.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-ip-addressing.html

---

### Q62
**Answer:** D

**Why D:** Within a Region, traffic that uses public or Elastic IP addresses is charged at a higher rate than traffic over private IPs. Using private IPs keeps the traffic on the private path at the standard inter-AZ rate. Placing chatty instances in the same AZ makes the private traffic free, at the cost of availability.

**Why not the others:**
- A: This adds NAT hourly and per-GB processing charges.
- B: There is no charge for the IGW itself, but it does not change the public-IP rate, and it routes the traffic needlessly through public addressing.
- C: Inter-Region data transfer costs more than intra-Region transfer.

**Ref:** https://aws.amazon.com/ec2/pricing/on-demand/#Data_Transfer

---

### Q63
**Answer:** A, E

**Why A, E:** AWS does not charge for inbound data transfer from the internet for most services. Data transferred between EC2 instances in the same AZ over private IPv4 addresses is free.

**Why not the others:**
- B: Cross-AZ traffic is charged per GB in each direction.
- C: Data transfer out to the internet is charged per GB.
- D: Inter-Region transfer is charged per GB.

**Ref:** https://aws.amazon.com/ec2/pricing/on-demand/#Data_Transfer

---

### Q64
**Answer:** D

**Why D:** Data transfer from S3 (or other AWS origins) to CloudFront is free, CloudFront's data transfer out rates are generally lower than direct transfer out, and repeated downloads are served from edge caches near users.

**Why not the others:**
- A: Global Accelerator improves performance over the AWS backbone but does not cache content and adds a data transfer premium.
- B: Transfer Acceleration mainly speeds up long-distance transfers and adds a per-GB charge on top of data transfer out.
- C: More bandwidth does not reduce per-GB data transfer out charges.

**Ref:** https://aws.amazon.com/cloudfront/pricing/

---

### Q65
**Answer:** D

**Why D:** Gateway endpoints have no hourly or per-GB charge. The more specific S3 prefix-list route takes precedence over the 0.0.0.0/0 route to the NAT gateway, so S3 traffic bypasses NAT processing automatically, with no code change. The NAT gateway still serves internet-bound traffic.

**Why not the others:**
- A: Interface endpoints charge per GB processed, which is cheaper than NAT for S3 but not free, and removing the NAT gateway breaks access to the SaaS API.
- B: More NAT gateways add hourly cost. They help availability and cross-AZ charges, but the S3 traffic would still incur NAT processing charges.
- C: Transfer Acceleration adds a per-GB fee and does not avoid NAT processing for traffic from the VPC.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html

---

### Q66
**Answer:** D, E

**Why D, E:** Instances in private subnets do not need public IPv4 addresses. A NAT gateway's addresses are shared by many instances, reducing the number of billed public IPs. AWS charges per hour for every public IPv4 address, in use or idle. Releasing unused Elastic IPs removes their charge.

**Why not the others:**
- A: Elastic IPs are also public IPv4 addresses and are charged the same.
- B: Flow logs add their own cost and do not remove public IPs.
- C: Global Accelerator has its own fees, and the instances would still have their own addresses unless re-architected.

**Ref:** https://aws.amazon.com/vpc/pricing/

---

### Q67
**Answer:** D

**Why D:** Transit Gateway pricing has an hourly charge per attachment and a data processing charge per GB sent to the transit gateway. That is why peering can be cheaper for a few high-traffic VPC pairs.

**Why not the others:**
- A: Interface endpoints charge per hour per AZ plus per GB processed.
- B: There is no hourly charge for VPC peering. You pay for data transfer only.
- C: Gateway endpoints for S3 and DynamoDB are free.

**Ref:** https://aws.amazon.com/transit-gateway/pricing/

---

### Q68
**Answer:** C

**Why C:** Network Firewall is a managed stateful firewall that covers Layer 3 to Layer 7. It supports domain list filtering for HTTP and TLS (SNI), Suricata-compatible intrusion prevention rules, and logging to S3, CloudWatch Logs or Data Firehose.

**Why not the others:**
- A: Security groups only accept IP ranges, prefix lists or security group references. They cannot filter on domain names.
- B: AWS WAF cannot be attached to an internet gateway. It protects CloudFront, ALB, API Gateway, AppSync, Cognito user pools, App Runner and Verified Access.
- D: NACLs are stateless IP and port filters with no domain or IPS features, and they have a small rule limit.

**Ref:** https://docs.aws.amazon.com/network-firewall/latest/developerguide/what-is-aws-network-firewall.html

---

### Q69
**Answer:** C

**Why C:** AWS Firewall Manager centrally creates and enforces Network Firewall (and WAF, Shield Advanced, security group and DNS Firewall) policies across accounts in an organization, including new accounts and VPCs that come into scope.

**Why not the others:**
- A: SCPs restrict API permissions and cannot create firewalls.
- B: Config can detect non-compliance but does not deploy firewalls.
- D: This depends on manual action per account and does not enforce the policy on new VPCs automatically.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/network-firewall-policies.html

---

### Q70
**Answer:** B

**Why B:** AWS Network Firewall is a managed, stateful network firewall. AWS scales and patches it. Transit gateway route tables steer inter-VPC traffic through the firewall before it reaches the destination VPC. The long-standing design places the firewall endpoints in a dedicated inspection VPC and turns on appliance mode for that attachment. Since mid-2025, Network Firewall can also attach natively to the transit gateway, so no inspection VPC is needed. Either way, the answer is Network Firewall in the transit gateway path.

**Why not the others:**
- A: Security group referencing lets rules refer to security groups in other VPCs. It does not inspect traffic.
- C: AWS WAF cannot be associated with a transit gateway.
- D: Flow logs record traffic and cannot drop it.

**Ref:** https://docs.aws.amazon.com/network-firewall/latest/developerguide/architectures.html

---

### Q71
**Answer:** D

**Why D:** An SCP at the root applies to every member account, including new ones, and even account administrators cannot override it. A Deny with an aws:PrincipalArn condition blocks internet gateway creation and attachment for everyone except the network team's role. This has worked the same way for years.

**Why not the others:**
- A: A script is reactive, leaves gaps between runs and does not stop anyone from attaching an internet gateway.
- B: VPC Block Public Access (November 2024) blocks traffic through internet gateways. It does not control which principals can create or attach them, and it cannot make an exception for one IAM role.
- C: A deny-all network ACL breaks all traffic and does not stop internet gateways being created or attached.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples.html

---

### Q72
**Answer:** B

**Why B:** Each Region's default VPC has a /16 CIDR (172.31.0.0/16), a default /20 subnet in each AZ, an internet gateway, a main route table with a route to it, and auto-assign public IPv4 turned on for default subnets.

**Why not the others:**
- A: The default security group allows inbound traffic only from members of the same group. The developer's group must allow SSH.
- C: The default VPC does have a default NACL, which allows all traffic.
- D: Default subnets assign regular auto-assigned public IPs, not Elastic IPs.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/default-vpc.html

---

### Q73
**Answer:** A

**Why A:** An interface endpoint can be reached from a peered VPC. You create the endpoint in the provider's Region and reach it over inter-Region VPC peering (or a transit gateway peering), which keeps traffic on the AWS backbone. This design has always worked. Since November 2024, PrivateLink also supports cross-Region interface endpoints, but only when the provider enables the consumer's Region on the endpoint service. This partner has not done that.

**Why not the others:**
- B: Before November 2024, interface endpoints could connect only to services in the same Region. Since then, a cross-Region connection needs the provider to enable it, which this partner will not do.
- C: Gateway endpoints exist only for Amazon S3 and DynamoDB, and only in the same Region.
- D: SiteLink connects on-premises sites through Direct Connect locations. It is unrelated to interface endpoints.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-access-aws-services.html

---

### Q74
**Answer:** C

**Why C:** VPC sharing lets the owner account share subnets with other accounts in the organization. Participants launch and manage their own resources in the shared subnets, while the owner manages the VPC, route tables, gateways and NACLs.

**Why not the others:**
- A: Peering connects separate VPCs. The teams would not be launching into the central VPC's subnets.
- B: PrivateLink shares services through endpoints, not subnets.
- D: The resources would then belong to the central account, not the teams.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-sharing.html

---

### Q75
**Answer:** B, E

**Why B, E:** An outbound endpoint with a forwarding rule sends queries for the on-premises domain from the VPC to the on-premises DNS servers. An inbound Resolver endpoint provides IP addresses in the VPC that on-premises DNS servers can forward queries to, so that they can resolve private hosted zones.

**Why not the others:**
- A: This assigns public DNS names to instances with public IPs. It does not provide hybrid resolution.
- C: The Amazon-provided DNS server at base plus two only answers queries from inside the VPC. On-premises clients need an inbound endpoint.
- D: Exposing internal names publicly is not required and weakens security.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html

---

### Q76
**Answer:** B

**Why B:** VPC routing uses longest prefix match. For example, a route for 10.1.0.0/16 to a peering connection takes precedence over 0.0.0.0/0 to a NAT gateway for traffic to 10.1.5.10.

**Why not the others:**
- A: The local route for the VPC CIDR cannot be deleted. Use NACLs and security groups to isolate subnets, or replace the local route's target with a middlebox appliance.
- C: Subnets without an explicit association use the main route table.
- D: A subnet is associated with exactly one route table at a time. A route table can be associated with many subnets.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/route-tables-priority.html

---

### Q77
**Answer:** C

**Why C:** With VPC ingress routing, you associate a route table with the internet gateway (an edge association) and point traffic for a subnet to an appliance or Gateway Load Balancer endpoint. The appliances inspect inbound traffic transparently before it reaches the web servers.

**Why not the others:**
- A: The web subnet route table controls outbound traffic from that subnet, not inbound traffic from the IGW.
- B: Internet gateways do not support security groups.
- D: Peering is not transitive and cannot be used as an inline inspection hop for internet traffic.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/gateway-route-tables.html

---

### Q78
**Answer:** A

**Why A:** A /20 spans 16 values of the third octet. Starting at 16, it covers 10.0.16.0 through 10.0.31.255. The /21 at 10.0.24.0 covers 10.0.24.0 to 10.0.31.255, which is inside the /20, so AWS would reject creating both subnets.

**Why not the others:**
- B: 10.0.23.255 is the end of a /21 starting at 10.0.16.0, not a /20.
- C: Prefix length does not prevent overlap. A smaller block can sit entirely inside a larger one.
- D: The whole /21 lies within the /20, not just a few addresses.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html

---

### Q79
**Answer:** B

**Why B:** Four equal subnets from a /22 are /24s of 256 addresses each. Subtracting the 5 addresses AWS reserves in every subnet leaves 251 usable.

**Why not the others:**
- A: 10.50.0.0/22 has 1,024 addresses. Divided into four, each subnet is a /24 with 256 addresses, but AWS reserves 5 in each.
- C: That would be a single /22 subnet (1,024 minus 5), not one of four.
- D: That is the usable count for a /25 (128 minus 5), which would give eight subnets, not four.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html

---

### Q80
**Answer:** B, E

**Why B, E:** The request leaves the instance to port 443 on the remote server, so the outbound NACL must allow it. The responses return to the instance's ephemeral source port. Because NACLs are stateless, an inbound rule for the ephemeral range is needed.

**Why not the others:**
- A: Nobody connects inbound to port 443 on the app server in this flow.
- C: NAT gateways track connections, but the subnet NACL is still evaluated in both directions.
- D: Outbound ephemeral ports would be needed for responses to inbound connections, not for this outbound flow.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/custom-network-acl.html

---

### Q81
**Answer:** D

**Why D:** The ALB nodes live in the public subnets. Their connections to targets on port 8080 leave the public subnet, so its stateless NACL must allow outbound 8080 (with return traffic already allowed inbound on ephemeral ports).

**Why not the others:**
- A: Targets in private subnets behind a public ALB is the standard pattern.
- B: Targets receive traffic from the ALB on 8080, not 443 from the internet.
- C: Security groups are stateful, and the default outbound rule allows all traffic anyway.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/nacl-examples.html

---

### Q82
**Answer:** A, D, F

**Why A, D, F:** Internet-facing load balancers need public subnets, and spreading them across AZs gives availability. Keeping app and data tiers private limits exposure. They can use NAT or VPC endpoints for outbound needs. Chaining security groups enforces least-privilege flows between tiers that keep working as instances scale.

**Why not the others:**
- B: Sharing one group allows unnecessary traffic between tiers.
- C: This removes isolation and availability.
- E: Databases should not be publicly reachable. Use Session Manager, a bastion or VPN for admin access.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-best-practices.html

---

### Q83
**Answer:** D

**Why D:** Sending traffic to a NAT gateway in another AZ incurs inter-AZ data transfer charges on top of NAT processing. A NAT gateway per AZ, or a regional NAT gateway that has presence in each AZ, avoids that.

**Why not the others:**
- A: Cross-AZ data transfer is charged.
- B: NAT gateway charges are per hour and per GB processed, not per source subnet.
- C: All of this traffic stays within one Region.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-pricing.html

---

### Q84
**Answer:** A

**Why A:** A private NAT gateway translates the source addresses of outbound traffic to its own private IP address in a routable subnet. That is the standard way to connect overlapping CIDRs to on-premises networks or other VPCs through a transit gateway. Private NAT gateways have been available since 2021 and are zonal.

**Why not the others:**
- B: VPC peering connects two VPCs. It cannot connect a VPC to an on-premises network.
- C: Regional NAT gateways (November 2025) support public connectivity only. Private NAT still needs a zonal NAT gateway.
- D: An egress-only internet gateway carries outbound IPv6 traffic to the internet. It does not translate addresses or reach on-premises networks.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-scenarios.html

---

### Q85
**Answer:** D

**Why D:** Direct Connect is a private connection, but it does not encrypt traffic by default. Running an IPsec Site-to-Site VPN over the Direct Connect connection encrypts the traffic and keeps Direct Connect's consistent network path. MACsec on supported dedicated connections is another option. Both have been available for years.

**Why not the others:**
- A: Macie discovers sensitive data in S3. It does not inspect or encrypt network traffic.
- B: Block Public Access controls internet gateway traffic. It does not encrypt anything.
- C: VPC Encryption Controls (November 2025) monitors and enforces encryption for traffic within and between VPCs. It does not add encryption to a Direct Connect link.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/aws-vpc-connectivity-options/aws-direct-connect-site-to-site-vpn.html

---

### Q86
**Answer:** B

**Why B:** Data transfer out over Direct Connect is billed at lower per-GB rates than data transfer out to the internet, and the dedicated connection gives consistent performance. At 200 TB per month, the savings outweigh the port-hour charges.

**Why not the others:**
- A: Transfer Acceleration speeds up transfers to and from S3 over the internet but adds a per-GB fee.
- C: CloudFront is for distributing content to many viewers, not bulk replication to one site.
- D: VPN traffic still flows over the internet and is billed at internet data transfer out rates, plus VPN connection hours.

**Ref:** https://aws.amazon.com/directconnect/pricing/

---

### Q87
**Answer:** B

**Why B:** Hosted connections are provisioned by partners at speeds from 50 Mbps up to 25 Gbps, letting the company buy closer to the bandwidth it needs.

**Why not the others:**
- A: A virtual interface runs on a connection. It is not a connection type.
- C: VPN tunnels are not sold by bandwidth, and this still needs an underlying Direct Connect connection.
- D: Dedicated connections come in 1, 10, 100 and 400 Gbps, so this pays for unused capacity, and provisioning can take longer.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/hosted_connection.html

---

### Q88
**Answer:** C

**Why C:** A public zonal NAT gateway must be in a public subnet, and that subnet's route table must send 0.0.0.0/0 to an internet gateway. Otherwise translated traffic has nowhere to go.

**Why not the others:**
- A: NAT gateways do not have security groups.
- B: That is the correct route for a private subnet.
- D: Private instances behind NAT do not need public IPs.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-troubleshooting.html

---

### Q89
**Answer:** D

**Why D:** A VPN can be set up quickly, is IPsec-encrypted by default and has low fixed costs. Direct Connect takes longer to provision, is not encrypted by default and costs more in port hours.

**Why not the others:**
- A: Consistent latency and very high bandwidth point to Direct Connect.
- B: VPN traffic runs over the internet (encrypted). Direct Connect is the private-path option.
- C: Direct Connect has lower data transfer out rates.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/aws-vpc-connectivity-options/network-to-amazon-vpc-connectivity-options.html

---

### Q90
**Answer:** A

**Why A:** Client VPN is a managed, OpenVPN-based remote-access VPN that associates with VPC subnets and supports Active Directory, SAML-based federation and mutual certificate authentication.

**Why not the others:**
- B: Site-to-Site VPN connects networks, not individual devices.
- C: Direct Connect connects a data center or colocation facility, not individual laptops.
- D: CloudHub connects multiple customer sites through a virtual private gateway.

**Ref:** https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/what-is.html

---

### Q91
**Answer:** B

**Why B:** The transit gateway provides transitive connectivity for low-volume flows and the shared VPN. Peering has no data processing charge, so routing the high-volume pair over peering (more specific routes win) removes most of the transit gateway processing cost.

**Why not the others:**
- A: This works but needs a full mesh and four VPN connections, which is harder to operate and pays for more VPN hours.
- C: This is simple, but 300 TB per month through the transit gateway incurs a large data processing charge.
- D: PrivateLink exposes specific services, adds per-GB endpoint charges and is not designed for general network connectivity.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/vpc-peering.html

---

### Q92
**Answer:** D

**Why D:** An endpoint policy is a resource policy on the endpoint that controls which principals, actions and resources can be accessed through it. Limiting it to one bucket prevents instances from using the endpoint to reach other buckets.

**Why not the others:**
- A: A policy on the allowed bucket cannot stop access to other buckets.
- B: Gateway endpoints do not have security groups.
- C: NACLs filter by IP and port, not DNS names, and S3 IPs are shared across buckets.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html

---

### Q93
**Answer:** C

**Why C:** Gateway endpoints for S3 work only for requests to buckets in the same Region. Cross-Region access needs another path, such as a NAT gateway or a cross-Region interface endpoint.

**Why not the others:**
- A: A public VIF is one way to reach public endpoints from on premises, but it is not a requirement for EC2.
- B: A bucket policy denial would return an access-denied error, not a timeout.
- D: Gateway endpoints support both S3 and DynamoDB.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html

---

### Q94
**Answer:** D, E

**Why D, E:** Peering requires non-overlapping CIDRs. VPC peering supports intra-Region and inter-Region connections, within or across accounts. Inter-Region peering traffic is encrypted and stays on the AWS backbone.

**Why not the others:**
- A: Edge-to-edge routing is not supported. A VPC cannot use a peer's internet gateway, NAT gateway or VPN connection.
- B: There is no hourly charge, only data transfer.
- C: Peering is never transitive.

**Ref:** https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-basics.html

---

### Q95
**Answer:** C

**Why C:** Cloud WAN builds and manages a global network from a central core network policy that defines segments, attachments and routing across Regions and on-premises sites. It uses the same building blocks as transit gateways.

**Why not the others:**
- A: Peering does not offer central segmentation policies or global management.
- B: SiteLink connects on-premises sites to each other through Direct Connect locations. It does not manage VPC segmentation.
- D: Transit gateways are regional. VPCs in other Regions cannot attach to it directly.

**Ref:** https://docs.aws.amazon.com/network-manager/latest/cloudwan/what-is-cloudwan.html

---

### Q96
**Answer:** D

**Why D:** Logs Insights runs interactive queries directly against flow logs in CloudWatch Logs, so you can find top talkers or REJECT records with no extra infrastructure.

**Why not the others:**
- A: CloudTrail Lake queries CloudTrail events, not flow logs.
- B: Athena queries data in S3 (and other sources through connectors). The usual flow log pattern is to publish to S3 for Athena.
- C: Inspector scans for software vulnerabilities and network reachability. It does not query flow logs.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AnalyzingLogData.html

---

### Q97
**Answer:** D

**Why D:** WAF IP sets hold thousands of addresses (10,000 per IP set) and can be updated through the API. The web ACL blocks matching requests at the ALB before they reach the instances.

**Why not the others:**
- A: NACLs default to 20 rules per direction (up to 40), far too few for 5,000 entries.
- B: Network Firewall can filter IP lists, but the ALB-specific WAF integration is simpler for application traffic. Inserting a firewall in front of the ALB needs routing changes.
- C: Security groups have no deny rules.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/waf-ip-set-managing.html

---

### Q98
**Answer:** A, B

**Why A, B:** ECR image layers are downloaded from S3. An S3 gateway endpoint carries that traffic for free instead of through NAT. Interface endpoint processing is cheaper per GB than NAT processing, and these endpoints keep ECR API calls and log delivery private.

**Why not the others:**
- C: More NAT gateways add hourly charges and do not reduce per-GB processing.
- D: Flow logs can help analysis but do not reduce cost by themselves.
- E: This makes the subnets public, which fails the requirement.

**Ref:** https://docs.aws.amazon.com/AmazonECR/latest/userguide/vpc-endpoints.html

---

### Q99
**Answer:** C, D

**Why C, D:** ECMP lets the transit gateway spread traffic across all active tunnels, so the aggregate bandwidth exceeds that of a single tunnel. With standard tunnels (about 1.25 Gbps each) that means several connections (for example, four connections with eight tunnels give about 10 Gbps). Since November 2025, large bandwidth tunnels (up to 5 Gbps each, transit gateway or Cloud WAN only) let two connections do the same job. Either way, multiple tunnels on a transit gateway are required.

**Why not the others:**
- A: Client VPN is for remote users, not site-to-site backup.
- B: Two standard tunnels give at most about 2.5 Gbps, far short of 8 Gbps.
- E: A virtual private gateway does not support large bandwidth tunnels or ECMP aggregation across VPN connections.

**Ref:** https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNTunnels.html

---

### Q100
**Answer:** C

**Why C:** An inbound REJECT means the request itself was blocked. Because the NACL allows inbound 443, the security group is the most likely control rejecting it. No outbound response exists because the request never got through.

**Why not the others:**
- A: An OS firewall drop happens after the security group. Flow logs would show the inbound traffic as ACCEPT.
- B: Routing problems do not produce REJECT records, which come from security group or NACL decisions.
- D: An outbound NACL problem would show inbound ACCEPT and outbound REJECT.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-records-examples.html

---

### Q101
**Answer:** A, D

**Why A, D:** Global Accelerator gives static anycast IPs and backbone routing for non-cacheable TCP and UDP traffic. You pay a fixed hourly fee plus a data transfer premium. CloudFront optimizes dynamic content delivery as well as caching, and data transfer from AWS origins to CloudFront edge locations is not charged.

**Why not the others:**
- B: NAT gateways handle outbound connections from private resources and add processing charges.
- C: Responses to internet users are still data transfer out.
- E: Users are on the internet, not in VPCs.

**Ref:** https://aws.amazon.com/global-accelerator/pricing/

---

### Q102
**Answer:** C, D

**Why C, D:** The ssm endpoint is the Systems Manager service endpoint that the agent registers with and calls. The ssmmessages endpoint carries the Session Manager data channel. Since SSM Agent 3.3.40.0 it also replaces ec2messages for agent messaging when available.

**Why not the others:**
- A: STS endpoints are needed by some other workloads, but Session Manager does not require one.
- B: AWS Config is not involved in Session Manager connectivity.
- E: The ec2 endpoint is only needed for specific features such as VSS-enabled snapshots.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/setup-create-vpc.html

---
