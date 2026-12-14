# Answers: Amazon Route 53

SAA-C03 · Module 08 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** example.com is the zone apex, where CNAME records are not allowed. An alias A record can sit at the apex, targets the ALB directly, follows changes in the ALB's IP addresses automatically, and alias queries to AWS resources are free.

**Why not the others:**
- A: DNS does not allow a CNAME at the zone apex.
- B: ALB IP addresses change over time, so hard-coded A records would break.
- D: NS records delegate a zone to name servers; they do not point to load balancers.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-choosing-alias-non-alias.html

---

### Q2
**Answer:** A

**Why A:** Latency-based routing answers with the record in the AWS Region that has the lowest measured network latency for the user, which is the best match for "fastest response".

**Why not the others:**
- B: Geolocation routes by where the user is, which is for compliance or localization and does not guarantee the lowest latency.
- C: Weighted routing splits traffic by fixed proportions, regardless of user location.
- D: Simple routing returns all values with no location awareness.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-latency.html

---

### Q3
**Answer:** D

**Why D:** Failover routing returns the primary record while its health check is healthy and the secondary when it is unhealthy. A secondary alias to the S3 website endpoint serves the static maintenance page automatically.

**Why not the others:**
- A: Without health checks, a weight of 0 means the S3 site never receives traffic, even when the ALB is down.
- B: Multivalue returns several values at random, so users would get the maintenance page even when the site is up.
- C: Simple routing returns both values with no health checks; clients pick either.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-failover.html

---

### Q4
**Answer:** B

**Why B:** Weighted routing returns each record in proportion to its weight divided by the total. Weights of 90 and 10 send about 10% to the new ALB, and changing the weights shifts traffic gradually.

**Why not the others:**
- A: Latency routing picks the fastest Region; it cannot set a percentage.
- C: Failover sends traffic to the secondary only when the primary is unhealthy.
- D: Multivalue returns records at random with no control over proportions.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-weighted.html

---

### Q5
**Answer:** C

**Why C:** Geolocation routing answers based on the user's location. Country records for Germany and France guarantee those users reach eu-central-1, and a Default record catches all other locations.

**Why not the others:**
- A: Latency routing can send German users to us-east-1 if network conditions favor it, so the rule is not guaranteed.
- B: Geoproximity uses distance and bias, so the boundary is not tied to specific countries.
- D: Weighted routing ignores location entirely.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geo.html

---

### Q6
**Answer:** A

**Why A:** In geoproximity routing, a positive bias (1 to 99) expands the geographic region from which Route 53 routes traffic to a resource, and shrinks neighboring regions accordingly.

**Why not the others:**
- B: Weights belong to weighted routing, not geoproximity.
- C: TTL controls caching, not which resource is chosen.
- D: Default records belong to geolocation routing.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geoproximity.html

---

### Q7
**Answer:** D

**Why D:** IP-based routing lets you define CIDR collections of client IP ranges and map each to an endpoint. Because the company knows the ISPs' ranges, it can route those users precisely.

**Why not the others:**
- A: Geolocation maps countries or states, not specific ISPs.
- B: Latency routing selects AWS Regions by measured latency; it cannot target ISP networks.
- C: Multivalue returns random healthy records.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-ipbased.html

---

### Q8
**Answer:** B

**Why B:** Multivalue answer routing returns up to eight healthy records chosen at random. Associating a health check with each record ensures failed instances are not returned.

**Why not the others:**
- A: Simple routing does not support health checks, so failed IPs would still be returned.
- C: Weighted routing returns one record per query, and without health checks it can return failed instances.
- D: Latency routing selects by AWS Region; records in the same Region cannot be distinguished, and it returns a single answer.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-multivalue.html

---

### Q9
**Answer:** A

**Why A:** Route 53 does not charge for alias queries to AWS resources such as CloudFront distributions, whereas CNAME queries are charged. Alias records route to the same distribution.

**Why not the others:**
- B: A private hosted zone is not reachable from the internet, which would break the site.
- C: Multivalue records are still charged per query and are not designed for CloudFront targets.
- D: A lower TTL causes more queries and higher cost.

**Ref:** https://aws.amazon.com/route53/pricing/

---

### Q10
**Answer:** C

