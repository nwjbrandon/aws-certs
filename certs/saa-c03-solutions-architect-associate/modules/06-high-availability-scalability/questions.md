# Questions: High Availability & Scalability: ELB and Auto Scaling

SAA-C03 · Module 06 · 73 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.1 · **Difficulty:** easy

A self-managed relational database runs on one EC2 instance. It cannot be split across nodes, and it now needs twice the memory to keep its working set in RAM. Which approach should the solutions architect take?

- A. Add a second instance behind a Network Load Balancer.
- B. Scale vertically by changing to a larger, memory-optimized instance type.
- C. Place the instance in an Auto Scaling group with a maximum of four instances.
- D. Enable cross-zone load balancing.

---

### Q2
**Task:** 2.2 · **Difficulty:** easy

A company's web application runs on a single EC2 instance. Traffic is growing unpredictably, and the application must stay available if an Availability Zone fails. The application is stateless. Which design meets these requirements?

- A. An Auto Scaling group across at least two Availability Zones behind an Application Load Balancer
- B. A larger instance type with an Elastic IP address
- C. Two instances in a cluster placement group behind a Network Load Balancer
- D. A scheduled stop and start of the instance in a second Availability Zone

---

### Q3
**Task:** 3.4 · **Difficulty:** easy

A company wants one load balancer to send requests for /api/* to one group of instances and /images/* to another group. Which load balancer should be used?

- A. Network Load Balancer
- B. Gateway Load Balancer
- C. Application Load Balancer
- D. Classic Load Balancer

---

### Q4
**Task:** 3.4 · **Difficulty:** easy

A multiplayer game server uses a custom UDP protocol and must handle millions of packets per second with the lowest possible latency. Which load balancer should the solutions architect choose?

- A. Application Load Balancer
- B. Classic Load Balancer
- C. Gateway Load Balancer
- D. Network Load Balancer

---

### Q5
**Task:** 3.4 · **Difficulty:** medium

A security team must send all inbound and outbound VPC traffic through a fleet of third-party virtual firewall appliances. The appliances must scale horizontally and be inserted transparently without changing the applications. Which service should be used?

- A. Gateway Load Balancer
- B. Network Load Balancer with TCP listeners
- C. Application Load Balancer with AWS WAF
- D. Classic Load Balancer with sticky sessions

---

### Q6
**Task:** 3.4 · **Difficulty:** easy

Which protocol and port does a Gateway Load Balancer use to exchange traffic with its appliance targets?

- A. VXLAN on UDP port 4789
- B. GENEVE on UDP port 6081
- C. GRE on IP protocol 47
- D. HTTPS on TCP port 443

---

### Q7
**Task:** 3.4 · **Difficulty:** hard

A SaaS provider must give enterprise customers a fixed set of IP addresses to allow through their firewalls. The application also needs host-based routing to send tenant subdomains to different target groups. Which design meets both requirements with the LEAST operational overhead?

- A. An Application Load Balancer with an Elastic IP address attached to each node
- B. A Classic Load Balancer with host-based rules
- C. A Network Load Balancer with Elastic IP addresses that forwards to an Application Load Balancer target
- D. Elastic IP addresses on every EC2 instance, with Route 53 weighted records

---

### Q8
**Task:** 2.2 · **Difficulty:** medium

EC2 instances behind an internet-facing Application Load Balancer currently allow HTTP from 0.0.0.0/0 in their security group. The security team wants the instances to accept traffic only through the load balancer. What should the solutions architect do?

- A. Move the instances to a public subnet and remove the security group.
- B. Add a network ACL rule that denies all traffic except port 80.
- C. Replace the rule with one that allows HTTP from the VPC CIDR range of the public subnets only.
- D. Replace the rule with one that allows HTTP only from the load balancer's security group.

---

### Q9
**Task:** 3.4 · **Difficulty:** easy

Web server logs behind an Application Load Balancer show only the load balancer's private IP addresses as the source. The analytics team needs the real client IP address. Where can the application find it?

- A. In the TCP source address of each request
- B. In the X-Forwarded-For HTTP header
- C. In the Proxy Protocol v2 header that the ALB adds by default
- D. In the instance metadata service

---

### Q10
**Task:** 2.2 · **Difficulty:** medium

An Auto Scaling group behind an Application Load Balancer uses default settings. When the application process crashes, the ALB marks the instance unhealthy, but the Auto Scaling group never replaces it, so capacity stays reduced. What should be changed?

- A. Enable Elastic Load Balancing health checks on the Auto Scaling group.
- B. Increase the target group's healthy threshold.
- C. Enable detailed monitoring on the instances.
- D. Turn on cross-zone load balancing.

---

### Q11
**Task:** 2.1 · **Difficulty:** medium

A legacy web application keeps user sessions in local memory. After it was placed behind an Application Load Balancer with four instances, users are logged out randomly. The company needs a fix today with no code changes. What should the solutions architect do?

- A. Use a Network Load Balancer instead.
- B. Reduce the Auto Scaling group to one instance.
- C. Enable sticky sessions on the ALB target group.
- D. Enable cross-zone load balancing.

---

### Q12
**Task:** 2.1 · **Difficulty:** medium

The same application from the previous scenario will be refactored. The goal is the MOST scalable and resilient handling of user sessions, so that any instance can serve any request and instance loss does not log users out. What should be done?

- A. Keep sticky sessions and raise the cookie duration to 7 days.
- B. Store sessions on an EBS volume attached to each instance.
- C. Store sessions on instance store volumes.
- D. Store sessions in a shared external store such as Amazon ElastiCache or Amazon DynamoDB.

---

### Q13
**Task:** 2.1 · **Difficulty:** medium

Which statements about sticky session cookies on Elastic Load Balancing are correct? (Choose two.)

- A. With duration-based stickiness, an Application Load Balancer generates a cookie named AWSALB.
- B. An Application Load Balancer uses the AWSELB cookie for duration-based stickiness.
- C. With application-based stickiness, the ALB generates its own cookie named AWSALBAPP.
- D. A custom application cookie can be named AWSALBTG.
- E. Network Load Balancers implement stickiness with an AWSNLB cookie.

---

### Q14
**Task:** 2.2 · **Difficulty:** medium

A Network Load Balancer spans two Availability Zones. AZ a has 2 registered instances and AZ b has 8. Clients resolve both NLB IP addresses about equally. The instances in AZ a are overloaded while those in AZ b are mostly idle. What should the solutions architect do with the LEAST effort?

- A. Replace the NLB with a Classic Load Balancer.
- B. Enable cross-zone load balancing on the NLB.
- C. Enable sticky sessions on the target group.
- D. Increase the deregistration delay.

---

### Q15
**Task:** 4.2 · **Difficulty:** medium

A team is enabling cross-zone load balancing on several load balancers and wants to understand data transfer costs. For which load balancers does enabling cross-zone load balancing result in inter-AZ data transfer charges?

- A. Application Load Balancers only
- B. Classic Load Balancers only
- C. All Elastic Load Balancing types
- D. Network Load Balancers and Gateway Load Balancers

---

### Q16
**Task:** 3.4 · **Difficulty:** medium

A company hosts shop.example.com, blog.example.org and api.example.net. Each domain has its own TLS certificate. The company wants all three behind one load balancer with an HTTPS listener on port 443. What makes this possible?

- A. An Application Load Balancer with multiple certificates on the listener, using Server Name Indication
- B. A Classic Load Balancer with three certificates on one listener
- C. A Gateway Load Balancer that inspects the TLS handshake
- D. One wildcard certificate for *.example.com on the listener

---

### Q17
**Task:** 3.4 · **Difficulty:** medium

A company runs three Classic Load Balancers, one per HTTPS domain, because each CLB can serve only one certificate. It wants to reduce cost and management overhead. What should the solutions architect recommend?

- A. Put the three CLBs behind a Network Load Balancer.
- B. Combine the certificates into one Subject Alternative Name certificate on one CLB and add host-based rules to the CLB.
- C. Migrate to one Application Load Balancer that uses SNI with all three certificates and host-based routing rules.
- D. Use a Gateway Load Balancer to share the certificates.

---

### Q18
**Task:** 3.4 · **Difficulty:** medium

Which statements about using AWS Certificate Manager (ACM) public certificates with Elastic Load Balancing are correct? (Choose two.)

- A. ACM public certificates must be renewed manually every 90 days.
- B. ACM public certificates used with ELB carry no additional charge.
- C. An ACM certificate requested in one Region can be selected by load balancers in every Region.
- D. ACM public certificates can be installed directly on EC2 instances only if the instance uses Nitro.
- E. ACM renews DNS-validated public certificates automatically while the CNAME validation record remains in place.

---

### Q19
**Task:** 3.4 · **Difficulty:** easy

An engineer requested an ACM certificate in us-east-1 and is creating an Application Load Balancer in eu-west-1. The certificate does not appear in the listener's certificate list. What should the engineer do?

- A. Copy the certificate to eu-west-1 with the ACM CopyCertificate API.
- B. Attach the certificate to a CloudFront distribution and point the ALB to it.
- C. Change the ALB to a global load balancer.
- D. Request (or import) a certificate in ACM in eu-west-1.

---

### Q20
**Task:** 2.2 · **Difficulty:** hard

A healthcare application must encrypt traffic all the way from clients to the EC2 instances, and the load balancer must route requests by URL path. Which configuration meets these requirements?

- A. An Application Load Balancer with an HTTPS listener and an HTTPS target group, with certificates installed on the instances
- B. An Application Load Balancer with an HTTPS listener and an HTTP target group
- C. A Network Load Balancer with a TCP listener on port 443 passing traffic through to the instances
- D. A Gateway Load Balancer with TLS termination on the appliances

---

### Q21
**Task:** 2.2 · **Difficulty:** medium

Users upload large video files through an Application Load Balancer. Uploads can take up to 10 minutes. During scale-in, some uploads fail partway through. What should the solutions architect change?

- A. Disable cross-zone load balancing.
- B. Shorten the health check interval.
- C. Increase the target group's deregistration delay to more than 10 minutes.
- D. Enable sticky sessions with a 10-minute duration.

---

### Q22
**Task:** 3.2 · **Difficulty:** medium

An API behind an Application Load Balancer answers every request in under one second. Rolling deployments are slow because each instance waits about 5 minutes after deregistration before it is terminated. What should be changed?

- A. Increase the health check timeout.
- B. Reduce the target group's deregistration delay, for example to 30 seconds.
- C. Turn off connection multiplexing on the ALB.
- D. Increase the Auto Scaling group's cooldown.

---

### Q23
**Task:** 3.2 · **Difficulty:** easy

A company wants its Auto Scaling group to keep average CPU utilization of the group at about 50% with the least configuration effort. Which scaling policy should be used?

- A. Simple scaling with one CloudWatch alarm
- B. Scheduled scaling every hour
- C. Step scaling with five steps
- D. Target tracking scaling with a target of 50% average CPU

---

### Q24
**Task:** 3.2 · **Difficulty:** easy

An online retailer runs a flash sale every Friday at 09:00 and traffic triples within minutes. Instances take several minutes to become ready. How should the Auto Scaling group be configured to handle the spike?

- A. Add a scheduled action that raises the minimum and desired capacity shortly before 09:00 each Friday.
- B. Use a simple scaling policy with a 600-second cooldown.
- C. Increase the deregistration delay before the sale.
- D. Rely on the default EC2 health checks.

---

### Q25
**Task:** 3.2 · **Difficulty:** medium

An application's traffic follows a strong daily pattern that repeats every weekday, and new instances need 15 minutes to warm up. Reactive scaling always lags behind the morning ramp. Which feature addresses this with the LEAST manual tuning?

- A. Step scaling with a lower CPU threshold
- B. Scheduled scaling actions updated every week by an engineer
- C. Predictive scaling, which forecasts load from history and launches capacity in advance
- D. A larger maximum capacity

---

### Q26
**Task:** 3.2 · **Difficulty:** medium

A team wants an Auto Scaling group to add 1 instance when CPU is between 60% and 75%, 3 instances when it is between 75% and 90%, and 5 instances above 90%. Which scaling policy type supports this?

- A. Target tracking
- B. Step scaling
- C. Scheduled scaling
- D. Simple scaling

---

### Q27
**Task:** 3.2 · **Difficulty:** hard

An Auto Scaling group uses a target tracking policy on average CPU. New instances run CPU-heavy start-up tasks for 4 minutes, which pushes the group average up and causes the policy to launch even more instances. What should be configured?

- A. A longer health check grace period
- B. A larger maximum capacity
- C. A shorter deregistration delay
- D. A default instance warmup of about 4 minutes on the group

---

### Q28
**Task:** 3.2 · **Difficulty:** medium

A web application runs behind an Application Load Balancer in an Auto Scaling group. Which metrics are good choices for a target tracking scaling policy? (Choose two.)

- A. ALBRequestCountPerTarget
- B. The number of EBS volumes attached to each instance
- C. StatusCheckFailed_System
- D. Average CPUUtilization of the group
- E. The total number of objects in the application's S3 bucket

---

### Q29
**Task:** 2.1 · **Difficulty:** medium

Worker instances in an Auto Scaling group process messages from an Amazon SQS queue. Each instance can process about 100 messages per minute. The company wants the fleet size to follow the queue depth. What is the recommended scaling approach?

- A. Target tracking on the group's average CPU utilization
- B. Target tracking on a custom metric for backlog per instance (visible messages divided by running instances)
- C. Scheduled scaling based on the hours when messages arrive
- D. Step scaling on the queue's ApproximateAgeOfOldestMessage only

---

### Q30
**Task:** 3.2 · **Difficulty:** easy

An engineer in an AWS account created in 2025 tries to create a launch configuration for a new Auto Scaling group and the option is not available. What should the engineer use?

- A. An AMI with user data embedded
- B. A CloudFormation stack that creates a launch configuration
- C. A launch template
- D. A Spot Fleet request

---

### Q31
**Task:** 4.2 · **Difficulty:** medium

A stateless, fault-tolerant web tier runs 20 On-Demand instances around the clock in an Auto Scaling group. The company wants to cut compute cost while always keeping at least 4 On-Demand instances for baseline capacity. Which solution meets these requirements?

- A. Use a mixed instances policy with an On-Demand base capacity of 4, the rest as Spot Instances across several instance types.
- B. Replace the group with 20 Dedicated Instances.
- C. Change the launch template to request Spot Instances only, with a single instance type.
- D. Increase the scaling cooldown to reduce the number of launches.

---

### Q32
**Task:** 2.2 · **Difficulty:** medium

Before an instance in an Auto Scaling group is terminated during scale-in, the company must copy its application logs to Amazon S3. Which feature should be used?

- A. A scheduled scaling action
- B. Instance scale-in protection
- C. A longer health check grace period
- D. A lifecycle hook on the terminating transition

---

### Q33
**Task:** 3.2 · **Difficulty:** medium

A company has built a new golden AMI and updated the launch template. It needs to replace all 30 running instances in the Auto Scaling group with the new version gradually, keeping at least 90% of capacity healthy. What is the simplest way?

- A. Terminate all instances at once so the group relaunches them.
- B. Start an instance refresh with a minimum healthy percentage of 90%.
- C. Create a second Auto Scaling group and delete the first.
- D. Change the termination policy to OldestInstance and wait for scale-in events.

---

### Q34
**Task:** 2.2 · **Difficulty:** hard

An application must keep at least 4 healthy instances serving traffic even if an entire Availability Zone fails. The Auto Scaling group spans three Availability Zones and balances instances evenly. What is the smallest minimum capacity that guarantees this?

- A. 4
- B. 5
- C. 6
- D. 8

---

### Q35
**Task:** 3.2 · **Difficulty:** medium

An Auto Scaling group with the default termination policy has 3 instances in AZ a, 5 in AZ b and 4 in AZ c. A scale-in event removes one instance. Where is the instance terminated?

- A. In AZ a, because it has the fewest instances
- B. In AZ c, chosen at random
- C. Whichever instance has the highest CPU utilization
- D. In AZ b, because it has the most instances

---

### Q36
**Task:** 3.2 · **Difficulty:** medium

One instance in an Auto Scaling group is running a long data export that must not be interrupted by scale-in, while the other instances can be terminated normally. What should be used?

- A. Instance scale-in protection on that instance
- B. Termination protection on the Auto Scaling group
- C. A larger desired capacity
- D. Suspending the Launch process

---

### Q37
**Task:** 3.4 · **Difficulty:** medium

A team wants an HTTPS endpoint that invokes an AWS Lambda function for /reports and forwards other paths to EC2 instances, all behind one load balancer. Which load balancer supports this?

- A. Network Load Balancer
- B. Application Load Balancer
- C. Gateway Load Balancer
- D. Classic Load Balancer

---

### Q38
**Task:** 3.4 · **Difficulty:** medium

Amazon ECS runs many copies of a containerized service on the same EC2 container instances, each on a random host port. Which load balancer feature allows traffic to reach all of these tasks?

- A. Cross-zone load balancing on a Classic Load Balancer
- B. Sticky sessions on a Network Load Balancer
- C. Dynamic port mapping with an Application Load Balancer target group
- D. Gateway Load Balancer endpoints

---

### Q39
**Task:** 3.4 · **Difficulty:** medium

A TCP-based licensing service must see the real client IP address as the source address of each connection, and the protocol is not HTTP. Which load balancer configuration meets this requirement?

- A. Application Load Balancer with X-Forwarded-For
- B. Classic Load Balancer with HTTP listeners
- C. Gateway Load Balancer with appliance targets
- D. Network Load Balancer with instance targets, which preserve the client IP

---

### Q40
**Task:** 3.4 · **Difficulty:** medium

A company wants users to sign in through its social identity provider before reaching an internal web application, without changing application code. Which solution has the LEAST operational overhead?

- A. Configure an authenticate action on the Application Load Balancer listener rule with Amazon Cognito or OIDC.
- B. Put a Network Load Balancer in front and enable TLS listeners.
- C. Install an authentication proxy on every instance.
- D. Use a Gateway Load Balancer with an identity appliance.

---

### Q41
**Task:** 3.4 · **Difficulty:** medium

A public web application behind an Application Load Balancer is receiving SQL injection attempts. The company wants to block these at the edge of the application with managed rules. What should the solutions architect do?

- A. Add a network ACL that denies port 443.
- B. Associate an AWS WAF web ACL with managed rule groups to the ALB.
- C. Switch to a Network Load Balancer.
- D. Enable sticky sessions.

---

### Q42
**Task:** 2.2 · **Difficulty:** medium

New instances in an Auto Scaling group with ELB health checks are terminated and replaced repeatedly. Each instance needs about 6 minutes to finish bootstrapping before the health check URL responds. What should be changed?

- A. Reduce the target group's healthy threshold to 1.
- B. Switch the group to EC2 health checks only.
- C. Set the health check grace period to longer than the bootstrap time.
- D. Reduce the deregistration delay.

---

### Q43
**Task:** 2.2 · **Difficulty:** easy

An Auto Scaling group was created with subnets from only one Availability Zone. A review flags this as a resilience risk. What should be done?

- A. Increase the maximum capacity.
- B. Use a larger instance type.
- C. Enable detailed monitoring.
- D. Add subnets from additional Availability Zones to the Auto Scaling group.

---

### Q44
**Task:** 3.4 · **Difficulty:** medium

A company wants to offer its service privately to customers' VPCs in other AWS accounts without VPC peering or exposing it to the internet. The service runs on EC2 instances in an Auto Scaling group. What should be placed in front of the instances?

- A. A Network Load Balancer configured as an AWS PrivateLink endpoint service
- B. An internet-facing Application Load Balancer with a security group
- C. A Classic Load Balancer with cross-zone load balancing
- D. An Elastic IP address on each instance

---

### Q45
**Task:** 2.1 · **Difficulty:** medium

A company is preparing a stateful web application for horizontal scaling across many instances. Users' sessions and uploaded files are currently stored on each instance's local disk. Which changes are required? (Choose two.)

- A. Enable sticky sessions with a long cookie duration.
- B. Move session data to Amazon ElastiCache or Amazon DynamoDB.
- C. Use larger instances so fewer instances are needed.
- D. Put the instances in a cluster placement group.
- E. Store uploaded files in Amazon S3 or Amazon EFS instead of local disks.

---

### Q46
**Task:** 3.2 · **Difficulty:** medium

An Auto Scaling group takes 12 minutes to bring a new instance into service. Which actions will shorten the time to add capacity? (Choose two.)

- A. Build a golden AMI with the application pre-installed.
- B. Increase the scaling cooldown period.
- C. Increase the target group's deregistration delay.
- D. Add a warm pool of pre-initialized instances.
- E. Switch from a launch template to a launch configuration.

---

### Q47
**Task:** 3.4 · **Difficulty:** medium

Which conditions can an Application Load Balancer listener rule use to route requests? (Choose three.)

- A. URL path
- B. Host header
- C. Query string parameters
- D. The client's negotiated TLS cipher suite
- E. The target instance type
- F. The CPU utilization of the target

---

### Q48
**Task:** 3.4 · **Difficulty:** medium

Which capabilities does a Network Load Balancer provide? (Choose two.)

- A. Path-based routing to different target groups
- B. Lambda functions as targets
- C. A static IP address per Availability Zone, optionally an Elastic IP
- D. Duration-based cookie stickiness named AWSALB
- E. Load balancing of UDP traffic

---

### Q49
**Task:** 4.2 · **Difficulty:** medium

A development environment uses an Auto Scaling group that runs 10 instances 24 hours a day, but developers work only from 08:00 to 18:00 on weekdays. Which actions reduce cost? (Choose two.)

- A. Raise the group's minimum capacity to 10.
- B. Disable all health checks to avoid replacement launches.
- C. Add scheduled actions that set the capacity to 0 in the evening and back up in the morning on weekdays.
- D. Use Dedicated Hosts for the instances.
- E. Use a mixed instances policy that runs most instances as Spot Instances.

---

### Q50
**Task:** 2.2 · **Difficulty:** easy

A web tier must survive the failure of an Availability Zone with no manual action. Which design elements are required? (Choose two.)

- A. A load balancer with subnets in multiple Availability Zones
- B. A cluster placement group for the web servers
- C. A single larger instance with an Elastic IP address
- D. An Elastic IP address on the load balancer
- E. An Auto Scaling group spanning multiple Availability Zones

---

### Q51
**Task:** 3.4 · **Difficulty:** medium

A company runs firewall appliances behind a Gateway Load Balancer. Traffic is growing, and the team wants the appliance fleet to grow and shrink automatically while staying registered with the load balancer. What should be done?

- A. Assign Elastic IP addresses to each appliance and update route tables.
- B. Run the appliances in an Auto Scaling group attached to the Gateway Load Balancer target group.
- C. Replace the Gateway Load Balancer with an Application Load Balancer.
- D. Enable sticky sessions on the Gateway Load Balancer.

---

### Q52
**Task:** 2.2 · **Difficulty:** medium

A company runs the same application behind Application Load Balancers in two Regions. Clients need two static IP addresses that never change, and traffic must fail over automatically to the healthy Region. Which service should be added?

- A. A Network Load Balancer in each Region
- B. Route 53 simple routing records
- C. Elastic IP addresses on the ALBs
- D. AWS Global Accelerator with both ALBs as endpoints

---

### Q53
**Task:** 2.2 · **Difficulty:** medium

After a deployment, an Application Load Balancer returns HTTP 503 errors for all requests. All targets in the target group show as unhealthy. The new application version serves its health page at /status instead of /health, and nothing else changed. What should the solutions architect do?

- A. Enable cross-zone load balancing.
- B. Increase the deregistration delay.
- C. Update the target group's health check path to /status.
- D. Replace the ALB with a Network Load Balancer.

---

### Q54
**Task:** 3.4 · **Difficulty:** easy

A company wants all HTTP requests to its Application Load Balancer to be sent to HTTPS automatically, without any change on the instances. What should be configured?

- A. A listener on port 80 with a redirect action to HTTPS on port 443
- B. A security group rule that blocks port 80
- C. A second target group listening on port 443
- D. Sticky sessions on the port 80 listener

---

### Q55
**Task:** 3.4 · **Difficulty:** medium

During planned maintenance, a team wants the Application Load Balancer to return a simple "Service under maintenance" page with HTTP 503 for all requests, without any instances running. What should be used?

- A. A redirect action to an S3 bucket in another Region
- B. A listener rule with a fixed-response action
- C. A Lambda target that returns the page
- D. An empty target group with health checks disabled

---

### Q56
**Task:** 3.2 · **Difficulty:** medium

A team wants to send 10% of production traffic to a new application version running in a separate target group, then increase the share gradually, using one Application Load Balancer. Which feature should be used?

- A. Cross-zone load balancing
- B. Sticky sessions with a 10% duration
- C. Two separate load balancers with Route 53 failover records
- D. Weighted target groups in a forward action

---

### Q57
**Task:** 3.4 · **Difficulty:** medium

A compliance standard requires that the HTTPS listener of an Application Load Balancer accept only TLS 1.2 or later with strong ciphers. How should this be enforced?

- A. Select an ELB security policy that allows only TLS 1.2 and above on the listener.
- B. Configure the security group to allow only TLS 1.2.
- C. Configure the instances to reject TLS 1.0.
- D. Attach an AWS WAF rule that inspects the TLS version.

---

### Q58
**Task:** 3.4 · **Difficulty:** medium

A TCP-based financial messaging service behind a Network Load Balancer must use TLS. The company wants to offload TLS processing from the instances and manage certificates with ACM. What should be configured?

- A. Switch to an Application Load Balancer with an HTTP listener.
- B. Use a TCP listener and install the certificates on each instance.
- C. Use a TLS listener on the Network Load Balancer with an ACM certificate.
- D. Use a Gateway Load Balancer for TLS offload.

---

### Q59
**Task:** 2.2 · **Difficulty:** easy

Which statement correctly distinguishes high availability from scalability?

- A. High availability means adding larger instances; scalability means adding more Availability Zones.
- B. High availability and scalability both require a cluster placement group.
- C. Scalability requires multi-Region deployment; high availability does not.
- D. High availability keeps the system running through failures, often by spanning Availability Zones; scalability is the ability to handle more load by scaling up or out.

---

### Q60
**Task:** 2.2 · **Difficulty:** medium

A legacy application can run on only one instance at a time. The company wants the instance to be replaced automatically in another Availability Zone if it or its AZ fails, at the lowest cost. What should the solutions architect do?

- A. Create an Auto Scaling group across two AZs with minimum, maximum and desired capacity all set to 1.
- B. Run two instances in different AZs at all times behind an ALB.
- C. Create a CloudWatch alarm that reboots the instance.
- D. Use a spread placement group with one instance.

---

### Q61
**Task:** 3.2 · **Difficulty:** medium

An application is memory-bound, and the team wants its Auto Scaling group to scale on memory utilization. The metric is not available in CloudWatch by default. What should be done?

- A. Enable detailed monitoring on the instances.
- B. Use the ALBRequestCountPerTarget metric instead.
- C. Install the CloudWatch agent to publish memory utilization as a custom metric, and create a target tracking policy on it.
- D. Use EC2 status checks to detect memory pressure.

---

### Q62
**Task:** 4.2 · **Difficulty:** medium

An Auto Scaling group runs mostly on Spot Instances. The team wants the group to launch replacement instances proactively when EC2 signals that a Spot Instance is at elevated risk of interruption. Which feature should be enabled?

- A. Instance scale-in protection
- B. Capacity Rebalancing
- C. Predictive scaling
- D. A longer deregistration delay

---

### Q63
**Task:** 3.2 · **Difficulty:** medium

A team wants to try predictive scaling but first review the forecasts against actual load for a few weeks before it changes capacity. How should predictive scaling be configured?

- A. Enable predictive scaling with a scheduled action.
- B. Use step scaling with predictive alarms.
- C. Set the predictive policy's maximum capacity to zero.
- D. Create the predictive scaling policy in forecast only mode.

---

### Q64
**Task:** 3.2 · **Difficulty:** medium

Newly registered targets behind an Application Load Balancer need a few minutes of light traffic to warm their caches. When they get a full share of requests immediately, they time out. Which ALB feature helps?

- A. Slow start mode on the target group
- B. Connection draining
- C. Cross-zone load balancing
- D. Sticky sessions

---

### Q65
**Task:** 3.4 · **Difficulty:** medium

During a migration, a company wants one Application Load Balancer in AWS to distribute traffic across EC2 instances and on-premises servers reachable over AWS Direct Connect. How can the on-premises servers be registered?

- A. As instance targets using their hostnames
- B. As Lambda targets that proxy requests
- C. As IP targets using their private IP addresses
- D. They cannot be registered; use a separate on-premises load balancer

---

### Q66
**Task:** 3.2 · **Difficulty:** hard

An application's traffic rises sharply within one to two minutes. A target tracking policy using standard 1-minute metrics reacts too slowly. The company wants faster reaction with minimal custom code. What should be done?

- A. Replace target tracking with simple scaling and a 300-second cooldown.
- B. Publish the application metric at high resolution (10-second) and scale with a step scaling policy driven by a high-resolution CloudWatch alarm with a 10-second period.
- C. Increase the deregistration delay.
- D. Use a scheduled action every minute.

---

### Q67
**Task:** 2.2 · **Difficulty:** medium

A Network Load Balancer uses TCP health checks on port 8080. The web application occasionally hangs while the port still accepts connections, and the NLB keeps sending traffic to the broken instances. What should be changed?

- A. Enable cross-zone load balancing.
- B. Reduce the deregistration delay.
- C. Replace the NLB with a Classic Load Balancer.
- D. Change the target group health check to HTTP against an application health endpoint.

---

### Q68
**Task:** 3.4 · **Difficulty:** medium

An internal Application Load Balancer serves an HTTPS application at app.corp.internal, a private domain name used only inside the company. Public certificate authorities will not issue certificates for this name. How should the certificate be provided with the LEAST operational overhead?

- A. Issue a private certificate from AWS Private Certificate Authority through ACM and attach it to the listener.
- B. Request a public ACM certificate with email validation.
- C. Use a self-signed certificate created on each instance.
- D. Use HTTP instead of HTTPS for internal names.

---

### Q69
**Task:** 2.1 · **Difficulty:** medium

A three-tier application has a public web tier and a private application tier, each in its own Auto Scaling group. The web tier must call the application tier through a load balancer that is not reachable from the internet. What should be used between the tiers?

- A. An internet-facing Application Load Balancer with a restrictive security group
- B. Elastic IP addresses on the application instances
- C. An internal Application Load Balancer in private subnets
- D. A Gateway Load Balancer

---

### Q70
**Task:** 2.2 · **Difficulty:** medium

An internet-facing Application Load Balancer must distribute traffic to instances in private subnets in three Availability Zones. In which subnets should the ALB be placed?

- A. The same private subnets as the instances
- B. Public subnets in each of the three Availability Zones
- C. One public subnet in a single Availability Zone
- D. Any subnet in another VPC connected by peering

---

### Q71
**Task:** 2.2 · **Difficulty:** easy

A security team must keep a record of every request processed by an Application Load Balancer, including client IP, latency and response code, for later analysis. What should be enabled?

- A. VPC Flow Logs on the instance subnets only
- B. CloudWatch detailed monitoring
- C. AWS Config recording for the load balancer
- D. ALB access logs delivered to an Amazon S3 bucket

---

### Q72
**Task:** 3.2 · **Difficulty:** hard

A business application has steady usage from 08:00 to 18:00 that needs at least 10 instances, plus unpredictable spikes during the day. Overnight, 2 instances are enough. Which configuration handles both patterns with the LEAST manual effort?

- A. Scheduled actions that set the minimum to 10 at 08:00 and to 2 at 18:00, combined with a target tracking policy for the spikes
- B. A fixed group of 10 instances with no scaling policies
- C. Simple scaling with one CPU alarm and a 1-hour cooldown
- D. Predictive scaling only, with the minimum capacity set to 0

---

### Q73
**Task:** 3.4 · **Difficulty:** easy

Which load balancers support Server Name Indication (SNI) to serve multiple TLS certificates on one listener? (Choose two.)

- A. Classic Load Balancer
- B. Application Load Balancer
- C. Gateway Load Balancer
- D. Network Load Balancer
- E. A Classic Load Balancer with cross-zone load balancing enabled

---
