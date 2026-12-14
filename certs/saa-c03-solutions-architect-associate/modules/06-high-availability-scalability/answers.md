# Answers: High Availability & Scalability: ELB and Auto Scaling

SAA-C03 · Module 06 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** A database that cannot be distributed scales vertically: a larger, memory-optimized instance gives it more RAM. Vertical scaling suits non-distributed systems, within hardware limits.

**Why not the others:**
- A: A second instance cannot share the work of a database that cannot be split across nodes.
- C: An Auto Scaling group adds instances (horizontal scaling), which this database cannot use.
- D: Cross-zone load balancing is a load balancer setting and adds no memory.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-resize.html

---

### Q2
**Answer:** A

**Why A:** An Auto Scaling group across two or more AZs scales out with demand and replaces failed instances. The ALB spreads traffic and stops routing to an AZ that fails. Because the app is stateless, horizontal scaling works directly.

**Why not the others:**
- B: One larger instance is still a single point of failure in one AZ.
- C: A cluster placement group is limited to one AZ.
- D: Scheduled stop/start gives no automatic failover and leaves gaps.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-load-balancer.html

---

### Q3
**Answer:** C

**Why C:** The Application Load Balancer works at layer 7 and supports path-based rules that forward /api/* and /images/* to different target groups.

**Why not the others:**
- A: NLB works at layer 4 and cannot see URL paths.
- B: GWLB sends traffic to network appliances; it does not do HTTP routing.
- D: CLB has no content-based routing rules.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/rule-condition-types.html

---

### Q4
**Answer:** D

**Why D:** The Network Load Balancer handles TCP and UDP at layer 4, scales to millions of requests per second, and has very low latency.

**Why not the others:**
- A: ALB supports HTTP/HTTPS/gRPC, not raw UDP.
- B: CLB does not support UDP and is legacy.
- C: GWLB is for inserting appliances, not for balancing application traffic to game servers.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/network/introduction.html

---

### Q5
**Answer:** A

**Why A:** Gateway Load Balancer is built for third-party virtual appliances such as firewalls and IDS/IPS. It acts as a transparent network gateway and load balances flows across an appliance fleet, so applications do not change.

**Why not the others:**
- B: NLB load balances to application targets; it is not a transparent bump-in-the-wire for all VPC traffic.
- C: AWS WAF on an ALB filters HTTP requests only, not all traffic through third-party firewalls.
- D: CLB is legacy and cannot insert appliances transparently.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/introduction.html

---

### Q6
**Answer:** B

**Why B:** Gateway Load Balancers encapsulate traffic to appliances using GENEVE on UDP port 6081, preserving the original packet.

**Why not the others:**
- A: VXLAN on 4789 is used by Traffic Mirroring, not GWLB.
- C: GRE is not used by GWLB.
- D: GWLB works at layer 3, not over HTTPS.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/introduction.html

---

### Q7
**Answer:** C

**Why C:** An NLB gives a static IP per AZ and can use Elastic IPs, which customers can allow-list. Registering an ALB as the NLB's target keeps host-based routing on the ALB. Both are managed, so overhead is low.

**Why not the others:**
- A: ALBs do not support Elastic IPs or static IPs.
- B: CLB does not support host-based routing and has no static IPs.
- D: EIPs per instance require constant reassignment as instances change and lose the load balancer's routing.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/network/application-load-balancer-target.html

---

### Q8
**Answer:** D

**Why D:** Referencing the load balancer's security group as the source allows only traffic that comes through the load balancer, whatever IPs its nodes use.

**Why not the others:**
- A: Removing security groups is not possible and would weaken security.
- B: A NACL allowing port 80 still allows it from anywhere.
- C: A CIDR rule allows any resource in those subnets, not only the load balancer.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-update-security-groups.html

---

### Q9
**Answer:** B

**Why B:** The ALB terminates the client connection and opens a new one to the target, so the target sees the ALB's IP. The original client IP is passed in the X-Forwarded-For header (with X-Forwarded-Proto and X-Forwarded-Port).

**Why not the others:**
- A: The TCP source address is the ALB node's private IP.
- C: Proxy Protocol v2 is an NLB option, not added by an ALB.
- D: Instance metadata has no information about clients.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/x-forwarded-headers.html

---

### Q10
**Answer:** A

**Why A:** By default, an Auto Scaling group uses only EC2 status checks, which pass while the OS is up even if the app has crashed. Turning on ELB health checks makes the group replace instances that fail the load balancer's health check.

**Why not the others:**
- B: The healthy threshold changes when the ALB marks a target healthy, not whether the ASG replaces it.
- C: Detailed monitoring gives 1-minute metrics; it does not trigger replacement.
- D: Cross-zone affects traffic distribution, not instance replacement.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-health-checks.html

---

### Q11
**Answer:** C

**Why C:** Sticky sessions bind each user to the same target using a cookie, so in-memory sessions keep working without code changes. It is a quick fix, not the long-term design.

**Why not the others:**
- A: NLB stickiness is by source IP and switching load balancers is a bigger change that still does not fix session handling as well.
- B: One instance removes scalability and availability.
- D: Cross-zone changes distribution but still sends users to different instances.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/sticky-sessions.html

---

### Q12
**Answer:** D

**Why D:** Moving session state to a shared store such as ElastiCache or DynamoDB makes the web tier stateless. Any instance can serve any request, load is spread evenly, and losing an instance does not log users out.

**Why not the others:**
- A: Longer stickiness increases imbalance, and users still lose sessions when their instance fails.
- B: An EBS volume per instance is still local to that instance.
- C: Instance store is local and ephemeral.

**Ref:** https://aws.amazon.com/caching/session-management/

---

### Q13
**Answer:** A, C

**Why A, C:** Duration-based stickiness on an ALB uses a load balancer cookie named AWSALB. With application-based stickiness, the ALB issues its own cookie AWSALBAPP alongside the application cookie.

**Why not the others:**
- B: AWSELB is the Classic Load Balancer's cookie.
- D: AWSALB, AWSALBAPP and AWSALBTG are reserved names that cannot be used for custom cookies.
- E: NLB stickiness is based on source IP, not cookies.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/sticky-sessions.html

---

### Q14
**Answer:** B

**Why B:** NLB cross-zone load balancing is off by default, so each node sends traffic only to targets in its own AZ. Half the traffic goes to the 2 instances in AZ a. Enabling cross-zone spreads traffic evenly across all 10 instances.

**Why not the others:**
- A: CLB is legacy and would be a large change for the same result.
- C: Stickiness does not even out AZ imbalance.
- D: Deregistration delay affects draining, not distribution.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/how-elastic-load-balancing-works.html#cross-zone-load-balancing

---

### Q15
**Answer:** D

**Why D:** For Network and Gateway Load Balancers, cross-zone is off by default and enabling it incurs regional data transfer charges between AZs. ALB cross-zone is on by default with no inter-AZ charge, and CLB has no charge either.

**Why not the others:**
- A: ALB cross-zone traffic is not charged.
- B: CLB cross-zone traffic is not charged.
- C: Only NLB and GWLB charge for it.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/network/network-load-balancers.html#cross-zone-load-balancing

---

### Q16
**Answer:** A

**Why A:** An ALB HTTPS listener can hold a default certificate plus additional certificates. With SNI, the client sends the hostname in the TLS handshake and the ALB presents the matching certificate.

**Why not the others:**
- B: CLB does not support SNI and can serve only one certificate per listener.
- C: GWLB does not terminate TLS or select certificates.
- D: A *.example.com wildcard does not cover example.org or example.net.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/create-https-listener.html

---

### Q17
**Answer:** C

**Why C:** One ALB with SNI can serve all three certificates on one HTTPS listener, and host-based rules send each domain to its target group. This removes two load balancers and their cost.

**Why not the others:**
- A: Adding an NLB in front adds cost and keeps three CLBs.
- B: CLBs do not support host-based rules.
- D: GWLB does not handle TLS certificates for web apps.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/create-https-listener.html

---

### Q18
**Answer:** B, E

**Why B, E:** Public ACM certificates used with integrated services such as ELB are free. ACM renews DNS-validated certificates automatically as long as the CNAME validation record stays in DNS. This holds whatever the certificate lifetime: public certificates were issued for 395 days and, since early 2026, for 198 days.

**Why not the others:**
- A: Renewal is automatic, and the lifetime is neither 90 days nor manual.
- C: ACM certificates are Regional; the load balancer must use a certificate from its own Region.
- D: Standard ACM public certificates cannot be installed on instances at all; the instance generation is irrelevant.

**Ref:** https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html

---

### Q19
**Answer:** D

**Why D:** ACM certificates are Regional resources. A load balancer in eu-west-1 can use only certificates in ACM in eu-west-1, so request or import one there.

**Why not the others:**
- A: There is no API that copies an ACM certificate between Regions.
- B: CloudFront needs certificates in us-east-1, but that does not attach a certificate to the ALB listener.
- C: ALBs are Regional; there is no global ALB.

**Ref:** https://docs.aws.amazon.com/acm/latest/userguide/acm-services.html

---

### Q20
**Answer:** A

**Why A:** The ALB terminates TLS to read the URL path and route the request, then re-encrypts traffic to targets with an HTTPS target group. Traffic is encrypted on both legs, meeting the end-to-end requirement while keeping path routing.

**Why not the others:**
- B: An HTTP target group sends unencrypted traffic from the ALB to the instances.
- C: TCP passthrough keeps encryption but the NLB cannot see paths, so path routing is lost.
- D: GWLB is for network appliances, not application routing.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-target-groups.html

---

### Q21
**Answer:** C

**Why C:** The deregistration delay lets in-flight requests finish before a deregistering target is removed. The default is 300 seconds; raising it above the longest upload time (up to 3,600 seconds allowed) prevents uploads being cut off during scale-in.

**Why not the others:**
- A: Cross-zone affects distribution, not draining.
- B: Faster health checks do not protect in-flight requests.
- D: Stickiness does not stop the target from being removed.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html#deregistration-delay

---

### Q22
**Answer:** B

**Why B:** The default deregistration delay is 300 seconds. Requests finish in under a second, so a short delay such as 30 seconds is enough and speeds up deployments and scale-in.

**Why not the others:**
- A: A longer health check timeout slows failure detection and does not affect deregistration.
- C: ALBs do not have a connection multiplexing setting that controls this.
- D: A longer cooldown delays scaling activities further.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html#deregistration-delay

---

### Q23
**Answer:** D

**Why D:** Target tracking keeps a metric close to a target value. EC2 Auto Scaling creates and manages the CloudWatch alarms and calculates the adjustments.

**Why not the others:**
- A: Simple scaling needs manual alarms and does not track a target value.
- B: Scheduled scaling does not react to CPU.
- C: Step scaling needs manual thresholds and steps, which is more effort.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-target-tracking.html

---

### Q24
**Answer:** A

**Why A:** The spike happens at a known time. A recurring scheduled action raises the capacity before 09:00 each Friday, so instances are ready when traffic arrives.

**Why not the others:**
- B: Reactive simple scaling with a long cooldown responds too late to a sudden known spike.
- C: Deregistration delay affects draining, not capacity.
- D: Health checks do not add capacity.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scheduled-scaling.html

---

### Q25
**Answer:** C

**Why C:** Predictive scaling analyses historical load (daily and weekly patterns) to forecast capacity and launches instances ahead of the forecast, which hides the 15-minute warm-up.

**Why not the others:**
- A: Step scaling still reacts after load rises.
- B: Hand-maintained schedules need ongoing manual tuning.
- D: A larger maximum does not make scaling happen earlier.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-predictive-scaling.html

---

### Q26
**Answer:** B

**Why B:** Step scaling defines adjustments for ranges of alarm breach (step adjustments), so a larger breach can add more instances.

**Why not the others:**
- A: Target tracking calculates adjustments automatically; you cannot define steps.
- C: Scheduled scaling acts on time, not CPU.
- D: Simple scaling applies one fixed adjustment per alarm.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-simple-step.html

---

### Q27
**Answer:** D

**Why D:** Default instance warmup excludes new instances from the group's aggregated metrics until warmup ends. The policy then does not react to start-up CPU and over-scale.

**Why not the others:**
- A: The health check grace period delays health checks, not metric aggregation for scaling.
- B: A larger maximum allows even more over-scaling.
- C: Deregistration delay affects scale-in draining only.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-default-instance-warmup.html

---

### Q28
**Answer:** A, D

**Why A, D:** ALBRequestCountPerTarget and average CPUUtilization are predefined target tracking metrics that rise and fall in proportion to the number of instances, which is what target tracking needs.

**Why not the others:**
- B: The number of EBS volumes does not reflect load.
- C: Status check failures indicate health problems, not load; health checks handle these.
- E: Object count in S3 does not change with fleet size.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-target-tracking.html

---

### Q29
**Answer:** B

**Why B:** AWS recommends scaling SQS workers on backlog per instance: the queue's visible messages divided by running instances, published as a custom metric, with target tracking set to the acceptable backlog (for example, 100 messages per minute times the acceptable latency).

**Why not the others:**
- A: CPU may not track queue depth, for example when workers wait on I/O.
- C: Scheduled scaling does not follow actual queue depth.
- D: Message age alone does not account for fleet size and can cause erratic scaling.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-using-sqs-queue.html

---

### Q30
**Answer:** C

**Why C:** Launch configurations are legacy. Since 1 October 2024 they are not available to new accounts, and launch templates are required. Launch templates also support the newest instance types and features.

**Why not the others:**
- A: An AMI alone does not define launch settings for an Auto Scaling group.
- B: CloudFormation cannot create a launch configuration in an account where the API is unavailable.
- D: Spot Fleet is a separate service, not an Auto Scaling group launch definition.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/launch-templates.html

---

### Q31
**Answer:** A

**Why A:** A mixed instances policy sets an On-Demand base capacity (4) and runs the rest on Spot across several instance types, which cuts cost sharply for a stateless, fault-tolerant tier. Diversifying types improves Spot availability.

**Why not the others:**
- B: Dedicated Instances cost more.
- C: Spot only, with one type, has no guaranteed baseline and a higher interruption risk.
- D: Cooldowns do not change the price of the instances that run.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups.html

---

### Q32
**Answer:** D

**Why D:** A lifecycle hook on the terminating transition puts the instance in a wait state so a script or automation can copy logs to S3 before the instance is terminated.

**Why not the others:**
- A: Scheduled actions change capacity at times; they do not run tasks on terminating instances.
- B: Scale-in protection prevents termination instead of allowing a clean termination.
- C: The grace period applies to new instances' health checks.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/lifecycle-hooks.html

---

### Q33
**Answer:** B

**Why B:** Instance refresh replaces instances in batches using the latest launch template, while keeping a minimum healthy percentage in service. It is built for this rollout.

**Why not the others:**
- A: Terminating everything causes an outage.
- C: A second group works for blue/green but is more work than instance refresh.
- D: Waiting for scale-in events is slow and unpredictable.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-instance-refresh.html

---

### Q34
**Answer:** C

**Why C:** With even balancing across three AZs, losing one AZ removes one third of the instances. To keep 4 after losing one AZ, the remaining two AZs need 2 each, so 2 per AZ and 6 in total.

**Why not the others:**
- A: 4 instances (2, 1, 1) can drop to 2 when the AZ with 2 fails.
- B: 5 instances (2, 2, 1) can drop to 3 when an AZ with 2 fails.
- D: 8 works but is more than the smallest number that guarantees 4.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-availability-zone-balanced.html

---

### Q35
**Answer:** D

**Why D:** The default termination policy first selects the AZ with the most instances (AZ b with 5) to keep the group balanced, then applies further criteria such as the oldest launch template within that AZ.

**Why not the others:**
- A: Removing from the smallest AZ would increase imbalance.
- B: The choice is not random between AZs.
- C: CPU utilization is not part of the default termination policy.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-termination-policies.html

---

### Q36
**Answer:** A

**Why A:** Instance scale-in protection stops the Auto Scaling group from choosing that specific instance during scale-in, while others can still be terminated.

**Why not the others:**
- B: There is no termination protection setting on the group itself that targets one instance.
- C: A larger desired capacity wastes money and does not protect a specific instance.
- D: Suspending Launch stops scale-out, not scale-in.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-instance-protection.html

---

### Q37
**Answer:** B

**Why B:** ALBs support Lambda functions as targets, so a path rule can send /reports to a Lambda target group and other paths to EC2 targets.

**Why not the others:**
- A: NLBs cannot use Lambda targets and cannot route by path.
- C: GWLB targets are appliances.
- D: CLB supports only EC2 instances.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/lambda-functions.html

---

### Q38
**Answer:** C

**Why C:** With dynamic port mapping, ECS registers each task with its host port in an ALB target group, so the same instance can appear several times on different ports.

**Why not the others:**
- A: CLB requires fixed ports and does not support dynamic port mapping.
- B: Stickiness does not register tasks.
- D: GWLB endpoints are for appliance traffic.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/alb.html

---

### Q39
**Answer:** D

**Why D:** For instance targets, an NLB preserves the client's source IP, so the service sees the real client address on non-HTTP TCP traffic.

**Why not the others:**
- A: X-Forwarded-For is an HTTP header; the service does not use HTTP.
- B: HTTP listeners do not fit a non-HTTP protocol.
- C: GWLB is for appliances, not for serving the application.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/network/edit-target-group-attributes.html#client-ip-preservation

---

### Q40
**Answer:** A

**Why A:** ALB listener rules can authenticate users through Amazon Cognito user pools (which federate social IdPs) or any OIDC provider before forwarding the request. No application changes are needed.

**Why not the others:**
- B: NLB TLS listeners do not authenticate users.
- C: Proxies on every instance add management work.
- D: GWLB does not provide user authentication.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/listener-authenticate-users.html

---

### Q41
**Answer:** B

**Why B:** AWS WAF integrates with ALBs. A web ACL with managed rule groups (such as the SQL database rule group) blocks SQL injection at layer 7 before requests reach instances.

**Why not the others:**
- A: Blocking port 443 would block all users.
- C: NLB cannot inspect HTTP and does not integrate with AWS WAF.
- D: Stickiness has no security effect.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html

---

### Q42
**Answer:** C

**Why C:** The health check grace period tells the Auto Scaling group to wait before acting on health checks for a new instance. Set it longer than the 6-minute bootstrap so instances are not replaced while still starting.

**Why not the others:**
- A: The healthy threshold does not stop the ASG from acting on early failures.
- B: Dropping ELB health checks hides real application failures.
- D: Deregistration delay affects scale-in draining.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/health-check-grace-period.html

---

### Q43
**Answer:** D

**Why D:** Adding subnets in more AZs lets the group spread instances and rebalance if an AZ fails.

**Why not the others:**
- A: More capacity in the same AZ still fails with that AZ.
- B: Bigger instances do not remove the single-AZ dependency.
- C: Monitoring does not add resilience.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-availability-zone-balanced.html

---

### Q44
**Answer:** A

**Why A:** AWS PrivateLink endpoint services are fronted by a Network Load Balancer (or a GWLB for appliances). Consumers create interface endpoints in their VPCs and reach the service privately without peering.

**Why not the others:**
- B: An internet-facing ALB exposes the service on the internet.
- C: CLB cannot back a PrivateLink endpoint service.
- D: Elastic IPs expose instances on the internet.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/create-endpoint-service.html

---

### Q45
**Answer:** B, E

**Why B, E:** To scale horizontally, instances must be stateless. Sessions go to a shared store such as ElastiCache or DynamoDB, and files go to shared storage such as S3 or EFS, so any instance can serve any user.

**Why not the others:**
- A: Sticky sessions keep the state local and do not solve file storage.
- C: Larger instances are vertical scaling.
- D: Cluster placement groups improve latency, not statelessness, and limit the tier to one AZ.

**Ref:** https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_mitigate_interaction_failure_stateless.html

---

### Q46
**Answer:** A, D

**Why A, D:** A golden AMI removes install time at boot. A warm pool keeps pre-initialized instances ready to move into service quickly.

**Why not the others:**
- B: A longer cooldown slows scaling.
- C: Deregistration delay affects scale-in, not launch speed.
- E: Launch configurations are legacy and do not speed up launches.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html

---

### Q47
**Answer:** A, B, C

**Why A, B, C:** ALB rule conditions include path, host header, HTTP header, HTTP method, query string and source IP.

**Why not the others:**
- D: Cipher suites are set by the listener's security policy, not used for routing.
- E: Instance type is not a routing condition.
- F: Target CPU is not a routing condition.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/rule-condition-types.html

---

### Q48
**Answer:** C, E

**Why C, E:** An NLB has one static IP per enabled AZ and can use an Elastic IP per subnet. It load balances TCP, UDP and TLS traffic.

**Why not the others:**
- A: Path-based routing is an ALB feature.
- B: Lambda targets are supported by ALB, not NLB.
- D: AWSALB cookies are used by ALB; NLB stickiness uses source IP.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/network/introduction.html

---

### Q49
**Answer:** C, E

**Why C, E:** Scheduled actions remove instances outside working hours, so you pay only for the hours used. Spot Instances in a mixed instances policy cost much less than On-Demand for interruptible dev workloads.

**Why not the others:**
- A: A minimum of 10 forces full capacity all the time.
- B: Disabling health checks hides failures and saves nothing meaningful.
- D: Dedicated Hosts cost more.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scheduled-scaling.html

---

### Q50
**Answer:** A, E

**Why A, E:** A load balancer enabled in several AZs keeps routing to healthy AZs, and an Auto Scaling group across several AZs replaces lost capacity in the remaining AZs automatically.

**Why not the others:**
- B: Cluster placement groups are single-AZ.
- C: One instance is a single point of failure.
- D: ALBs cannot use Elastic IPs, and a static IP does not add AZ resilience.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-load-balancer.html

---

### Q51
**Answer:** B

**Why B:** Attaching the GWLB target group to an Auto Scaling group registers and deregisters appliances automatically as the group scales.

**Why not the others:**
- A: Traffic reaches appliances through the GWLB, not per-appliance Elastic IPs.
- C: ALB cannot insert layer 3 appliances transparently.
- D: GWLB already keeps flows on the same appliance; stickiness does not add capacity.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/introduction.html

---

### Q52
**Answer:** D

**Why D:** Global Accelerator provides two static anycast IP addresses, routes users over the AWS network, and fails over between Regional endpoints such as ALBs based on health.

**Why not the others:**
- A: Each Regional NLB has its own IPs; clients would need to switch between Regions themselves.
- B: Simple routing has no health-based failover.
- C: ALBs do not support Elastic IPs.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/introduction-how-it-works.html

---

### Q53
**Answer:** C

**Why C:** The health check still targets /health, which no longer exists, so every target fails and the ALB returns 503. Updating the path to /status makes targets healthy again.

**Why not the others:**
- A: Cross-zone does not affect failing health checks.
- B: Deregistration delay does not fix health checks.
- D: Changing load balancer type does not fix the wrong path.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html

---

### Q54
**Answer:** A

**Why A:** An ALB listener on port 80 with a redirect action sends an HTTP 301 to HTTPS on port 443. Instances need no changes.

**Why not the others:**
- B: Blocking port 80 makes HTTP requests fail instead of redirecting.
- C: A target group does not redirect clients.
- D: Stickiness has nothing to do with redirection.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/rule-action-types.html

---

### Q55
**Answer:** B

**Why B:** A fixed-response action makes the ALB return a custom status code and body itself, with no targets needed.

**Why not the others:**
- A: A redirect sends users elsewhere and needs another endpoint.
- C: A Lambda target works but adds a function to build and manage.
- D: An empty target group causes generic 503 errors without a custom message.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/rule-action-types.html

---

### Q56
**Answer:** D

**Why D:** A forward action can split traffic across multiple target groups with weights (for example 90/10) and change them over time for canary or blue/green releases.

**Why not the others:**
- A: Cross-zone is about AZ distribution.
- B: Stickiness does not split traffic by percentage.
- C: Failover records send all traffic to one side, not a percentage.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/rule-action-types.html

---

### Q57
**Answer:** A

**Why A:** ELB security policies define the TLS protocols and ciphers a listener negotiates. Choosing a policy that allows only TLS 1.2 and later enforces the standard at the load balancer.

**Why not the others:**
- B: Security groups filter by IP, port and protocol, not TLS version.
- C: The ALB terminates client TLS, so instance settings do not affect the client connection.
- D: TLS negotiation happens before WAF evaluates HTTP requests.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html

---

### Q58
**Answer:** C

**Why C:** NLBs support TLS listeners that terminate TLS using an ACM certificate, offloading the work from the instances while keeping layer 4 handling of the TCP protocol.

**Why not the others:**
- A: The service uses TCP, not HTTP, so an HTTP listener does not fit.
- B: A TCP listener with certificates on instances does not offload TLS, and certificates are managed on every instance.
- D: GWLB is for appliances and does not terminate TLS.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/network/tls-listener-certificates.html

---

### Q59
**Answer:** D

**Why D:** High availability means the service survives failures, typically by running in at least two AZs. Scalability means handling more load, vertically (bigger instances) or horizontally (more instances).

**Why not the others:**
- A: It mixes the definitions.
- B: Cluster placement groups are unrelated and reduce availability.
- C: Neither requires multiple Regions by definition.

**Ref:** https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html

---

### Q60
**Answer:** A

**Why A:** An Auto Scaling group with min, max and desired set to 1 across two AZs keeps exactly one instance running and replaces it in a healthy AZ if it or its AZ fails. You pay only for one instance.

**Why not the others:**
- B: The application cannot run on two instances at once, and running two costs more.
- C: A reboot does not help if the AZ or host fails.
- D: A placement group does not replace failed instances.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/auto-scaling-benefits.html

---

### Q61
**Answer:** C

**Why C:** EC2 does not publish memory metrics because memory is inside the guest OS. The CloudWatch agent collects memory utilization as a custom metric, which a target tracking policy can then use.

**Why not the others:**
- A: Detailed monitoring increases the frequency of existing metrics but adds no memory metric.
- B: Request count may not track memory pressure.
- D: Status checks detect failures, not memory load.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Install-CloudWatch-Agent.html

---

### Q62
**Answer:** B

**Why B:** Capacity Rebalancing lets the Auto Scaling group respond to EC2 instance rebalance recommendations by launching a replacement Spot Instance before the at-risk instance is interrupted.

**Why not the others:**
- A: Scale-in protection does not stop Spot interruptions.
- C: Predictive scaling forecasts load, not Spot interruption risk.
- D: Deregistration delay only drains connections.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-capacity-rebalancing.html

---

### Q63
**Answer:** D

**Why D:** Predictive scaling policies can run in forecast only mode, which produces forecasts you can compare with actual load without changing capacity. You switch to forecast and scale when satisfied.

**Why not the others:**
- A: Scheduled actions are a separate feature and would change capacity.
- B: Step scaling has no predictive alarms.
- C: Setting a capacity limit to zero is not how forecast evaluation works and would break the group.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-predictive-scaling.html

---

### Q64
**Answer:** A

**Why A:** Slow start mode gives a newly registered target a linearly increasing share of requests during the slow start duration, so it can warm up before receiving its full share.

**Why not the others:**
- B: Connection draining handles targets leaving, not joining.
- C: Cross-zone affects AZ distribution.
- D: Stickiness keeps clients on a target but does not ramp up new targets.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html#slow-start-mode

---

### Q65
**Answer:** C

**Why C:** ALB target groups with the IP target type can register private IP addresses outside the VPC, such as on-premises servers reached over Direct Connect or VPN.

**Why not the others:**
- A: Instance targets must be EC2 instance IDs.
- B: A Lambda proxy adds complexity and cost.
- D: IP targets make this possible with one ALB.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-target-groups.html#target-type

---

### Q66
**Answer:** B

**Why B:** High-resolution custom metrics and CloudWatch alarms with 10-second periods have been available for years, and a step scaling policy can act on such an alarm, so the group reacts to fast ramps within seconds rather than minutes. Only a metric publisher is needed. Since November 2024 target tracking can also use high-resolution metrics directly, but the step scaling approach works both before and after that change.

**Why not the others:**
- A: Simple scaling with a long cooldown is slower.
- C: Deregistration delay affects scale-in only.
- D: Scheduled actions do not respond to actual load.

**Ref:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html#high-resolution-alarms

---

### Q67
**Answer:** D

**Why D:** A TCP health check only confirms the port accepts connections. An HTTP or HTTPS health check against an application endpoint detects a hung application and removes those targets.

**Why not the others:**
- A: Cross-zone does not change health detection.
- B: Deregistration delay does not detect failures.
- C: CLB is legacy and the health check type, not the load balancer type, is the issue.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/network/target-group-health-checks.html

---

### Q68
**Answer:** A

**Why A:** AWS Private Certificate Authority issues private certificates for internal names, and ACM manages and renews them for use on the ALB listener. This is managed with minimal effort.

**Why not the others:**
- B: Public certificate authorities, including ACM's public CA, cannot issue certificates for private domains like corp.internal.
- C: Self-signed certificates on instances do not help the ALB listener and are not trusted by clients.
- D: Dropping HTTPS breaks the encryption requirement.

**Ref:** https://docs.aws.amazon.com/privateca/latest/userguide/PcaWelcome.html

---

### Q69
**Answer:** C

**Why C:** An internal ALB has only private IP addresses and is reachable only from within the VPC (and connected networks), which fits traffic between the web and application tiers.

**Why not the others:**
- A: An internet-facing ALB is reachable from the internet even if restricted.
- B: Elastic IPs expose instances publicly and remove load balancing.
- D: GWLB is for appliances.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/how-elastic-load-balancing-works.html#load-balancer-scheme

---

### Q70
**Answer:** B

**Why B:** An internet-facing ALB needs public subnets (with a route to an internet gateway) in each AZ it serves, and can then route to private targets in those AZs.

**Why not the others:**
- A: Private subnets have no internet gateway route, so the ALB would not be reachable from the internet.
- C: An ALB needs subnets in at least two AZs, and one AZ is not highly available.
- D: The ALB's subnets must be in its own VPC.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/application-load-balancers.html#subnets-load-balancer

---

### Q71
**Answer:** D

**Why D:** ALB access logs record each request, including client IP, latencies, request path and response codes, and are delivered to an S3 bucket for analysis (for example with Athena).

**Why not the others:**
- A: Flow logs record IP traffic metadata, not HTTP request details.
- B: Detailed monitoring gives aggregated metrics, not per-request logs.
- C: AWS Config records configuration changes.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-access-logs.html

---

### Q72
**Answer:** A

**Why A:** Scheduled actions handle the known business-hours floor (min 10 by day, 2 at night), and target tracking adds capacity for unpredictable spikes above that floor. The two work together automatically.

**Why not the others:**
- B: A fixed 10 instances wastes money overnight and cannot handle spikes.
- C: Simple scaling with a 1-hour cooldown reacts slowly and ignores the schedule.
- D: Predictive scaling alone does not guarantee the business-hours floor and does not handle unforecast spikes as well as target tracking.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scheduled-scaling.html

---

### Q73
**Answer:** B, D

**Why B, D:** Application Load Balancers and Network Load Balancers (with TLS listeners) support multiple certificates per listener and select one using SNI.

**Why not the others:**
- A: Classic Load Balancers support one certificate per listener and no SNI.
- C: Gateway Load Balancers do not terminate TLS.
- E: Cross-zone load balancing does not add SNI support to a CLB.

**Ref:** https://docs.aws.amazon.com/elasticloadbalancing/latest/network/tls-listener-certificates.html

---
