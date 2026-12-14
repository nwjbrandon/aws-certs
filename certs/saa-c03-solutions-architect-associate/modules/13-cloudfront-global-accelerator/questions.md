# Questions: Amazon CloudFront & AWS Global Accelerator

SAA-C03 · Module 13 · 44 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 3.4 · **Difficulty:** easy

A media company hosts product images and videos in an S3 bucket in us-east-1. Customers in Asia and Europe complain about slow page loads. The content changes rarely. Which solution improves performance for global users MOST cost-effectively?

- A. Place AWS Global Accelerator in front of the S3 bucket.
- B. Create an Amazon CloudFront distribution with the S3 bucket as the origin.
- C. Enable S3 Cross-Region Replication to buckets in Asia and Europe and use Route 53 latency routing.
- D. Enable S3 Transfer Acceleration on the bucket.

---

### Q2
**Task:** 1.2 · **Difficulty:** medium

A company serves a static website from a private S3 bucket through Amazon CloudFront. Security requires that the objects can be retrieved only through CloudFront, never directly from S3, and objects are encrypted with SSE-KMS. Which solution meets these requirements?

- A. Restrict the bucket policy to the CloudFront IP address ranges.
- B. Use the S3 static website endpoint as a custom origin and enable Block Public Access.
- C. Configure an Origin Access Identity (OAI) and keep the bucket public.
- D. Configure Origin Access Control (OAC) on the S3 origin and a bucket policy that allows the CloudFront service principal with a condition on the distribution's ARN, and allow the service principal to use the KMS key.

---

### Q3
**Task:** 3.4 · **Difficulty:** medium

An online game uses a custom UDP protocol. Players worldwide experience high latency and jitter connecting to game servers behind Network Load Balancers in two AWS Regions. Which solution improves performance?

- A. Use Amazon CloudFront with the NLBs as custom origins.
- B. Enable S3 Transfer Acceleration.
- C. Use Route 53 geolocation routing to the NLBs.
- D. Use AWS Global Accelerator with the NLBs as endpoints.

---

### Q4
**Task:** 1.2 · **Difficulty:** easy

Because of licensing agreements, a streaming company must prevent viewers in certain countries from accessing its video catalog delivered through Amazon CloudFront. What is the simplest way to meet this requirement?

- A. Use security groups on the origin to block the country IP ranges.
- B. Add a bucket policy on the S3 origin that denies requests from those countries.
- C. Enable CloudFront geographic restrictions with a blocklist of the countries.
- D. Configure Route 53 geolocation routing with no record for those countries.

---

### Q5
**Task:** 3.4 · **Difficulty:** easy

A developer fixed a bug in main.js and uploaded the new file to the S3 origin of a CloudFront distribution. Users still receive the old file, and the cache TTL is 24 hours. What should the developer do to make the change visible immediately?

- A. Enable S3 Versioning on the origin bucket.
- B. Change the price class of the distribution.
- C. Create a CloudFront invalidation for /main.js.
- D. Restart the CloudFront distribution.

---

### Q6
**Task:** 4.4 · **Difficulty:** medium

