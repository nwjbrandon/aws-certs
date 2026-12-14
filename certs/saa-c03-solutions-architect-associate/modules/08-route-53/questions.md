# Questions: Amazon Route 53

SAA-C03 · Module 08 · 54 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 3.4 · **Difficulty:** easy

A company hosts its website behind an Application Load Balancer. The domain example.com is hosted in Amazon Route 53. Users must be able to reach the site by typing example.com without the www prefix. Which record should a solutions architect create?

- A. A CNAME record for example.com that points to the ALB's DNS name
- B. An A record for example.com that lists the ALB's current IP addresses
- C. An alias A record for example.com that targets the ALB
- D. An NS record for example.com that points to the ALB

---

### Q2
**Task:** 3.4 · **Difficulty:** easy

A company runs identical copies of its web application in us-east-1, eu-west-1 and ap-southeast-1, each behind an Application Load Balancer. Users around the world should be sent to the deployment that gives them the fastest response. Which Route 53 routing policy should be used?

- A. Latency-based routing
- B. Geolocation routing
- C. Weighted routing
- D. Simple routing

---

### Q3
**Task:** 2.2 · **Difficulty:** medium

A company's website runs on EC2 instances behind an ALB in one Region. If the site becomes unavailable, users must automatically see a static "maintenance" page hosted in an Amazon S3 bucket configured for static website hosting. Which Route 53 configuration meets this requirement?

- A. Weighted records with weight 100 for the ALB and weight 0 for the S3 website, with no health checks
- B. A multivalue answer record that contains both the ALB and the S3 website endpoint
- C. A simple record with two values: the ALB and the S3 website endpoint
- D. Failover routing with a primary alias record to the ALB that is health checked and a secondary alias record to the S3 website endpoint

---

### Q4
**Task:** 3.4 · **Difficulty:** medium

A company is releasing a new version of its API on a separate ALB. It wants to send about 10% of DNS-based traffic to the new version and the rest to the current version, then gradually increase the share. Which solution meets these requirements?

- A. Latency-based routing with one record per ALB
- B. Weighted routing with weights of 90 for the current ALB and 10 for the new ALB
- C. Failover routing with the new ALB as secondary
- D. Multivalue answer routing with both ALBs

---

### Q5
**Task:** 3.4 · **Difficulty:** medium

Because of data protection rules, a company must ensure that users located in Germany and France are always served by its deployment in eu-central-1. All other users should be served by its deployment in us-east-1. Which Route 53 configuration meets this requirement?

- A. Latency-based routing with records for eu-central-1 and us-east-1
- B. Geoproximity routing with a positive bias on eu-central-1
- C. Geolocation routing with records for Germany and France pointing to eu-central-1 and a Default record pointing to us-east-1
- D. Weighted routing with 50% to each Region

---

### Q6
**Task:** 3.4 · **Difficulty:** medium

A company serves users from resources in us-east-1 and us-west-2 by using Route 53 geoproximity routing. The us-west-2 deployment has extra capacity, and the company wants it to receive traffic from a larger geographic area without listing countries or states. Which action meets this requirement?

- A. Increase the bias value on the us-west-2 record.
- B. Increase the weight of the us-west-2 record.
- C. Lower the TTL of the us-west-2 record.
- D. Add a Default location record for us-west-2.

---

### Q7
**Task:** 3.4 · **Difficulty:** medium

A video streaming company knows the IP address ranges of several large internet service providers. It wants users from those providers to be sent to specific edge-optimized endpoints that have direct peering with each ISP. Which Route 53 routing policy is MOST appropriate?

- A. Geolocation routing
- B. Latency-based routing
- C. Multivalue answer routing
- D. IP-based routing with CIDR collections

---

### Q8
**Task:** 2.2 · **Difficulty:** medium

A company runs a UDP-based service on six EC2 instances with Elastic IP addresses and no load balancer. It wants DNS responses to include several instance IP addresses so clients can choose one, and unhealthy instances must not be returned. Which solution meets these requirements?

- A. A simple routing record that contains all six IP addresses
- B. Multivalue answer routing with one record per instance, each associated with a health check
- C. Weighted routing with equal weights and no health checks
- D. Latency-based routing with one record per instance

