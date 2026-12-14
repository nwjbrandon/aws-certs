# Answers: Amazon CloudFront & AWS Global Accelerator

SAA-C03 · Module 13 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** CloudFront caches static content at edge locations close to viewers, lowering latency and reducing requests and data transfer from the origin.

**Why not the others:**
- A: Global Accelerator does not support S3 buckets as endpoints and does not cache content.
- C: This works but stores full copies in extra Regions and adds complexity; caching rarely changing content at the edge is cheaper.
- D: Transfer Acceleration speeds long-distance uploads and downloads to one bucket but does not cache; for repeated reads of static content CloudFront is cheaper and faster.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html

---

### Q2
**Answer:** D

**Why D:** OAC signs CloudFront's requests to S3, supports SSE-KMS, and a bucket policy restricted by AWS:SourceArn ensures only that distribution can read the bucket.

**Why not the others:**
- A: CloudFront IP ranges are shared by all customers, so other distributions could still read the bucket.
- B: The website endpoint only serves public content, so Block Public Access would break it, and it cannot use OAC.
- C: OAI is legacy and does not support SSE-KMS; keeping the bucket public allows direct access.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html

---

### Q3
**Answer:** D

**Why D:** Global Accelerator supports UDP and routes players onto the AWS global network at the nearest edge location, then to the closest healthy Regional endpoint, reducing latency and jitter.

**Why not the others:**
- A: CloudFront only supports HTTP(S)-based traffic, not a custom UDP protocol.
- B: Transfer Acceleration applies only to S3 transfers.
- C: DNS routing chooses a Region but the traffic still traverses the public internet.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/what-is-global-accelerator.html

---

### Q4
**Answer:** C

**Why C:** CloudFront geo restriction blocks requests from viewers in the listed countries and returns 403 at the edge, with a single distribution setting.

**Why not the others:**
- A: Origins see CloudFront edge IPs, not viewer IPs; security groups can't block by viewer country.
- B: S3 bucket policies cannot evaluate viewer country, and requests arrive from CloudFront, not viewers.
- D: DNS answers can be bypassed with other resolvers, and CloudFront would still serve cached content.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/georestrictions.html

---

### Q5
**Answer:** C

**Why C:** An invalidation removes the object from edge caches so the next request fetches the new version from the origin.

**Why not the others:**
- A: Versioning keeps prior versions in S3 but does not affect CloudFront caches.
- B: Price class affects which edge locations are used, not cache contents.
- D: Distributions cannot be restarted, and disabling and enabling does not clear caches quickly.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html

---

### Q6
**Answer:** C

**Why C:** Versioned names make new files distinct cache keys, so no invalidation is required for assets and browser or proxy caches cannot serve stale versions. AWS recommends this for frequent updates.

**Why not the others:**
- A: This forces every request to the origin, defeating caching and increasing cost and latency.
- B: Price class does not affect invalidation costs or staleness.
- D: More paths increases charges beyond the free monthly allowance and still leaves proxy caches stale.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/UpdatingExistingObjects.html

---

### Q7
**Answer:** C

**Why C:** Global Accelerator provides two static anycast IPs that never change and uses health checks to shift traffic between Regional endpoint groups quickly, without DNS TTL delays.

**Why not the others:**
- A: CloudFront origin failover applies to GET/HEAD/OPTIONS and does not provide a small fixed set of IPs by default; it is also not suited to non-HTTP TCP.
- B: DNS failover depends on client caching of records and does not give static IP addresses.
- D: ALBs do not support Elastic IP addresses, and EIPs alone do not provide cross-Region failover.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/introduction-how-it-works.html

---

### Q8
**Answer:** C

**Why C:** Anycast lets the network choose the closest location for a shared IP, which Global Accelerator uses at AWS edge locations.

**Why not the others:**
- A: Unicast is about a one-to-one mapping, not DNS.
- B: This reverses the definitions.
- D: Anycast is used with both IPv4 and IPv6.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/introduction-how-it-works.html

---

### Q9
**Answer:** A, C

**Why A, C:**
- A: Each accelerator gets two static IPv4 addresses (and optionally IPv6) served from independent network zones.
- C: Listeners can be TCP or UDP, so it works for gaming, IoT and VoIP as well as HTTP.