**Why C:** Resolvers cache the old record for up to the old TTL, so lowering it at least one full old-TTL period (a day here) before the change lets clients pick up the new value within about a minute. Raising it afterwards cuts query volume and cost.

**Why not the others:**
- A: With a 24-hour TTL, some clients could keep using the old endpoint for up to a day.
- B: A TTL of 0 permanently maximizes query volume and cost, and some resolvers ignore it.
- D: Deleting and recreating does not clear resolver caches holding the old value.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-values-basic.html

---

### Q11
**Answer:** D

**Why D:** A private hosted zone answers queries only from the VPCs associated with it, so names resolve inside those three VPCs but not from the internet.

**Why not the others:**
- A: Public hosted zones answer anyone on the internet; there is no resource policy that restricts DNS queries.
- B: Geolocation routing does not hide records from the internet and is not designed for that.
- C: Inbound endpoints let on-premises resolvers query into a VPC; they do not create private names.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zones-private.html

---

### Q12
**Answer:** B

**Why B:** To use private hosted zones, a VPC must have both enableDnsSupport and enableDnsHostnames set to true. If either is false, the VPC Resolver does not answer for the zone.

**Why not the others:**
- A: Private hosted zones support standard record types, not only alias records.
- C: Private hosted zones are not delegated from a registrar.
- D: DNS uses port 53 to the VPC Resolver, and security groups do not filter traffic to the Amazon-provided DNS server.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zone-private-considerations.html

---

### Q13
**Answer:** A

**Why A:** A Route 53 VPC Resolver (formerly Route 53 Resolver) inbound endpoint provides IP addresses in the VPC that on-premises DNS servers can forward queries to. The VPC Resolver then answers from the private hosted zone.

**Why not the others:**
- B: Outbound endpoints send queries from the VPC to other DNS servers; they are the wrong direction.
- C: Making the zone public exposes internal names to the internet.
- D: Private hosted zones can be associated only with VPCs, not on-premises networks.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-forwarding-inbound-queries.html

---

### Q14
**Answer:** C

**Why C:** An outbound endpoint plus a forwarding rule for corp.example.local makes the VPC Resolver forward matching queries over the VPN to the on-premises DNS servers. It is managed, so there are no DNS servers to run.

**Why not the others:**
- A: Self-managed DNS servers on EC2 add patching, scaling and availability work.
- B: Copying records creates a second source of truth that drifts out of date.
- D: Inbound endpoints accept queries from on-premises; they do not forward queries out.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-forwarding-outbound-queries.html

---

### Q15
**Answer:** A, B

**Why A and B:** On-premises to AWS resolution uses an inbound endpoint that on-premises DNS servers forward to. AWS to on-premises resolution uses an outbound endpoint with a forwarding rule associated with the VPC. Together they give bidirectional hybrid DNS over Direct Connect.

**Why not the others:**
- C: A public hosted zone would expose internal on-premises names and duplicate records.
- D: Pointing the VPC only at on-premises DNS breaks resolution of AWS and private hosted zone names unless those servers forward back, adding complexity.
- E: VPC peering connects two VPCs; it cannot connect to an on-premises network, and connectivity already exists.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html

---

### Q16
**Answer:** D

**Why D:** Registration and DNS hosting are separate. Create a public hosted zone in Route 53, note its four name servers, and update the NS records for the domain at the current registrar.

**Why not the others:**
- A: Transferring registration is optional; DNS can be hosted in Route 53 while registered elsewhere.
- B: A private hosted zone does not answer internet queries.
- C: Delegation uses NS records, not a CNAME.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/migrate-dns-domain-in-use.html

---

### Q17
**Answer:** B

**Why B:** A Route 53 health check can monitor the data stream of a CloudWatch alarm. An alarm on the custom error-rate metric with a 5% threshold makes the health check unhealthy, which triggers failover in the private hosted zone.

**Why not the others:**
- A: The global health checkers run on the internet and cannot reach private IP addresses. Even a new private endpoint health check would test reachability, not the 5% error-rate condition.
- C: Checking name servers says nothing about the application.
- D: A calculated health check needs child health checks to evaluate.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html

---

### Q18
**Answer:** A

**Why A:** A calculated health check monitors up to 255 child health checks and can be configured to be healthy when at least a specified number of children are healthy, here two of three.