---

### Q9
**Task:** 4.4 · **Difficulty:** easy

A company has CNAME records in Route 53 that point several subdomains to its Amazon CloudFront distribution. These records receive billions of queries each month. How can the company reduce its Route 53 query charges without changing where traffic goes?

- A. Replace the CNAME records with alias records that target the CloudFront distribution.
- B. Move the records to a private hosted zone.
- C. Replace the CNAME records with multivalue answer records.
- D. Lower the TTL on the CNAME records.

---

### Q10
**Task:** 4.4 · **Difficulty:** medium

A company will migrate its web application to a new load balancer next week. The existing A record has a TTL of 86,400 seconds. The company wants clients to move to the new endpoint quickly after the cutover and keep DNS query costs low afterwards. Which approach meets these requirements?

- A. Keep the TTL at 86,400 seconds and update the record at cutover.
- B. Set the TTL to 0 permanently.
- C. Lower the TTL to about 60 seconds at least a day before the cutover, update the record at cutover, then raise the TTL again.
- D. Delete the record at cutover and create a new one with the same name.

---

### Q11
**Task:** 3.4 · **Difficulty:** medium

A company wants internal service names such as orders.internal.example.com to be resolvable from EC2 instances in three of its VPCs, but not from the internet. Which solution meets this requirement?

- A. A public hosted zone with records restricted by a resource-based policy
- B. Geolocation routing that returns no answer for internet users
- C. An inbound Route 53 VPC Resolver endpoint in each VPC
- D. A private hosted zone associated with the three VPCs

---

### Q12
**Task:** 3.4 · **Difficulty:** medium

A solutions architect created a private hosted zone and associated it with a VPC. EC2 instances in the VPC cannot resolve the records in the zone. What is the MOST likely cause?

- A. Private hosted zones support only alias records.
- B. The VPC's enableDnsSupport or enableDnsHostnames attribute is set to false.
- C. The private hosted zone needs an NS record at the domain registrar.
- D. Security groups on the instances block outbound HTTPS.

---

### Q13
**Task:** 3.4 · **Difficulty:** medium

A company is connected to AWS through AWS Direct Connect. Servers in its data center must resolve records in a Route 53 private hosted zone associated with a VPC. Which solution meets this requirement?

- A. Create a Route 53 VPC Resolver inbound endpoint in the VPC and configure the on-premises DNS servers to forward queries for the zone to the endpoint's IP addresses.
- B. Create a Route 53 VPC Resolver outbound endpoint and a forwarding rule for the zone.
- C. Convert the private hosted zone to a public hosted zone.
- D. Associate the data center's network with the private hosted zone.

---

### Q14
**Task:** 3.4 · **Difficulty:** medium

EC2 instances in a VPC must resolve hostnames in the company's on-premises domain corp.example.local, which is served by on-premises DNS servers. A Site-to-Site VPN connects the networks. Which solution meets this requirement with the LEAST operational overhead?

- A. Run BIND DNS servers on EC2 and change the VPC DHCP options set to use them.
- B. Create a private hosted zone named corp.example.local and copy the on-premises records into it.
- C. Create a Route 53 VPC Resolver outbound endpoint and a forwarding rule that sends queries for corp.example.local to the on-premises DNS servers.
- D. Create a Route 53 VPC Resolver inbound endpoint in the VPC.

---

### Q15
**Task:** 3.4 · **Difficulty:** hard

A company is building hybrid DNS between its data center and a VPC connected through AWS Direct Connect. On-premises applications must resolve names in the private hosted zone aws.example.com, and EC2 instances must resolve names in the on-premises zone dc.example.com. Which combination of steps meets these requirements? (Choose two.)

- A. Create an inbound endpoint and configure the on-premises DNS servers to forward aws.example.com queries to it.
- B. Create an outbound endpoint and a forwarding rule for dc.example.com that targets the on-premises DNS servers, and associate the rule with the VPC.
- C. Create a public hosted zone for dc.example.com.
- D. Change the VPC DHCP options set to use only the on-premises DNS servers.
- E. Create a VPC peering connection between the VPC and the on-premises network.

