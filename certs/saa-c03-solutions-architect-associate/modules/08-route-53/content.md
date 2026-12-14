# Amazon Route 53

SAA-C03 · Module 08 · facts checked against AWS documentation, December 2026

## Exam relevance

| Task | What the exam tests here |
|------|--------------------------|
| 2.2 Design highly available and/or fault-tolerant architectures | Health checks, failover (active-passive) routing, multivalue answers, calculated health checks, health checks for private resources, multi-Region DR with DNS |
| 3.4 Determine high-performing and/or scalable network architectures | Latency-based routing, geolocation vs geoproximity vs IP-based, alias records to ELB/CloudFront/S3, hybrid DNS with Resolver endpoints, private hosted zones |
| 4.4 Design cost-optimized network architectures | Alias queries to AWS resources are free, CNAME queries are charged, TTL trade-offs, hosted zone pricing |

Typical question shapes: "route users to the Region with the lowest latency", "send 10% of traffic to the new version", "point the zone apex at an ALB", "fail over to a static S3 site", "on-premises servers must resolve private hosted zone names", "restrict content by country".

## Core concepts

### DNS basics

- **DNS** translates names (www.example.com) to IP addresses. It is hierarchical: root → **TLD** (.com, .org, .uk) → **second-level domain** (example.com) → subdomains (www, api).
- **FQDN:** the full name including the trailing root dot, `api.www.example.com.`
- **Domain registrar:** where you buy/renew the name (Route 53, GoDaddy, etc.). **DNS service:** hosts the zone and answers queries. They can be different companies.
- **Zone file / hosted zone:** the set of records for a domain. **Name servers:** authoritative servers answer for a zone; recursive resolvers (your ISP, the VPC resolver) look up answers and cache them for the TTL.
- Resolution flow: client → recursive resolver → root → TLD server (returns NS for the domain) → authoritative server (returns the record) → resolver caches by TTL → client.

### Route 53 overview

- Highly available, scalable, **authoritative DNS** plus **domain registration** plus **health checking**. The only AWS service with a **100% availability SLA**.
- Global service (control plane in us-east-1).

**Records** contain: name, **type**, value, **routing policy**, **TTL**.

| Type | Meaning |
|---|---|
| A | Name → IPv4 address |
| AAAA | Name → IPv6 address |
| CNAME | Name → another name. **Not allowed at the zone apex** (example.com), and the name cannot have other records |
| NS | Name servers for the zone (delegation) |
| SOA | Start of authority for the zone |
| Others | MX (mail), TXT (verification, SPF), CAA (which CAs may issue certificates), SRV, PTR, DS (DNSSEC) |

**Hosted zones** ($0.50 per hosted zone per month for the first 25)
- **Public hosted zone:** answers queries from the internet.
- **Private hosted zone:** answers only from the **VPCs you associate** with it (can be in other accounts). Requires the VPC attributes **enableDnsSupport** and **enableDnsHostnames** set to true. Use for internal names like `db.corp.internal`.
- Split-view (split-horizon) DNS: a public and private zone with the same name; VPC clients get private answers.
- On creation Route 53 assigns **4 name servers** (a delegation set).

