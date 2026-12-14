# Questions: Amazon VPC and Hybrid Networking

SAA-C03 · Module 25 · 102 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 3.4 · **Difficulty:** easy

A solutions architect is planning a new subnet for a batch tier. The subnet must hold at least 29 EC2 instances, each with one private IPv4 address. The architect wants the smallest subnet that works. Which subnet size should the architect choose?

- A. /28
- B. /27
- C. /26
- D. /25

---

### Q2
**Task:** 3.4 · **Difficulty:** easy

A developer creates a subnet with the CIDR block 10.0.4.0/24 and asks why the console shows 251 available IPv4 addresses instead of 256. Which addresses are unavailable for instances?

- A. 10.0.4.0, 10.0.4.1, 10.0.4.2, 10.0.4.3 and 10.0.4.255
- B. 10.0.4.0, 10.0.4.1, 10.0.4.254 and 10.0.4.255 plus one address for the internet gateway
- C. 10.0.4.1 through 10.0.4.5
- D. 10.0.4.0 and 10.0.4.255 only, plus three addresses held for the NAT gateway

---

### Q3
**Task:** 3.4 · **Difficulty:** medium

A company is creating a VPC with the primary CIDR block 10.20.0.0/16. The network team wants four equally sized subnets that use the whole range with no overlap. Which set of CIDR blocks meets this requirement?

- A. 10.20.0.0/17, 10.20.64.0/17, 10.20.128.0/17, 10.20.192.0/17
- B. 10.20.0.0/20, 10.20.16.0/20, 10.20.32.0/20, 10.20.48.0/20
- C. 10.20.0.0/18, 10.20.32.0/18, 10.20.64.0/18, 10.20.96.0/18
- D. 10.20.0.0/18, 10.20.64.0/18, 10.20.128.0/18, 10.20.192.0/18

---

### Q4
**Task:** 3.4 · **Difficulty:** easy

A team is choosing an IPv4 CIDR block for a new VPC. Which statement about the size of a VPC IPv4 CIDR block is correct?

- A. Each IPv4 CIDR block must be between /16 and /28, and more blocks can be added later as secondary CIDRs.
- B. The block can be any size from /8 to /28, so a single VPC can use the whole 10.0.0.0/8 range.
- C. The block must be exactly /16, and subnets are carved from it in fixed /24 sizes.
- D. The block can be any size from /16 to /32 so that a VPC can be sized for a single host.

---

### Q5
**Task:** 3.4 · **Difficulty:** medium

A company has a VPC with CIDR 10.0.0.0/16 and needs to peer it with a partner's VPC and connect it to an on-premises network that uses 10.0.0.0/8 internally. A new VPC must be created for a separate workload that will later connect to both. Which CIDR choice for the new VPC is MOST appropriate?

- A. 100.64.0.0/8, because carrier-grade NAT space never needs routing.
- B. 172.16.0.0/16, because it does not overlap the existing VPC or the on-premises 10.0.0.0/8 network.
- C. 10.0.0.0/16, because using the same CIDR in every VPC keeps the design consistent.
- D. 10.1.0.0/16, because it does not overlap with the existing VPC.

---

### Q6
**Task:** 3.4 · **Difficulty:** medium

An application VPC uses 10.0.0.0/16 and every address range is allocated to subnets. The team must add 4,000 more IP addresses for new subnets without migrating any existing resources. Which solution requires the LEAST effort?

- A. Create a new VPC with a larger CIDR block and migrate all resources into it.
- B. Resize the existing subnets to larger CIDR blocks.
- C. Associate a secondary IPv4 CIDR block, such as 10.1.0.0/20, with the VPC and create new subnets from it.
- D. Edit the VPC primary CIDR block to 10.0.0.0/15.

---

### Q7
**Task:** 1.2 · **Difficulty:** easy

A newly created EC2 instance in a custom VPC has a public IPv4 address, but it cannot be reached from the internet. The subnet's route table contains only the local route. An internet gateway is attached to the VPC. What should the solutions architect do?

- A. Assign an Elastic IP address instead of the auto-assigned public IP.
- B. Add a route for 0.0.0.0/0 that targets the internet gateway to the subnet's route table.
- C. Create a NAT gateway in the subnet and route 0.0.0.0/0 to it.
- D. Attach a second internet gateway to the VPC.

---

### Q8
**Task:** 1.2 · **Difficulty:** easy

Which statement correctly describes how a subnet is classified as public or private in an Amazon VPC?

- A. A subnet is public if it was created with the "public" option enabled in the subnet settings.
- B. A subnet is public if its network ACL allows inbound traffic from 0.0.0.0/0.
- C. A subnet is public if instances in it have security groups that allow inbound HTTP.
- D. A subnet is public if its associated route table has a route to an internet gateway.

---

### Q9
**Task:** 1.2 · **Difficulty:** medium

A company runs application servers in private subnets across two Availability Zones. The servers must download OS patches from the internet, but nothing on the internet may start a connection to them. The company wants a managed solution that keeps working if either AZ fails. Which solution meets these requirements with the LEAST operational overhead?

- A. Use AWS-managed NAT gateways with AZ-independent egress: a zonal NAT gateway in a public subnet in each AZ, with each private subnet routed to the NAT gateway in its own AZ.
- B. Create one zonal NAT gateway in a public subnet in the first AZ and route both private subnets to it.
- C. Launch a NAT instance in a public subnet in each AZ and disable the source/destination check.
- D. Place the servers in public subnets with security groups that deny all inbound traffic.

---

### Q10
**Task:** 3.4 · **Difficulty:** medium

A company deployed a single zonal NAT gateway in a public subnet in AZ-a. Private subnets in AZ-a, AZ-b and AZ-c all route 0.0.0.0/0 to it. During an AZ-a outage, instances in AZ-b and AZ-c lost internet access. The company wants to keep using zonal NAT gateways. What should the solutions architect do to prevent this?

- A. Replace the NAT gateway with a NAT instance in an Auto Scaling group spanning all three AZs.
- B. Enable cross-zone load balancing on the NAT gateway.
- C. Add a second Elastic IP address to the existing NAT gateway.
- D. Create a NAT gateway in a public subnet in each AZ and route each private subnet to the NAT gateway in the same AZ.

---

### Q11
**Task:** 4.4 · **Difficulty:** medium

A startup runs a small development VPC with one private subnet. Developers need occasional outbound internet access for package downloads, and traffic is a few GB per month. Downtime of the outbound path is acceptable. The startup wants to reduce cost, and it is willing to manage an instance. Which option is the MOST cost-effective?

- A. A NAT instance on a small burstable EC2 instance in a public subnet, with source/destination check disabled
- B. A regional NAT gateway
- C. A zonal NAT gateway in each of two AZs
- D. An interface VPC endpoint for each package repository

---

### Q12
**Task:** 1.2 · **Difficulty:** medium

An engineer launches an EC2 instance from a Linux AMI to act as a NAT instance in a public subnet. The private subnet route table sends 0.0.0.0/0 to the instance, but private instances still cannot reach the internet. The NAT instance itself can reach the internet. What is the MOST likely cause?

- A. The source/destination check is still enabled on the NAT instance.
- B. The NAT instance must be placed in the private subnet.
- C. NAT instances only work with IPv6 traffic.
- D. The private instances need public IP addresses.

