# Getting Started: AWS Global Infrastructure

SAA-C03, Module 01

## Exam relevance

- **2.2 Highly available / fault-tolerant architectures**: knowing that an Availability Zone (AZ) is the
  unit of failure inside a Region, and a Region is the unit of isolation for disasters and data residency.
  Almost every HA question assumes "spread across at least two AZs".
- **1.1 Secure access**: the shared responsibility model (who patches what), and data residency (data
  stays in the Region you choose unless you move it).
- **4.2 Cost-optimized compute**: prices differ by Region and data transfer between AZs and Regions is
  charged, so Region choice and AZ layout are cost decisions too.

The exam rarely asks for raw numbers (how many Regions). It asks you to pick the right *scope*: global,
Regional, zonal or edge.

## Core concepts

### A short history (context only, not tested)
AWS started as internal infrastructure at Amazon, launched publicly with SQS in 2004 and relaunched in
2006 with SQS, S3 and EC2. It is used for enterprise IT, backup and storage, analytics, websites, mobile,
gaming, ML and more. Market-share and revenue figures change every quarter and are not exam material.

### Regions
- A **Region** is a separate geographic area (for example `us-east-1`, `eu-west-3`, `ap-east-2`) made of
  multiple, isolated AZs. Each Region is designed to be fully isolated from other Regions.
- Most services are **Regional**: an EC2 instance, an RDS database or an S3 bucket lives in one Region.
  Data does **not** leave a Region unless you (or a feature you turn on, such as replication) move it.
- Regions launched after March 2019 are **opt-in**: you must enable them on the account before use.
- Some services are **global** (single control plane, not tied to one Region): IAM, Route 53,
  CloudFront, AWS Organizations, and AWS WAF when attached to CloudFront.
- Not every service or instance type is in every Region. Check the Regional services list.

### How to choose a Region (four factors)

| Factor | Question to ask |
|--------|-----------------|
| Compliance / data residency | Does law or a contract say the data must stay in a country? This usually overrides everything else. |
| Latency (proximity) | Where are the users? Closer Region = lower latency. |
| Service availability | Does the Region offer the services and instance types the design needs? |
| Pricing | Prices differ by Region; the same instance can cost more in one Region than another. |

### Availability Zones
- Each Region has **at least three AZs** (a few older Regions have more, e.g. six in `us-east-1`).
- An AZ is **one or more discrete data centers** with redundant power, networking and connectivity.
- AZs in a Region are physically separated (meaningful distance, within about 100 km / 60 miles of each
  other) so that a flood, fire or power event hits only one, but are linked with high-bandwidth,
  low-latency, fully redundant networking.
- AZ names (`us-east-1a`) are mapped **per account**; the **AZ ID** (`use1-az1`) is the same physical
  zone for everyone. Use AZ IDs when coordinating placement across accounts.
- Traffic between AZs in the same Region is charged (data transfer); traffic within an AZ over private IP
  is free.

### Points of presence (edge locations)
- Hundreds of edge locations and regional edge caches in many more cities than there are Regions.
- Used by **CloudFront** (CDN caching), **Route 53** (DNS), **AWS Global Accelerator** (anycast entry to
  the AWS backbone), AWS WAF and AWS Shield.
- You do not run EC2 at an edge location. Edge = content delivery and network entry, not general compute.

### Other infrastructure types (appear as answer options)

| Type | What it is | Typical scenario |
|------|-----------|------------------|
| Local Zone | Extension of a Region placed in a metro area, runs a subset of services (EC2, EBS, some others) | Single-digit-millisecond latency for users in one city (media rendering, gaming) |
| Wavelength Zone | AWS compute inside a telecom carrier's 5G network | Ultra-low latency for mobile devices on 5G |
| AWS Outposts | AWS-managed racks/servers in your own data center | Data must stay on premises, or local processing near on-prem systems |
| Dedicated Local Zones / sovereign Regions | Isolated infrastructure for strict sovereignty needs | Government or regulated workloads |

### Shared responsibility model
- **AWS: security OF the cloud**: physical facilities, hardware, global network, the virtualization layer,
  and the software of managed services.
- **Customer: security IN the cloud**: data, IAM, encryption choices, network configuration (security
  groups, NACLs), and the guest OS and apps on EC2.
- The line moves with the service: on **EC2 (IaaS)** you patch the guest OS; on **RDS** AWS patches the
  DB engine and OS but you control access, backups retention and encryption settings; on **Lambda/S3**
  AWS runs everything below your code/data.
- **Shared controls**: patch management, configuration management, awareness and training (each side
  does its own part).

### AWS Management Console tour (what matters for the exam)
- The console shows a Region selector; most service pages are scoped to the selected Region. A resource
  "missing" from the console is very often in another Region.
