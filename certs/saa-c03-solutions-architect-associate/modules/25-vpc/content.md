# Amazon VPC and Hybrid Networking

SAA-C03 · Module 25 · facts checked against AWS docs and What's New, December 2026

## Exam relevance

- **Task 1.2 Design secure workloads and applications**: VPC design with security groups, route
  tables, network ACLs and NAT gateways; public/private subnet segmentation; securing connections to
  and from AWS (Site-to-Site VPN, Direct Connect, MACsec); private service access (VPC endpoints,
  PrivateLink); traffic visibility (Flow Logs, Traffic Mirroring); AWS Network Firewall.
- **Task 3.4 Determine high-performing and/or scalable network architectures**: subnet tiers, IP
  addressing and CIDR planning, routing, hybrid connectivity options (VPN, Direct Connect, PrivateLink),
  topologies that scale (Transit Gateway, Direct Connect gateway, Cloud WAN).
- **Task 4.4 Design cost-optimized network architectures**: NAT gateway vs NAT instance, one NAT per AZ
  vs shared, gateway endpoints instead of NAT, peering vs Transit Gateway, Direct Connect vs VPN vs
  internet, AZ-to-AZ and Region-to-Region data transfer, public IPv4 charges.

VPC is one of the most heavily tested areas. Expect:

- CIDR and subnet maths ("smallest subnet for N hosts", AWS's 5 reserved addresses).
- Troubleshooting: "instance can't reach the internet", "inbound ACCEPT, outbound REJECT in flow
  logs", "peered VPCs can't talk".
- Security group vs NACL (stateful vs stateless, allow-only vs allow/deny, ephemeral ports).
- Endpoint choice: gateway (S3, DynamoDB, free) vs interface (everything else, from on-prem too).
- Hybrid: VPN vs Direct Connect, DX resiliency models, DX gateway vs Transit Gateway, VPN as DX backup.
- Network cost questions in nearly every exam.

## Core concepts

### CIDR basics (IPv4)

- A CIDR block is a base IP plus a prefix length: `10.0.0.0/16`. Number of addresses = 2^(32 − prefix).

| Prefix | Addresses | Usable in an AWS subnet (−5) |
|---|---|---|
| /16 | 65,536 | 65,531 |
| /20 | 4,096 | 4,091 |
| /22 | 1,024 | 1,019 |
| /24 | 256 | 251 |
| /25 | 128 | 123 |
| /26 | 64 | 59 |
| /27 | 32 | 27 |
| /28 | 16 | 11 |

- Quick maths: each step of one in the prefix halves or doubles the block. A /24 octet boundary
  covers 256 addresses; a /20 spans 16 values of the third octet (10.0.16.0 to 10.0.31.255); a /18
  spans 64 values (0, 64, 128, 192).
- Private (RFC 1918) ranges: `10.0.0.0/8`, `172.16.0.0/12` (default VPCs use 172.31.0.0/16),
  `192.168.0.0/16`. Everything else is public.

### VPC and subnets

- A **VPC** is a Regional, logically isolated network. Default quota: 5 VPCs per Region (soft).
- **IPv4 CIDR size**: each block is between /16 and /28. Default 5 IPv4 CIDR blocks per VPC,
  adjustable up to 50. You can add **secondary CIDRs** later; you cannot resize an existing block or
  subnet. Blocks must not overlap with other blocks or with anything you will peer or route to.
- A **subnet** lives in one AZ. AWS reserves **5 addresses** per subnet: network address (.0), VPC
  router (.1), Amazon DNS (.2), future use (.3), broadcast (last). So a "29 hosts" requirement needs a
  /26, not a /27.
- **Public subnet** = its route table has `0.0.0.0/0 → igw-…`. Instances also need a public IPv4
  (auto-assigned or Elastic IP). **Private subnet** = no route to an IGW.
- **Default VPC**: one per Region, 172.31.0.0/16, a /20 default subnet per AZ, IGW attached, main route
  table routes to it, auto-assign public IPv4 on. Instances are public by default.
- **VPC sharing (AWS RAM)**: owner shares subnets with other accounts in the organization;
  participants launch their own resources into them; owner controls routing, gateways and NACLs.

### Route tables

- Each subnet is associated with exactly one route table (main route table if not explicit).
- The **local route** for the VPC CIDR cannot be deleted.
- **Longest prefix match** wins: an S3 prefix-list route to a gateway endpoint beats `0.0.0.0/0` to a
  NAT gateway; a `/24` peering route beats a `/16` transit gateway route.
- **Route propagation** adds BGP routes learned by a virtual private gateway into subnet route tables.
- **Ingress routing (gateway route table)**: associate a route table with the IGW or VGW to send inbound
  traffic through an appliance or Gateway Load Balancer endpoint before it reaches the subnet.

### Internet gateway, bastion hosts

- **Internet gateway (IGW)**: horizontally scaled, redundant, one per VPC; performs 1:1 NAT for
  instances with public IPv4 addresses. No bandwidth limit to manage, no cost of its own.
- **Bastion host**: an EC2 instance in a public subnet used to SSH into private instances. Its
  security group should allow port 22 only from a restricted range (corporate public CIDR).
  Modern alternatives with no inbound ports: **Systems Manager Session Manager** (IAM-controlled,
  logged; private instances need interface endpoints `ssm` and `ssmmessages` or a NAT path) and
  **EC2 Instance Connect Endpoint**.

### NAT instance (legacy, still tested)

- An EC2 instance in a public subnet with an Elastic IP that forwards traffic for private subnets.
- Must **disable the source/destination check**.
- You manage everything: AMI, patching, scaling, failover scripts, security groups. Bandwidth depends
  on instance type. Can double as a bastion and supports port forwarding.
- The Amazon Linux NAT AMI reached end of support in 2023; you build your own on a current OS.

### NAT gateway

- AWS-managed, IPv4 outbound-only for private resources. **No security groups** (use NACLs and
  instance security groups). Cannot be used as a bastion.
- **5 Gbps, scales automatically up to 100 Gbps**.
- **Zonal NAT gateway** (the classic type): lives in a public subnet in one AZ with an Elastic IP;
  redundant only within that AZ. For HA, one NAT gateway per AZ and per-AZ route tables. This also
  avoids cross-AZ data charges.
- Each IP address supports **55,000 simultaneous connections to a unique destination** (IP, port,
  protocol). Port exhaustion shows as `ErrorPortAllocation`; fix by adding secondary IPs (up to 8 per
  zonal NAT gateway; 2 Elastic IPs by default, quota adjustable).
- **Private NAT gateway** (zonal, private availability mode): translates to a private IP for traffic
  to other VPCs or on premises, e.g. overlapping CIDRs through a transit gateway.
- **Regional NAT gateway** (November 2025): created with `--availability-mode regional`. One NAT
  gateway ID for the whole VPC that **automatically expands to every AZ where you have ENIs** (can take
  up to 60 minutes; traffic is processed cross-zone until then) and contracts when an AZ has no
  workloads.
  - No public subnet needed; it has its own route table with a pre-configured route to the IGW.
  - Up to 32 IP addresses per AZ (vs 8 for zonal).
  - Automatic mode (AWS manages IPs and AZ expansion) or manual mode (you manage per-AZ IPs).
  - **Does not support private NAT**; keep zonal NAT gateways for that.
- Pricing: hourly charge plus per-GB processed (regional and zonal alike), plus normal data transfer.

### Security groups vs network ACLs

| | Security group | Network ACL |
|---|---|---|
| Level | Network interface (instance) | Subnet |
| Rules | Allow only | Allow and deny |
| State | **Stateful**: return traffic allowed automatically | **Stateless**: return traffic must be allowed explicitly |
| Evaluation | All rules evaluated together | In rule-number order, lowest first, first match wins |
| Default | New SG: no inbound, all outbound | Default NACL: allow all. **New custom NACL: deny all** |
| Sources | CIDR, prefix list, another security group | CIDR only |
| Limits | 60 inbound + 60 outbound rules (default) | 20 rules per direction (up to 40) |

- **Ephemeral ports**: a client picks a random high port for the return path. Linux uses roughly
  32768-60999, Windows 49152-65535, NAT gateways and ELB 1024-65535. A NACL rule for 1024-65535
  covers them all.
  - Inbound web server: NACL inbound 443, **outbound 1024-65535**.
  - Outbound call from a private instance: NACL outbound 443, **inbound 1024-65535**.
  - Remember the NACL of *each* subnet the flow crosses (e.g. ALB subnet outbound to targets on 8080).
- **Security group referencing**: same VPC; across same-Region peering (even cross-account); and,
  since September 2024, across **Transit Gateway** VPC attachments in the same Region (enable on the
  TGW and the attachment; inbound rules only).
- Blocking a specific IP: NACL deny rule with a lower rule number than the allow, or AWS WAF IP set
  for large lists at the ALB/CloudFront layer (see Module 27).

### VPC peering

- Private connection between two VPCs: same or different account, same or different Region
  (inter-Region traffic encrypted on the AWS backbone).
- **No overlapping CIDRs**. **Not transitive**. **No edge-to-edge routing**: you cannot use a peer's
  IGW, NAT gateway, VPN or Direct Connect.
- After accepting, **update route tables on both sides**.
- No hourly cost; you pay standard data transfer (free within the same AZ, inter-AZ rate otherwise).

### VPC endpoints and AWS PrivateLink

| | Gateway endpoint | Interface endpoint (PrivateLink) |
|---|---|---|
| Services | **S3 and DynamoDB only** | Most AWS services (S3 and DynamoDB too), partner/SaaS and your own services |
| How | Route-table target (prefix list) | ENI with private IPs in your subnets |
| Security | Endpoint policy | Endpoint policy **and security groups** |
| Cost | **Free** | Per hour per AZ + per GB |
| Reachable from on prem / peered VPC / TGW | **No** | **Yes** |
| Region | Same Region only | Same Region, or cross-Region (since Nov 2024 for endpoint services, Nov 2025 for some AWS services) |
| DNS | Public service names, routed privately | Private DNS makes default names resolve to the endpoint (needs `enableDnsSupport` and `enableDnsHostnames`) |

- **S3 gateway vs interface**: gateway for VPC-internal access (free); interface when on-premises,
  peered or cross-Region clients need it.
- **DynamoDB** has had interface endpoints since March 2024, but the gateway endpoint remains the
  free choice inside a VPC.
- **Lambda in a VPC** uses the subnet route tables: reach DynamoDB/S3 with gateway endpoints, other
  services with interface endpoints or a NAT gateway.
- Restrict a bucket to an endpoint with a bucket policy condition `aws:SourceVpce` (or `aws:SourceVpc`).
  `aws:SourceIp` does not work for requests that arrive through VPC endpoints.
- **PrivateLink endpoint services**: a provider puts a service behind an **NLB** (or GWLB), and
  consumers in other VPCs/accounts create interface endpoints. One-way, scales to thousands of
  consumers, **works with overlapping CIDRs**, no peering or routing between networks.
- **Centralized interface endpoints**: put endpoints in a shared-services VPC, reach them through
  Transit Gateway, and use Route 53 private hosted zones to resolve names. Saves the per-AZ hourly cost
  of duplicating endpoints in every VPC.

### VPC Flow Logs

- Capture IP traffic metadata at VPC, subnet or ENI level (includes ELB, RDS, ElastiCache, NAT
  gateway and other managed ENIs).
- Destinations: **CloudWatch Logs, Amazon S3, Amazon Data Firehose (Kinesis Data Firehose)**.
  CloudWatch Logs needs an IAM role trusted by `vpc-flow-logs.amazonaws.com`.
- Key fields: `srcaddr dstaddr srcport dstport protocol packets bytes action (ACCEPT/REJECT)`; newer
  versions add fields such as `pkt-srcaddr`, `flow-direction` and an encryption-status field.
- Not captured: traffic to the Amazon DNS server, instance metadata (169.254.169.254), Time Sync,
  DHCP, Windows license activation, mirrored traffic.
- Analysis: CloudWatch Logs Insights or metric filters + alarms; S3 + Athena; Firehose to
  OpenSearch.
- **Troubleshooting**:
  - Inbound REJECT → security group or NACL blocks the request.
  - Inbound ACCEPT, outbound REJECT → **NACL** (stateless) is missing the return rule.
  - Outbound ACCEPT, inbound REJECT → NACL missing the inbound ephemeral rule.

### VPC Traffic Mirroring

- Copies actual packets from source ENIs (Nitro-based) to a target ENI, NLB or Gateway Load Balancer
  endpoint, with filters. For IDS/IPS appliances, forensics and content inspection. No agents.

### IPv6 in a VPC

- IPv4 cannot be disabled for a VPC: the VPC keeps its IPv4 CIDR. Subnets can be dual-stack or
  IPv6-only.
- Amazon-provided IPv6 blocks are /56 per VPC, /64 per subnet, and **globally unique (public)**.
- **Egress-only internet gateway**: stateful outbound-only IPv6 (the IPv6 equivalent of NAT); route
  `::/0 → eigw-…`.
- Classic trap: "cannot launch instance in a dual-stack subnet" → the subnet ran out of **IPv4**
  addresses; add a new IPv4 CIDR and subnet.

### AWS Site-to-Site VPN

- IPsec tunnels over the internet between a **customer gateway** (your device, public IP or behind
  NAT-T) and a **virtual private gateway (VGW)** or **transit gateway**. Two tunnels per connection
  for redundancy.
- Static or dynamic (BGP) routing. Enable **route propagation** on subnet route tables, and allow the
  on-prem CIDR in security groups (ICMP for ping tests).
- Bandwidth: standard tunnels up to **1.25 Gbps**; **large bandwidth tunnels up to 5 Gbps** (November
  2025; Transit Gateway or Cloud WAN only, not VGW, not accelerated VPN). Scale further with
  **ECMP on a transit gateway** across tunnels and connections.
- **Accelerated VPN**: tunnels terminate on Global Accelerator edge locations (Transit Gateway only).
- **AWS VPN CloudHub**: several customer gateways to one VGW, each with a unique BGP ASN; sites can
  talk to each other through the VGW (hub and spoke over the internet, encrypted, low cost).
- **AWS Client VPN**: managed OpenVPN-based remote access for users (AD, SAML, certificates).

### AWS Direct Connect (DX)

- Dedicated private connection from your network to AWS at a **Direct Connect location**.
- Connection types:
  - **Dedicated**: 1, 10, 100, 400 Gbps; physical port for you; request from AWS.
  - **Hosted**: 50 Mbps to 25 Gbps, provisioned by a Direct Connect Partner; capacity can be adjusted.
  - Lead times are often longer than a month: use VPN when you need something in days.
- Virtual interfaces:
  - **Public VIF**: public AWS endpoints (S3, DynamoDB, etc.) over DX.
  - **Private VIF**: a VPC through a VGW or a Direct Connect gateway.
  - **Transit VIF**: transit gateways through a Direct Connect gateway.
- **Direct Connect gateway**: global; connect one DX to VPCs in many Regions/accounts. Does **not**
  route VPC-to-VPC traffic. Combine with Transit Gateway when VPCs must also talk to each other.
- **Encryption**: DX is not encrypted by default. Options: **MACsec** (Layer 2, line rate, on
  supported 10/100/400 Gbps dedicated connections), IPsec VPN over a public VIF, or **Private IP VPN**
  over a transit VIF to a transit gateway.
- **Resiliency** (Resiliency Toolkit):
  - Development/test: one connection.
  - **High resiliency**: one connection at each of two locations.
  - **Maximum resiliency**: two connections on separate devices at each of two (or more) locations.
  - Low-cost backup: Site-to-Site VPN (BGP prefers DX for the same prefix).
- Data transfer out over DX is cheaper per GB than out to the internet.

### AWS Transit Gateway (TGW)

- Regional hub for thousands of VPCs, VPNs, Direct Connect gateways and Connect (SD-WAN)
  attachments; **transitive** routing. Inter-Region **TGW peering**. Share across accounts with
  **AWS RAM**.
- **TGW route tables** control which attachments can reach which (segmentation: dev vs prod).
- Only AWS service that supports **IP multicast** between VPCs.
- **ECMP** across VPN tunnels to multiply VPN bandwidth.
- Pricing: per attachment-hour + per GB processed. For a few very high-volume VPC pairs, adding
  peering alongside the TGW reduces processing charges.
- **AWS Cloud WAN**: global network built from a central core network policy with segments across
  Regions and on-prem sites (managed layer above transit-gateway concepts).

### AWS Network Firewall

- Managed, stateful, Layer 3-7 firewall for whole VPCs: inspects VPC-to-VPC, internet in/out and
  DX/VPN traffic. Internally built on Gateway Load Balancer.
- Rule groups: stateless (5-tuple), stateful (5-tuple, **domain lists** for HTTP/TLS SNI, Suricata IPS
  signatures, regex), allow/drop/alert; TLS inspection.
- Logs to S3, CloudWatch Logs, Data Firehose.
- Centrally managed across accounts with **AWS Firewall Manager**.
- **Native Transit Gateway attachment** (mid-2025): attach the firewall directly to a TGW instead of
  building an inspection VPC.

### Network protection layers on AWS

| Layer | Tool |
|---|---|
| Subnet | Network ACL |
| ENI/instance | Security group |
| HTTP(S) application | AWS WAF (CloudFront, ALB, API Gateway, AppSync, Cognito, App Runner, Verified Access) |
| DDoS | AWS Shield Standard / Advanced |
| Whole VPC, L3-L7 | AWS Network Firewall |
| Multi-account policy | AWS Firewall Manager |
| Account-wide internet blocking | VPC Block Public Access |

### Networking costs (simplified, per GB)

- **Ingress** from the internet: free.
- Same AZ, private IPs: free. Different AZ: charged (about $0.01/GB each way).
- Using **public or Elastic IPs** between instances in a Region: charged at a higher rate. Use private IPs.
- Inter-Region: charged (about $0.02/GB). Internet egress: the highest (about $0.09/GB, tiered).
- **NAT gateway**: hourly + per-GB processing. Gateway endpoints: free. Interface endpoints: hourly per
  AZ + low per-GB.
- **Public IPv4**: since February 2024 every public IPv4 address (attached or idle) is billed hourly.
- **S3**: ingress free; S3 → CloudFront free; CloudFront → internet usually cheaper than S3 → internet
  and cached; Transfer Acceleration adds a per-GB fee; Cross-Region Replication pays inter-Region transfer.
- Design tips: keep chatty traffic in one AZ where availability allows, put RDS read replicas in the
  same AZ as heavy readers, use DX for large egress to on-prem, CloudFront for global delivery, and
  gateway endpoints for S3/DynamoDB.

## Decision tables

### Which connectivity option?

| Scenario says | Pick |
|---|---|
| Two VPCs, private, cheapest | VPC peering |
| Many VPCs (10+), transitive, shared VPN/DX | Transit Gateway (+ RAM for multi-account) |
| Global multi-Region network with central segment policy | AWS Cloud WAN |
| Expose one service to many VPCs/accounts, overlapping CIDRs | PrivateLink (NLB + endpoint service) |
| Other accounts deploy into central subnets | VPC sharing (RAM) |
| On-prem link, encrypted, fast to set up, cheap | Site-to-Site VPN |
| Consistent latency, high bandwidth, private, weeks OK | Direct Connect |
| DX but < 1 Gbps or partner-provisioned | Hosted connection (50 Mbps to 25 Gbps) |
| One DX to VPCs in many Regions | Direct Connect gateway + private VIF |
| One DX to many VPCs that also talk to each other | DX gateway + transit VIF + Transit Gateway |
| Encrypt DX at line rate | MACsec |
| IPsec over DX with private IPs | Private IP VPN to Transit Gateway |
| Cheap DX backup | Site-to-Site VPN |
| Several branch offices talk via AWS over VPN | VPN CloudHub |
| Individual remote users | Client VPN |
| More than 1.25 Gbps over VPN | Large tunnels (5 Gbps) and/or ECMP on a Transit Gateway |
| Multicast | Transit Gateway |

### Which endpoint / NAT?

| Scenario says | Pick |
|---|---|
| Private subnet → S3/DynamoDB, same Region, cheapest | Gateway endpoint |
| On prem/peered VPC → S3 privately | S3 interface endpoint |
| Private subnet → SQS, KMS, SSM, ECR API, Logs… | Interface endpoints (private DNS) |
| Private subnet → internet (IPv4), managed, HA, least config | Regional NAT gateway (or zonal NAT per AZ) |
| Private NAT for overlapping CIDRs | Zonal private NAT gateway |
| Tiny dev workload, cheapest, can manage EC2 | NAT instance |
| IPv6 outbound only | Egress-only internet gateway |
| ErrorPortAllocation on NAT gateway | Add secondary IPs to the NAT gateway |

### Which visibility/security tool?

| Scenario says | Pick |
|---|---|
| Who talked to whom, ACCEPT/REJECT | VPC Flow Logs |
| Full packet copies to IDS appliances | Traffic Mirroring |
| Block one IP/range at the subnet | NACL deny rule (lower number) |
| Block thousands of IPs for an HTTP app | AWS WAF IP set |
| Domain allow-list for outbound, IPS | AWS Network Firewall |
| Same firewall policy across all accounts | Firewall Manager |
| No VPC in the account may use IGWs (except exclusions) | VPC Block Public Access |
| Audit/enforce encryption in transit in VPCs | VPC Encryption Controls |

## Architecture patterns

### Classic two-AZ VPC

```
                        Internet
                           |
                     [Internet GW]
          +----------------+----------------+
          | AZ-a                       AZ-b |
  Public  | ALB node, NAT GW-a    ALB node, NAT GW-b |  RT: 0.0.0.0/0 -> igw
  Private | App (RT: 0/0 -> NAT-a)  App (RT: 0/0 -> NAT-b) |
  Data    | RDS primary            RDS standby      |  no internet route
          +---------------------------------------+
      S3/DynamoDB via gateway endpoints (prefix-list routes in private RTs)
```

With a **regional NAT gateway**, the NAT boxes and per-AZ routes collapse into one `0.0.0.0/0 →
nat-regional` route shared by all private subnets, and the public subnets are only needed for the ALB.

### Hub-and-spoke hybrid network

```mermaid
flowchart LR
  DC[On-premises DC] -- DX transit VIF --> DXGW[Direct Connect gateway]
  DC -. Site-to-Site VPN backup (ECMP) .-> TGW
  DXGW --> TGW[Transit Gateway]
  TGW --> P[Prod VPCs]
  TGW --> D[Dev VPCs]
  TGW --> S[Shared services VPC: interface endpoints, Resolver endpoints]
  TGW --> NFW[Network Firewall attachment]
```

- Separate TGW route tables keep dev and prod apart while both reach shared services and on premises.
- Route 53 Resolver inbound/outbound endpoints in the shared VPC provide hybrid DNS.

### PrivateLink SaaS

```
Consumer VPC (any CIDR) -- interface endpoint --> endpoint service -> NLB -> provider app
```

## Recent changes

- **Exam lag**: exam items are written months ahead. Where a scenario could be solved with either the
  classic design or a late-2025 feature, the questions in this module accept both (for example "a NAT
  gateway per AZ, or a regional NAT gateway"; "ECMP across several VPN connections on a transit gateway,
  with standard 1.25 Gbps or large 5 Gbps tunnels"). Expect the classic answers on the exam.
- **Site-to-Site VPN bandwidth modification** (May 2026): existing connections can switch between
  standard and large tunnels without being recreated. No question depends on this.
- **VPC Encryption Controls declarative policies** (Jul 2026): apply encryption enforcement across an
  organization. No question depends on this.
- **Regional NAT gateway** (Nov 2025): multi-AZ by default, no public subnet, own route table, up to 32
  IPs per AZ; no private NAT support.
- **Site-to-Site VPN large bandwidth tunnels** (Nov 2025): up to 5 Gbps per tunnel on Transit Gateway or
  Cloud WAN; existing connections can be switched between standard and large since 2026.
- **PrivateLink cross-Region** (Nov 2024 for endpoint services, Nov 2025 for some AWS services).
- **VPC Encryption Controls** (Nov 2025): monitor and enforce encryption in transit in VPCs.
- **Network Firewall native Transit Gateway attachment** (Jun/Jul 2025), and flexible cost allocation
  (Nov 2025).
- **VPC Block Public Access** (Nov 2024): account-level block of IGW/EIGW traffic with exclusions.
- **Security group referencing over Transit Gateway** (Sep 2024).
- **DynamoDB interface endpoints** (Mar 2024).
- **Public IPv4 address charge** (Feb 2024): all public IPv4 addresses are billed hourly.
- **Amazon Data Firehose** is the current name of Kinesis Data Firehose (a flow log destination).
- **Snow Family**: Snowball Edge is no longer available to new customers since November 2025, so
  Direct Connect and DataSync are the main transfer options for new designs (see Module 26).
- Slide check: the slide figures for NAT gateway bandwidth (5 to 100 Gbps), Direct Connect speeds (1 to
  400 Gbps dedicated, 50 Mbps to 25 Gbps hosted), VPN 1.25 Gbps standard tunnels and 5 IPv4 CIDRs per
  VPC (now adjustable to 50) remain correct as defaults.

## Exam traps

- **/27 for 29 hosts** is wrong: AWS keeps 5 addresses per subnet.
- A subnet is not public because of a setting: it is public because of its **route to an IGW**.
- **NAT gateways have no security groups**; NAT instances do, and need the source/destination check
  disabled.
- A zonal NAT gateway is not multi-AZ. "Lost internet when one AZ failed" = one NAT for all AZs.
- **New custom NACLs deny everything**; the default NACL allows everything.
- NACL **rule order**: an allow at 100 beats a deny at 200.
- Security groups can't deny. Need to block an IP → NACL or WAF.
- "Inbound ACCEPT / outbound REJECT" in flow logs → NACL.
- Peering is **not transitive** and has no edge-to-edge routing.
- Gateway endpoints are **not reachable from on premises or over peering/TGW** and only work in the
  same Region.
- Interface endpoint timeouts → the endpoint's **security group**.
- DX gateway does **not** give VPC-to-VPC connectivity.
- DX is **not encrypted** by default.
- VPN CloudHub is for **sites** talking to each other; Client VPN is for **users**.
- ECMP for VPN needs a **Transit Gateway**, not a VGW.
- Egress-only IGW is **IPv6 only**; NAT gateway is IPv4.
- "High resiliency" (two locations, one connection each) ≠ "maximum resiliency" (two locations,
  two connections each on separate devices).
- Traffic between instances over **public IPs** costs more than over private IPs, even in the same AZ.

## Key takeaways

- VPC CIDR /16 to /28; 5 CIDRs by default (up to 50); 5 reserved IPs per subnet.
- Public subnet = route to IGW + public IP on the instance.
- NAT gateway: managed, 5 to 100 Gbps, no SG; zonal = per AZ for HA; regional = automatic multi-AZ.
- NAT instance: disable source/dest check; cheapest but self-managed.
- SG stateful, allow-only, instance level; NACL stateless, allow/deny, ordered, subnet level.
- Ephemeral ports 1024-65535 for NACL return traffic.
- Peering: no overlap, not transitive, update both route tables, free hourly.
- Gateway endpoint (S3, DynamoDB) free; interface endpoint for everything else and for on-prem access.
- PrivateLink: NLB + endpoint service; overlapping CIDRs fine; one-way.
- Flow Logs → CloudWatch Logs, S3, Data Firehose; use them to tell SG vs NACL problems apart.
- VPN: 2 tunnels, 1.25 Gbps standard, 5 Gbps large (TGW), ECMP on TGW.
- DX: dedicated 1/10/100/400 Gbps, hosted 50 Mbps to 25 Gbps; public/private/transit VIFs; not encrypted
  (MACsec or VPN); VPN as cheap backup; two locations for HA.
- DX gateway = many Regions' VPCs from one DX; TGW = transitive hub, multicast, RAM sharing.
- Network Firewall = managed L3-7 VPC firewall with domain filtering and IPS; Firewall Manager for scale.
- Cheapest paths: same AZ private IP, gateway endpoints, CloudFront from S3, DX for big egress.

## Further reading

- Amazon VPC User Guide: https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html
- Subnet sizing: https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html
- NAT gateways: https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html
- Regional NAT gateways: https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html
- Network ACLs: https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html
- VPC quotas: https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html
- AWS PrivateLink: https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html
- VPC Flow Logs: https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html
- Site-to-Site VPN tunnels: https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNTunnels.html
- Direct Connect: https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html
- Direct Connect resiliency: https://docs.aws.amazon.com/directconnect/latest/UserGuide/resiliency_toolkit.html
- Transit Gateway: https://docs.aws.amazon.com/vpc/latest/tgw/what-is-transit-gateway.html
- AWS Network Firewall: https://docs.aws.amazon.com/network-firewall/latest/developerguide/what-is-aws-network-firewall.html
- VPC connectivity options whitepaper: https://docs.aws.amazon.com/whitepapers/latest/aws-vpc-connectivity-options/introduction.html
- Data transfer pricing (EC2): https://aws.amazon.com/ec2/pricing/on-demand/#Data_Transfer