---

### Q13
**Task:** 1.2 · **Difficulty:** easy

Which statement about NAT gateways is correct?

- A. A NAT gateway starts with 5 Gbps of bandwidth and scales automatically up to 100 Gbps.
- B. A zonal NAT gateway automatically fails over to another AZ if its AZ fails.
- C. A NAT gateway can be used as a bastion host for SSH access.
- D. A NAT gateway can be associated with security groups to restrict which instances may use it.

---

### Q14
**Task:** 3.4 · **Difficulty:** medium

A workload in private subnets sends a high volume of outbound connections to a single third-party API endpoint through a zonal NAT gateway. CloudWatch shows the ErrorPortAllocation metric increasing. What should the solutions architect do to resolve the issue with the LEAST change?

- A. Associate additional Elastic IP addresses (secondary IPs) with the NAT gateway.
- B. Increase the bandwidth setting of the NAT gateway to 100 Gbps.
- C. Replace the NAT gateway with a larger NAT instance.
- D. Add an interface VPC endpoint for the third-party API.

---

### Q15
**Task:** 1.2 · **Difficulty:** medium

Administrators must SSH into Linux EC2 instances in private subnets. The security team wants no inbound ports open to the internet, no SSH keys to manage, and every session logged. Which solution BEST meets these requirements?

- A. Assign Elastic IP addresses to the private instances and allow SSH from the corporate IP range.
- B. Deploy a bastion host in a public subnet that allows SSH from 0.0.0.0/0.
- C. Use AWS Systems Manager Session Manager with the SSM Agent and an instance profile, and send session logs to CloudWatch Logs or S3.
- D. Deploy a bastion host in a public subnet that allows SSH only from the corporate IP range.

---

### Q16
**Task:** 1.2 · **Difficulty:** easy

A company uses a bastion host in a public subnet to reach private instances. What should the bastion host's security group allow for inbound traffic to follow best practice?

- A. SSH on port 22 only from the company's public IP range
- B. SSH on port 22 from the private instances' security group
- C. SSH on port 22 from 0.0.0.0/0
- D. All traffic from the VPC CIDR

---

### Q17
**Task:** 1.2 · **Difficulty:** easy

Which statement correctly compares security groups and network ACLs?

- A. Security groups are stateful and support allow rules only. Network ACLs are stateless and support allow and deny rules.
- B. Both are stateful, but only network ACLs are evaluated in rule-number order.
- C. Security groups are stateless and support deny rules. Network ACLs are stateful and support allow rules only.
- D. Security groups apply at the subnet level and network ACLs apply at the instance level.

---

### Q18
**Task:** 1.2 · **Difficulty:** medium

A network ACL associated with a public subnet has the following inbound rules: rule 100 ALLOW TCP 443 from 0.0.0.0/0; rule 110 DENY all traffic from 203.0.113.0/24; rule * DENY all. A client at 203.0.113.25 sends HTTPS requests to a web server in the subnet. What happens?

- A. The request is denied because of the default rule *.
- B. The request is allowed only if the server's security group also has a deny rule for the client.
- C. The request is denied because deny rules take precedence over allow rules.
- D. The request is allowed because rule 100 matches first.

---

### Q19
**Task:** 1.2 · **Difficulty:** medium

A web server in a public subnet responds on TCP 443. The subnet's custom network ACL allows inbound TCP 443 from 0.0.0.0/0 and allows outbound TCP 443 to 0.0.0.0/0. The security group allows inbound 443. Clients time out. What must be changed?

- A. Add an inbound NACL rule that allows TCP ports 1024-65535 from 0.0.0.0/0.
- B. Add an outbound rule to the security group that allows TCP 443.
- C. Add an outbound NACL rule that allows TCP ports 1024-65535 to 0.0.0.0/0.
- D. Change the NACL to the default NACL with a deny-all rule.

---

### Q20
**Task:** 1.2 · **Difficulty:** easy

A solutions architect creates a new custom network ACL and associates it with a subnet. Immediately afterward, all traffic to and from instances in the subnet stops. Why?

- A. Associating a NACL resets all security groups in the subnet.
- B. New custom NACLs only allow traffic from the VPC CIDR.
- C. A subnet can only be associated with the default NACL.
- D. A newly created custom NACL denies all inbound and outbound traffic until you add allow rules.

---

### Q21
**Task:** 1.2 · **Difficulty:** hard

A three-tier application uses an ALB in public subnets, app servers in private app subnets and an Amazon RDS for MySQL DB instance in private DB subnets. The security team requires that only the app servers can connect to the database, even as app servers scale in and out and receive new IP addresses. Which configuration meets this requirement with the LEAST ongoing maintenance?

- A. In the DB security group, add a deny rule for the ALB security group.
- B. In the DB security group, allow inbound TCP 3306 from 0.0.0.0/0, and rely on the DB being in a private subnet.
- C. In the DB security group, allow inbound TCP 3306 with the app servers' security group as the source.
- D. Add a NACL rule on the DB subnets allowing TCP 3306 from each app server's private IP address.

---

### Q22
**Task:** 1.2 · **Difficulty:** medium

A company wants to block a specific malicious IPv4 address range from reaching every instance in a subnet, while all other internet clients must continue to reach the web servers. Which is the SIMPLEST control to use at the VPC layer?

- A. Create a VPC Flow Log filter that rejects the range.
- B. Add a DENY inbound rule for the range to the subnet's network ACL with a lower rule number than the rule that allows HTTP/HTTPS.
- C. Add a deny rule to the web servers' security group.
- D. Remove the internet gateway route from the subnet's route table.

---

### Q23
**Task:** 3.4 · **Difficulty:** medium

VPC A (10.0.0.0/16) is peered with VPC B (10.1.0.0/16), and VPC B is peered with VPC C (10.2.0.0/16). Instances in VPC A cannot reach instances in VPC C. What is the cause, and what is the fix?

- A. VPC peering is not transitive. Create a peering connection between VPC A and VPC C and add routes in both VPCs.
- B. VPC B must enable IP forwarding on its route tables.
- C. Peering connections require the same AWS account. Move VPC C into the same account.
- D. The CIDR blocks overlap. Re-address VPC C.

---

### Q24
**Task:** 3.4 · **Difficulty:** easy

A team created and accepted a VPC peering connection between two VPCs in the same Region. Instances still cannot communicate. Security groups allow the traffic. What is the MOST likely missing step?

- A. Add routes in the route tables of both VPCs that send the peer VPC's CIDR to the peering connection.
- B. Create a transit gateway to activate the peering connection.
- C. Attach an internet gateway to both VPCs.
- D. Enable DNS hostnames on both VPCs.

---

### Q25
**Task:** 1.2 · **Difficulty:** medium

Two VPCs in the same Region and in different AWS accounts are connected by VPC peering. The database security group in VPC B must allow traffic only from the application servers in VPC A, even as their IPs change. What should the solutions architect configure?

- A. Reference VPC A's security group by name in a NACL rule in VPC B.
- B. In VPC B's database security group, reference VPC A's application security group (using the account ID and group ID) as the source.
- C. Security group referencing is not supported across accounts, so a Network Firewall is required.
- D. Add VPC A's entire CIDR block to the DB security group.

