# Amazon CloudFront & AWS Global Accelerator

SAA-C03, Module 13 · Builds on Module 6 (ALB/NLB), Module 8 (Route 53 routing) and Modules 10-12 (S3, static websites, S3 security).

## Exam relevance

- **Task 3.4 High-performing network architectures**: choose an edge service (CloudFront for cacheable HTTP content, Global Accelerator for non-HTTP or static-IP needs), reduce latency for global users.
- **Task 4.4 Cost-optimized network architectures**: cache to cut origin load and data transfer out, price classes, CloudFront vs cross-Region replication.
- **Task 1.2 Secure workloads**: restrict S3 origins with Origin Access Control (OAC), private ALB/EC2 origins with VPC origins, geo restriction, AWS WAF and Shield at the edge, HTTPS end to end, signed URLs/cookies.
- **Task 2.1 Scalable, loosely coupled architectures**: offload static content, multi-Region active-active entry points, fast Regional failover with Global Accelerator.

Typical exam patterns:
- "Static content to global users, lower latency, reduce load on origin" → CloudFront.
- "Only CloudFront may read the S3 bucket" → CloudFront + OAC + bucket policy.
- "UDP / TCP gaming or IoT, static IP addresses, fast Regional failover" → Global Accelerator.
- "Block users from specific countries" → CloudFront geo restriction (or AWS WAF geo match).
- "Updated file not showing" → CloudFront invalidation (or versioned file names).
- "Content is read in one other Region with low latency, dynamic data" → S3 Cross-Region Replication, not CloudFront.

## Core concepts

### Amazon CloudFront
- A **content delivery network (CDN)** with 600+ points of presence (edge locations) and Regional edge caches. Viewers connect to the nearest edge; cached content is served locally, misses go to the origin over the AWS backbone.
- Integrated with **AWS Shield Standard** (DDoS protection, automatic, free) and **AWS WAF** (web ACLs at the edge).
- Supports HTTP/HTTPS, HTTP/2, HTTP/3, WebSocket, gRPC. It is **HTTP(S) only**: not for raw TCP/UDP.
- Distribution has **origins** and **cache behaviors** (path patterns such as `/images/*`, `/api/*`), each with cache policy (TTLs, cache key), origin request policy, response headers policy, viewer protocol policy (redirect HTTP to HTTPS).

**Origins**
| Origin | Notes |
|---|---|
| S3 bucket (REST endpoint) | Use **Origin Access Control (OAC)** + bucket policy allowing the `cloudfront.amazonaws.com` service principal with `AWS:SourceArn` = distribution ARN. Bucket stays private. OAC supports SSE-KMS, all Regions, PUT/POST. **Origin Access Identity (OAI)** is legacy. |
| S3 static website endpoint | Custom (HTTP) origin; needed for website features like index redirects. Cannot use OAC; bucket must be public (or use a Referer secret header). |
| VPC origin | Private ALB, NLB or EC2 instance in private subnets. CloudFront reaches it without the origin being internet-facing (since Nov 2024). |
| Custom origin (HTTP) | Public ALB, EC2, on-premises server, API Gateway, Lambda function URL, MediaPackage. Must be publicly reachable; restrict it to CloudFront with the **CloudFront managed prefix list** in the security group plus a secret custom header checked by the ALB/WAF. |
| Origin groups | Primary + secondary origin for **origin failover** on specified HTTP error codes (GET/HEAD/OPTIONS). |

**Geo restriction**: allowlist or blocklist countries at the distribution level (based on a third-party GeoIP database). For finer rules (per path, combined with other conditions) use AWS WAF geo match.

**Caching and invalidation**
- TTLs from the cache policy and origin `Cache-Control`/`Expires` headers. Cache key = URL + whatever headers, cookies and query strings the cache policy includes. Smaller cache key = higher hit ratio.
- **Invalidation** removes objects from all edge caches before TTL expiry (paths, wildcards such as `/images/*` or `/*`). First 1,000 invalidation paths per month are free, then charged per path. For frequent updates, AWS recommends **versioned file names** (`app.v2.js`), which are cheaper and avoid stale copies in browser caches.

**Price classes**: All edge locations (best performance), Price Class 200 (excludes most expensive Regions), Price Class 100 (North America, Europe, Israel only: cheapest). Viewers outside included Regions are still served, from a farther edge.