**Why not the others:**
- B: One Region is enough; multiple Regions are optional.
- D: Global Accelerator does not cache; that is CloudFront.
- E: Endpoints are ALB, NLB, EC2 instances and Elastic IP addresses.

**Ref:** https://aws.amazon.com/global-accelerator/faqs/

---

### Q10
**Answer:** B, D

**Why B, D:** The managed prefix list limits the ALB to CloudFront's origin-facing IP addresses, and the secret header proves the request came from this company's distribution rather than any other CloudFront distribution. Together they are the standard way to lock an internet-facing ALB to CloudFront. Since November 2024, CloudFront VPC origins can reach an internal ALB instead, but the requirement keeps the ALB internet-facing.

**Why not the others:**
- A: Global Accelerator adds a second edge service and cost, and it does not restrict who can reach the ALB.
- C: A script that maintains NACLs is fragile, NACLs have small rule limits, and CloudFront IP ranges change.
- E: OAC signs requests to S3, Lambda function URLs and some other AWS origins; it is not supported for ALB origins.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/restrict-access-to-load-balancer.html

---

### Q11
**Answer:** A, B

**Why A, B:**
- A: The prefix list alone allows any CloudFront distribution; the secret header ties requests to this distribution.
- B: This blocks traffic that does not come from CloudFront edge servers.

**Why not the others:**
- C: OAC is for S3 (and some other AWS origins such as Lambda function URLs and MediaStore), not ALBs.
- D: Geo restriction filters viewers, not direct requests to the origin.
- E: ALBs do not support Elastic IP addresses, and CloudFront has no such allowlist.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/restrict-access-to-load-balancer.html

---

### Q12
**Answer:** D

**Why D:** Price Class 100 uses only edge locations in the lowest-cost areas (North America, Europe, Israel). Viewers elsewhere are still served, just from a farther edge.

**Why not the others:**
- A: Lower TTLs increase origin requests and cost.
- B: That would block occasional visitors, which is not desired.
- C: Global Accelerator adds hourly and premium transfer charges and does not cache.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PriceClass.html

---

### Q13
**Answer:** B

**Why B:** CRR maintains a near real-time full copy in the target Region, suiting dynamic content needed with low latency in a specific Region.

**Why not the others:**
- A: This speeds individual transfers but each read still goes to us-east-1.
- C: S3 is not a supported Global Accelerator endpoint.
- D: Cached copies would be stale for up to a day; CloudFront is best for static, cacheable content.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html

---

### Q14
**Answer:** B, C

**Why B, C:**
- B: Global Accelerator provides two fixed anycast IPs and health-check based Regional failover.
- C: Global Accelerator handles UDP and routes over the AWS backbone; CloudFront is HTTP(S) only.

**Why not the others:**
- A: CloudFront geo restriction handles this.
- D: Caching at the edge is CloudFront's strength.
- E: CloudFront caches downloads at edge locations.

**Ref:** https://aws.amazon.com/global-accelerator/faqs/

---

### Q15
**Answer:** B

**Why B:** Origin groups let CloudFront retry a request to the secondary origin when the primary returns configured error codes or times out, and CRR keeps the secondary up to date.

**Why not the others:**
- A: CloudFront needs an origin, and switching origins via DNS is slower and more complex than origin failover.
- C: Long TTLs cannot guarantee every object is cached at every edge, and they block updates.
- D: S3 buckets are not Global Accelerator endpoints.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/high_availability_origin_failover.html

---

### Q16
**Answer:** A