---

### Q26
**Task:** 3.4 · **Difficulty:** medium

A company has 40 VPCs across several accounts in one Region and needs full mesh connectivity among them plus connectivity to an on-premises data center through a single VPN. The current peering mesh is difficult to manage. Which solution is MOST operationally efficient?

- A. Create additional VPC peering connections until every VPC is peered with every other VPC, and add a VPN to each VPC.
- B. Deploy an AWS Transit Gateway, share it with the other accounts through AWS RAM, attach each VPC, and attach the Site-to-Site VPN to the transit gateway.
- C. Use a Direct Connect gateway to route traffic between the VPCs.
- D. Use AWS VPN CloudHub to connect the VPCs to each other.

---

### Q27
**Task:** 4.4 · **Difficulty:** medium

A company needs private connectivity between exactly two VPCs in the same Region. Traffic between them is several TB per month. Which option is the MOST cost-effective?

- A. Site-to-Site VPN between the two VPCs over the internet
- B. AWS Transit Gateway
- C. AWS PrivateLink with an NLB in one VPC
- D. VPC peering

---

### Q28
**Task:** 1.2 · **Difficulty:** easy

Application servers in a private subnet upload data to Amazon S3 in the same Region through a NAT gateway. The company wants the traffic to stay on the AWS network and to stop paying NAT gateway data processing charges for it. Which solution meets these requirements MOST cost-effectively?

- A. Move the servers to a public subnet so traffic bypasses the NAT gateway.
- B. Enable S3 Transfer Acceleration on the bucket.
- C. Create an interface VPC endpoint for Amazon S3.
- D. Create a gateway VPC endpoint for Amazon S3 and add it to the private subnets' route tables.

---

### Q29
**Task:** 3.4 · **Difficulty:** medium

An on-premises data center is connected to a VPC with AWS Direct Connect (private VIF). On-premises applications must access Amazon S3 privately, using private IP addresses, without going over the internet. Which solution meets this requirement?

- A. Use S3 Transfer Acceleration from on premises.
- B. Route S3 traffic from on premises through a NAT gateway in the VPC.
- C. Create an interface VPC endpoint for S3 and have on-premises applications use the endpoint-specific DNS names over Direct Connect.
- D. Create a gateway VPC endpoint for S3 and advertise its prefix list to on premises.

---

### Q30
**Task:** 1.2 · **Difficulty:** medium

A Lambda function attached to private subnets in a VPC must read and write an Amazon DynamoDB table. The subnets have no NAT gateway, and the company does not want any internet path. Which solution is the MOST cost-effective?

- A. Create a DynamoDB Accelerator (DAX) cluster in the VPC.
- B. Add a NAT gateway and an internet gateway.
- C. Remove the Lambda function from the VPC.
- D. Create a gateway VPC endpoint for DynamoDB, associate it with the Lambda subnets' route tables, and allow access in the endpoint policy and the function's IAM role.

---

### Q31
**Task:** 1.2 · **Difficulty:** medium

A company wants instances in a VPC to reach Amazon SQS, AWS KMS and Amazon CloudWatch Logs without using a NAT gateway or internet gateway. The application uses the default service hostnames and the code must not change. What should the solutions architect do?

- A. Peer the VPC with the AWS service VPC.
- B. Create interface VPC endpoints and update the application to use regional public IP addresses.
- C. Create interface VPC endpoints for each service with private DNS enabled, and enable DNS hostnames and DNS resolution on the VPC.
- D. Create gateway VPC endpoints for each service.

---

### Q32
**Task:** 1.2 · **Difficulty:** medium

Instances in a VPC use an interface VPC endpoint for AWS Secrets Manager. Calls to the endpoint time out, while DNS correctly resolves the service name to private IPs in the VPC. What is the MOST likely cause?

- A. Interface endpoints require a NAT gateway in the same subnet.
- B. The endpoint policy is missing, which blocks network connectivity.
- C. The route table lacks a route to the endpoint.
- D. The security group attached to the endpoint network interfaces does not allow inbound HTTPS (TCP 443) from the instances.

---

### Q33
**Task:** 1.2 · **Difficulty:** hard

A company's S3 bucket holds sensitive data. The bucket must only be accessible from a specific VPC through a gateway VPC endpoint, even for users with valid IAM permissions. Which bucket policy approach meets this requirement?

- A. Attach an endpoint policy to the gateway endpoint that allows only that bucket.
- B. Deny all requests where aws:SourceIp is not the VPC CIDR block.
- C. Deny all S3 actions unless the request's aws:SourceVpce condition key equals the gateway endpoint ID.
- D. Enable S3 Block Public Access on the bucket.

---

### Q34
**Task:** 3.4 · **Difficulty:** medium

A SaaS provider hosts an API in its own VPC behind a Network Load Balancer. Hundreds of customers in their own AWS accounts must consume the API privately. Many customers use CIDR blocks that overlap with the provider's VPC. Which solution meets these requirements?

- A. Expose the NLB as a VPC endpoint service (AWS PrivateLink) and have each customer create an interface endpoint in their VPC
- B. VPC peering between the provider VPC and each customer VPC
- C. A transit gateway shared with every customer
- D. Make the NLB internet-facing and restrict it with security groups

---

### Q35
**Task:** 1.2 · **Difficulty:** medium

Which of the following can be reached using a gateway VPC endpoint? (Choose two.)

- A. Amazon Kinesis Data Streams
- B. AWS Systems Manager
- C. Amazon S3
- D. Amazon DynamoDB
- E. Amazon SQS

---

### Q36
**Task:** 4.4 · **Difficulty:** hard

A company has a central shared-services VPC that is connected to 20 spoke VPCs through a transit gateway. Each spoke VPC currently has its own interface VPC endpoints for the same 10 AWS services in 3 AZs. The finance team wants to reduce endpoint cost without exposing traffic to the internet. Which solution is MOST cost-effective?

- A. Centralize the interface endpoints in the shared-services VPC, disable private DNS on them, and use Route 53 private hosted zones associated with the spoke VPCs to resolve service names to the central endpoints.
- B. Replace interface endpoints with gateway endpoints for all 10 services.
- C. Replace the interface endpoints with NAT gateways in each spoke VPC.
- D. Use VPC peering instead of the transit gateway so that endpoints can be shared.

---

### Q37
**Task:** 1.2 · **Difficulty:** medium

A company's security team needs to capture information about the IP traffic going to and from network interfaces in a VPC, including accepted and rejected connections, for analysis with Amazon Athena. Which solution meets this requirement with the LEAST operational overhead?

- A. Enable VPC Traffic Mirroring to an NLB and store packets in Amazon S3.
- B. Enable AWS CloudTrail data events for the VPC.
- C. Enable VPC Flow Logs for the VPC with Amazon S3 as the destination, and query the logs with Athena.
- D. Install packet capture agents on every EC2 instance and upload logs to S3.

---

### Q38
**Task:** 1.2 · **Difficulty:** hard

An instance in a subnet receives SSH requests from an administrator's IP. VPC Flow Logs for the instance ENI show the inbound traffic on port 22 as ACCEPT, and the matching outbound response traffic to the administrator's ephemeral port as REJECT. What is the MOST likely cause?