**Why not the others:**
- B: Failover records choose between endpoints; they do not compute a combined status.
- C: Multivalue answers return records, they do not aggregate health.
- D: A dashboard shows status but cannot drive DNS decisions.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-creating-values.html

---

### Q19
**Answer:** C

**Why C:** Route 53 health checkers send requests from published AWS IP ranges. If the security group allows only the office range, the checks time out. Adding rules for the Route 53 health checker ranges fixes it.

**Why not the others:**
- A: TCP checks would be blocked by the same security group.
- B: String matching adds a body check but does not fix blocked connections.
- D: A lower threshold makes the check fail faster, not succeed.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-router-firewall-rules.html

---

### Q20
**Answer:** D

**Why D:** String matching checks that the response body (within the first 5,120 bytes) contains a specified string. Searching for text that appears only on a working page makes the error page fail the health check even with HTTP 200.

**Why not the others:**
- A: A TCP connection succeeds even when the page shows an error.
- B: A faster interval still treats HTTP 200 as healthy.
- C: Request count does not indicate whether responses are correct.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html

---

### Q21
**Answer:** B

**Why B:** AAAA records map a name to an IPv6 address.

**Why not the others:**
- A: A records map to IPv4 addresses.
- C: CNAME maps a name to another name.
- D: PTR records are for reverse lookups (IP to name).

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/ResourceRecordTypes.html

---

### Q22
**Answer:** A

**Why A:** A CNAME can map a subdomain to any hostname, including one outside AWS. The vendor manages IP changes behind its hostname.

**Why not the others:**
- B: Alias records can target only supported AWS resources or records in the same hosted zone, not arbitrary external hostnames.
- C: Hard-coded IPs break when the vendor changes them.
- D: MX records route email, not web traffic.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/ResourceRecordTypes.html

---

### Q23
**Answer:** C

**Why C:** An Elastic IP address is static, so a standard A record with the EIP as its value is the right choice.

**Why not the others:**
- A: Alias records cannot target EC2 instance DNS names.
- B: app.example.com is not the apex, and CNAMEs at the apex are not allowed anyway.
- D: NS records delegate zones to name servers.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-to-ec2-instance.html

---

### Q24
**Answer:** D

**Why D:** Latency alias records send users to the lowest-latency Region. With Evaluate target health set to Yes, Route 53 uses the ALB's own health (healthy targets) and stops returning a Region whose ALB is unhealthy, so no separate health checks are needed.

**Why not the others:**
- A: Equal weights ignore latency, and without health evaluation users can be sent to a failed Region.
- B: Geolocation routes by location, not latency.
- C: Failover is active-passive; eu-west-1 would receive traffic only after a failure.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-complex-configs.html

---

### Q25
**Answer:** A

**Why A:** Multivalue answer routing supports a health check per record and returns only healthy records (up to eight), so failed instances drop out of answers.

**Why not the others:**
- B: Simple routing records cannot be associated with health checks.
- C: A tiny TTL increases query cost and still returns the failed IP because Route 53 does not know it is unhealthy.
- D: Simple routing allows only one record per name and type.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-simple.html

---

### Q26
**Answer:** A, C

**Why A and C:** Geolocation routing uses the most specific matching location (state, then country, then continent). A Default record handles queries from locations with no matching record and from IPs that cannot be geolocated.

**Why not the others:**
- B: That describes latency-based routing.
- D: Distance with bias describes geoproximity routing.
- E: Geolocation records can be created directly in a hosted zone without Traffic Flow.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geo.html

---

### Q27
**Answer:** C

**Why C:** For alias records that target ELB load balancers, Evaluate target health makes Route 53 use the load balancer's own health, with no Route 53 health check required and therefore no health check charges.

**Why not the others:**
- A: CNAME queries are charged and health checks are still billed, so cost rises.
- B: Standard 30-second checks cost less than fast checks, but the company still pays for 40 health checks.
- D: A single calculated check cannot tell Route 53 which individual ALB is unhealthy, and it still needs child checks.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-values-alias.html

---

### Q28
**Answer:** D

**Why D:** Reading right to left: the trailing dot is the root, .com is the top-level domain, example.com is the second-level domain, and www and api are subdomains.