---

### Q16
**Task:** 3.4 · **Difficulty:** medium

A company registered its domain with a third-party registrar. It wants to use Amazon Route 53 as its DNS service while keeping the registration with the current registrar. Which steps are required?

- A. Transfer the domain to Route 53; DNS cannot be hosted separately from registration.
- B. Create a private hosted zone and associate it with a VPC.
- C. Create a CNAME record at the registrar that points to Route 53.
- D. Create a public hosted zone in Route 53 and update the domain's name server (NS) records at the registrar to the hosted zone's four name servers.

---

### Q17
**Task:** 2.2 · **Difficulty:** medium

An internal application runs on EC2 instances in private subnets and publishes a custom CloudWatch metric for its error rate. The company uses Route 53 failover records in a private hosted zone, and wants failover to the secondary environment when the error rate exceeds 5%. Which health check approach meets this requirement?

- A. An HTTP health check on the instances' private IP addresses from the global Route 53 health checkers
- B. A CloudWatch alarm on the error-rate metric and a Route 53 health check that monitors the alarm
- C. A TCP health check against the private hosted zone's name servers
- D. A calculated health check with no child health checks

---

### Q18
**Task:** 2.2 · **Difficulty:** medium

A company's storefront depends on three regional components, each with its own Route 53 health check. The storefront should be considered healthy as long as at least two of the three components are healthy. Which solution meets this requirement?

- A. A calculated health check that reports healthy when at least two of its three child health checks are healthy
- B. Three separate failover record sets, one per component
- C. A multivalue answer record with the three health checks
- D. A CloudWatch dashboard that shows the three health checks

---

### Q19
**Task:** 2.2 · **Difficulty:** easy

A company created Route 53 HTTP health checks for its public web servers. The servers are working, but every health check reports unhealthy. The servers' security group allows HTTP only from the company's office IP range. What is the MOST likely fix?

- A. Change the health checks to TCP.
- B. Enable string matching on the health checks.
- C. Allow inbound HTTP from the Route 53 health checker IP address ranges.
- D. Lower the failure threshold to 1.

---

### Q20
**Task:** 2.2 · **Difficulty:** medium

When a web application's backend database is down, its home page still returns HTTP 200 but shows the text "Service temporarily unavailable". The company wants Route 53 to fail over to another Region in this case. Which health check configuration meets this requirement?

- A. A TCP health check on port 443
- B. An HTTP health check with a 10-second request interval
- C. A health check that monitors the CloudWatch metric for ALB request count
- D. An HTTPS health check with string matching that looks for text that appears only on a working home page

---

### Q21
**Task:** 3.4 · **Difficulty:** easy

A company is enabling IPv6 for its website. Which Route 53 record type maps a hostname to an IPv6 address?

- A. A
- B. AAAA
- C. CNAME
- D. PTR

---

### Q22
**Task:** 3.4 · **Difficulty:** medium

A company uses a third-party SaaS e-commerce platform. The vendor asks the company to point shop.example.com at the vendor hostname stores.saasvendor.net, whose IP addresses change frequently. example.com is hosted in Route 53. Which record should the company create?

- A. A CNAME record for shop.example.com with the value stores.saasvendor.net
- B. An alias record for shop.example.com that targets stores.saasvendor.net
- C. An A record for shop.example.com with the vendor's current IP addresses
- D. An MX record for shop.example.com with the value stores.saasvendor.net

---

### Q23
**Task:** 3.4 · **Difficulty:** medium

A small application runs on a single EC2 instance with an Elastic IP address. The company wants app.example.com, hosted in Route 53, to resolve to the instance. Which record meets this requirement?

- A. An alias record that targets the instance's public DNS name
- B. A CNAME record at the zone apex that targets the instance
- C. An A record for app.example.com with the Elastic IP address as its value
- D. An NS record for app.example.com that points to the instance

---

### Q24
**Task:** 2.2 · **Difficulty:** hard