- A. The route table has no route to the internet gateway.
- B. The instance's security group does not allow outbound traffic to the administrator.
- C. The subnet's network ACL does not allow outbound traffic to the administrator's ephemeral port range.
- D. The instance's security group does not allow inbound SSH.

---

### Q39
**Task:** 1.2 · **Difficulty:** medium

Which destinations can VPC Flow Logs publish to directly? (Choose three.)

- A. Amazon S3
- B. Amazon Kinesis Data Streams
- C. AWS CloudTrail
- D. Amazon Data Firehose
- E. Amazon OpenSearch Service
- F. Amazon CloudWatch Logs

---

### Q40
**Task:** 1.2 · **Difficulty:** medium

A team enabled VPC Flow Logs and created an IAM role for publishing to Amazon CloudWatch Logs, but no log streams appear. Flow log status shows an error about access. What is the MOST likely cause?

- A. CloudWatch Logs requires a VPC interface endpoint before flow logs can be delivered.
- B. Flow logs to CloudWatch Logs only work for the default VPC.
- C. The IAM role's trust policy does not allow vpc-flow-logs.amazonaws.com to assume it, or its permissions do not include the CloudWatch Logs actions needed (such as logs:CreateLogStream and logs:PutLogEvents).
- D. Flow logs must be enabled on every ENI separately before they work at the VPC level.

---

### Q41
**Task:** 1.2 · **Difficulty:** medium

Which type of traffic is NOT captured by VPC Flow Logs?

- A. Queries from instances to the Amazon-provided DNS server (Route 53 Resolver)
- B. Traffic between two EC2 instances in different subnets of the same VPC
- C. Traffic rejected by a network ACL
- D. Traffic from the internet to a public load balancer's network interfaces

---

### Q42
**Task:** 1.2 · **Difficulty:** easy

A company needs an encrypted connection between its data center and a VPC within a few days. Bandwidth needs are modest, and the connection can run over the internet. Which solution meets these requirements?

- A. AWS PrivateLink
- B. AWS Site-to-Site VPN with a virtual private gateway (or transit gateway) on the AWS side and a customer gateway for the on-premises device
- C. VPC peering with the data center network
- D. AWS Direct Connect dedicated connection

---

### Q43
**Task:** 1.2 · **Difficulty:** medium

A Site-to-Site VPN connection shows both tunnels UP. On-premises hosts can ping each other but cannot reach EC2 instances in the VPC. The VPN uses a virtual private gateway with dynamic (BGP) routing. Which TWO actions are MOST likely required? (Choose two.)

- A. Allow inbound traffic (for example ICMP for ping) from the on-premises CIDR in the instances' security groups.
- B. Create a NAT gateway in each private subnet.
- C. Enable the source/destination check on the instances.
- D. Attach an internet gateway to the VPC.
- E. Enable route propagation for the virtual private gateway on the VPC subnet route tables (or add static routes to the on-premises CIDR).

---

### Q44
**Task:** 3.4 · **Difficulty:** medium

A company has three branch offices, each with its own Site-to-Site VPN connection to the same virtual private gateway. The branches must also communicate with each other securely and cheaply using the existing connections. Which solution meets these requirements?

- A. Create VPC peering connections between the branch networks.
- B. Use AWS VPN CloudHub by configuring each customer gateway with a unique BGP ASN and dynamic routing on the shared virtual private gateway.
- C. Order a Direct Connect connection for each branch.
- D. Deploy AWS Client VPN for each branch office.

---

### Q45
**Task:** 3.4 · **Difficulty:** medium

A company needs consistent, low-latency, high-bandwidth private connectivity of 10 Gbps between its data center and AWS for daily transfers of large datasets. The company can wait several weeks for setup. Which solution BEST meets these requirements?

- A. An AWS Direct Connect 10 Gbps dedicated connection at a Direct Connect location with a private virtual interface
- B. Site-to-Site VPN with a virtual private gateway
- C. AWS DataSync over the internet
- D. Accelerated Site-to-Site VPN

---

### Q46
**Task:** 3.4 · **Difficulty:** easy

Which type of AWS Direct Connect virtual interface should be used to access public AWS services, such as Amazon S3 public endpoints, over the Direct Connect link?

- A. Hosted virtual interface on a VPN
- B. Transit virtual interface
- C. Public virtual interface
- D. Private virtual interface

---

### Q47
**Task:** 3.4 · **Difficulty:** medium

A company has one Direct Connect connection in us-east-1. It needs private access from its data center to VPCs in us-east-1, eu-west-1 and ap-southeast-2. VPC-to-VPC traffic is not required. Which solution meets these requirements with the LEAST effort?

- A. Order a separate Direct Connect connection in each Region.
- B. Create VPC peering connections from the us-east-1 VPC to the other VPCs and route traffic through it.
- C. Create a Direct Connect gateway, associate it with the virtual private gateways of the three VPCs, and connect to it with a private VIF.
- D. Create a public VIF and access the VPCs through their public IP addresses.

---

### Q48
**Task:** 1.2 · **Difficulty:** medium

A financial company uses a 10 Gbps AWS Direct Connect dedicated connection. A new regulation requires that data in transit over the connection be encrypted, with the least possible impact on throughput. Which solution BEST meets this requirement?

- A. Direct Connect encrypts all traffic by default, so no action is required.
- B. Enable MACsec on the Direct Connect dedicated connection, using a supported router at the customer side.
- C. Run a Site-to-Site VPN over the internet in place of Direct Connect.
- D. Enable TLS on the Direct Connect gateway.

---

### Q49
**Task:** 1.2 · **Difficulty:** medium

A company wants IPsec encryption over its existing AWS Direct Connect connection to a transit gateway, using private IP addresses for the VPN endpoints. Which approach meets this requirement?

- A. Use AWS PrivateLink to encrypt Direct Connect traffic.
- B. Create a Private IP Site-to-Site VPN connection to the transit gateway over a transit VIF on the Direct Connect gateway.
- C. Enable MACsec on a hosted connection.
- D. Configure a public VIF and create a VPN connection to a virtual private gateway over public IPs.

---

### Q50
**Task:** 1.2 · **Difficulty:** hard

A company runs critical production workloads that depend on AWS Direct Connect. The business requires maximum resiliency against device, connection and location failure. Which design meets this requirement?

- A. Separate connections terminating on separate devices in at least two Direct Connect locations
- B. One Direct Connect connection with a Site-to-Site VPN as backup
- C. Two Direct Connect connections at a single Direct Connect location
- D. One Direct Connect connection at each of two locations

---

### Q51
**Task:** 4.4 · **Difficulty:** medium

A company uses a single AWS Direct Connect connection for hybrid traffic. Management wants a backup path if Direct Connect fails, at the lowest cost. Reduced bandwidth during failover is acceptable. Which solution meets these requirements?

- A. An AWS Snowball Edge device kept on site
- B. A Site-to-Site VPN connection to the same virtual private gateway or transit gateway as a backup path
- C. AWS Global Accelerator in front of the VPC
- D. A second Direct Connect connection at another location

---

### Q52
**Task:** 3.4 · **Difficulty:** hard

A company connects its data center to AWS over the internet using Site-to-Site VPN. It needs about 5 Gbps of aggregate encrypted throughput, which is more than one standard tunnel (about 1.25 Gbps) can carry. Which solution meets this requirement?