**Why A:** Signed cookies grant access to multiple files (for example /courses/123/*) without changing URLs, and the custom policy sets the expiry.

**Why not the others:**
- B: Signed URLs work per file and change each URL, which the company wants to avoid.
- C: Geo restriction is country-based, not subscriber-based.
- D: Pre-signed URLs go directly to S3, bypassing CloudFront, and require changing every URL.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-choosing-signed-urls-cookies.html

---

### Q17
**Answer:** A

**Why A:** CloudFront only uses ACM certificates from us-east-1, regardless of where the origin runs.

**Why not the others:**
- B: Viewer location does not matter for CloudFront certificates.
- C: CloudFront is global and reads certificates only from us-east-1.
- D: Certificates are not deployed per viewer Region.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cnames-and-https-requirements.html

---

### Q18
**Answer:** B

**Why B:** Custom routing accelerators map listener ports deterministically to specific EC2 instance IPs and ports, letting the matchmaker steer players to an exact session while traffic uses the AWS backbone.

**Why not the others:**
- A: DNS cannot map individual sessions to ports and adds caching delays.
- C: CloudFront doesn't carry UDP game traffic.
- D: A standard accelerator chooses the closest healthy endpoint; it cannot route a user to a specific instance and port chosen by application logic.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/work-with-custom-routing-accelerators.html

---

### Q19
**Answer:** C

**Why C:** Traffic dials control the percentage of traffic sent to each Regional endpoint group, enabling gradual shifts.

**Why not the others:**
- A: This returns multiple healthy records at random; it does not apply to Global Accelerator traffic.
- B: Client affinity keeps a client on the same endpoint; it doesn't set Regional percentages.
- D: Origin groups are a CloudFront failover feature.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoint-groups-traffic-dial.html

---

### Q20
**Answer:** C, D

**Why C, D:**
- C: ALBs (internet-facing or internal) are supported endpoints.
- D: Elastic IP addresses are supported endpoints.

**Why not the others:**
- A: A distribution is not a Global Accelerator endpoint.
- B: DynamoDB tables are not network endpoints for accelerators.
- E: S3 buckets are not supported endpoints.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoints.html

---

### Q21
**Answer:** D

**Why D:** AWS WAF integrates with CloudFront to inspect requests at edge locations; managed rules cover SQL injection, and rate-based rules limit floods, while Shield Standard is automatically included.

**Why not the others:**
- A: This adds significant operational overhead and filters traffic only after it reaches the Region.
- B: Geo restriction cannot detect SQL injection.
- C: Manual NACL updates are slow and origin sees CloudFront IPs, not attacker IPs.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/cloudfront-features.html

---

### Q22
**Answer:** D

**Why D:** Every value in the cache key creates a separate cached object. Removing unnecessary values lets more requests share the same cached object.

**Why not the others:**
- A: Failover improves availability, not cache efficiency.
- B: Invalidations empty caches and reduce hit ratio.
- C: Fewer edge locations does not fix a fragmented cache key.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cache-hit-ratio.html

---

### Q23
**Answer:** D

**Why D:** Clients always connect to the same two IPs, and Global Accelerator moves traffic to healthy endpoints within seconds, independent of DNS caching.

**Why not the others:**
- A: Caching dynamic API responses for a day is incorrect, and CloudFront origin failover only retries GET/HEAD/OPTIONS.
- B: Many clients and resolvers ignore very low TTLs, and lookups still add latency; failover is not deterministic.
- C: Failover routing still relies on DNS answers that clients may cache.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/introduction-benefits-of-migrating.html

---

### Q24
**Answer:** A

**Why A:** Cache behaviors match path patterns and each can have its own origin, cache policy and origin request policy, so one distribution serves both workloads.

**Why not the others:**
- B: This sends all asset requests to S3, increasing latency and cost.
- C: An alternate domain name can be associated with only one distribution at a time.
- D: The API runs on the ALB; rewriting to S3 breaks it.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html

---

### Q25
**Answer:** B

**Why B:** OAC supports SSE-KMS, PUT/POST/DELETE requests and all Regions, whereas OAI does not support SSE-KMS. AWS recommends OAC.

**Why not the others:**
- A: The website endpoint doesn't support uploads via PUT or private access.
- C: OAI does not support SSE-KMS-encrypted objects.
- D: This removes the requirement for private access and SSE-KMS.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html

---

### Q26
**Answer:** D

**Why D:** CloudFront caches popular content at the edge, so the origin serves far fewer bytes. Data transfer from AWS origins to CloudFront is free, and CloudFront edge rates are lower than direct EC2 internet egress at volume.

**Why not the others:**
- A: Global Accelerator adds a premium per-GB charge and does not reduce origin egress because it doesn't cache.
- B: This may help latency for some viewers but does not reduce data transfer volume.
- C: More instances serve more traffic but don't reduce data transfer costs.

**Ref:** https://aws.amazon.com/cloudfront/pricing/

---

### Q27
**Answer:** D

**Why D:** AWS WAF rules can combine conditions (country and URI path) and log matched requests, giving finer control than distribution-wide geo restriction.

**Why not the others:**
- A: DNS has no visibility into URL paths.
- B: S3 cannot evaluate viewer country.
- C: This works but adds a separate distribution and domain to manage; WAF can do it on the existing distribution.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-type-geo-match.html

---

### Q28
**Answer:** B

**Why B:** The accelerator's anycast IPs stay the same while endpoint groups and weights behind them can change, so traffic can move between Regions without touching devices.

**Why not the others:**
- A: CloudFront does not carry MQTT over raw TCP.
- C: Elastic IP addresses are Regional and cannot be moved to another Region.
- D: Devices use hard-coded IPs, not DNS names.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/introduction-benefits-of-migrating.html

---

### Q29
**Answer:** A

**Why A:** CloudFront supports S3 and custom HTTP origins, which can be AWS resources or external servers.

**Why not the others:**
- B: Custom origins can be anywhere, and S3 origins can be cross-account with appropriate policies.
- C: CloudFront talks to origins over HTTP(S).
- D: Buckets in any Region can be origins.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistS3AndCustomOrigins.html

---

### Q30
**Answer:** A

**Why A:** The website endpoint can't use OAC, so a shared secret header checked by the bucket policy is the common way to limit direct access. Alternatively, move redirects to CloudFront Functions and switch to the REST endpoint with OAC.

**Why not the others:**
- B: Geo restriction limits viewers by country and does not stop direct S3 access.
- C: The website endpoint serves only public content; blocking public access breaks the site.
- D: OAC works with the S3 REST endpoint, not website endpoints.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistS3AndCustomOrigins.html

---

### Q31
**Answer:** B

**Why B:** Flat-rate plans bundle CloudFront, AWS WAF and DDoS protection, Route 53 DNS and log ingestion for a fixed monthly price with no overage charges, regardless of traffic spikes or attacks.

**Why not the others:**
- A: Price class lowers per-GB rates but costs still vary with traffic.
- C: The savings bundle discounts usage-based charges in exchange for a commitment but still bills for usage.
- D: This does not provide a CDN and adds variable costs plus a large Shield Advanced subscription.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/flat-rate-pricing-plan.html

---

### Q32
**Answer:** C

**Why C:** CloudFront can provide a dedicated anycast static IP list (3 IPs for apex domains) that can be used in plain A records, while the distribution keeps caching. It requires the all-edge-locations price class.

**Why not the others:**
- A: CloudFront distributions are not Global Accelerator endpoints.
- B: CloudFront edge IPs change frequently and are shared; hard-coding them will break.
- D: Elastic IP addresses can't be attached to CloudFront distributions.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/request-static-ips.html

---

### Q33
**Answer:** B, E

**Why B, E:**
- B: Both bring user traffic onto the AWS backbone at a nearby edge location.
- E: Shield Standard is included at no extra cost with both services.

**Why not the others:**
- A: Only CloudFront caches.
- C: Only Global Accelerator supports UDP.
- D: Global Accelerator provides two static IPs by default; CloudFront uses DNS names unless a static IP list is requested.

**Ref:** https://aws.amazon.com/global-accelerator/faqs/

---

### Q34
**Answer:** C

**Why C:** CloudFront accelerates dynamic HTTPS content too: TLS terminates at the nearby edge, connections to the origin are persistent and pooled, and traffic travels over the AWS backbone.

**Why not the others:**
- A: Transfer Acceleration is only for S3 buckets.
- B: This requires re-architecting and doesn't address network latency to the web tier.
- D: With a single Region there is nowhere else to route users.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html

---

### Q35
**Answer:** D

**Why D:** CloudFront returns a 301 redirect to the HTTPS URL, so HTTP users are moved to HTTPS.

**Why not the others:**
- A: Field-level encryption protects specific form fields, not the viewer protocol.
- B: This controls CloudFront-to-origin connections, not viewer connections.
- C: HTTP requests would be rejected with 403 rather than redirected.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-https-viewers-to-cloudfront.html

---

### Q36
**Answer:** A

**Why A:** With client affinity set to source IP, Global Accelerator sends all requests from the same client IP to the same endpoint, preserving session state.

**Why not the others:**
- B: The application is not behind CloudFront, and CloudFront has no such setting.
- C: The load balancer type doesn't control which Regional endpoint Global Accelerator chooses.
- D: Traffic dials split traffic but do not keep a client on the same endpoint.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/about-listeners.html

---

### Q37
**Answer:** A

**Why A:** Field-level encryption encrypts selected POST fields at the edge with a public key; only the holder of the private key can decrypt them, protecting the field through the whole application stack.

**Why not the others:**
- B: The data is form input to an application, not an S3 object, and SSE protects data at rest.
- C: WAF inspects and blocks requests; it does not encrypt fields.
- D: HTTPS protects data in transit but CloudFront and the origin see plaintext after termination.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html

---

### Q38
**Answer:** A, B

**Why A, B:**
- A: Wildcards let one path invalidate many objects.
- B: The first 1,000 paths per month are free; additional paths incur a charge, and a wildcard path counts as one path.

**Why not the others:**
- C: Invalidation affects only edge caches.
- D: Browser and proxy caches are outside CloudFront's control.
- E: New object names are fetched on first request; no invalidation is needed.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PayingForInvalidation.html

---

### Q39
**Answer:** C, E

**Why C, E:**
- C: Origin Shield adds a centralized caching layer so that requests from many edges are collapsed before reaching the origin, improving hit ratio and reducing origin load.
- E: Longer TTLs and fewer cache key variants mean more requests are served from cache.

**Why not the others:**
- A: Failover adds a backup origin; it doesn't reduce request volume.
- B: Compression reduces bytes transferred but disabling it doesn't reduce origin requests.
- D: Fewer edge locations does not reduce origin requests.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/origin-shield.html

---

### Q40
**Answer:** C

**Why C:** Global Accelerator supports internal ALBs and EC2 instances in private subnets as endpoints, reducing the internet-exposed attack surface. Shield Standard protects the accelerator.

**Why not the others:**
- A: Global Accelerator does not apply KMS encryption to traffic; use TLS for encryption.
- B: It does not cache.
- D: It is a network-layer service; inspection requires AWS WAF on the ALB.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoints.html

---

### Q41
**Answer:** A

**Why A:** CloudFront origin groups only fail over GET, HEAD and OPTIONS requests. Using a Route 53 failover name or accelerator as the origin moves all requests, including POST, to the healthy Region.

**Why not the others:**
- B: POST responses are not cached, and checkout must reach the backend.
- C: Origin failover does not apply to POST requests, so checkout would still fail.
- D: Origin Shield is a cache layer, not a failover mechanism.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/high_availability_origin_failover.html

---

### Q42
**Answer:** B

**Why B:** Data transfer from AWS origins (such as S3, EC2 and ELB) to CloudFront is not charged; you pay for CloudFront delivery to viewers instead.

**Why not the others:**
- A: This is the main CloudFront charge (unless covered by a flat-rate plan).
- C: Requests are billed per 10,000.
- D: Paths beyond the free allowance are charged.

**Ref:** https://aws.amazon.com/cloudfront/pricing/

---

### Q43
**Answer:** B

**Why B:** Even with a single Region, Global Accelerator brings users onto the AWS backbone at a nearby edge location, avoiding congested public internet paths and reducing jitter.

**Why not the others:**
- A: With only one endpoint, latency routing provides no benefit.
- C: CloudFront supports HTTP-based protocols, not arbitrary TCP.
- D: The platform must stay in one Region.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/what-is-global-accelerator.html

---

### Q44
**Answer:** A

**Why A:** OAC requests come from the CloudFront service principal; the bucket owner must allow it, scoped to the specific distribution, even across accounts.

**Why not the others:**
- B: Distributions do not assume IAM roles for S3 access.
- C: Public access defeats the purpose of OAC.
- D: Acceleration doesn't affect authorization.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html

---