A company runs an active-active application in us-east-1 and eu-west-1, each behind an ALB. Users should go to the Region with the lowest latency, and if an entire Region's application fails, users should automatically go to the other Region. The company wants to avoid creating and paying for separate health checks. Which solution meets these requirements?

- A. Weighted alias records with equal weights and no health checks
- B. Geolocation alias records with a Default record for us-east-1
- C. Failover alias records with us-east-1 as primary
- D. Latency alias records for both ALBs with Evaluate target health set to Yes

---

### Q25
**Task:** 2.2 · **Difficulty:** medium

A Route 53 simple routing record for api.example.com contains the IP addresses of three EC2 instances. One instance fails, but some clients keep receiving its IP address and see errors. The company wants Route 53 to stop returning failed instances' addresses. Which change meets this requirement?

- A. Replace the simple record with multivalue answer records, one per instance, each with a health check.
- B. Add a health check to the existing simple routing record.
- C. Lower the TTL of the simple record to 1 second.
- D. Add a second simple record with the same name.

---

### Q26
**Task:** 3.4 · **Difficulty:** medium

A solutions architect is configuring Route 53 geolocation routing for a global website. Which statements about geolocation routing are correct? (Choose two.)

- A. When records overlap, Route 53 uses the most specific match, such as a US state record over a United States record over a North America record.
- B. Route 53 selects the record with the lowest network latency to the user.
- C. A Default record answers queries from locations that do not match any geolocation record.
- D. Route 53 selects the record whose resource is physically closest, adjusted by a bias.
- E. Geolocation routing can be configured only with Traffic Flow.

---

### Q27
**Task:** 4.4 · **Difficulty:** medium

A company has 40 weighted alias records that point to Application Load Balancers in several Regions. It currently pays for a separate Route 53 health check on each ALB. The company wants to keep failing over away from unhealthy ALBs while reducing Route 53 costs. Which solution meets these requirements?

- A. Replace the alias records with CNAME records that have health checks.
- B. Increase the health check interval from 10 seconds to 30 seconds and keep all health checks.
- C. Remove the separate health checks and set Evaluate target health to Yes on the alias records.
- D. Replace the health checks with a single calculated health check for all ALBs.

---

### Q28
**Task:** 3.4 · **Difficulty:** easy

In the fully qualified domain name api.www.example.com., which part is the second-level domain (SLD)?

- A. .com
- B. api
- C. www.example.com
- D. example.com

---

### Q29
**Task:** 3.4 · **Difficulty:** easy

A new team member asks what a Route 53 hosted zone is. Which description is correct?

- A. A VPC subnet where Route 53 runs DNS servers for the account
- B. A container for the records that define how traffic is routed for a domain and its subdomains
- C. A registration record that proves ownership of a domain
- D. A group of health checks that monitor the same application

---

### Q30
**Task:** 2.2 · **Difficulty:** medium

A company configured Route 53 failover routing with a primary non-alias A record pointing to a web server's IP address and a secondary record pointing to a backup server. During a test the primary web server was shut down, but Route 53 kept returning the primary record. What is the MOST likely cause?

- A. The secondary record must have a higher weight than the primary.
- B. No health check is associated with the primary record.
- C. The TTL of the primary record is too low.
- D. Failover routing works only in private hosted zones.

---

### Q31
**Task:** 2.2 · **Difficulty:** medium

A company runs its application behind an ALB in us-east-1 and keeps a scaled-down copy behind an ALB in us-west-2 for disaster recovery. Traffic must go to us-east-1 while it is healthy and switch to us-west-2 automatically otherwise. Which Route 53 configuration steps meet these requirements? (Choose two.)

- A. Create a failover alias record of type Primary that targets the us-east-1 ALB, with Evaluate target health set to Yes.
- B. Create a failover alias record of type Secondary that targets the us-west-2 ALB.
- C. Create a weighted record with weight 0 for the us-west-2 ALB.
- D. Create a geolocation Default record that targets the us-west-2 ALB.
- E. Create a multivalue answer record that contains both ALBs.

---

### Q32
**Task:** 3.4 · **Difficulty:** medium

A company uses the domain example.com for its public website. It also wants employees on EC2 instances inside its VPCs to resolve app.example.com to a private IP address, while internet users resolve app.example.com to a public endpoint. Which solution meets these requirements?