- A. Enable accelerated VPN on a virtual private gateway to raise the per-tunnel limit.
- B. Switch to AWS Client VPN to remove per-tunnel limits.
- C. Attach several VPN connections to a virtual private gateway and enable ECMP.
- D. Terminate the VPN connections on a transit gateway and use multiple tunnels with equal-cost multi-path (ECMP) routing over BGP.

---

### Q53
**Task:** 3.4 · **Difficulty:** medium

A company wants one AWS Direct Connect connection to provide on-premises access to 30 VPCs in two Regions, and the VPCs must also be able to communicate with each other. Which architecture meets these requirements?

- A. A transit VIF to a Direct Connect gateway associated with a transit gateway in each Region, with the VPCs attached to their Region's transit gateway and the two transit gateways peered
- B. A private VIF to a Direct Connect gateway associated with all 30 virtual private gateways
- C. A public VIF and VPC peering between all VPCs
- D. One VPN connection per VPC using AWS VPN CloudHub

---

### Q54
**Task:** 3.4 · **Difficulty:** medium

A company needs to isolate development VPCs from production VPCs while both connect to shared services and to on premises through the same transit gateway. Which transit gateway feature should the solutions architect use?

- A. Network ACLs on the transit gateway
- B. Multiple transit gateway route tables, with each VPC attachment associated to a route table and only selected routes propagated to it
- C. VPC peering between the transit gateway and each VPC
- D. Security groups on transit gateway attachments

---

### Q55
**Task:** 3.4 · **Difficulty:** easy

A media company needs to send UDP multicast traffic between EC2 instances in several VPCs for a legacy market-data feed. Which AWS service supports IP multicast?

- A. AWS Transit Gateway
- B. VPC peering
- C. Network Load Balancer
- D. AWS Direct Connect gateway

---

### Q56
**Task:** 1.2 · **Difficulty:** medium

A company uses a transit gateway to connect many VPCs in the same Region. The security team wants database security groups in one VPC to allow traffic from the application security group in another VPC, rather than from CIDR ranges. Which approach meets this requirement?

- A. Add the security group ID to the transit gateway route table.
- B. Enable security group referencing support on the transit gateway and on the VPC attachments, then reference the application security group in the database security group's inbound rules.
- C. This is impossible. Security groups can only reference groups in the same VPC or across VPC peering.
- D. Use a Network ACL that references the application security group.

---

### Q57
**Task:** 3.4 · **Difficulty:** medium

A company's data center connects to AWS through a transit VIF. The company wants to share this Direct Connect connection with VPCs in many accounts in the same Region and minimize the number of virtual interfaces. Which design should be used?

- A. Share the Direct Connect connection itself through AWS RAM.
- B. Connect the transit VIF to a Direct Connect gateway associated with a transit gateway, and share the transit gateway with other accounts through AWS Resource Access Manager.
- C. Use VPC peering from a central VPC to all other VPCs, and connect the central VPC through a private VIF.
- D. Create one private VIF per VPC on the same connection.

---

### Q58
**Task:** 1.2 · **Difficulty:** medium

A security team needs to copy all network packets from selected EC2 instances' network interfaces to a fleet of third-party intrusion detection appliances for deep packet inspection, without installing agents. Which feature meets this requirement?

- A. AWS Network Firewall alert logs
- B. VPC Traffic Mirroring with the appliances behind a Network Load Balancer or Gateway Load Balancer as the mirror target
- C. VPC Flow Logs
- D. Amazon GuardDuty

---

### Q59
**Task:** 1.2 · **Difficulty:** easy

Instances in a dual-stack private subnet must reach the internet over IPv6 for software updates. Internet hosts must not be able to start IPv6 connections to the instances. Which component should the solutions architect add?

- A. An internet gateway with a ::/0 route
- B. An egress-only internet gateway, with a ::/0 route from the subnet's route table
- C. A network ACL that denies inbound IPv6
- D. A NAT gateway

---

### Q60
**Task:** 3.4 · **Difficulty:** medium

A company enabled IPv6 on its VPC and subnets. An Auto Scaling group now fails to launch instances in one subnet with an error about insufficient free addresses, even though IPv6 addresses are abundant. The subnet is dual-stack. What is the cause, and what should the solutions architect do?

- A. IPv6 must be disabled on the subnet.
- B. Every instance in a dual-stack subnet still needs a private IPv4 address, and the subnet has run out. Add a secondary IPv4 CIDR block to the VPC and create a new subnet from it.
- C. Assign Elastic IP addresses to the instances.
- D. The VPC has reached its limit of five IPv6 CIDR blocks.

---

### Q61
**Task:** 3.4 · **Difficulty:** easy

Which statement about IPv6 in Amazon VPC is correct?

- A. Amazon-provided IPv6 addresses are globally unique, and a dual-stack VPC still requires an IPv4 CIDR block for the VPC.
- B. Security groups do not support IPv6 rules.
- C. IPv6 addresses assigned from an Amazon-provided block are private and need NAT to reach the internet.
- D. An IPv6 VPC CIDR block can be any size from /16 to /28.

---

### Q62
**Task:** 4.4 · **Difficulty:** medium

A company runs an application on EC2 instances that send large amounts of data to each other across Availability Zones using public IPv4 addresses (Elastic IPs) in the same Region. Which change will MOST reduce data transfer charges?

- A. Add a NAT gateway between the instances.
- B. Use an internet gateway route for the traffic.
- C. Move the instances to different Regions.
- D. Have the instances communicate using private IP addresses.

---

### Q63
**Task:** 4.4 · **Difficulty:** medium

A company is reviewing network charges. Which data transfer path is generally free of data transfer charges? (Choose two.)

- A. Data transfer into AWS from the internet (ingress)
- B. Traffic between two EC2 instances in different AZs in the same Region using private IP addresses
- C. Data transfer from EC2 to the internet beyond the free tier
- D. Data transfer between Regions
- E. Traffic between two EC2 instances in the same Availability Zone using private IP addresses

---

### Q64
**Task:** 4.4 · **Difficulty:** medium

A company's EC2 application sends large report files from us-east-1 to users around the world over the internet. Most users download the same reports. The company wants to reduce data transfer out costs and improve download speed. Which solution meets these requirements?

- A. Use AWS Global Accelerator in front of the EC2 instances.
- B. Enable S3 Transfer Acceleration and have users download directly from S3.
- C. Move the EC2 instances to a larger instance type with more bandwidth.
- D. Store the reports in Amazon S3 and serve them through Amazon CloudFront.

---

### Q65
**Task:** 4.4 · **Difficulty:** hard

Private subnets in a VPC send about 50 TB per month to Amazon S3 buckets in the same Region through a NAT gateway, and smaller amounts to an external SaaS API on the internet. The company wants to lower the monthly network bill without changing application code. Which solution is MOST cost-effective?

- A. Add an interface VPC endpoint for S3 and remove the NAT gateway.
- B. Replace the NAT gateway with three NAT gateways, one per AZ.
- C. Enable S3 Transfer Acceleration on the buckets.
- D. Add an S3 gateway VPC endpoint to the private subnets' route tables and keep the NAT gateway for the SaaS API traffic.

