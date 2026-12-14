# Answers: Getting Started: AWS Global Infrastructure

SAA-C03 · Module 01 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** An Availability Zone is one or more data centers with independent power and networking. Running instances in two or more AZs behind a load balancer keeps the site up when one data center fails, and it stays in one Region, so it is simpler and cheaper than multi-Region.

**Why not the others:**
- A: A bigger instance is still a single point of failure in one AZ.
- C: You cannot run EC2 instances in edge locations; they serve CloudFront, Route 53 and Global Accelerator.
- D: Multi-Region works but adds cost and complexity the requirement (one data center failure) does not need.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html

---

### Q2
**Answer:** C

**Why C:** A data residency rule overrides latency. Frankfurt is in Germany, and data in a Region does not leave it unless the customer moves or replicates it, so avoiding replication keeps the records in Germany.

**Why not the others:**
- A: London is outside Germany, so it breaks the residency rule even if it is closer to some users.
- B: Price is irrelevant when the law fixes the location; the cheapest EU Region may not be in Germany.
- D: The origin (and stored data) would be in the UK, which breaks the rule.

**Ref:** https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html

---

### Q3
**Answer:** A, C

**Why A, C:** With no compliance constraint, the main Region selection factors are latency (proximity to users), service availability in the Region, and pricing. Proximity drives API latency and the Region must offer the services the design uses.

**Why not the others:**
- B: IAM is a global service; user limits are per account, not per Region.
- D: AZ names are just per-account labels and do not affect the choice.
- E: The Organizations management account is not tied to a Region; workloads can run in any enabled Region.

**Ref:** https://aws.amazon.com/about-aws/global-infrastructure/regional-product-services/

---

### Q4
**Answer:** D

**Why D:** EC2 is infrastructure as a service. The customer owns everything from the guest operating system up, including OS patches, applications and firewall configuration.

**Why not the others:**
- A: Host hardware is AWS's responsibility (security of the cloud).
- B: The hypervisor is managed and patched by AWS.
- C: Physical data center security is AWS's responsibility.

**Ref:** https://aws.amazon.com/compliance/shared-responsibility-model/

---

### Q5
**Answer:** A

**Why A:** With a managed database, AWS handles the host, OS and engine patching, but the customer still controls access: security groups, network placement, database users and encryption settings.

**Why not the others:**
- B: AWS patches the operating system under RDS; the customer cannot log in to it.
- C: Storage hardware is AWS's responsibility.
- D: The inter-AZ network is part of the global infrastructure that AWS runs.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html

---

### Q6
**Answer:** C

**Why C:** CloudFront caches content at edge locations around the world, so readers get images and videos from a nearby location. It sits in front of the existing origin, with no change to the application, which gives the least operational overhead.

**Why not the others:**
- A: Copies in every Region would work but are costly and hard to operate.
- B: Edge locations do not run customer EC2 instances.
- D: A bigger instance does not reduce network distance to faraway readers.

**Ref:** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html

---

### Q7
**Answer:** D

**Why D:** Local Zones place AWS compute and storage in large metro areas, close to users, for single-digit millisecond latency. AWS runs the hardware, so the studio does not manage anything on site.

**Why not the others:**
- A: Outposts also gives low latency, but it is hardware installed and housed in the studio's own facility, which the studio does not want.
- B: Wavelength targets mobile devices on 5G networks, not office workstations.
- C: CloudFront caches content; it does not run rendering compute near the users.

**Ref:** https://docs.aws.amazon.com/local-zones/latest/ug/what-is-aws-local-zones.html

---

### Q8
**Answer:** A

**Why A:** Wavelength embeds AWS compute and storage inside telecom providers' 5G networks, so traffic from mobile devices reaches the app without leaving the carrier network.

**Why not the others:**
- B: Outposts runs in a customer's own facility, not in the mobile network.
- C: Global Accelerator improves the path to a Region over the AWS backbone, but processing still happens in the Region.
- D: CloudFront caches content; it is not a low-latency compute location for 5G devices.