**Why not the others:**
- A: .com is the top-level domain.
- B: api is a subdomain label (the host part).
- C: www.example.com is a subdomain of the SLD.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/route-53-concepts.html

---

### Q29
**Answer:** B

**Why B:** A hosted zone is a container for records that tell Route 53 how to answer queries for a domain (such as example.com) and its subdomains. It can be public or private.

**Why not the others:**
- A: Hosted zones are not network resources; Route 53 name servers are managed by AWS.
- C: Registration is handled by the registrar, separate from the hosted zone.
- D: Health checks are separate resources that can be associated with records.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zones-working-with.html

---

### Q30
**Answer:** B

**Why B:** For non-alias failover records, Route 53 can only know the primary is unhealthy if a health check is associated with it. Without one, Route 53 treats the primary as always healthy and keeps returning it.

**Why not the others:**
- A: Failover records have no weights.
- C: A low TTL makes clients pick up changes faster; it does not stop failover.
- D: Failover routing works in public and private hosted zones.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-configuring.html

---

### Q31
**Answer:** A, B

**Why A and B:** Active-passive DR uses a failover Primary record and a failover Secondary record with the same name. Evaluate target health on the primary alias makes Route 53 switch to the secondary when the us-east-1 ALB has no healthy targets.

**Why not the others:**
- C: Weighted routing cannot be mixed with failover records for the same name, and weight 0 alone does not provide failover.
- D: A geolocation Default record is for unmatched locations, not failover.
- E: Multivalue would send traffic to both Regions all the time.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-failover.html

---

### Q32
**Answer:** D

**Why D:** Split-view DNS uses a public and a private hosted zone with the same name. The VPC Resolver answers from the private zone for associated VPCs, while internet users get answers from the public zone.

**Why not the others:**
- A: Geolocation cannot distinguish VPC clients from internet clients.
- B: Weighted records in a public zone are visible to everyone, and weight 0 would never be returned.
- C: Inbound endpoints are for on-premises resolvers to query into AWS, not split-view DNS.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zone-private-considerations.html

---

### Q33
**Answer:** C

**Why C:** Latency-based and geolocation queries are billed at a higher rate than standard queries. With a single Region and one office, latency routing provides no benefit, so simple routing gives the same result at the standard query price.

**Why not the others:**
- A: Geolocation queries also cost more than standard queries.
- B: A second Region adds infrastructure cost without benefit.
- D: A lower TTL increases the number of queries and cost.

**Ref:** https://aws.amazon.com/route53/pricing/

---

### Q34
**Answer:** A

**Why A:** A TCP health check is healthy when Route 53 can establish a TCP connection within 10 seconds, which suits non-HTTP services such as SMTP.

**Why not the others:**
- B: An HTTP check expects an HTTP response; an SMTP server would fail it even when working.
- C: A calculated check needs child health checks.
- D: Port 443 is not the service being monitored.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html

---

### Q35
**Answer:** C

**Why C:** A weighted record with weight 0 receives no traffic unless all records in the group have weight 0. Setting it back to a positive weight re-enables it immediately.

**Why not the others:**
- A: TTL affects caching, not whether the record is returned.
- B: Weighted and failover records cannot be mixed in the same record set.
- D: Removing the health check makes Route 53 assume the record is always healthy, so traffic continues.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-weighted.html

---

### Q36
**Answer:** A, B

**Why A and B:** Time to detect is roughly the request interval multiplied by the failure threshold. A 10-second (fast) interval and a failure threshold of 1 minimize that time.

**Why not the others:**
- C: String matching checks content; it does not speed up detection.
- D: Inverting the status makes a healthy endpoint report unhealthy, which is not the goal.
- E: Latency measurement adds graphs; it does not affect detection time.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-creating-values.html

---

### Q37
**Answer:** B, C

**Why B and C:** S3 static website endpoints and API Gateway custom domain names are supported alias targets, along with ELB, CloudFront, Elastic Beanstalk, VPC interface endpoints, Global Accelerator and others.

**Why not the others:**
- A: Alias records cannot target an EC2 instance's DNS name; use an A record with an Elastic IP or a load balancer.
- D: RDS endpoints are not alias targets; use a CNAME.
- E: Alias records cannot target hostnames outside AWS; use a CNAME.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-choosing-alias-non-alias.html

---