- Global services (IAM, Route 53, CloudFront) show "Global" instead of a Region.

## Decision tables

| Scenario says | Pick |
|---------------|------|
| "Survive the failure of a single data center" | Multi-AZ in one Region |
| "Survive a Region-wide outage / natural disaster" | Multi-Region (replication + DNS failover) |
| "Data must remain in country X" | A Region in country X (or Outposts / Local Zone in X) and no cross-Region replication |
| "Lowest latency for users worldwide, static and dynamic content" | CloudFront (edge locations) |
| "Single-digit ms latency for users in one metro area that has no Region" | Local Zone |
| "Low latency for 5G mobile devices" | Wavelength |
| "Must run on premises but use AWS APIs" | Outposts |
| "New service not available in the chosen Region" | Choose a Region where it is available, or redesign |
| "Same workload, cheaper" (no residency constraint) | Compare Regional pricing |

| Scope | Examples |
|-------|----------|
| Global | IAM, Route 53, CloudFront, Organizations |
| Regional | S3 buckets, VPC, Lambda, DynamoDB tables, SQS |
| Zonal | EC2 instance, EBS volume, subnet |
| Edge | CloudFront caches, Route 53 DNS, Global Accelerator entry points |

## Architecture patterns

```
Region (e.g. eu-west-3)
+--------------------------------------------------------------+
|  AZ a                 AZ b                 AZ c               |
|  [subnet]             [subnet]             [subnet]           |
|  EC2 / DB primary     EC2 / DB standby     EC2                |
+--------------------------------------------------------------+
        ^  users reach the Region via edge locations (CloudFront / Route 53)
```

- **Multi-AZ** is the default HA pattern: spread instances across 2+ AZs behind a load balancer.
- **Multi-Region** adds disaster recovery and global latency reduction, at higher cost and complexity.
- **Edge + Region**: serve cached content from edge locations, keep the origin in one Region.

## Recent changes

- **Footprint grows constantly.** In 2025-2026 AWS opened Regions such as Asia Pacific (Taipei,
  `ap-east-2`), Asia Pacific (New Zealand) and the first AWS European Sovereign Cloud Region (Germany),
  opened South America (Chile) to select customers, and added AZs to existing Regions (a fourth AZ in
  Europe (London) in Aug 2026). AWS public pages listed about 39 Regions and 120+ AZs in late 2026.
  The slides' counts are lower. Never memorise counts for the exam.
- **Market figures in the slides (2023 revenue, Q1 2024 share)** are out of date and not exam material.
- **Local Zones** keep being added (for example Istanbul May 2026, Las Vegas Aug 2026). The exam tests
  the *concept* of a Local Zone, not the list.

## Exam traps

- **Edge location is not an AZ.** You cannot place an EC2 instance at an edge location for HA.
- **AZ name vs AZ ID**: `us-east-1a` in two accounts may be different physical zones.
- **"Highly available" means multi-AZ**, not multi-Region, unless the question mentions Region failure or
  disaster recovery across geographies.
- **Compliance beats latency.** If a scenario has a residency requirement, the closest Region to users may
  be wrong.
- **Shared responsibility on managed services**: the customer still owns data, access control and
  encryption configuration, even on S3, RDS or DynamoDB.
- **IAM is global**: you do not recreate users per Region.

## Key takeaways

- Region = isolated geographic area with 3+ AZs; most services are Regional.
- AZ = one or more data centers with independent power and networking, linked by low-latency links.
- HA inside a Region = spread across AZs; DR from a Region outage = multi-Region.
- Choose a Region by compliance, latency, service availability and price (compliance first).
- Data stays in a Region unless you replicate or move it.
- Regions launched after March 2019 must be enabled (opt-in).
- Edge locations serve CloudFront, Route 53, Global Accelerator; far more of them than Regions.
- Local Zones = metro latency; Wavelength = 5G latency; Outposts = on premises.
- AWS secures the cloud itself; you secure what you put in it (data, IAM, OS on EC2, network rules).
- Patch the guest OS on EC2 yourself; AWS patches RDS engines and Lambda runtimes.
- Inter-AZ data transfer costs money; intra-AZ private traffic is free.
- Use AZ IDs to line up zones across accounts.

## Further reading

- https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html
- https://aws.amazon.com/about-aws/global-infrastructure/regional-product-services/
- https://aws.amazon.com/compliance/shared-responsibility-model/
- https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/abstract-and-introduction.html
- https://docs.aws.amazon.com/local-zones/latest/ug/what-is-aws-local-zones.html
- https://docs.aws.amazon.com/wavelength/latest/developerguide/what-is-wavelength.html
- https://docs.aws.amazon.com/outposts/latest/userguide/what-is-outposts.html
- https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-regions.html