---

### Q66
**Task:** 4.4 · **Difficulty:** medium

Since February 2024, a company notices a new line item on its bill for public IPv4 addresses. It has many EC2 instances with auto-assigned public IPs that only need outbound internet access, plus some unattached Elastic IPs. Which actions will reduce this charge? (Choose two.)

- A. Convert the auto-assigned public IPs to Elastic IPs.
- B. Enable VPC Flow Logs on the subnets.
- C. Use AWS Global Accelerator to give each instance a static anycast IP.
- D. Move instances that only need outbound access into private subnets behind a NAT gateway, and disable auto-assign public IPv4.
- E. Release Elastic IP addresses that are not associated with running resources.

---

### Q67
**Task:** 4.4 · **Difficulty:** medium

A company has a dozen workloads that must connect to many AWS services and to 15 VPCs. The architect is comparing connectivity costs. Which statement about network costs is correct?

- A. Interface VPC endpoints have no charge for data processed.
- B. VPC peering charges per hour for each peering connection.
- C. Gateway VPC endpoints charge per hour per AZ.
- D. Transit gateway charges per attachment per hour and per GB of data processed.

---

### Q68
**Task:** 1.2 · **Difficulty:** medium

A company wants to inspect and filter all traffic entering and leaving its VPCs, including stateful domain-name filtering for outbound HTTPS (allowing only *.example.com and a third-party repository) and intrusion prevention signatures. The company prefers a managed service. Which solution meets these requirements?

- A. Security groups with outbound rules for the allowed domains
- B. AWS WAF attached to an internet gateway
- C. AWS Network Firewall with stateful domain list rule groups and Suricata-compatible IPS rules
- D. Network ACLs with deny rules for known bad IP addresses

---

### Q69
**Task:** 1.2 · **Difficulty:** hard

A company has 60 accounts in AWS Organizations, each with VPCs. The security team wants the same AWS Network Firewall policies deployed and enforced on all current and future VPCs, with central management. Which solution meets these requirements with the LEAST operational overhead?

- A. Use a service control policy that requires Network Firewall.
- B. Use AWS Config rules to report VPCs without a firewall.
- C. Use AWS Firewall Manager with a Network Firewall policy scoped to the organization.
- D. Write a CloudFormation template for Network Firewall and ask each account owner to deploy it.

---

### Q70
**Task:** 1.2 · **Difficulty:** medium

A company wants centralized, stateful inspection of all traffic between VPCs that are attached to a transit gateway. It wants a managed AWS service, with no firewall appliances to patch or scale. Which approach meets these requirements?

- A. Enable security group referencing on the transit gateway.
- B. Deploy AWS Network Firewall in a central inspection path for the transit gateway, and use transit gateway route tables to send inter-VPC traffic through the firewall.
- C. Attach an AWS WAF web ACL to the transit gateway.
- D. Use VPC Flow Logs on the transit gateway to drop bad traffic.

---

### Q71
**Task:** 1.2 · **Difficulty:** medium

A company uses AWS Organizations. In every member account, only the central network team's IAM role may create or attach internet gateways. All other principals, including account administrators, must be blocked, and the control must apply automatically to new accounts. Which solution meets these requirements?

- A. Run a script that removes 0.0.0.0/0 routes from all route tables every hour.
- B. Turn on VPC Block Public Access in bidirectional mode in each account.
- C. Apply a network ACL that denies all traffic to every subnet.
- D. Attach an SCP to the organization root that denies ec2:CreateInternetGateway and ec2:AttachInternetGateway unless aws:PrincipalArn matches the network team's role.

---

### Q72
**Task:** 1.2 · **Difficulty:** easy

A new AWS account was opened, and a developer launches an EC2 instance in the default VPC without choosing a subnet. The instance is immediately reachable over SSH from the internet when its security group allows it. Why?

- A. The default security group allows all inbound traffic from the internet.
- B. Default VPC subnets are public: the VPC has an attached internet gateway with a 0.0.0.0/0 route, and instances in default subnets get public IPv4 addresses automatically.
- C. The default VPC has no network ACLs.
- D. Default VPCs use Elastic IP addresses for all instances.

---

### Q73
**Task:** 3.4 · **Difficulty:** medium

An application in a VPC in eu-west-1 must privately consume a partner's VPC endpoint service (AWS PrivateLink) that exists only in us-east-1. The partner has not enabled cross-Region access on the endpoint service and will not change its configuration. Traffic must stay on the AWS network. Which solution meets these requirements?

- A. Create a VPC in us-east-1 with an interface endpoint for the partner's service, and connect that VPC to the eu-west-1 VPC with inter-Region VPC peering.
- B. Create an interface endpoint in the eu-west-1 VPC that points directly to the us-east-1 endpoint service.
- C. Create a gateway endpoint in eu-west-1 for the partner's service.
- D. Use AWS Direct Connect SiteLink between the two Regions.

---

### Q74
**Task:** 3.4 · **Difficulty:** medium

A company has an application that runs in a central account's VPC. Other teams in the same AWS Organization want to deploy their EC2 instances into subnets of that VPC so that they can use centrally managed networking, while still managing their own resources in their own accounts. Which solution meets this requirement?

- A. VPC peering between the central VPC and each team's VPC
- B. Use AWS PrivateLink to share the subnets.
- C. Share the subnets with the teams' accounts using AWS Resource Access Manager (VPC sharing).
- D. Create cross-account IAM roles so that teams launch instances in the central account.

---

### Q75
**Task:** 3.4 · **Difficulty:** hard

A company runs a hybrid environment. On-premises servers must resolve private Route 53 hosted zone names for VPC resources, and EC2 instances must resolve names in the on-premises corporate domain. Connectivity uses Direct Connect. Which solution meets these requirements? (Choose two.)

- A. Enable DNS hostnames on the VPC.
- B. Create a Route 53 Resolver outbound endpoint and a forwarding rule for the corporate domain that points to the on-premises DNS servers.
- C. Point on-premises DNS servers at the VPC .2 resolver address over Direct Connect.
- D. Make the private hosted zone public so that on premises can resolve it.
- E. Create a Route 53 Resolver inbound endpoint in the VPC, and configure the on-premises DNS servers to forward the AWS private zone queries to it.

---

### Q76
**Task:** 1.2 · **Difficulty:** easy

Which statement about route tables in an Amazon VPC is correct?

- A. The local route can be deleted to isolate subnets from each other.
- B. When routes overlap, the most specific (longest prefix) route is used.
- C. Subnets that are not explicitly associated have no routes at all.
- D. A subnet can be associated with multiple route tables at the same time.

---

### Q77
**Task:** 3.4 · **Difficulty:** medium

A company has a VPC with public and private subnets and an internet gateway. The security team wants all inbound internet traffic to the public subnets to pass through a fleet of security appliances in a dedicated subnet before reaching the web servers, without changing the web servers. Which configuration enables this?

- A. Add a route for the web subnet CIDR to the appliance ENI in the web subnet's route table.
- B. Attach security groups to the internet gateway.
- C. Associate a route table with the internet gateway (ingress routing) that sends traffic for the web subnet CIDR to a Gateway Load Balancer endpoint fronting the appliances.
- D. Use VPC peering to send inbound traffic through a security VPC.