### Q38
**Answer:** D

**Why D:** To associate a VPC in another account, the zone owner creates an association authorization for that VPC, and then the VPC owner associates the VPC with the hosted zone (via CLI, SDK or API).

**Why not the others:**
- A: A copy creates two sources of truth that drift apart.
- B: A public zone exposes internal names to the internet.
- C: VPC peering does not share private hosted zones.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zone-private-associate-vpcs-different-accounts.html

---

### Q39
**Answer:** A

**Why A:** Without a Default record, Route 53 returns no answer for locations that do not match any geolocation record. A Default record covers all unmatched locations.

**Why not the others:**
- B: Changing the routing policy is more work and loses the geolocation behavior the company chose.
- C: TTL does not create answers for unmatched locations.
- D: Health checks do not add coverage for South America.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geo.html

---

### Q40
**Answer:** B

**Why B:** Geoproximity routing works on the distance between users and resources. A resource can be an AWS Region or a custom location given by latitude and longitude, and bias expands or shrinks the area served by each resource.

**Why not the others:**
- A: Latency records must be associated with an AWS Region, so a non-AWS data center cannot be a latency location, and latency is not distance.
- C: Geolocation uses country or continent boundaries, not distance, and has no bias to shift boundaries smoothly.
- D: Weighted routing ignores user location.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geoproximity.html

---

### Q41
**Answer:** C

**Why C:** Resolver endpoints use elastic network interfaces in the subnets you choose. Specifying IP addresses in at least two Availability Zones (the minimum is two IP addresses) keeps the endpoint available if one AZ fails.

**Why not the others:**
- A: Resolver endpoints have no Multi-AZ setting; availability comes from IPs in multiple AZs.
- B: Two VPCs do not help on-premises resolvers if the zone is associated with only one, and it adds complexity.
- D: An NLB is not needed and is not a supported pattern for Resolver endpoints.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-forwarding-inbound-queries.html

---

### Q42
**Answer:** B, C

**Why B and C:** A central outbound endpoint and forwarding rule in the networking account handle forwarding to on-premises. Sharing the rule through AWS RAM lets other accounts associate it with their VPCs in the same Region, and queries are forwarded through the central endpoint.

**Why not the others:**
- A: An outbound endpoint per VPC multiplies cost and management.
- D: Copying records creates drift and manual work.
- E: Global Accelerator accelerates application traffic; it does not forward DNS queries.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-rules-managing.html

---

### Q43
**Answer:** D

**Why D:** Route 53 starts returning the secondary as soon as the health check fails, but resolvers and clients cache the old answer until the TTL expires. A 1-hour TTL means up to an hour of stale answers. Lowering the TTL (for example to 60 seconds) shortens that window.

**Why not the others:**
- A: SOA refresh is for secondary DNS servers; it does not control resolver caching of failover records.
- B: Calculated checks combine statuses; they do not speed up client failover.
- C: Route 53 does not cache answers for an hour; caching happens in resolvers.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-configuring.html

---

### Q44
**Answer:** A

**Why A:** When you register a domain with Route 53, it automatically creates a public hosted zone with the same name and sets the domain's name servers to that zone's name servers.

**Why not the others:**
- B: Private hosted zones are never created automatically by registration.
- C: Route 53 does not create alias records for your resources.
- D: Health checks are created only when you configure them.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-register.html

---

### Q45
**Answer:** A, B, C

**Why A, B and C:** Route 53 marks an endpoint healthy when more than 18% of health checkers report healthy. HTTP/HTTPS checks need a 2xx or 3xx response, and string matching searches the first 5,120 bytes of the body.

**Why not the others:**
- D: Global health checkers send requests from the internet and cannot reach private IP addresses (use CloudWatch alarm checks, or the newer private endpoint health checks from a VPC source).
- E: Any 2xx or 3xx code is healthy, not only 200.
- F: The intervals are 30 seconds (standard) or 10 seconds (fast).

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html

---

### Q46
**Answer:** B

**Why B:** Delegating a subdomain means creating a hosted zone for the subdomain and adding an NS record in the parent zone that lists the subdomain zone's name servers. The parent and child zones can be in different accounts.