A company deploys front-end updates to CloudFront several times a day and currently invalidates /* after each deployment. The invalidation charges are increasing and some users behind corporate proxies still see stale files. Which approach should the solutions architect recommend?

- A. Set the default TTL to 0 for all objects.
- B. Switch the distribution to Price Class 100.
- C. Use versioned file names (for example app.3f9a1.js) and reference them from the HTML, invalidating only the HTML if needed.
- D. Create invalidations for each individual file instead of /*.

---

### Q7
**Task:** 2.1 · **Difficulty:** medium

A company runs a stateful TCP application in us-east-1 and eu-west-1 behind Application Load Balancers. Clients' firewalls allow only a fixed set of IP addresses, and the company needs to fail over between Regions in under a minute when a Region becomes unhealthy. Which solution meets these requirements?

- A. Amazon CloudFront with an origin group of the two ALBs
- B. Route 53 failover routing with a 60-second TTL
- C. AWS Global Accelerator with an endpoint group per Region containing the ALBs
- D. Elastic IP addresses attached to the ALBs

---

### Q8
**Task:** 3.4 · **Difficulty:** easy

Which statement correctly contrasts unicast and anycast IP addressing?

- A. Unicast addresses are always assigned by DNS round robin.
- B. With unicast, all edge locations share one IP; with anycast, each edge has a unique IP.
- C. With anycast, multiple servers advertise the same IP address and clients are routed to the nearest one; with unicast, one IP address identifies one server.
- D. Anycast works only for IPv6 addresses.

---

### Q9
**Task:** 3.4 · **Difficulty:** medium

Which statements about AWS Global Accelerator are correct? (Choose two.)

- A. It provides two static anycast IP addresses that act as a fixed entry point for the application.
- B. It requires the application to be deployed in at least three Regions.
- C. It supports both TCP and UDP traffic.
- D. It caches static content at edge locations.
- E. It can use an S3 bucket as an endpoint.

---

### Q10
**Task:** 1.2 · **Difficulty:** medium

A company puts Amazon CloudFront in front of an internet-facing Application Load Balancer that serves a web application. The ALB must stay internet-facing for now, but it must accept only requests that come through the company's own CloudFront distribution. Which combination of steps meets this requirement? (Choose two.)

- A. Use AWS Global Accelerator in front of the ALB and point CloudFront to the accelerator.
- B. Configure CloudFront to add a secret custom header to origin requests, and add an ALB listener rule or AWS WAF rule that allows only requests with that header.
- C. Enable ALB access logs and have a script update network ACLs to block IP addresses that are not CloudFront's.
- D. Restrict the ALB security group's inbound rule to the CloudFront managed prefix list.
- E. Attach an origin access control (OAC) to the ALB origin.

---

### Q11
**Task:** 1.2 · **Difficulty:** medium

A company uses CloudFront with a public, internet-facing ALB as a custom origin and cannot move to private origins yet. It wants to ensure that requests reach the ALB only through its CloudFront distribution. Which combination of steps should the solutions architect take? (Choose two.)

- A. Configure CloudFront to add a secret custom header to origin requests and have an ALB listener rule (or AWS WAF) reject requests without it.
- B. Allow inbound traffic to the ALB security group only from the AWS-managed prefix list for CloudFront origin-facing servers.
- C. Enable Origin Access Control for the ALB origin.
- D. Enable geo restriction for all countries except the company's.
- E. Attach an Elastic IP address to the ALB and allowlist it in CloudFront.

---

### Q12
**Task:** 4.4 · **Difficulty:** medium

A startup's audience is located almost entirely in the United States and Europe. It wants to lower the cost of its CloudFront distribution while still serving the occasional visitor from other continents. What should it do?

- A. Lower the TTL so fewer objects are cached.
- B. Enable geo restriction to block all countries outside the US and Europe.
- C. Use AWS Global Accelerator instead of CloudFront.
- D. Select Price Class 100 for the distribution.

---

### Q13
**Task:** 2.1 · **Difficulty:** medium

A company has a read-heavy application in us-east-1 that stores frequently updated JSON documents in S3. A new analytics team in ap-northeast-1 needs low-latency reads of the latest documents within seconds of changes. Which solution is MOST appropriate?

- A. Enable S3 Transfer Acceleration on the bucket.
- B. Configure S3 Cross-Region Replication to a bucket in ap-northeast-1 and have the team read locally.
- C. Use AWS Global Accelerator in front of the S3 bucket.
- D. Put CloudFront in front of the us-east-1 bucket with a 24-hour TTL.

---

### Q14
**Task:** 3.4 · **Difficulty:** medium

Which scenarios are better served by AWS Global Accelerator than by Amazon CloudFront? (Choose two.)

- A. Blocking viewers from embargoed countries for a media site
- B. An HTTP API that must expose static IP addresses so partners can allowlist them, with deterministic failover between Regions
- C. A VoIP application using UDP that needs consistent low latency for global users
- D. A website serving cacheable images and videos to global users
- E. Distributing software downloads with high cache hit ratio

---

### Q15
**Task:** 2.1 · **Difficulty:** medium

A company serves a website through CloudFront from an S3 bucket in us-east-1. It wants the site to keep serving content if the primary bucket becomes unavailable. Which solution provides automatic failover with the LEAST operational overhead?

- A. Use Route 53 failover routing between the two buckets.
- B. Replicate the bucket to us-west-2 with S3 CRR and configure a CloudFront origin group with the us-east-1 bucket as primary and the us-west-2 bucket as secondary.
- C. Increase the default TTL to 1 year so content is always cached.
- D. Use AWS Global Accelerator with the two buckets as endpoints.

---

### Q16
**Task:** 1.2 · **Difficulty:** medium

A company sells online training videos. Only paying subscribers should be able to watch all videos in a course for 24 hours, delivered through CloudFront. The company does not want to change every video URL. Which solution meets these requirements?

- A. Use CloudFront signed cookies with a custom policy that covers the course path and expires after 24 hours.
- B. Use CloudFront signed URLs for each video.
- C. Enable CloudFront geo restriction for subscriber countries.
- D. Generate S3 pre-signed URLs for each video.

---

### Q17
**Task:** 1.2 · **Difficulty:** easy

A company wants to use its own domain name (www.example.com) with HTTPS on a CloudFront distribution. Where must the AWS Certificate Manager (ACM) certificate be requested or imported?

- A. In the US East (N. Virginia) us-east-1 Region
- B. In the Region closest to most viewers
- C. In the same Region as the origin S3 bucket
- D. In every Region where viewers are located

---

### Q18
**Task:** 3.4 · **Difficulty:** hard

A company runs a multiplayer game in which a matchmaking service must direct each player to a specific game session on a specific EC2 instance and port, across several Regions. Players connect over UDP. Which solution meets these requirements?

- A. Route 53 geoproximity routing with weighted records per instance
- B. AWS Global Accelerator custom routing accelerator with the EC2 instances in VPC subnet endpoints
- C. Amazon CloudFront with Lambda@Edge routing logic
- D. AWS Global Accelerator standard accelerator with NLB endpoints

---

### Q19
**Task:** 2.1 · **Difficulty:** medium

A company uses AWS Global Accelerator with endpoint groups in us-east-1 and eu-west-1. It plans a blue/green style migration in which 10% of global traffic is shifted to eu-west-1 first, then more over time. Which feature should be used?

- A. Route 53 multivalue answer routing
- B. Client affinity set to source IP
- C. Traffic dials on the endpoint groups
- D. CloudFront origin groups

---

### Q20
**Task:** 3.4 · **Difficulty:** easy

Which types of endpoints can be attached to an AWS Global Accelerator standard accelerator? (Choose two.)

- A. Amazon CloudFront distribution
- B. Amazon DynamoDB table
- C. Application Load Balancer
- D. Elastic IP address
- E. Amazon S3 bucket

---

### Q21
**Task:** 1.2 · **Difficulty:** medium

A company's web application behind CloudFront is targeted by SQL injection attempts and HTTP floods from bots. Which solution protects the application at the edge with the LEAST operational overhead?

- A. Deploy a fleet of EC2 instances running a third-party WAF behind the ALB.
- B. Enable CloudFront geo restriction for all countries.
- C. Use network ACLs on the origin subnets to block attacker IPs manually.
- D. Associate an AWS WAF web ACL with the CloudFront distribution using managed rule groups and a rate-based rule.

---

### Q22
**Task:** 3.4 · **Difficulty:** medium

A company's CloudFront distribution has a low cache hit ratio. Analysis shows that the cache policy includes all query strings, all cookies and the User-Agent header in the cache key, although the origin returns the same content regardless of these values. What should the solutions architect do to improve the cache hit ratio?

- A. Enable origin failover with an origin group.
- B. Create an invalidation for /* every hour.
- C. Switch to Price Class 100.
- D. Change the cache policy to include only the query strings, headers and cookies that actually change the response.

---

### Q23
**Task:** 2.1 · **Difficulty:** hard

A company runs an HTTP API in two Regions behind ALBs. Currently Route 53 latency-based routing is used, but during a recent Regional outage some clients kept sending traffic to the failed Region for several minutes because of cached DNS answers. Which solution reduces failover time the MOST?

- A. Add a CloudFront distribution with a 1-day TTL in front of the API.
- B. Lower the Route 53 record TTL to 1 second.
- C. Use Route 53 failover routing instead of latency routing.
- D. Put AWS Global Accelerator in front of both ALBs so clients use static anycast IPs and traffic is shifted by health checks.

---

### Q24
**Task:** 3.4 · **Difficulty:** medium

A company serves both static assets and a dynamic API from the same domain through CloudFront. Static assets are in S3 and the API runs on an ALB. Requests to /api/* must never be cached and must forward all headers, while assets must be cached for a week. How should the distribution be configured?

- A. Create two origins and two cache behaviors: /api/* pointing to the ALB with the CachingDisabled policy and an all-viewer origin request policy, and the default behavior pointing to S3 with a long TTL cache policy.
- B. Set the default TTL to 0 for the whole distribution and rely on browser caching for assets.
- C. Create two distributions with the same alternate domain name.
- D. Use Lambda@Edge to rewrite all /api/* requests to S3.

---

### Q25
**Task:** 1.2 · **Difficulty:** medium

A company currently uses an Origin Access Identity (OAI) for a CloudFront distribution with an S3 origin. It now needs to encrypt the bucket with SSE-KMS and allow uploads through CloudFront using PUT. What should the solutions architect do?

- A. Switch the origin to the S3 static website endpoint.
- B. Migrate from OAI to Origin Access Control (OAC) and update the bucket policy and KMS key policy for the CloudFront service principal.
- C. Keep the OAI and add the OAI to the KMS key policy.
- D. Make the bucket public and use SSE-S3.

---

### Q26
**Task:** 4.4 · **Difficulty:** medium

A company serves 500 TB per month of video from EC2 instances in one Region directly to the internet. Data transfer out costs are high and most viewers request the same popular videos. Which solution reduces costs the MOST while improving performance?

- A. Use AWS Global Accelerator in front of the instances.
- B. Move the instances to a Region closer to most viewers.
- C. Add more EC2 instances in an Auto Scaling group.
- D. Serve the videos through Amazon CloudFront with the EC2 fleet (or an S3 bucket) as origin.

---

### Q27
**Task:** 3.4 · **Difficulty:** medium

A company wants to restrict access to its CloudFront-served site in one country, but only for the /promotions/* path, and needs to log blocked requests. Geo restriction applies to the whole distribution. What should be used instead?

- A. Route 53 geolocation routing for the promotions path
- B. An S3 bucket policy denying requests by country
- C. A second distribution with geo restriction enabled for the promotions content only
- D. An AWS WAF web ACL on the distribution with a geo match rule scoped to the /promotions/ URI path

---

### Q28
**Task:** 2.1 · **Difficulty:** medium

An IoT company's devices send telemetry over MQTT (TCP) to brokers in three Regions. Devices have hard-coded IP addresses that cannot easily be changed in the field. The company needs the ability to move traffic between Regions without updating devices. Which solution meets these requirements?

- A. Use CloudFront in front of the brokers.
- B. Use AWS Global Accelerator and configure devices with the accelerator's static IP addresses.
- C. Assign Elastic IP addresses to brokers in one Region and remap them during failover.
- D. Use Route 53 weighted records.

---

### Q29
**Task:** 3.4 · **Difficulty:** easy

Which statement about Amazon CloudFront origins is correct?

- A. An origin can be an S3 bucket, an Application Load Balancer, an EC2 instance, or any HTTP server, including servers on premises.
- B. Origins must be in the same AWS account as the distribution.
- C. Origins must support UDP.
- D. Only S3 buckets in us-east-1 can be used as origins.

---

### Q30
**Task:** 1.2 · **Difficulty:** hard

A static website uses the S3 static website endpoint as a CloudFront custom origin because it relies on S3 website redirect rules. Security wants to prevent users from bypassing CloudFront and reading content directly from the website endpoint. What can be done?

- A. Configure CloudFront to send a secret Referer (or custom) header and add a bucket policy that allows s3:GetObject only when that header value is present.
- B. Enable CloudFront geo restriction.
- C. Turn on S3 Block Public Access for the bucket.
- D. Enable OAC on the website endpoint origin.

---

### Q31
**Task:** 4.4 · **Difficulty:** medium

A small company runs a marketing website with unpredictable traffic spikes and occasional DDoS attempts. Finance wants a predictable monthly bill for the CDN, web application firewall and DNS, with no overage charges. Which option meets this requirement?

- A. Use pay-as-you-go pricing with Price Class 100.
- B. Subscribe the distribution to a CloudFront flat-rate pricing plan.
- C. Purchase a CloudFront Security Savings Bundle for 3 years.
- D. Use AWS Global Accelerator with Shield Advanced.

---

### Q32
**Task:** 3.4 · **Difficulty:** hard

A company wants to point its apex domain example.com to a CloudFront distribution using a DNS provider that does not support alias or CNAME-flattening records, so it needs A records with fixed IP addresses. The company wants to keep CloudFront caching. Which solution meets this requirement?

- A. Put AWS Global Accelerator in front of CloudFront.
- B. Use the IP addresses returned by resolving the distribution's domain name today.
- C. Request a CloudFront anycast static IP list for the apex domain use case and create A records pointing to those IPs.
- D. Assign an Elastic IP address to the distribution.

---

### Q33
**Task:** 3.4 · **Difficulty:** medium

A company is choosing between Amazon CloudFront and AWS Global Accelerator for a new global application. Which characteristics do both services share? (Choose two.)

- A. They both cache content at edge locations.
- B. They use the AWS global network and edge locations to improve performance for global users.
- C. They both support UDP traffic.
- D. They both provide two static IP addresses by default.
- E. They are protected by AWS Shield Standard automatically.

---

### Q34
**Task:** 2.1 · **Difficulty:** medium

A web application in a single Region suffers from slow response times for users in other continents. Most pages are personalized and cannot be cached, but they are served over HTTPS. The company wants to improve performance without re-architecting or deploying to other Regions. Which solution is MOST appropriate?

- A. Enable S3 Transfer Acceleration.
- B. Deploy a read replica database in each continent.
- C. Put a CloudFront distribution in front of the application with caching disabled for dynamic paths.
- D. Use Route 53 geolocation routing.

---

### Q35
**Task:** 1.2 · **Difficulty:** easy

A company wants all viewers of its CloudFront distribution to use HTTPS. Viewers who request HTTP URLs should still reach the site. Which setting meets this requirement?

- A. Enable field-level encryption.
- B. Set the origin protocol policy to HTTPS Only.
- C. Set the viewer protocol policy to HTTPS Only.
- D. Set the viewer protocol policy to Redirect HTTP to HTTPS.

---

### Q36
**Task:** 2.1 · **Difficulty:** hard

A company runs a stateful web application in two Regions behind ALBs accessed through AWS Global Accelerator. Users report being logged out when their requests occasionally go to different endpoints. Which change resolves this with the LEAST effort?

- A. Enable client affinity (source IP) on the Global Accelerator listener.
- B. Enable sticky sessions on CloudFront.
- C. Replace the ALBs with NLBs.
- D. Set traffic dials for both Regions to 50%.

---

### Q37
**Task:** 1.2 · **Difficulty:** medium

A company uses CloudFront to deliver a sign-up form. The credit card number field must be encrypted at the edge so that only a specific back-end payment service can decrypt it, even though other services along the path handle the request. Which feature should be used?

- A. CloudFront field-level encryption with a public key, where only the payment service holds the private key
- B. SSE-KMS on the origin bucket
- C. AWS WAF SQL injection rules
- D. HTTPS between viewers and CloudFront

---

### Q38
**Task:** 3.4 · **Difficulty:** medium

Which statements about CloudFront invalidations are correct? (Choose two.)

- A. An invalidation path can include a wildcard, such as /images/*.
- B. A monthly allowance of invalidation paths is free, after which each path is charged.
- C. Invalidations delete the objects from the S3 origin.
- D. Invalidations also clear copies cached in users' browsers.
- E. Invalidations are required whenever a new object with a new name is added to the origin.

---

### Q39
**Task:** 2.1 · **Difficulty:** medium

A company hosts a static site in an S3 bucket behind CloudFront. During a traffic spike of 50,000 requests per second, the company wants to make sure the S3 origin receives as few requests as possible. Which CloudFront features help reduce origin load? (Choose two.)

- A. Enable origin failover with an origin group.
- B. Disable compression.
- C. Enable Origin Shield in the Region closest to the origin.
- D. Use the Price Class 100 setting.
- E. Use cache policies with appropriately long TTLs and a minimal cache key.

---

### Q40
**Task:** 1.2 · **Difficulty:** medium

A company exposes an internal ALB to global users through AWS Global Accelerator. Which security benefit does this design provide?

- A. Global Accelerator encrypts all traffic automatically using customer KMS keys.
- B. Global Accelerator caches responses, so the ALB is not exposed to most requests.
- C. The ALB can remain internal with no public IP, while clients reach it through the accelerator's static IPs over the AWS network.
- D. Global Accelerator inspects HTTP requests for SQL injection.

---

### Q41
**Task:** 3.4 · **Difficulty:** hard

A company runs an e-commerce site behind CloudFront with a single ALB origin in us-east-1. It wants the site to remain available if the ALB in us-east-1 fails, using a standby deployment in us-west-2. Checkout pages use POST requests. Which solution provides failover for all request types?

- A. Front the two ALBs with Route 53 failover records (or Global Accelerator) and use that single hostname as the CloudFront origin.
- B. Increase the CloudFront TTL so cached checkout pages are served during failure.
- C. Configure a CloudFront origin group with the two ALBs.
- D. Enable Origin Shield in us-west-2.

---

### Q42
**Task:** 4.4 · **Difficulty:** easy

A company serves content from S3 to users only through CloudFront. Which data transfer is free of charge in this architecture?

- A. Data transferred from CloudFront to viewers on the internet
- B. Data transferred from the S3 origin to CloudFront edge locations
- C. HTTPS requests from viewers
- D. Invalidation paths beyond 1,000 per month

---

### Q43
**Task:** 3.4 · **Difficulty:** medium

A financial trading platform has users in Asia connecting over TCP to a matching engine in eu-central-1. Users experience variable latency due to internet routing. The platform must stay in one Region. Which solution reduces latency variability?

- A. Use Route 53 latency-based routing.
- B. Deploy AWS Global Accelerator with the matching engine's NLB as the endpoint.
- C. Deploy CloudFront in front of the NLB.
- D. Add a second Region in Asia.

---

### Q44
**Task:** 1.2 · **Difficulty:** medium

A company stores static assets in an S3 bucket owned by Account A and serves them through a CloudFront distribution in Account B using OAC. Requests fail with 403 errors. Which change fixes the issue?

- A. In Account A, update the bucket policy to allow s3:GetObject for the cloudfront.amazonaws.com service principal with AWS:SourceArn set to Account B's distribution ARN.
- B. Create an IAM role in Account B and attach it to the distribution.
- C. Make the bucket public and keep OAC enabled.
- D. Enable S3 Transfer Acceleration on the bucket.

---