- A. Create two records with the same name in the public hosted zone and use geolocation routing.
- B. Use weighted routing in the public hosted zone with the private IP at weight 0.
- C. Create a Route 53 VPC Resolver inbound endpoint for the VPCs.
- D. Create a private hosted zone named example.com associated with the VPCs, in addition to the public hosted zone, and add app.example.com with the private IP to the private zone.

---

### Q33
**Task:** 4.4 · **Difficulty:** medium

An internal admin portal is used only by staff from one office and runs in a single AWS Region. Its Route 53 record uses latency-based routing with a single record. The company wants to reduce DNS query costs. Which change is MOST appropriate?

- A. Change the record to geolocation routing.
- B. Add a second latency record in another Region.
- C. Change the record to simple routing.
- D. Reduce the TTL of the record.

---

### Q34
**Task:** 2.2 · **Difficulty:** medium

A company runs a public-facing SMTP relay on EC2 instances and uses Route 53 failover records for it. The service does not speak HTTP. The company wants Route 53 to detect when the relay stops accepting connections on port 25. Which health check should be used?

- A. A TCP health check on port 25
- B. An HTTP health check on port 25 with string matching
- C. A calculated health check with no children
- D. An HTTPS health check on port 443

---

### Q35
**Task:** 3.4 · **Difficulty:** medium

A company uses weighted routing to send traffic to blue and green environments. It wants to temporarily stop sending any traffic to the green environment without deleting its record, so that it can be re-enabled quickly. Which action meets this requirement?

- A. Lower the TTL of the green record to 0.
- B. Change the green record to a failover secondary record.
- C. Set the weight of the green record to 0.
- D. Remove the health check from the green record.

---

### Q36
**Task:** 2.2 · **Difficulty:** medium

A company uses Route 53 failover routing for a public web application. Failover currently takes several minutes, and the company wants Route 53 to detect an unhealthy primary endpoint as quickly as possible. Which health check settings reduce the time to detect a failure? (Choose two.)

- A. Set the request interval to 10 seconds.
- B. Set the failure threshold to 1.
- C. Enable string matching.
- D. Enable the Invert health check status option.
- E. Enable latency measurement on the health check.

---

### Q37
**Task:** 3.4 · **Difficulty:** medium

A solutions architect is creating Route 53 alias records. Which of the following can be the target of an alias record? (Choose two.)

- A. The public DNS name of an EC2 instance
- B. An Amazon S3 bucket configured as a static website
- C. An Amazon API Gateway custom domain name
- D. An Amazon RDS DB instance endpoint
- E. The hostname of a server in an on-premises data center

---

### Q38
**Task:** 3.4 · **Difficulty:** medium

Account A owns a private hosted zone named internal.example.com. A VPC in Account B, in the same Region, needs to resolve records in that zone. Which solution meets this requirement?

- A. Copy all records into a new private hosted zone in Account B.
- B. Convert the zone to a public hosted zone.
- C. Peer the two VPCs; peering shares private hosted zones automatically.
- D. In Account A, authorize the association of Account B's VPC with the zone, then associate the VPC from Account B.

---

### Q39
**Task:** 3.4 · **Difficulty:** medium

A company uses geolocation routing with records for Europe and North America only. Users in South America report that the website does not resolve. Which change fixes the problem with the LEAST effort?

- A. Add a Default geolocation record that points to one of the existing endpoints.
- B. Switch to latency-based routing.
- C. Increase the TTL of the existing records.
- D. Add a health check to the Europe record.

---

### Q40
**Task:** 3.4 · **Difficulty:** hard

A company serves users from an AWS Region and from its own data center, which is not in AWS. It wants Route 53 to route each user to the nearer of the two locations by geographic distance, and to be able to shift the boundary later to send more users to AWS. Which solution meets these requirements?

- A. Latency-based routing with one record for the Region and one for the data center
- B. Geoproximity routing that uses the AWS Region for one record and the data center's latitude and longitude for the other, with bias to adjust the boundary
- C. Geolocation routing by country
- D. Weighted routing with weights adjusted monthly