**TTL**
- How long resolvers cache a record. **High TTL** (e.g. 24 h): fewer queries, lower cost, but changes propagate slowly. **Low TTL** (e.g. 60 s): faster changes, more queries, higher cost.
- Lower the TTL **before** a planned migration, then raise it afterwards.
- TTL is mandatory for every record **except alias records** (alias uses the target's TTL).

### CNAME vs alias

| | CNAME | Alias |
|---|---|---|
| Target | Any hostname | Selected AWS resources, or another record in the same hosted zone |
| Zone apex (example.com) | **No** | **Yes** |
| Query charge | Charged | **Free** for queries to AWS resources |
| TTL | You set it | Set by Route 53 (you cannot set it) |
| Record type | CNAME | A or AAAA (sometimes others) |
| Health | | Can **evaluate target health** |

**Alias targets:** Elastic Load Balancing (ALB, NLB, CLB), **CloudFront** distributions, **API Gateway** custom domains, **Elastic Beanstalk** environments, **S3 static website** endpoints, **VPC interface endpoints**, **Global Accelerator** accelerators, **App Runner**, **AppSync** custom domains, OpenSearch Service custom domains, another Route 53 record in the same hosted zone.
**Not an alias target:** an **EC2 instance's public DNS name** (use an A record with the Elastic IP, or put the instance behind a load balancer).

### Routing policies

Routing policy decides what Route 53 **returns to the DNS query**; Route 53 does not proxy traffic.

| Policy | How it works | Health checks | Use it for |
|---|---|---|---|
| **Simple** | One record, may hold several values; client picks one at random. With alias, only one target | **No** | Single resource |
| **Weighted** | Records with same name get weights 0-255; traffic ∝ weight / sum. Weight 0 = stop sending (if all 0, equal) | Yes | Canary/blue-green, A/B tests, splitting across Regions |
| **Latency** | Returns the record whose **AWS Region** has lowest measured latency to the user | Yes | Global apps for best performance |
| **Failover** | **Primary** and **secondary**; secondary returned when primary's health check fails. Primary **must** have a health check | Required on primary | Active-passive DR |
| **Geolocation** | Based on the user's **continent, country or US state**; most specific match wins. Create a **Default** record for unmatched locations | Yes | Localization, content restriction/compliance, distribution rights |
| **Geoproximity** | Based on the distance between users and resources, adjusted by **bias** (1 to 99 grows a region, -1 to -99 shrinks it). Resources can be AWS Regions or lat/long. Standard records since Jan 2024; Traffic Flow adds a visual map | Yes | Shift traffic gradually between locations |
| **IP-based** | You define **CIDR collections** (client IP ranges) and map them to endpoints | Yes | Route known ISP/corporate ranges to specific endpoints, cost or performance optimisation |
| **Multivalue answer** | Returns **up to 8 healthy records** at random | Yes | Simple client-side load balancing with health checks (**not a replacement for ELB**) |
| **AZ-affinity** (Nov 2026) | Returns the record in the querying client's AZ / zone group / Region, falling back to less specific | Yes | Keep traffic in-AZ inside VPCs (too new to be examined) |

- **Traffic Flow:** visual editor for complex trees of policies (traffic policies, versioned, applied as policy records, extra cost).

### Health checks

- Health checks are for **public** endpoints, other health checks, or CloudWatch alarms. Route 53 is **not** a load balancer; health checks change which records are returned.
- **Endpoint health checks:** about 15 global health checkers; endpoint is healthy if **more than 18%** of checkers report healthy. Interval **30 s** (standard) or **10 s** (fast, extra cost). Failure threshold default **3**. HTTP/HTTPS healthy = **2xx or 3xx**; TCP = connection. Optional **string matching** in the **first 5,120 bytes** of the body. Can choose checker Regions.
- Your firewall / security group must **allow the Route 53 health checker IP ranges**.
- **Calculated health checks:** a parent combines up to **255 child** checks with AND, OR, or "at least N healthy". Use for maintenance without failing everything, or composite service health.
- **Private resources:** traditional health checkers are on the internet and cannot reach private IPs. Classic approach: publish a **CloudWatch metric**, create a **CloudWatch alarm**, and create a Route 53 health check **on the alarm**. (Nov 2026: **private endpoint health checks** from a VPC "health check source" can now probe private endpoints directly.)
- Health checks integrate with CloudWatch metrics/alarms for notification.
- **Evaluate target health** on alias records lets Route 53 use the health of the ELB (or other target) without a separate health check.

### Domain registrar vs DNS service

- Registering with Route 53 automatically creates a public hosted zone and sets the domain's name servers.
- **Domain at a third-party registrar, DNS on Route 53:** create a public hosted zone in Route 53, then update the **NS records at the registrar** to the 4 Route 53 name servers.
- You can also transfer the domain registration to Route 53, or keep DNS at a third party and only register in Route 53.

### Hybrid DNS: Route 53 VPC Resolver (formerly Route 53 Resolver)

- Every VPC has the **Route 53 VPC Resolver** (the "AmazonProvidedDNS" at VPC CIDR +2 / 169.254.169.253). It answers for private hosted zones, VPC DNS names and public names. AWS renamed **Route 53 Resolver → Route 53 VPC Resolver** in Nov 2025.
- **Inbound endpoint:** ENIs in your VPC that **on-premises DNS servers forward to**, so on-premises clients resolve **private hosted zone** and AWS names.
- **Outbound endpoint:** VPC Resolver **forwards** queries for specified domains (via **forwarding rules**) to **on-premises DNS servers**, so AWS resources resolve `corp.example.com`.
- Requires network connectivity (**Site-to-Site VPN or Direct Connect**). Endpoints need at least 2 IPs in 2 AZs for availability. Rules can be shared across accounts with **AWS RAM**.
- **Route 53 Profiles** (2024): bundle private hosted zone associations, Resolver rules and DNS Firewall rule groups and apply them to many VPCs/accounts.
- **Route 53 Resolver DNS Firewall:** filter outbound DNS queries from VPCs (block malicious domains, data exfiltration).

## Decision tables

| Scenario says | Choose |
|---|---|
| Point example.com (apex) at an ALB, CloudFront, or S3 website | **Alias** A/AAAA record |
| Point app.example.com to a non-AWS hostname | **CNAME** |
| Lowest latency for global users across Regions | **Latency-based** routing |
| Send 5% of traffic to a new stack | **Weighted** routing |
| Active-passive DR with automatic switch to a static site | **Failover** routing + health check on primary |
| Users in Germany must hit the EU stack (law/compliance/language) | **Geolocation** (plus a Default record) |
| Move more traffic toward a Region gradually by geography | **Geoproximity** with **bias** |
| Route by client ISP / IP range | **IP-based** routing (CIDR collections) |
| Return several healthy IPs, client chooses | **Multivalue answer** |
| Health of private resource drives failover | CloudWatch alarm-based health check (or private endpoint health check) |
| Combine many checks into one status | **Calculated** health check |
| On-premises must resolve private hosted zone | **Inbound** Resolver endpoint |
| VPC workloads must resolve on-premises domain | **Outbound** Resolver endpoint + forwarding rule |
| Internal names only visible inside VPCs | **Private hosted zone** |
| Domain at another registrar, DNS on Route 53 | Public hosted zone + update **NS at registrar** |
| Reduce DNS query cost for AWS targets | Use **alias** instead of CNAME; raise TTL |
| Fast DNS changes during a migration | Lower TTL ahead of time |

**Geolocation vs geoproximity vs latency vs IP-based**

| | Decides on | Typical reason |
|---|---|---|
| Latency | Measured network latency user → AWS Region | Performance |
| Geolocation | User's country/continent/state | Compliance, localization, licensing |
| Geoproximity | Physical distance, adjustable with bias | Shift load between Regions |
| IP-based | Client source IP CIDR | Known networks (ISPs, offices) |

## Architecture patterns

**Multi-Region active-passive**

```
example.com  FAILOVER PRIMARY  -> alias ALB us-east-1   (health check / evaluate target health)
             FAILOVER SECONDARY -> alias S3 website or ALB eu-west-1
```

**Multi-Region active-active with failover**

```
example.com  LATENCY us-east-1 -> alias ALB-1 (evaluate target health)
             LATENCY eu-west-1 -> alias ALB-2 (evaluate target health)
If ALB-1 unhealthy, Route 53 answers with the next-best healthy Region.
```

**Canary release**: two weighted records, `v1` weight 95 and `v2` weight 5; raise v2 gradually; set v1 to 0 to finish.

**Hybrid DNS**

```
On-prem DNS --(forward aws.corp)--> Inbound endpoint (VPC) --> VPC Resolver --> Private hosted zone
VPC workloads --> VPC Resolver --(rule: onprem.corp)--> Outbound endpoint --> On-prem DNS
                    (over Site-to-Site VPN or Direct Connect)
```

**Nested policies**: e.g. geolocation at the top (EU vs US), each pointing to a weighted or failover set underneath (alias to another record in the same zone, or Traffic Flow).

## Recent changes

Exam items lag AWS launches. Items marked *(mid-2026 or later)* are for awareness only; no question in this module depends on them.


- **Route 53 Resolver renamed Route 53 VPC Resolver** (Nov 2025), when **Route 53 Global Resolver** was previewed (anycast DNS resolver for authorized clients anywhere, with DNS filtering; GA March 2026).
- **Calculated health checks:** current docs say a parent can monitor up to **255** child health checks (some course material says 256).
- **Geoproximity** can be used on standard records without Traffic Flow (Jan 2024).
- **IP-based routing** (2022) with CIDR collections.
- **Route 53 Profiles** (2024) to share DNS settings across VPCs and accounts.
- **Accelerated recovery** for public hosted zones (Nov 2025): keep DNS change operations available, with a 60-minute RTO, if us-east-1 is impaired.
- *(mid-2026 or later)* **Public DNS fallback for private hosted zones** (Nov 2026): names missing from a private zone can be retried against public DNS instead of returning NXDOMAIN. Older behavior (and the exam answer): add the record to the private zone.
- *(mid-2026 or later)* **Private endpoint health checks** (Nov 2026): health check sources in a VPC let Route 53 probe private IPs/hostnames directly. Older exam answers still use CloudWatch alarm-based health checks.
- *(mid-2026 or later)* **AZ-affinity routing policy** (Nov 2026).
- Alias records now support more targets (VPC interface endpoints, App Runner, AppSync, OpenSearch custom domains).

## Exam traps

- **CNAME cannot be at the zone apex.** Alias can. "Point example.com at an ALB" = alias.
- **Alias cannot point to an EC2 instance DNS name.**
- **Alias to AWS resources is free**; CNAME queries are charged.
- You **can't set TTL on alias** records.
- **Simple routing has no health checks.** Multiple values in a simple record are returned all at once; client chooses.
- **Multivalue is not a load balancer**; it returns up to 8 healthy values.
- **Latency is not geography.** "Closest" by network latency = latency routing; "users in France must see French site" = geolocation.
- **Geolocation needs a Default record**, or users from unmapped locations get no answer.
- **Geoproximity bias** changes the size of a region; weighted changes percentages.
- **Failover primary needs a health check.**
- Route 53 health checkers can't reach **private IPs** (classic answer: CloudWatch alarm health check).
- Health checks need the **checker IP ranges allowed** in security groups/NACLs.
- A private hosted zone that matches a name **hides** the public zone for that name inside the VPC (NXDOMAIN if the record is missing).
- **Inbound vs outbound** Resolver endpoints: direction is from the perspective of the VPC. On-prem → AWS = inbound.
- Private hosted zones need **DNS hostnames and DNS support** enabled on the VPC.
- Registrar ≠ DNS service. Third-party registrar + Route 53 DNS = update **NS records** at the registrar.
- DNS changes are subject to **client caching (TTL)**; failover is not instant for clients that ignore TTL.

## Key takeaways

- Route 53 = authoritative DNS + registrar + health checks; 100% SLA.
- A/AAAA/CNAME/NS are the core record types; CNAME never at apex.
- Alias: AWS targets, apex allowed, free queries, no custom TTL, not EC2 DNS names.
- Public hosted zones answer the internet; private hosted zones answer associated VPCs.
- TTL trade-off: high = cheap and slow to change; low = fast and more queries.
- Simple (no health checks), weighted (percentages), latency (fastest Region), failover (active-passive).
- Geolocation = where the user is (needs Default); geoproximity = distance + bias; IP-based = CIDR collections.
- Multivalue = up to 8 healthy records, not a load balancer.
- Health checks: >18% of checkers healthy, 2xx/3xx, 30 s or 10 s, string match in first 5,120 bytes.
- Calculated health checks combine children; private resources via CloudWatch alarms.
- Inbound endpoint: on-prem resolves AWS. Outbound endpoint + rules: AWS resolves on-prem.
- Third-party registrar: point its NS records to the Route 53 hosted zone's name servers.

## Further reading

- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/Welcome.html
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/ResourceRecordTypes.html
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-choosing-alias-non-alias.html
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover.html
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zones-private.html
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html
- https://aws.amazon.com/route53/faqs/