**Ref:** https://docs.aws.amazon.com/wavelength/latest/developerguide/what-is-wavelength.html

---

### Q9
**Answer:** B

**Why B:** Outposts brings AWS-managed infrastructure into the customer's facility, with the same APIs and tools as the Region, so data can stay inside the factory.

**Why not the others:**
- A: A Local Zone is AWS's facility in a metro area, so the data would leave the factory.
- C: An in-country Region keeps data in the country, not in the factory; encryption does not change location.
- D: Wavelength runs in the telecom provider's network, not on the customer's site.

**Ref:** https://docs.aws.amazon.com/outposts/latest/userguide/what-is-outposts.html

---

### Q10
**Answer:** B

**Why B:** AZ names like `us-east-1a` are mapped independently for each account, so the same name can be a different physical zone. The AZ ID is a consistent identifier for the physical zone across accounts.

**Why not the others:**
- A: Names never synchronise between accounts; that is the cause of the problem.
- C: AWS does not rename AZs on request; AZ IDs exist to solve this.
- D: Edge locations do not host EC2 workloads and are not AZs.

**Ref:** https://docs.aws.amazon.com/ram/latest/userguide/working-with-az-ids.html

---

### Q11
**Answer:** B, D

**Why B, D:** IAM and Route 53 are global services: identities and hosted zones are not tied to a Region.

**Why not the others:**
- A: An EBS volume lives in one AZ (zonal).
- C: A VPC is Regional and spans the AZs of one Region.
- E: An RDS instance is created in a Region (and an AZ, or several with Multi-AZ).

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/global-services.html

---

### Q12
**Answer:** A

**Why A:** EC2 is a Regional service and the console shows resources for the selected Region only. Switching to the Region the colleague used will show the instances.

**Why not the others:**
- B: There is no visibility delay for new instances.
- C: EC2 instances cannot run in edge locations.
- D: IAM is global; where a user was created does not limit which Regions it can see.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html

---

### Q13
**Answer:** D

**Why D:** Only a second Region protects against a Region-wide failure. Continuous replication keeps data loss to minutes (RPO), and a standby stack with DNS failover gives recovery within an hour (RTO).

**Why not the others:**
- A: Any number of AZs is still inside the same Region.
- B: More instances in the same AZs do not help if the Region is unavailable.
- C: CloudFront can serve cached pages but cannot run trades or protect the data.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q14
**Answer:** C

**Why C:** Prices for the same instance type differ between Regions. With no latency or residency constraint, running batch work in a cheaper Region is a direct saving with no code or instance change.

**Why not the others:**
- A: Proximity matters for latency, which this workload does not need.
- B: Spreading across AZs adds resilience and inter-AZ data transfer cost, not savings.
- D: Local Zones target low latency in a metro area and are generally not cheaper than the parent Region.

**Ref:** https://aws.amazon.com/ec2/pricing/on-demand/

---

### Q15
**Answer:** A

**Why A:** Data transferred between instances in the same AZ over private IPv4 addresses is free, while inter-AZ and inter-Region traffic is charged. The cluster does not need HA, so one AZ is acceptable.

**Why not the others:**
- B: Cross-AZ traffic is charged in each direction, which is expensive at terabyte scale.
- C: Traffic using public or Elastic IP addresses is charged even within one AZ.
- D: Inter-Region traffic is the most expensive option and adds latency.

**Ref:** https://aws.amazon.com/ec2/pricing/on-demand/#Data_Transfer

---

### Q16
**Answer:** C

**Why C:** An AZ is one or more discrete data centers with redundant power, networking and connectivity, located in a Region and linked to the other AZs by low-latency networking.

**Why not the others:**
- A: That describes an edge location or regional edge cache.
- B: It is reversed: a Region contains several AZs.
- D: That describes AWS Outposts.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/aws-overview/global-infrastructure.html

---

### Q17
**Answer:** D

**Why D:** Regions introduced after March 20, 2019 are disabled by default. An administrator must enable (opt in to) the Region before resources can be created there.