**Why not the others:**
- A: A CNAME cannot delegate a zone, and pointing to an account is meaningless in DNS.
- C: A private hosted zone does not answer internet queries.
- D: dev.example.com is a subdomain and cannot be registered as a separate domain.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-routing-traffic-for-subdomains.html

---

### Q47
**Answer:** C

**Why C:** Equal weights split traffic evenly, and Evaluate target health on alias records removes a Region from answers when its ALB is unhealthy, sending all traffic to the healthy Region.

**Why not the others:**
- A: Simple routing does not support health checks.
- B: Failover is active-passive; one Region would get no traffic while healthy.
- D: Geolocation routes by user location, not an even split.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-complex-configs.html

---

### Q48
**Answer:** A

**Why A:** Health checks are billed monthly, with extra charges for optional features such as the fast (10-second) interval, latency measurement, HTTPS and string matching. Turning off unneeded options lowers the cost of every check.

**Why not the others:**
- B: Calculated checks still need child checks, which keep their costs.
- C: CloudWatch alarm checks add CloudWatch alarm costs and need metrics to be published.
- D: Record TTLs do not affect health check charges.

**Ref:** https://aws.amazon.com/route53/pricing/

---

### Q49
**Answer:** D

**Why D:** Route 53 Resolver DNS Firewall filters DNS queries leaving VPCs through the VPC Resolver. AWS managed domain lists cover known malicious domains, rule actions can block, and query logging records attempts.

**Why not the others:**
- A: Security groups filter by IP and port, not domain names.
- B: Creating empty private zones for every malicious domain is unmanageable and gives no logging of attempts.
- C: A self-managed DNS proxy adds patching, scaling and availability work.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall.html

---

### Q50
**Answer:** B

**Why B:** To route a domain to an S3 static website endpoint with an alias record, the bucket name must exactly match the record name, for example www.example.com.

**Why not the others:**
- A: S3 static website endpoints are supported alias targets.
- C: The bucket can be in any Region that supports website endpoints.
- D: Versioning is not required for website hosting or alias targets.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/RoutingToS3Bucket.html

---

### Q51
**Answer:** C

**Why C:** Route 53 Profiles group private hosted zone associations, Resolver rules and DNS Firewall rule groups. A Profile can be shared across accounts with AWS RAM and associated with many VPCs, and updates to the Profile apply everywhere.

**Why not the others:**
- A: Per-VPC scripting is exactly the overhead the company wants to avoid.
- B: Inbound endpoints are for on-premises queries into AWS and do not distribute settings.
- D: Peering does not share DNS configuration and does not scale to 200 VPCs.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/profiles.html

---

### Q52
**Answer:** A

**Why A:** Nesting records keeps both requirements: a geolocation record for Europe aliases to a failover record set inside Europe, so European users never leave Europe, and the Default geolocation record sends everyone else to us-east-1.

**Why not the others:**
- B: Latency routing could send European users to us-east-1 and other users to Europe.
- C: Failing over to us-east-1 would move European traffic out of Europe.
- D: Weighted routing splits European users between Regions instead of preferring eu-central-1, and it has no failover order.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-complex-configs.html

---

### Q53
**Answer:** B

**Why B:** When a private hosted zone matches the queried name, the VPC Resolver answers only from that zone and returns NXDOMAIN if the name is missing; it does not fall through to the public zone. Adding the record to the private zone (split-view DNS) fixes it. Note: since November 2026 you can also enable public DNS fallback on a private hosted zone so missing names are retried against public DNS, but the classic answer of adding the record works under both old and new behavior.

**Why not the others:**
- A: The public record is never consulted by the VPC Resolver for this name, so its TTL does not matter.
- C: Inbound endpoints serve on-premises resolvers, not EC2 instances in the VPC.
- D: Recreating the public record does not change how the private zone takes precedence.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zone-private-considerations.html

---

### Q54
**Answer:** B

**Why B:** Alias records can target a CloudFront distribution at the zone apex and at www, so the redirect instance is no longer needed. Alias queries to CloudFront are free, unlike CNAME queries. Both names must be listed as alternate domain names on the distribution.

**Why not the others:**
- A: Keeping the EC2 instance keeps its cost and maintenance.
- C: A CNAME is not allowed at the zone apex.
- D: An ALB and Auto Scaling group increase cost and overhead for a simple redirect.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-to-cloudfront-distribution.html

---