---

### Q41
**Task:** 3.4 · **Difficulty:** medium

A company is creating a Route 53 VPC Resolver inbound endpoint so that on-premises DNS servers can resolve private hosted zones. The endpoint must remain available if one Availability Zone fails. How should the endpoint be configured?

- A. Create the endpoint with one IP address and enable Multi-AZ on it.
- B. Create two separate VPCs, each with one inbound endpoint.
- C. Specify IP addresses in subnets in at least two Availability Zones.
- D. Put the endpoint behind a Network Load Balancer.

---

### Q42
**Task:** 3.4 · **Difficulty:** hard

A company has 50 AWS accounts in AWS Organizations, each with VPCs that must resolve the on-premises domain corp.example.com. A networking account already has Direct Connect connectivity to the data center. The company wants to minimize the number of Resolver endpoints to manage. Which combination of steps meets these requirements? (Choose two.)

- A. Create an outbound endpoint in every VPC of every account.
- B. Create an outbound endpoint and a forwarding rule for corp.example.com in the networking account.
- C. Share the forwarding rule with the other accounts by using AWS Resource Access Manager, and associate it with their VPCs.
- D. Copy the on-premises records into a private hosted zone in each account.
- E. Use AWS Global Accelerator to route DNS queries to the data center.

---

### Q43
**Task:** 2.2 · **Difficulty:** medium

A company uses Route 53 failover routing between two non-alias A records that point to Elastic IP addresses. The health check detects a failure within 30 seconds, but many users keep reaching the failed endpoint for about an hour. What is the MOST likely reason, and how can it be improved?

- A. Route 53 waits for the hosted zone's SOA refresh interval; lower the SOA refresh value.
- B. Health checks propagate slowly; switch to calculated health checks.
- C. Failover records are cached by Route 53 for 1 hour; switch to weighted records.
- D. The records have a TTL of about 1 hour, so resolvers cache the old answer; lower the TTL on the failover records.

---

### Q44
**Task:** 3.4 · **Difficulty:** easy

A company registers a new domain name by using Amazon Route 53. What does Route 53 do automatically?

- A. It creates a public hosted zone for the domain and configures the domain to use the zone's name servers.
- B. It creates a private hosted zone and associates it with the default VPC.
- C. It creates alias records for all load balancers in the account.
- D. It creates a health check for the domain's root.

---

### Q45
**Task:** 2.2 · **Difficulty:** hard

Which statements about Route 53 health checks that monitor a public endpoint are correct? (Choose three.)

- A. Route 53 considers the endpoint healthy if more than 18% of the health checkers report it healthy.
- B. For HTTP and HTTPS checks, the endpoint must return a 2xx or 3xx status code.
- C. With string matching, the string must appear in the first 5,120 bytes of the response body.
- D. Route 53 global health checkers can reach endpoints at private IP addresses in any VPC.
- E. Only HTTP status code 200 is considered healthy.
- F. The only available request interval is 60 seconds.

---

### Q46
**Task:** 3.4 · **Difficulty:** medium

The example.com public hosted zone is managed by a central team. A development team wants to manage all records under dev.example.com in its own hosted zone in a different AWS account. Which solution meets this requirement?

- A. Create a CNAME record for dev.example.com in the example.com zone that points to the development account.
- B. Create a public hosted zone for dev.example.com in the development account, and add an NS record for dev.example.com in the example.com zone with the new zone's name servers.
- C. Create a private hosted zone for dev.example.com and share it with AWS RAM.
- D. Register dev.example.com as a separate domain.

---

### Q47
**Task:** 2.2 · **Difficulty:** medium

A company runs an active-active application in two Regions. It wants Route 53 to split traffic evenly between the Regions and automatically stop sending traffic to a Region whose application is unhealthy. Which solution meets these requirements?

- A. Simple routing with both ALB endpoints as values
- B. Failover routing with one Region as primary
- C. Weighted alias records with equal weights and Evaluate target health set to Yes
- D. Geolocation routing with a Default record

---

### Q48
**Task:** 4.4 · **Difficulty:** medium