**Securing content**
- HTTPS viewer-to-edge (ACM certificate in **us-east-1** for custom domains) and edge-to-origin.
- **Signed URLs** (one file) or **signed cookies** (many files) with trusted key groups for paid/private content. Different from S3 pre-signed URLs, which go straight to S3.
- **Field-level encryption** for sensitive form fields.
- AWS WAF web ACLs for rate limiting, SQL injection, bot control.

**Edge compute** (detail in serverless modules): CloudFront Functions (lightweight JS, viewer request/response, sub-millisecond) and Lambda@Edge (Node.js/Python, viewer and origin events, longer runtime, network access).

**CloudFront vs S3 Cross-Region Replication**

| | CloudFront | S3 CRR |
|---|---|---|
| Scope | Global edge network | Specific target Region(s) |
| Content | Cached, TTL-based, read-heavy static (or dynamic acceleration) | Full copy, near real-time, read-only replica |
| Best for | Static content everywhere | Dynamic content needed at low latency in a few Regions |
| Writes | Proxied to origin | Replicated asynchronously |

### Unicast vs anycast
- **Unicast**: one server owns one IP address.
- **Anycast**: many servers advertise the same IP; the network routes clients to the nearest one. Global Accelerator (and CloudFront static IPs) use anycast.

### AWS Global Accelerator
- Gives you **2 static anycast IPv4 addresses** (optionally dual-stack with IPv6, or bring your own IPs) advertised from AWS edge locations. Traffic enters the AWS global network at the closest edge and rides the backbone to the best healthy **endpoint**.
- **Endpoints**: Application Load Balancer, Network Load Balancer, EC2 instances, Elastic IP addresses; public or private (internal ALB/EC2 work). Grouped into **endpoint groups** per Region with **traffic dials** (percentage per Region) and **endpoint weights**.
- **Health checks** on endpoints; failover to a healthy Region typically in **under a minute** with no DNS caching issues because client IPs never change.
- **Protocols**: TCP and UDP (any application), so it suits gaming, VoIP, IoT, MQTT, and HTTP apps that need static IPs or deterministic failover.
- **Client affinity** (source IP) for stateful apps. Preserves client IP for ALB and EC2 endpoints.
- **Security**: only 2 IPs to allowlist in client firewalls; AWS Shield Standard included; endpoints can stay private.
- **Custom routing accelerators** map ports deterministically to specific EC2 instances/ports (for example, a game matchmaker assigning players to a specific server).
- **Pricing**: fixed hourly fee per accelerator plus Data Transfer-Premium per GB. No caching.

### Global Accelerator vs CloudFront

| | CloudFront | Global Accelerator |
|---|---|---|
| Layer | HTTP(S) application, caches content at edge | Network (TCP/UDP), proxies packets, no caching |
| Content | Cacheable static + dynamic HTTP | Non-HTTP (gaming, IoT, VoIP) or HTTP needing static IPs/fast failover |
| IP addresses | DNS name (static anycast IP lists on request) | 2 static anycast IPs by default |
| Failover | Origin groups (HTTP error based) | Health-check based, Regional, < 1 minute |
| Both | Use the AWS global network and edge locations, integrate with Shield | |

## Decision tables

| Scenario says | Pick |
|---|---|
| Static website/images/videos to global users, reduce origin load | CloudFront |
| Keep S3 bucket private, serve only via CDN | CloudFront + OAC |
| ALB/EC2 must not be internet-facing but serve global users | CloudFront VPC origin (or Global Accelerator with private endpoints) |
| Multiplayer game over UDP, global, low latency | Global Accelerator |
| Customers' firewalls allowlist a fixed set of IPs; app in multiple Regions | Global Accelerator (2 static IPs) |
| Deterministic Regional failover in seconds, not DNS TTL | Global Accelerator |
| Block access from embargoed countries | CloudFront geo restriction |
| Serve paid content to subscribers via CDN | CloudFront signed URLs / signed cookies |
| Fresh file needed immediately after deploy | Invalidation, or versioned file names |
| Reduce CDN cost, audience only in US/EU | Price Class 100 |
| Dynamic read-only data in 2 Regions at low latency | S3 CRR |
| Route by latency with DNS only, no static IP needed | Route 53 latency routing |
| Apex domain needs A records with static IPs for CloudFront | CloudFront anycast static IP list (or Route 53 alias, simpler) |

## Architecture patterns

**Static site with private bucket**

```
Viewer ─HTTPS─► CloudFront (ACM cert, WAF, geo restriction)
                   ├─ /*      ─► S3 bucket (private, OAC, bucket policy: SourceArn = distribution)
                   └─ /api/*  ─► ALB (VPC origin or public ALB with CloudFront prefix list + secret header)
```