---

### Q78
**Task:** 3.4 · **Difficulty:** medium

A network engineer must check whether the subnet 10.0.16.0/20 overlaps with the subnet 10.0.24.0/21 in the same VPC. Which statement is correct?

- A. They overlap, because 10.0.16.0/20 covers 10.0.16.0 to 10.0.31.255, which includes all of 10.0.24.0/21.
- B. They do not overlap, because a /20 ends at 10.0.23.255.
- C. They do not overlap, because subnets with different prefix lengths can never overlap.
- D. They overlap only by the 5 AWS-reserved addresses.

---

### Q79
**Task:** 3.4 · **Difficulty:** medium

A VPC uses 10.50.0.0/22. The architect wants to create subnets of equal size in each of four Availability Zones, using the whole VPC range. How many usable IPv4 addresses will each subnet have for resources?

- A. 256
- B. 251
- C. 1,019
- D. 123

---

### Q80
**Task:** 1.2 · **Difficulty:** medium

An application server in a private subnet connects to a third-party HTTPS API on the internet through a NAT gateway. The subnet uses a custom network ACL. Which NACL rules on the private subnet are required for this traffic? (Choose two.)

- A. Inbound: allow TCP 443 from 0.0.0.0/0
- B. Outbound: allow TCP 443 to 0.0.0.0/0
- C. No rules are required because NAT gateways are stateful.
- D. Outbound: allow TCP 1024-65535 to the NAT gateway only
- E. Inbound: allow TCP 1024-65535 from 0.0.0.0/0

---

### Q81
**Task:** 1.2 · **Difficulty:** hard

Users can reach a web application through an internet-facing ALB in public subnets, but the ALB health checks to targets in private subnets fail. The targets' security group allows inbound TCP 8080 from the ALB's security group. The private subnets use a custom NACL that allows inbound TCP 8080 from the public subnet CIDRs and outbound TCP 1024-65535 to 0.0.0.0/0. The public subnets' NACL allows inbound 443 from 0.0.0.0/0, inbound 1024-65535 from 0.0.0.0/0, outbound 1024-65535 to 0.0.0.0/0, and nothing else outbound. What is the cause?

- A. ALBs cannot reach targets in private subnets.
- B. The private subnets' NACL must allow inbound TCP 443 from 0.0.0.0/0.
- C. The targets' security group needs an outbound rule for the ALB.
- D. The public subnets' NACL does not allow outbound TCP 8080 to the private subnet CIDRs, so the ALB's health checks and forwarded requests to the targets are dropped.

---

### Q82
**Task:** 1.2 · **Difficulty:** medium

A company is designing a multi-tier VPC for a web application. Which design follows AWS network segmentation best practices? (Choose three.)

- A. Place internet-facing load balancers in public subnets in at least two Availability Zones.
- B. Use the default security group for every tier to simplify management.
- C. Put all tiers in a single public subnet to reduce cross-AZ data transfer.
- D. Place application servers and databases in private subnets with no direct route to the internet gateway.
- E. Give the database instances public IP addresses so administrators can connect directly.
- F. Use security groups that reference the security group of the tier in front, such as app servers allowing traffic only from the load balancer's security group.

---

### Q83
**Task:** 4.4 · **Difficulty:** medium

A company has a zonal NAT gateway in AZ-a. Private subnets in AZ-b and AZ-c route through it and send large volumes of internet-bound traffic. Apart from resilience, what cost issue does this design create, and how is it solved?

- A. There is no extra cost. NAT gateways are free for traffic from other AZs.
- B. NAT gateways charge more for each source subnet attached. Merge the private subnets into one.
- C. Traffic is charged at inter-Region rates. Move the NAT gateway to another Region.
- D. Traffic from AZ-b and AZ-c crosses AZ boundaries and incurs inter-AZ data transfer charges. Deploying a NAT gateway per AZ (or a regional NAT gateway) keeps traffic in its own AZ.

---

### Q84
**Task:** 3.4 · **Difficulty:** hard

A VPC's CIDR range overlaps with part of the company's on-premises network. Workloads in the VPC must start connections to on-premises servers through a transit gateway, and the on-premises firewall must see source addresses from a single, non-overlapping private range. Which solution meets these requirements?

- A. Create a private NAT gateway in a subnet from a routable, non-overlapping secondary CIDR, and route the on-premises traffic through it to the transit gateway.
- B. Create a VPC peering connection between the VPC and the on-premises network.
- C. Create a NAT gateway in regional availability mode and route the on-premises traffic to it.
- D. Create an egress-only internet gateway and route the on-premises traffic to it.

---

### Q85
**Task:** 1.2 · **Difficulty:** medium

A company connects its data center to a VPC over an AWS Direct Connect private virtual interface. A new compliance rule requires all traffic over this connection to be encrypted in transit. The company wants to keep using Direct Connect for the traffic. Which solution meets this requirement?

- A. Use Amazon Macie to classify the traffic.
- B. Turn on VPC Block Public Access for the VPC.
- C. Turn on VPC Encryption Controls in enforce mode for the VPC.
- D. Run an AWS Site-to-Site VPN (IPsec) connection over the Direct Connect connection.

---

### Q86
**Task:** 4.4 · **Difficulty:** medium

A company transfers about 200 TB per month from AWS to its on-premises data center over the internet. It wants to cut data transfer costs and get more consistent performance. Which solution is MOST appropriate?

- A. Enable S3 Transfer Acceleration.
- B. Use AWS Direct Connect for the transfers.
- C. Use Amazon CloudFront to deliver the data to the data center.
- D. Add more Site-to-Site VPN tunnels.

---

### Q87
**Task:** 3.4 · **Difficulty:** medium

A company needs a 500 Mbps connection to AWS from its data center within a short time. It does not need a full 1 Gbps port and wants to avoid paying for unused capacity. Which option is MOST suitable?

- A. A transit VIF on a public Direct Connect location
- B. A hosted Direct Connect connection of 500 Mbps from an AWS Direct Connect Partner
- C. A 500 Mbps Site-to-Site VPN connection over Direct Connect
- D. A 1 Gbps dedicated Direct Connect connection

---

### Q88
**Task:** 1.2 · **Difficulty:** easy

An instance in a private subnet with a route to a zonal NAT gateway cannot reach the internet. Which configuration is the MOST likely cause?

- A. The NAT gateway's security group blocks outbound traffic.
- B. The private subnet route table sends 0.0.0.0/0 to the NAT gateway.
- C. The zonal NAT gateway was created in a private subnet whose route table has no route to an internet gateway.
- D. The private instance does not have a public IP address.

---

### Q89
**Task:** 3.4 · **Difficulty:** medium

A company is choosing between AWS Site-to-Site VPN and AWS Direct Connect for a new hybrid connection. Which requirement points to Site-to-Site VPN rather than Direct Connect?

- A. The connection must deliver consistent latency and 100 Gbps of throughput.
- B. Traffic must never traverse the public internet.
- C. The company needs reduced data transfer out rates for hundreds of TB per month.
- D. The connection must be up within a day and be encrypted by default, at low cost.

---

### Q90
**Task:** 1.2 · **Difficulty:** medium