**Why not the others:**
- A: Service quotas do not control whether a Region is enabled.
- B: IAM is global; Region enablement is an account setting.
- C: Moving between OUs does not enable a Region (SCPs can only restrict access further).

**Ref:** https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-regions.html

---

### Q18
**Answer:** C, E

**Why C, E:** For S3, AWS runs the service and hardware. The customer still owns its data protection choices (encryption settings, keys) and access control (bucket policies, IAM, Block Public Access).

**Why not the others:**
- A: Hardware durability is AWS's responsibility.
- B: AWS patches the S3 service software.
- D: Physical data center controls belong to AWS.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html

---

### Q19
**Answer:** B

**Why B:** Global Accelerator gives two static anycast IP addresses. Traffic, including UDP, enters the AWS network at the nearest edge location and travels over the AWS backbone to the Regional endpoint.

**Why not the others:**
- A: CloudFront handles HTTP/HTTPS (and WebSocket) content delivery; it does not accelerate raw UDP game traffic.
- C: Local Zones add compute in specific cities but do not provide a global static entry point.
- D: Latency-based routing only picks an endpoint through DNS; traffic still crosses the public internet and there are no static anycast IPs.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/what-is-global-accelerator.html

---

### Q20
**Answer:** A

**Why A:** Several AZs in the single in-country Region give fault tolerance against data center failures while all data stays in the country. This is the highest availability that meets the rule.

**Why not the others:**
- B: Replicating to another country breaks the residency requirement.
- C: A single AZ is less available than a multi-AZ deployment.
- D: Caching citizen records worldwide moves the data outside the country.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/availability-zones.html

---

### Q21
**Answer:** D

**Why D:** Physical security of facilities is part of "security of the cloud", which AWS owns for every service.

**Why not the others:**
- A: Owning the instance does not give the customer any role in facility security.
- B: Shared controls are areas like patching and training where each party does its own part; physical security is AWS only.
- C: The ISP has nothing to do with AWS facilities.

**Ref:** https://aws.amazon.com/compliance/shared-responsibility-model/

---

### Q22
**Answer:** A, D

**Why A, D:** With Lambda, AWS runs and patches the servers, OS and runtime environment and scales the fleet. The customer owns its code and dependencies and the IAM permissions given to the function.

**Why not the others:**
- B: AWS patches the operating system and runtime under Lambda.
- C: Lambda scales automatically; the customer does not manage servers.
- E: The virtualization layer is AWS's responsibility.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/lambda-security.html

---

### Q23
**Answer:** C

**Why C:** Service availability varies by Region. With no residency constraint, the practical choice is the closest Region that offers the service, keeping related components there to avoid extra cross-Region latency.

**Why not the others:**
- A: The CLI uses the same Regional endpoints; a service that is not offered in a Region cannot be used there by any tool.
- B: Outposts supports a limited set of services, and running hardware on site is a large overhead for this need.
- D: Edge locations do not host general AWS services.

**Ref:** https://aws.amazon.com/about-aws/global-infrastructure/regional-product-services/

---

### Q24
**Answer:** B, C, F

**Why B, C, F:** A load balancer across AZs routes traffic only to healthy instances, an Auto Scaling group spanning AZs replaces lost capacity in the surviving zones, and a synchronous standby (for example RDS Multi-AZ) lets the database fail over without data loss.

**Why not the others:**
- A: Everything in one AZ fails together, whatever the instance size.
- D: Session data on one instance's local disk is lost when that instance or its AZ fails.
- E: Restoring a nightly snapshot loses up to a day of data and takes time; it is backup, not high availability.

**Ref:** https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/use-fault-isolation-to-protect-your-workload.html

---

### Q25
**Answer:** B

**Why B:** IAM is a global service. Users, groups, roles and policies apply in every Region; whether they can act in ap-southeast-2 depends only on their policies (and any SCPs).

**Why not the others:**
- A: Duplicating users is unnecessary and creates extra credentials to manage.
- C: There is no IAM replication between Regions because IAM is not Regional.
- D: VPC peering connects networks; it has nothing to do with IAM authorization.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html

---