**Global multi-Region app with static IPs**

```
Clients ─► 2 anycast IPs (Global Accelerator)
            ├─ endpoint group us-east-1 (traffic dial 100%) ─► NLB ─► EC2
            └─ endpoint group eu-west-1 (traffic dial 100%) ─► NLB ─► EC2
           health checks → unhealthy Region removed in < 1 min
```

**Origin failover**

```
CloudFront origin group: primary S3 bucket (us-east-1) → on 5xx/403/404 → secondary S3 bucket (us-west-2, CRR copy)
```

## Recent changes

- **2022 onward**: Origin Access Control (OAC) replaces Origin Access Identity (OAI) as the recommended way to secure S3 origins (OAI is legacy; slides may still show OAI).
- **Nov 2024**: **CloudFront VPC origins**: private ALB, NLB and EC2 in private subnets as origins, no public exposure needed (2025: shareable across accounts with AWS RAM).
- **Nov 2024**: **CloudFront anycast static IPs**: request a dedicated list (21 IPs for allowlisting/zero-rating, or 3 IPs for apex domains); requires the "all edge locations" price class. Before this, "static IPs" pointed only to Global Accelerator.
- **2024**: Global Accelerator dual-stack and support for more endpoint Regions continued through 2025.
- **Aug 2025**: configurable origin response timeouts and a TLS 1.3 security policy.
- **Nov 2025**: **CloudFront flat-rate pricing plans** (Free, Pro, Business, Premium) bundle CDN, WAF, DDoS protection, Route 53 DNS and logging into a fixed monthly price with no overage charges. Pay-as-you-go pricing still exists.

## Exam traps

- CloudFront is not just for static content: it also accelerates dynamic HTTP content, but it **cannot** carry UDP or arbitrary TCP. That is Global Accelerator.
- Global Accelerator **does not cache**. If the scenario emphasises caching or reducing origin load, it is CloudFront.
- OAC works with the S3 **REST** endpoint. The S3 static website endpoint is a custom origin and can't use OAC.
- A custom origin (public ALB) is still reachable directly unless you lock it to the CloudFront managed prefix list and check a secret header. VPC origins avoid the problem.
- ACM certificates for CloudFront must be in **us-east-1**. For ALB, the certificate is in the ALB's Region.
- Geo restriction applies to the whole distribution; it is based on viewer IP, so VPN users may bypass it.
- Invalidations are not instant per se, cost money beyond 1,000 paths a month, and don't clear browser caches. Versioned file names are the best practice for frequent updates.
- Price classes reduce cost by excluding edge Regions; they don't block viewers in those Regions.
- S3 pre-signed URL (direct to S3) vs CloudFront signed URL (through the CDN, can cover paths with a custom policy).
- Route 53 latency routing depends on DNS TTLs and client caching; Global Accelerator failover does not.
- Global Accelerator gives 2 IPs (not 1), each served from independent network zones.

## Key takeaways

- CloudFront = CDN for HTTP(S): caching, edge security (WAF, Shield, geo restriction, HTTPS), 600+ edge locations.
- Use OAC to keep S3 origins private; OAI is legacy.
- Use VPC origins for private ALB/NLB/EC2; otherwise lock public origins to the CloudFront prefix list.
- Origin groups give CloudFront failover between origins.
- Invalidate for urgent fixes; version file names for routine releases.
- Price Class 100/200 trade reach for cost.
- Signed URLs/cookies protect premium content behind CloudFront.
- CloudFront vs CRR: global cache vs full replica in chosen Regions.
- Global Accelerator = 2 static anycast IPs, TCP/UDP, AWS backbone, health-checked failover in seconds, no caching.
- Endpoints for Global Accelerator: ALB, NLB, EC2, Elastic IP; traffic dials per Region; client affinity optional.
- Pick Global Accelerator for gaming/IoT/VoIP, static IP allowlisting, or fast Regional failover; CloudFront for cacheable web content.

## Further reading

- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-vpc-origins.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/georestrictions.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/high_availability_origin_failover.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PriceClass.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/request-static-ips.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/flat-rate-pricing-plan.html
- https://docs.aws.amazon.com/global-accelerator/latest/dg/what-is-global-accelerator.html
- https://aws.amazon.com/global-accelerator/faqs/
- https://aws.amazon.com/cloudfront/faqs/