Remote employees need secure access from their laptops to private resources in a VPC and to on-premises resources reachable through the VPC. The company wants a managed solution that uses OpenVPN-based clients and integrates with Active Directory or SAML authentication. Which service should be used?

- A. AWS Client VPN
- B. AWS Site-to-Site VPN
- C. AWS Direct Connect
- D. AWS VPN CloudHub

---

### Q91
**Task:** 4.4 · **Difficulty:** hard

A company has 4 VPCs in one Region. Two of them (an analytics VPC and a data VPC) exchange around 300 TB per month. The others exchange very little traffic. All four need to reach each other and on premises through one VPN. The company wants to minimize cost while keeping operations simple. Which design is MOST cost-effective?

- A. Use VPC peering between all VPCs and a separate VPN connection to each VPC.
- B. Attach all four VPCs and the VPN to a transit gateway, and add a VPC peering connection between the analytics and data VPCs with more specific routes for their CIDRs.
- C. Attach all four VPCs to a transit gateway and route all traffic through it.
- D. Use AWS PrivateLink for all VPC-to-VPC traffic.

---

### Q92
**Task:** 1.2 · **Difficulty:** medium

A company wants instances in a private subnet to reach only one specific S3 bucket through the gateway endpoint, preventing data exfiltration to other buckets. Which control should be used?

- A. An S3 bucket policy on the allowed bucket
- B. A security group on the gateway endpoint that allows only the bucket's IP range
- C. A NACL deny rule for other buckets' DNS names
- D. A VPC endpoint policy on the gateway endpoint that allows access only to the specific bucket's ARN

---

### Q93
**Task:** 3.4 · **Difficulty:** medium

An EC2 instance in us-east-1 uses an S3 gateway endpoint. The application now also needs to read a bucket in eu-west-1, but requests to that bucket time out. The private subnet has no NAT gateway. What is the cause?

- A. S3 requires a Direct Connect public VIF for cross-Region access.
- B. The bucket policy blocks the gateway endpoint.
- C. Gateway endpoints only support buckets in the same Region as the VPC. Traffic to the eu-west-1 bucket has no route.
- D. Gateway endpoints only support DynamoDB.

---

### Q94
**Task:** 1.2 · **Difficulty:** medium

Which statements about VPC peering are correct? (Choose two.)

- A. A VPC can use a peer VPC's internet gateway or NAT gateway to reach the internet.
- B. Peering connections are billed per hour.
- C. Peering connections are transitive when both VPCs are in the same account.
- D. VPCs with overlapping IPv4 CIDR blocks cannot be peered.
- E. Peering connections can be created between VPCs in different AWS accounts and different Regions.

---

### Q95
**Task:** 3.4 · **Difficulty:** medium

A company is building a global network with VPCs in eight Regions and several on-premises sites. It wants a central policy to define network segments (production, development) across Regions, with automatic route propagation and attachments, managed as one network. Which AWS service is designed for this?

- A. VPC peering
- B. AWS Direct Connect SiteLink
- C. AWS Cloud WAN
- D. One transit gateway in us-east-1 with all VPCs attached

---

### Q96
**Task:** 1.2 · **Difficulty:** medium

A company wants to analyze VPC Flow Logs to find the top talkers and rejected connections in near real time with minimal setup, using queries in the console. Flow logs are currently sent to CloudWatch Logs. Which tool should they use?

- A. AWS CloudTrail Lake
- B. Amazon Athena directly on the CloudWatch log group
- C. Amazon Inspector
- D. CloudWatch Logs Insights

---

### Q97
**Task:** 1.2 · **Difficulty:** hard

A web application runs on EC2 instances behind an ALB. The security team wants to block a list of malicious IP addresses before they reach the application, while legitimate users continue to connect. The block list changes daily and has about 5,000 entries. Which solution is MOST appropriate?

- A. Add DENY rules for each address to the public subnet NACL.
- B. Use AWS Network Firewall in the ALB's subnets with a stateless rule per IP.
- C. Add DENY rules to the ALB security group.
- D. Associate an AWS WAF web ACL with the ALB that blocks requests matching an IP set containing the list.

---

### Q98
**Task:** 4.4 · **Difficulty:** hard

A company runs a containerized application in private subnets across three AZs. The containers pull images from Amazon ECR and write logs to CloudWatch Logs, generating several TB per month through a single NAT gateway. The company wants to cut NAT costs significantly while keeping the subnets private. Which combination of actions meets these requirements? (Choose two.)

- A. Create an S3 gateway endpoint, because ECR stores image layers in Amazon S3.
- B. Create interface endpoints for ECR (ecr.api and ecr.dkr) and CloudWatch Logs.
- C. Add a second NAT gateway to spread the traffic.
- D. Enable VPC Flow Logs to identify the traffic.
- E. Replace the NAT gateway with an internet gateway and give containers public IPs.

---

### Q99
**Task:** 3.4 · **Difficulty:** hard

A company's primary hybrid connection is a 10 Gbps Direct Connect link to a transit gateway. It wants an encrypted backup over the internet that can carry at least 8 Gbps if Direct Connect fails. Which combination of steps meets this requirement? (Choose two.)

- A. Use AWS Client VPN for the backup.
- B. Use one VPN connection with standard tunnels.
- C. Enable ECMP on the transit gateway and advertise the same prefixes over BGP on all VPN tunnels.
- D. Create enough Site-to-Site VPN connections to the transit gateway that their combined tunnels exceed 8 Gbps.
- E. Terminate the VPNs on a virtual private gateway to get ECMP across tunnels.

---

### Q100
**Task:** 1.2 · **Difficulty:** hard

VPC Flow Logs for an EC2 instance show inbound requests on TCP 443 from a client as REJECT. Outbound records for that client are absent. The subnet's NACL allows inbound 443 and outbound 1024-65535. What should the solutions architect check first?

- A. The instance's OS firewall
- B. The route table's route to the internet gateway
- C. The instance's security group inbound rules for TCP 443 from the client's address range
- D. The NACL's outbound ephemeral port rule

---

### Q101
**Task:** 4.4 · **Difficulty:** medium

A company serves a high-traffic API to users in many countries from EC2 instances behind an ALB in one Region. Most responses are unique per user and cannot be cached. The company wants better global performance. Which statement about cost and performance is correct? (Choose two.)

- A. AWS Global Accelerator improves performance by routing users onto the AWS backbone at the nearest edge, and it adds a data transfer premium on top of standard data transfer.
- B. Placing a NAT gateway in front of the ALB reduces data transfer out charges.
- C. Moving the ALB to a private subnet removes data transfer out charges.
- D. Amazon CloudFront can also accelerate dynamic, non-cacheable content through persistent connections to the origin, and origin fetches from AWS origins to CloudFront are free of data transfer charges.
- E. VPC peering with the users' networks is the cheapest option.

---

### Q102
**Task:** 1.2 · **Difficulty:** medium

A company wants to use Session Manager to open shell sessions on instances in private subnets with no NAT gateway or internet access. The instances run a current version of the SSM Agent. Which interface endpoints are required at a minimum? (Choose two.)

- A. com.amazonaws.region.sts
- B. com.amazonaws.region.config
- C. com.amazonaws.region.ssm
- D. com.amazonaws.region.ssmmessages
- E. com.amazonaws.region.ec2

---