A company has 100 Route 53 health checks on AWS endpoints. Each uses a 10-second request interval and latency measurement. A review shows that a 30-second interval is acceptable and nobody uses the latency graphs. The company wants to reduce health check costs. Which action meets this requirement?

- A. Change the checks to the standard 30-second interval and disable latency measurement.
- B. Replace all checks with calculated health checks.
- C. Change all checks to monitor CloudWatch alarms instead.
- D. Increase the TTL of all records that use the checks.

---

### Q49
**Task:** 3.4 · **Difficulty:** medium

A security team wants to prevent EC2 instances in its VPCs from resolving known malicious domains, and to log any attempts. Which solution meets this requirement with the LEAST operational overhead?

- A. Add deny rules for the malicious domains to the instances' security groups.
- B. Create a private hosted zone for each malicious domain with no records.
- C. Run a DNS filtering proxy on EC2 and set it in the DHCP options set.
- D. Use Route 53 Resolver DNS Firewall with a managed domain list and associate the rule group with the VPCs.

---

### Q50
**Task:** 2.2 · **Difficulty:** medium

A company wants a failover secondary record for www.example.com that is an alias to an Amazon S3 static website. In the Route 53 console the bucket does not appear as an alias target. The bucket is named example-static-site and has static website hosting enabled. What is the MOST likely cause?

- A. Alias records cannot target S3.
- B. The bucket name must match the record name, so the bucket must be named www.example.com.
- C. The bucket must be in us-east-1.
- D. The bucket must have versioning enabled.

---

### Q51
**Task:** 3.4 · **Difficulty:** medium

A company has 200 VPCs across 30 accounts. Each VPC must have the same private hosted zone associations, Resolver forwarding rules and DNS Firewall rule groups. The company wants to apply and update these settings centrally with the LEAST operational overhead. Which solution meets these requirements?

- A. Write a script that associates each resource with each VPC individually.
- B. Create a Route 53 VPC Resolver inbound endpoint in every VPC.
- C. Create a Route 53 Profile with the DNS settings, share it with AWS RAM, and associate it with the VPCs.
- D. Peer all VPCs to a central VPC that has the settings.

---

### Q52
**Task:** 2.2 · **Difficulty:** hard

A company must keep European users' traffic in Europe. European users should be served from eu-central-1, failing over to eu-west-1 if eu-central-1 is unhealthy. All other users go to us-east-1. Which Route 53 design meets these requirements?

- A. A geolocation record for Europe that is an alias to a failover record set (primary eu-central-1, secondary eu-west-1), plus a Default geolocation record for us-east-1
- B. Latency records for eu-central-1, eu-west-1 and us-east-1 with health checks
- C. Failover records with eu-central-1 as primary and us-east-1 as secondary
- D. Weighted records with 50% to eu-central-1 and 50% to eu-west-1, and a geolocation Default for us-east-1

---

### Q53
**Task:** 3.4 · **Difficulty:** hard

A company has a public hosted zone example.com that contains www.example.com. It also created a private hosted zone example.com, associated with its VPC, that contains only internal records. Now EC2 instances in the VPC get NXDOMAIN for www.example.com, while internet users resolve it correctly. Which action will let the instances resolve www.example.com?

- A. Lower the TTL of www.example.com in the public hosted zone.
- B. Add a www.example.com record to the private hosted zone.
- C. Create a Route 53 VPC Resolver inbound endpoint in the VPC.
- D. Delete www.example.com from the public hosted zone and recreate it.

---

### Q54
**Task:** 4.4 · **Difficulty:** medium

A company serves a static website through Amazon CloudFront. www.example.com is a CNAME to the distribution, and the zone apex example.com points to an A record for a small EC2 instance that only redirects visitors to www. The company wants to cut cost and operational overhead. Which solution meets these requirements?

- A. Keep the EC2 instance and change the CNAME to a weighted record.
- B. Create alias A records for both example.com and www.example.com that target the CloudFront distribution, and remove the EC2 instance.
- C. Create a CNAME record at the apex that points to the CloudFront distribution.
- D. Move the EC2 redirect to an Auto Scaling group behind an ALB.

---
