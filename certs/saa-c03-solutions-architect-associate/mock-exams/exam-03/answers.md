# Mock Exam 03: Answers

SAA-C03 · Mock Exam 03 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** IAM Identity Center gives one sign-in portal and central permission sets that it deploys as roles into every account in the organization. AD Connector is a proxy: it sends authentication requests to the on-premises domain controllers over Direct Connect, so no passwords are copied to AWS. Permission sets assigned to AD groups follow AD group membership, and nothing has to be built per account. That is the least overhead.

**Why not the others:**
- A: IAM users in 40 accounts means long-term credentials, separate passwords and a custom sync script. This is the opposite of federation and needs the most work.
- B: Cognito user pools are for customer (application) identities, not workforce access to the AWS console and APIs across accounts.
- D: This works, but you must create and maintain the SAML provider and roles in all 40 accounts and run an AD FS farm. That is much more overhead than Identity Center.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-ad.html

---

### Q2
**Answer:** A

**Why A:** AWS Elastic Disaster Recovery (AWS DRS) replicates block-level changes continuously, so the RPO is seconds. It keeps the data in a staging area subnet with small replication servers and cheap storage. Full-size recovery instances launch only for a drill or a failover, typically within minutes. You do not pay for idle production-size compute.

**Why not the others:**
- B: Application Migration Service is for migrating. Cutting over makes AWS the primary site and leaves on premises as an unmanaged DR site. That is not what the board asked for.
- C: Nightly backups give an RPO of up to 24 hours, and restoring 120 VMs takes hours, not minutes.
- D: Running a full copy of every server all the time is the most expensive option, and rsync and log shipping are fragile and need manual work.

**Ref:** https://docs.aws.amazon.com/drs/latest/userguide/what-is-drs.html

---

### Q3
**Answer:** D

**Why D:** A transit gateway is a Regional hub. Each new VPC needs only one attachment, and transit gateway route tables decide which VPCs can talk to each other. A Direct Connect gateway is global and connects to the transit gateways in both Regions through transit VIFs, so on-premises reaches every attached VPC without a new VIF per VPC. Peering the transit gateways across Regions lets the selected VPCs in us-east-1 and eu-west-1 reach each other.

**Why not the others:**
- A: You need a separate private VIF for every VPC. With 85 VPCs and more coming, this does not scale, and it hits the per-connection VIF quota.
- B: A Direct Connect gateway supports only a limited number of virtual private gateway associations, and you still need a new association for every VPC. It also does not route traffic between VPCs.
- C: VPC peering is not transitive, and a full mesh grows as n² connections. A VPN appliance on EC2 is a single point of failure and a bottleneck.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-transit-gateways.html

---

### Q4
**Answer:** B

**Why B:** Data transfer out over AWS Direct Connect is charged at a much lower per-GB rate than data transfer out to the internet, so the 40 TB pulled back each month costs much less. A dedicated circuit also gives consistent bandwidth and latency. 1 Gbps is enough for about 100 TB of business-hours traffic per month.

**Why not the others:**
- A: A second VPN adds bandwidth, but the traffic still crosses the internet. Throughput stays unpredictable and you pay internet data transfer out rates.
- C: Transfer Acceleration adds a per-GB charge on top of the normal transfer cost and still uses the internet. It helps long-distance uploads, not cost.
- D: DataSync adds a per-GB fee and still uses the same internet VPN path. It does not fix either problem.

**Ref:** https://aws.amazon.com/directconnect/pricing/

---

### Q5
**Answer:** C

**Why C:** MACsec gives IEEE 802.1AE Layer 2 encryption at line rate between the customer router and the AWS Direct Connect device. It is supported on dedicated 10 Gbps and 100 Gbps (and higher) connections at selected locations. It encrypts all traffic on the link and needs no IPsec tunnels.

**Why not the others:**
- A: IPsec VPN over Direct Connect works, but each tunnel has limited bandwidth. Getting close to 10 Gbps needs many tunnels with ECMP over a transit gateway, which is the tunnel management the bank wants to avoid.
- B: Direct Connect is private but not encrypted, and application TLS does not cover all traffic. It does not meet "all traffic must be encrypted".
- D: AWS Client VPN is for individual users' devices, not for site-to-site router links, and it would remove the dedicated bandwidth.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html

---

### Q6
**Answer:** D

**Why D:** Amazon MQ for ActiveMQ is managed Apache ActiveMQ. It supports JMS, OpenWire, AMQP, STOMP and MQTT, so the components need only a new broker endpoint, not a rewrite. An active/standby deployment runs brokers in two AZs with shared durable storage and fails over automatically.

**Why not the others:**
- A: SQS and SNS are the cloud-native choice, but replacing JMS calls with SDK calls is the rewrite the company wants to avoid.
- B: MSK uses the Kafka protocol, not JMS over OpenWire, so the code would have to change.
- C: This is self-managed, not managed. EBS volumes are tied to one AZ, so a store on EBS does not survive an AZ failure without extra replication.

**Ref:** https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/amazon-mq-broker-architecture.html

---

### Q7
**Answer:** B

**Why B:** An AWS KMS custom key store backed by AWS CloudHSM keeps key material in a single-tenant CloudHSM cluster that the company controls. The cluster runs in the company's VPC and uses FIPS-validated HSMs. The keys are still KMS keys, so S3 SSE-KMS and default bucket encryption work unchanged, and every use is logged in CloudTrail.

**Why not the others:**
- A: Imported key material still lives in the shared AWS KMS HSM fleet, not in single-tenant HSMs that the company controls.
- C: With SSE-C, the application must send the key with every request, so S3 default encryption with SSE-KMS no longer works. CloudTrail also does not record key use the way it does for KMS.
- D: An external key store keeps the keys outside AWS in the company's own key manager. The data center is closing, so this fails the requirement that the HSMs run in AWS.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/keystore-cloudhsm.html

---

### Q8
**Answer:** A

**Why A:** FSx for Windows File Server is native Windows SMB storage. It supports NTFS ACLs, DFS Namespaces and joining a self-managed AD. A Multi-AZ deployment keeps a synchronous standby in a second AZ with automatic failover, and SSD storage gives sub-millisecond latency.

**Why not the others:**
- B: EFS supports only NFS for Linux. Windows clients and NTFS ACLs are not supported.
- C: S3 File Gateway runs as a VM or appliance and keeps the data in S3. Its latency depends on the cache and the network, and it does not give the full NTFS and DFS behavior that the application expects.
- D: FSx for Lustre is a POSIX file system for Linux HPC workloads and does not serve SMB.

**Ref:** https://docs.aws.amazon.com/fsx/latest/WindowsGuide/high-availability-multiAZ.html

---

### Q9
**Answer:** C

**Why C:** Tape Gateway presents an iSCSI virtual tape library, so the existing backup application keeps working as before. When tapes are ejected, they move to the S3 Glacier Deep Archive pool, which is the lowest-cost storage. Retrieval takes about 12 hours, well inside the 48-hour notice.

**Why not the others:**
- A: You would have to change the backup application to write to a file share, and S3 Standard-IA costs far more than Deep Archive for 10-year retention.
- B: Volume Gateway provides block volumes, not a tape interface, and keeping EBS snapshots for 10 years costs much more.
- D: DataSync cannot read tapes. It copies files from NFS, SMB or object storage, so the backup process would have to change, and Flexible Retrieval costs more than Deep Archive.

**Ref:** https://docs.aws.amazon.com/storagegateway/latest/tgw/WhatIsStorageGateway.html

---

### Q10
**Answer:** B, D

**Why B and D:** SCPs set the maximum permissions for every principal in member accounts, including administrators, and an explicit deny always wins. A deny on organizations:LeaveOrganization stops accounts from leaving. A Region-deny SCP that uses aws:RequestedRegion, with a NotAction exemption for global services such as IAM, Organizations, Route 53, CloudFront and support, blocks deployments elsewhere and leaves the global services working.

**Why not the others:**
- A: Administrators with AdministratorAccess can remove or change permissions boundaries, and new roles would not get the boundary automatically. It is not a guardrail for the whole organization.
- C: AWS Config is detective. Resources are created first and deleted later, so deployment in other Regions is not prevented.
- E: Deactivating STS Regional endpoints affects only where temporary credentials are issued. It does not stop resources from being created in other Regions.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples_general.html

---

### Q11
**Answer:** A

**Why A:** The EC2 recover action, or the simplified automatic recovery that is on by default for supported instances, moves the instance to new hardware when a system status check fails. The recovered instance keeps the same instance ID, ENI, private IP addresses, Elastic IP addresses and metadata, so the IP and MAC that the license is bound to stay the same. Only one copy ever runs.

**Why not the others:**
- B: An Auto Scaling group replaces the instance with a new one that has a new ENI, private IP and MAC address, which breaks the license.
- C: A new instance from an AMI also gets a new ENI and MAC, and you have to build and maintain the Lambda logic.
- D: A second running copy breaks the single-copy license, and the standby would have a different IP and MAC.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-recover.html

---

### Q12
**Answer:** B

**Why B:** This is a heterogeneous migration. DMS Schema Conversion (or the AWS Schema Conversion Tool) converts the Oracle schema and PL/SQL into PostgreSQL and flags what needs manual work. AWS DMS then does a full load while the source stays online and uses change data capture to keep Aurora in sync. The cutover only needs replication to catch up, which takes minutes.

**Why not the others:**
- A: Data Pump is an Oracle-to-Oracle tool. Its dump files cannot be imported into PostgreSQL, and a weekend window breaks the 15-minute cutover.
- C: Application Migration Service rehosts the server, so the database stays Oracle on EC2 and the licensing cost stays.
- D: Full load only, with no CDC, means writes must stop for the whole 6 TB copy, and creating the tables by hand does not convert the stored procedures.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/CHAP_SchemaConversion.html

---

### Q13
**Answer:** D

**Why D:** Compute Savings Plans apply to EC2 usage in any instance family, size, OS, tenancy and Region, and also to AWS Fargate and AWS Lambda. As workloads move to Graviton or Fargate, the commitment keeps applying. The 3-year term gives up to about 66% off.

**Why not the others:**
- A: Standard RIs are tied to an instance family and Region. Moving to Graviton or Fargate leaves unused reservations.
- B: EC2 Instance Savings Plans give a bigger discount but are locked to one instance family in one Region, and they do not cover Fargate.
- C: Spot can be interrupted at any time, which does not suit steady 24/7 workloads, and Spot is not a commitment.

**Ref:** https://docs.aws.amazon.com/savingsplans/latest/userguide/plan-types.html

---

### Q14
**Answer:** C

**Why C:** An S3 interface endpoint (AWS PrivateLink) puts ENIs with private IP addresses in the VPC. On-premises clients can reach those IPs over the private VIF, so S3 traffic stays private end to end. The servers only need to use the endpoint-specific DNS names, or private DNS through a Route 53 Resolver inbound endpoint.

**Why not the others:**
- A: Gateway endpoints are route table targets that work only for traffic from inside the VPC. You cannot reach them from on premises over Direct Connect or VPN.
- B: Proxies send traffic to S3 public endpoints through a NAT gateway. This adds servers to manage and does not keep S3 access on private IPs.
- D: A public VIF avoids the internet but uses S3 public IP addresses, which breaks the private IP requirement.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/privatelink-interface-endpoints.html

---

### Q15
**Answer:** C, E

**Why C and E:** AWS Transfer Family gives a fully managed SFTP endpoint backed by S3. Importing the existing host key avoids host-key warnings, service-managed users keep the partners' SSH keys, and a DNS record keeps the hostname. Uploaded files are S3 objects, so S3 events (through EventBridge) or a Transfer Family managed workflow can start processing automatically with no servers.

**Why not the others:**
- A: Self-managed OpenSSH with s3fs works, but you have to patch, scale and secure it yourself, and s3fs is not a reliable POSIX layer.
- B: The partners push files to the company. DataSync cannot pull from 300 external partner systems and does not replace an SFTP endpoint.
- D: Partners would have to change their tools, and the company would have to manage long-term IAM access keys for outsiders.

**Ref:** https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html

---

### Q16
**Answer:** D

**Why D:** Amazon Macie finds sensitive data such as passport and national ID numbers in S3 with managed data identifiers. With a delegated administrator for the organization, one account manages Macie for all member accounts and sees all findings. Automated sensitive data discovery keeps sampling buckets and builds a sensitivity profile as new data arrives, with no jobs to schedule by hand.

**Why not the others:**
- A: Running regex queries over 2 PB is expensive and only works for formats Athena can read. You would build and maintain the detection logic yourself.
- B: GuardDuty S3 Protection finds threats, such as unusual access patterns, in S3 data events. It does not classify the content of objects.
- C: Amazon Inspector scans EC2, ECR images and Lambda for software vulnerabilities. It does not inspect S3 data.

**Ref:** https://docs.aws.amazon.com/macie/latest/user/discovery-asdd.html

---

### Q17
**Answer:** A

**Why A:** DataSync is built for online migrations from NFS or SMB to S3. It transfers in parallel, verifies integrity, has a configurable bandwidth limit and copies only changed files on later runs. A 10 Gbps link moves 200 TB in a few days, so scheduled incremental runs keep S3 current until cutover with no custom code.

**Why not the others:**
- B: AWS Snowball Edge is no longer available to new customers. An offline copy also cannot capture files that change after the device ships, so an online sync is still needed, and the idle 10 Gbps link is fast enough anyway.
- C: Parallel aws s3 sync scripts with custom checksum checks are the custom scripting the company wants to avoid, and there is no central scheduling or throttling.
- D: S3 File Gateway is for ongoing hybrid access. For a bulk migration, its cache size and upload rate become the bottleneck, and rsync adds scripting.

**Ref:** https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html

---

### Q18
**Answer:** B

**Why B:** A Multi-AZ DB instance deployment keeps a synchronous standby in another AZ. If the primary or its AZ fails, RDS fails over automatically, usually in 1-2 minutes, and points the same DNS endpoint at the standby. Replication is synchronous, so no committed transactions are lost, and the application does not change.

**Why not the others:**
- A: Read replicas use asynchronous replication, so the latest transactions can be lost. Promotion is manual and creates a new endpoint, so the application would have to change.
- C: Restoring from hourly snapshots can lose up to an hour of data and takes a long time.
- D: DynamoDB is a different database model and needs a full application rewrite.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZSingleStandby.html

---

### Q19
**Answer:** C

**Why C:** StackSets with service-managed permissions use the Organizations integration to deploy a stack to every account in the target OUs. With automatic deployment turned on, any account added to those OUs gets the stack (here, the audit role that trusts the security account) with no manual work.

**Why not the others:**
- A: Manual creation does not scale to 200 accounts plus new accounts every week, and people forget steps.
- B: IAM users with long-term access keys in every account go against best practice (use roles and temporary credentials), and you must rotate 200 sets of keys.
- D: You cannot share IAM roles through AWS RAM. Cross-account access uses role trust policies.

**Ref:** https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-manage-auto-deployment.html

---

### Q20
**Answer:** A

**Why A:** Route 53 Resolver endpoints are the managed way to do hybrid DNS. An outbound endpoint and a forwarding rule send corp.example.local queries to the on-premises DNS servers. Sharing the rule through AWS RAM lets VPCs in other accounts use it. An inbound endpoint gives on-premises conditional forwarders IP addresses to query for the private hosted zone.

**Why not the others:**
- B: Running BIND servers in 30 VPCs means patching, scaling and keeping them highly available yourself. This is the most overhead.
- C: A public hosted zone would expose internal records to the internet, and its records would no longer be private.
- D: Private hosted zones can be associated only with VPCs, not with on-premises networks or Direct Connect gateways.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html

---

### Q21
**Answer:** B

**Why B:** Babelfish for Aurora PostgreSQL understands the SQL Server wire protocol (TDS) and T-SQL. Many SQL Server applications can connect with few or no code changes, and Aurora PostgreSQL has no commercial license cost.

**Why not the others:**
- A: RDS for SQL Server Enterprise still includes the Enterprise license in the price, and Multi-AZ roughly doubles it. Cost goes up, not down.
- C: Moving to DynamoDB is a full data model and code rewrite, which the team cannot afford.
- D: Standard Edition still has license costs, may not support Enterprise features the application uses, and Dedicated Hosts add cost and management work.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/babelfish.html

---

### Q22
**Answer:** C

**Why C:** AWS Firewall Manager centrally manages AWS WAF across the organization. An AWS WAF policy with automatic remediation attaches the baseline web ACL to every ALB and API Gateway stage in scope, including new ones. Rule groups that run first or last are controlled centrally, and account owners can add their own rules in between.

**Why not the others:**
- A: Custom scripts in 60 accounts are fragile, leave gaps between runs and must be maintained.
- B: Shield Advanced adds DDoS protection and response support. It does not deploy or enforce WAF rule baselines across accounts.
- D: Network Firewall filters traffic at the VPC level. It cannot use the WAF managed rule groups, and it cannot inspect HTTPS payloads without extra TLS inspection setup. It also does not protect API Gateway, which does not run in the company's VPCs.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/waf-policies.html

---

### Q23
**Answer:** D

**Why D:** SQS FIFO queues keep strict order within a message group and allow different groups to be processed in parallel. Using the customer ID as the group ID gives per-customer order with parallel processing across customers. Deduplication IDs give exactly-once processing within the deduplication window, and the queue stores messages during month-end spikes.

**Why not the others:**
- A: Standard queues deliver at least once and in best-effort order, so orders can arrive out of order or twice.
- B: SNS standard topics do not guarantee order or deduplication, and a Lambda failure could drop events without a DLQ.
- C: One shard gives order but limits throughput (1 MB/s or 1,000 records/s for writes) and parallelism. Kinesis consumers can also see duplicate records on retries.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fifo-queues.html

---

### Q24
**Answer:** A, D

**Why A and D:** A cluster placement group packs instances close together in one AZ on a high-bisection-bandwidth network segment, which gives the lowest latency between nodes. Elastic Fabric Adapter lets MPI bypass the OS kernel (OS-bypass), which gives the low, steady latency that tightly coupled HPC jobs need.

**Why not the others:**
- B: Spread placement groups place each instance on separate hardware, which is meant for availability. They also allow only 7 instances per AZ, which is not enough for 64 nodes, and they do not reduce latency.
- C: Spreading across AZs adds inter-AZ latency and data transfer cost, which hurts tightly coupled jobs.
- E: Burstable instances have no EFA support and run on CPU credits. They do not suit sustained HPC.

**Ref:** https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/efa.html

---

### Q25
**Answer:** A

**Why A:** AWS Backup supports all four resource types and copies backups across accounts within the organization. Vault Lock in compliance mode makes the vault WORM. After the grace period ends, nobody, including the root user and AWS, can delete recovery points early, shorten retention or remove the lock. A vault in a separate account protects the copy if production is compromised.

**Why not the others:**
- B: Governance mode can be removed or changed by users with the right IAM permissions, so it is not immutable.
- C: RDS and DynamoDB backups are not stored as S3 objects you can version, and the production account would hold the only copy. MFA delete can still be turned off by the root user.
- D: An SCP can be detached by organization administrators and does not apply to the management account. It is a guardrail, not immutability, and there is no separate account copy.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html

---

### Q26
**Answer:** B, E

**Why B and E:** AWS Config records every configuration change and checks it against rules such as restricted-ssh and s3-bucket-public-read-prohibited, which keeps a compliance history for auditors. Config remediation actions run Systems Manager Automation runbooks, for example AWS-DisablePublicAccessForSecurityGroup and AWS-DisableS3BucketPublicReadWrite, to reverse the change automatically.

**Why not the others:**
- A: CloudTrail Insights finds unusual API call rates or error rates. It does not check resource configuration against a compliance baseline.
- C: Trusted Advisor checks can report open ports, but a weekly email is not automatic remediation, and it keeps no per-resource compliance timeline.
- D: Amazon Inspector looks for software vulnerabilities and network reachability. It does not undo security group or bucket policy changes.

**Ref:** https://docs.aws.amazon.com/config/latest/developerguide/remediation.html

---

### Q27
**Answer:** C

**Why C:** EFS lifecycle management moves files that have not been accessed to the cheaper Infrequent Access class and later to the Archive class. A "transition into Standard on first access" policy moves files back to Standard when a project is reopened, so applications see the same NFS file system with no changes. The file system stays Regional (Multi-AZ).

**Why not the others:**
- A: Moving to S3 means the applications must change from NFS to the S3 API, and Deep Archive retrieval takes hours, which does not suit projects reopened without warning.
- B: Throughput mode affects performance and throughput cost, not the cost of storing 500 TB.
- D: EBS volumes are in one AZ, which breaks the Multi-AZ requirement, and a self-managed NFS server adds management work and a single point of failure.

**Ref:** https://docs.aws.amazon.com/efs/latest/ug/lifecycle-management-efs.html

---

### Q28
**Answer:** B

**Why B:** A permissions boundary limits the maximum permissions of a role, whatever policies are attached to it. If developers can create roles only when the iam:PermissionsBoundary condition matches the approved boundary, and cannot change or remove boundaries or the boundary policy, they can serve themselves without creating roles that are more powerful than the boundary. This is the standard pattern for delegating IAM administration.

**Why not the others:**
- A: A path restriction controls which role names developers can create. They could still attach AdministratorAccess to those roles and escalate their own access.
- C: Denying iam:CreateRole stops self-service, which is the opposite of what the team wants.
- D: Access Analyzer policy generation helps you write least-privilege policies after the fact. It does not stop a developer from creating an over-privileged role.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html

---

### Q29
**Answer:** D

**Why D:** Aurora custom endpoints let you group specific DB instances behind their own DNS name. Reporting queries go to dedicated, larger replicas, and the application uses an endpoint that excludes them, so the two workloads no longer compete. Only connection strings change.

**Why not the others:**
- A: The problem is on the readers, not the writer. A bigger writer does not separate reporting from customer reads.
- B: Ad hoc month-end reports rarely repeat the same queries, so caching helps little, and the application would need caching logic.
- C: A cross-Region replica isolates the load but adds cross-Region transfer cost, more lag and a second cluster to manage. That is more than the problem needs.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Endpoints.Custom.html

---

### Q30
**Answer:** A

**Why A:** ECS is the simpler orchestrator and needs no Kubernetes skills. Fargate removes servers and cluster capacity management. An ALB with path-based rules routes to each service, and ECS Service Auto Scaling scales tasks on CPU, memory or request count.

**Why not the others:**
- B: EKS needs Kubernetes skills, and self-managed node groups mean managing servers, which the team wants to avoid.
- C: An EC2 capacity provider means patching and scaling container instances, which is server management.
- D: Lambda container images run event-driven functions with a maximum run time per invocation (15 minutes, or 30 minutes since November 2026). Long-running Spring Boot web servers would need refactoring, and Spring's startup time hurts cold starts.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html

---

### Q31
**Answer:** C, D

**Why C and D:** Session Manager gives a browser or CLI shell through the SSM Agent's outbound connection. It needs no inbound ports, no SSH keys and no bastion, and it can log every session to S3 or CloudWatch Logs. The instances need a role with AmazonSSMManagedInstanceCore. Because the subnets have no internet route, they also need interface endpoints for ssm, ssmmessages and ec2messages, and an S3 gateway endpoint to write the logs.

**Why not the others:**
- A: A bastion host is explicitly forbidden, and it needs an inbound SSH port.
- B: Public IPs and EC2 Instance Connect from the console need inbound SSH from the internet, which breaks both the private-subnet design and the no-inbound-ports rule.
- E: Opening port 22 is an inbound port, and SSH sessions are not logged centrally to S3.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html

---

### Q32
**Answer:** B

**Why B:** AWS X-Ray traces each request across Lambda, ECS and downstream AWS calls. It records segments and subsegments with timings and errors and builds a service map. Lambda active tracing is a setting, and ECS tasks run the X-Ray daemon as a sidecar. You can see straight away which hop adds 5 seconds.

**Why not the others:**
- A: Flow logs show IP-level packets that were accepted or rejected. They have no request IDs or application latency per call.
- C: CloudTrail records AWS control-plane and data API calls, not the latency of calls between your own services.
- D: Correlating logs by timestamp across 12 log groups is manual and unreliable, and it gives no service map.

**Ref:** https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html

---

### Q33
**Answer:** C

**Why C:** Amazon MSK runs open-source Apache Kafka, so existing producers, Kafka Streams applications and Kafka clients work after a change to the bootstrap servers. MSK Connect runs Kafka Connect connectors as a managed, auto-scaling service. An S3 sink connector delivers topics to S3 without connector servers to manage.

**Why not the others:**
- A: Kinesis uses its own API, so every producer and consumer would have to be rewritten.
- B: RabbitMQ speaks AMQP, not the Kafka protocol, so the code would change. The Lambda writer is also extra custom code.
- D: Self-managed Kafka on EC2 is not a managed service. The company would still run brokers, ZooKeeper or KRaft controllers, and Connect workers.

**Ref:** https://docs.aws.amazon.com/msk/latest/developerguide/msk-connect.html

---

### Q34
**Answer:** D

**Why D:** Gateway VPC endpoints for S3 and DynamoDB have no hourly or per-GB charges. After you add them to the route tables, traffic to those services goes through the endpoint instead of the NAT gateway, which removes the NAT data processing charge for that 300 TB. The applications need no changes.

**Why not the others:**
- A: NAT instances avoid the per-GB processing fee but are self-managed, have bandwidth limits and become single points of failure unless you build HA yourself.
- B: Interface endpoints work but charge per hour per AZ and per GB processed. That is cheaper than NAT but costs more than free gateway endpoints.
- C: Putting workloads in public subnets weakens security. It removes NAT charges but is not an acceptable design.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html

---

### Q35
**Answer:** A

**Why A:** ACM-issued public certificates are free and renewed automatically by ACM's managed renewal. With DNS validation, ACM renews with no action from you, as long as the validation CNAME stays in DNS and the certificate is in use with an integrated service such as ALB or CloudFront.

**Why not the others:**
- B: ACM does not renew imported certificates. An alert still leaves someone to buy and re-import the certificate by hand, which is what caused the outages.
- C: Email-validated certificates need someone to approve the renewal email, so renewal is not fully automatic.
- D: ALB and CloudFront cannot load certificates from Secrets Manager. They use ACM (or IAM for legacy cases), so this does not deploy anything.

**Ref:** https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html

---

### Q36
**Answer:** B

**Why B:** API Gateway REST APIs support usage plans with API keys, per-client throttling and quotas. A private integration through a VPC link reaches a Network Load Balancer in the VPC. The NLB's IP targets can be on-premises addresses reachable over Direct Connect, so the legacy servers never get a public endpoint.

**Why not the others:**
- A: A public ALB can target on-premises IPs, but it has no API keys, usage plans or per-partner quotas.
- C: This needs public IPs on the on-premises servers and gives no API key management or quotas.
- D: HTTP APIs do not support usage plans or API keys, and Lambda proxies add code to write and maintain.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-private-integration.html

---

### Q37
**Answer:** D

**Why D:** S3 File Gateway exposes an NFS (or SMB) share on premises and stores each file as an S3 object in its native format, so the ML pipeline can read them directly. The local cache serves recently used files with low latency, and the application keeps writing to an NFS path with no change.

**Why not the others:**
- A: EFS is a file system, not S3 objects, so the pipeline would need a copy step. Mounting it over VPN adds latency for every on-site read.
- B: Volume Gateway stores block volumes as EBS snapshots, not as readable S3 objects. iSCSI also does not match the application's NFS writes.
- C: A daily copy means images reach S3 up to 24 hours late, and the company must keep and maintain the NAS.

**Ref:** https://docs.aws.amazon.com/filegateway/latest/files3/what-is-file-s3.html

---

### Q38
**Answer:** C

**Why C:** The aws:PrincipalOrgID condition in a resource policy limits access to principals in the named organization. One statement covers all current and future accounts with no upkeep. Principals still need matching permissions in their own accounts' identity policies.

**Why not the others:**
- A: Listing 150 account IDs works but needs updating every time an account is added, which is easy to forget.
- B: A public bucket can be read by anyone on the internet. An obscure prefix is not access control.
- D: A shared role adds role-assumption plumbing in every account, and its trust policy still needs to say which accounts may assume it.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-principalorgid

---

### Q39
**Answer:** A

**Why A:** Instance Scheduler on AWS is an AWS solution that stops and starts EC2 and RDS instances on tag-based schedules. Stopped instances keep their EBS volumes and configuration. Running only 60 of the 168 hours in a week cuts compute cost by about 64%.

**Why not the others:**
- B: Reserved Instances lower the hourly rate but you still pay for all 168 hours, which saves less than stopping the instances for 108 hours.
- C: RDS has no Spot option, and Spot interruptions would disrupt developers. It also does not keep state the way a stopped instance does.
- D: Recreating instances every day loses state that is not baked into AMIs, adds complexity and still runs into instance limits and boot times.

**Ref:** https://docs.aws.amazon.com/solutions/latest/instance-scheduler-on-aws/solution-overview.html

---

### Q40
**Answer:** B, D, F

**Why B, D and F:** This is warm standby. An Aurora global database replicates storage across Regions with typical lag under a second, which meets the 1-minute RPO, and the secondary can be promoted in minutes. A scaled-down but running stack in us-west-2 can scale out within the 15-minute RTO. Route 53 failover routing moves users when the primary health check fails. The standby runs at small capacity, so it costs much less than active-active.

**Why not the others:**
- A: Nightly snapshots give an RPO of up to 24 hours, and restoring a cluster takes too long for the RTO.
- C: A full-size second Region serving half the traffic is active-active, which the company wants to avoid for cost reasons.
- E: S3 Cross-Region Replication copies S3 objects. It cannot replicate EBS volumes, and instances should be rebuilt from AMIs or launch templates anyway.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q41
**Answer:** B

**Why B:** AWS Network Firewall is a managed, stateful firewall with Suricata-compatible IPS rules and domain-list filtering. In a centralized inspection VPC attached to the transit gateway, transit gateway route tables send east-west and on-premises traffic through the firewall endpoints in each AZ. Appliance mode keeps both directions of a flow in the same AZ, so stateful inspection works.

**Why not the others:**
- A: Security groups and NACLs are Layer 3/4 filters. They have no IPS or domain filtering and are managed separately in each VPC.
- C: AWS WAF protects HTTP(S) at ALBs, API Gateway and CloudFront. It does not see VPC-to-VPC or on-premises traffic of all kinds.
- D: GuardDuty detects threats but does not inspect traffic inline. Blocking afterwards is not a firewall.

**Ref:** https://docs.aws.amazon.com/network-firewall/latest/developerguide/architectures.html

---

### Q42
**Answer:** C

**Why C:** AWS Batch manages queues, scheduling, dependencies, retries and compute scaling for containerized batch jobs. A managed Spot compute environment with a capacity-optimized allocation strategy gives the lowest cost. Retry strategies handle interruptions, and the environment scales to zero when the night's work is done.

**Why not the others:**
- A: A Lambda function can run for at most 15 minutes (30 minutes since November 2026), so the longer jobs of up to 90 minutes cannot run under either limit.
- B: On-Demand capacity costs more, and a self-built cron scheduler has to handle dependencies, retries and scaling itself.
- D: EMR is for distributed data frameworks such as Spark. These are independent container jobs, and a long-running cluster costs money when idle.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html

---

### Q43
**Answer:** D

**Why D:** Aurora I/O-Optimized has no per-request I/O charges, in exchange for higher instance and storage prices. AWS recommends it when I/O makes up more than about 25% of Aurora spend. At 60%, switching the storage configuration lowers the total cost, and the application does not change.

**Why not the others:**
- A: More replicas add instance cost and do not remove I/O charges. Aurora Standard bills I/O for the whole cluster.
- B: Moving off Aurora is a migration project, and you lose Aurora features. It is not the simplest change when a storage setting solves the problem.
- C: A cache needs application changes, and it does not reduce write I/O.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.StorageReliability.html#aurora-storage-type

---

### Q44
**Answer:** A

**Why A:** SNS-to-SQS fan-out gives each consumer its own durable queue. SQS keeps messages for up to 14 days, so the ECS service can catch up after 6 hours of maintenance, and a failing consumer only builds up its own backlog. S3 can publish to one SNS topic for the event type.

**Why not the others:**
- B: S3 does not allow several notification configurations for the same event type that overlap on prefix and suffix, so you cannot send the same event to three queues directly.
- C: With a single queue, each message is delivered to only one consumer, so the teams would steal each other's messages.
- D: A polling Lambda is custom code that couples the consumers. If one consumer is down, you must build your own retry and buffering.

**Ref:** https://docs.aws.amazon.com/sns/latest/dg/welcome.html

---

### Q45
**Answer:** C

**Why C:** S3 Object Lock in compliance mode is WORM storage. No user, including the root user, can overwrite or delete a locked object version or shorten its retention. AWS has had it assessed for SEC 17a-4 style requirements. Legal holds have no expiry and stay until removed, so they keep records under litigation past the 6-year retention.

**Why not the others:**
- A: MFA delete adds friction, but the root user can still delete versions or turn off versioning with MFA. It is not WORM.
- B: Governance mode can be bypassed by users with s3:BypassGovernanceRetention, so it does not meet "nobody, including root".
- D: A bucket policy can be edited by an administrator, and a storage class change does not make data immutable.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

---

### Q46
**Answer:** B

**Why B:** AWS Global Accelerator gives two static anycast IP addresses that customers can allow-list once. It supports TCP and UDP, brings users onto the AWS backbone at the nearest edge location, and moves traffic between Regional endpoint groups within seconds based on health checks, with no DNS caching delays.

**Why not the others:**
- A: CloudFront serves HTTP(S) and WebSocket, not raw UDP. Its IP ranges are large and change, so they are not practical to allow-list.
- C: Latency-based DNS depends on client DNS caching and TTLs, so failover is slow. Traffic also travels over the public internet to the Region.
- D: Customers would have to allow-list several addresses. DNS failover is slower, and there is no edge entry onto the AWS network.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/what-is-global-accelerator.html

---

### Q47
**Answer:** A, E

**Why A and E:** Service quotas apply per account and per Region. A DR Region needs its quotas raised to match production before a disaster, not during one. CloudWatch alarms on Service Quotas usage metrics, together with quota checks in every DR test, warn you when production growth leaves the DR Region short again.

**Why not the others:**
- B: The vCPU quota is Regional. Raising it in us-east-1 does nothing for launches in us-west-2.
- C: Spot Instances have their own vCPU quotas, can be interrupted and may not be available in a Regional event, which is not reliable for DR.
- D: New accounts start with default or even lower quotas, so this makes the problem worse and adds account management.

**Ref:** https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html

---

### Q48
**Answer:** D

**Why D:** SCPs apply to the root user of member accounts. One SCP at the organization root denies all actions to those root users, so a stolen root password cannot be used to change resources. It covers new accounts automatically, with nothing to manage per account. This has worked for years. Since November 2024, centralized root access management can also remove member root credentials, and sts:AssumeRoot gives short privileged sessions for rare root-only tasks. That complements the SCP, and the SCP answer remains valid.

**Why not the others:**
- A: Physical MFA for 300 root users is heavy to manage, and it does not limit what root can do if MFA is also compromised.
- B: IAM password policies apply to IAM users, not the root user, and they do not limit what a signed-in root user can do.
- C: There is no API to set the root password. Rotating 300 root passwords is a lot of work and does not limit what root can do.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html

---

### Q49
**Answer:** A

**Why A:** User-defined cost allocation tags, once activated in the management (payer) account, appear as dimensions in Cost Explorer and as columns in the Cost and Usage Report. That allows monthly chargeback by business unit and project across shared accounts. AWS Budgets can filter by tag to alert per unit, and tag policies keep the tag values consistent.

**Why not the others:**
- B: Storage Lens reports usage and activity, not costs by business unit. A spreadsheet allocation is manual and does not cover EBS and EFS.
- C: Billing alarms work at the account or service level. They cannot separate costs for units that share accounts.
- D: An account per business unit is a good long-term structure, but re-migrating resources is a large project, not the least effort for chargeback.

**Ref:** https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html

---

### Q50
**Answer:** D

**Why D:** An in-memory cache returns repeated identical lookups in sub-millisecond time and takes that load off the database CPU. Cache-aside with a 5-minute TTL matches the accepted staleness and needs only small changes to the data access code.

**Why not the others:**
- A: A bigger instance adds CPU headroom, but disk-based queries still take milliseconds, and IOPS is not the bottleneck.
- B: Replicas spread the load, but each read still takes milliseconds, and you pay for whole extra instances.
- C: DAX gives microsecond reads for DynamoDB, but moving the catalog means a data model change and application rewrite.

**Ref:** https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html

---

### Q51
**Answer:** B

**Why B:** Secrets Manager stores the credentials encrypted with KMS, hands them out at runtime to principals allowed by IAM (the instance role), logs every access in CloudTrail and rotates them on a schedule with managed rotation for RDS. The alternating-users strategy keeps one valid credential at all times, so rotation causes no downtime.

**Why not the others:**
- A: Parameter Store SecureString keeps the secret off the instance but has no built-in rotation. A cron job is custom code and can break sessions that are using the old password.
- C: The encrypted file is still on the instance and never rotates.
- D: The credentials still end up on instance disks, rotation is manual, and S3 object access is not a good secret audit trail.

**Ref:** https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotation-strategy.html

---

### Q52
**Answer:** C

**Why C:** Step Functions Standard workflows can run for up to a year, keep a visual, auditable history of every execution, and have declarative Retry with exponential backoff. The .waitForTaskToken pattern pauses the workflow until the underwriter's approval returns the token, with no polling code.

**Why not the others:**
- A: Chaining Lambda functions means writing your own state handling, retries and audit trail, which is fragile and has no visual history.
- B: Queues between steps decouple them, but you must write the orchestration logic, retries and run history yourself, and run EC2 workers.
- D: Express workflows run for at most 5 minutes, so they cannot wait 5 days for an approval, and they do not keep full execution history like Standard workflows.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html#connect-wait-token

---

### Q53
**Answer:** A

**Why A:** S3 Replication Time Control comes with an SLA to replicate 99.99% of new objects within 15 minutes. It turns on replication metrics, such as pending bytes, operations and latency, and S3 event notifications for objects that miss the 15-minute threshold, which meets the alerting requirement.

**Why not the others:**
- B: Standard CRR usually replicates within minutes but has no 15-minute SLA and no events for missed thresholds.
- C: Batch Replication is for existing objects or failed replications. Running it once a day misses the 15-minute target.
- D: DataSync runs scheduled batches with no time-bound SLA, and you would have to build your own completion alerts.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html

---

### Q54
**Answer:** D

**Why D:** AWS DMS reads SQL Server transaction logs for change data capture, which adds very little load to production. It can write directly to S3 in Parquet format with near-real-time changes. Registering the data in the Glue Data Catalog makes it queryable in Athena, and DMS Serverless can remove instance sizing.

**Why not the others:**
- A: Nightly exports are up to 24 hours old and in CSV, which misses both the latency and format requirements.
- B: Glue crawlers discover schemas and update the Data Catalog. They do not copy data, and scanning production every 5 minutes adds load.
- C: A nightly restore is a day old, it is not a data lake in Parquet, and federated queries put load on a relational database.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.S3.html

---

### Q55
**Answer:** B, C

**Why B and C:** You cannot share snapshots encrypted with an AWS managed key, because you cannot change its key policy. Copy the snapshot in the production account and re-encrypt it with a customer managed key. Then allow the DR account to use that key in the key policy and share the snapshot. The DR account can then copy it and re-encrypt it with its own key.

**Why not the others:**
- A: AWS managed key policies cannot be edited, so you cannot grant another account access.
- D: Removing encryption breaks security and compliance requirements.
- E: Encrypted snapshots cannot be made public, and public snapshots would expose data anyway.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/share-kms-key.html

---

### Q56
**Answer:** B

**Why B:** VPC peering has no per-GB processing charge. Within an AZ, peering traffic is free, and across AZs only standard inter-AZ transfer applies. Routing uses the most specific prefix, so a peering route for the other VPC's CIDR takes precedence over the broader transit gateway route for just those two VPCs, and everything else stays on the transit gateway.

**Why not the others:**
- A: PrivateLink also charges per GB processed plus per-endpoint hours, and replacing all connectivity is a major redesign.
- C: A VPN needs appliances, has limited tunnel bandwidth and still adds charges. It is the wrong tool between two VPCs in one Region.
- D: Inter-Region traffic adds cross-Region data transfer charges on top of processing, which raises cost.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/vpc-peering.html

---

### Q57
**Answer:** A

**Why A:** AWS recommends a backlog-per-instance metric for scaling on SQS. The acceptable backlog per instance is the acceptable latency divided by the processing time, so 10 / 2 = 5 messages. Target tracking then adds or removes instances in proportion to the backlog, whatever the current fleet size.

**Why not the others:**
- B: The scenario says CPU does not reflect backlog, so CPU scaling cannot meet the latency goal.
- C: Scheduled scaling ignores the real backlog, so a spike outside the schedule misses the 10-minute target.
- D: Raw queue depth does not account for how many instances are already running, so the policy scales too much or too little. That is why AWS recommends backlog per instance.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-using-sqs-queue.html

---

### Q58
**Answer:** D

**Why D:** gp3 costs about 20% less per GiB than gp2 and includes a baseline of 3,000 IOPS and 125 MiB/s regardless of size. Extra throughput can be provisioned separately for the volumes that need 150 MiB/s. For the io1 volumes, which peak at 2,500 IOPS, gp3 removes the expensive provisioned IOPS charge. Elastic Volumes changes the type while the volume is attached and in use.

**Why not the others:**
- A: st1 is HDD, built for large sequential throughput. It has poor random IOPS, cannot be a boot volume and would hurt the application servers.
- B: Archived snapshots are not volumes in use. Restoring takes hours, and the servers need their volumes all the time.
- C: io2 is priced like io1 for IOPS, so the IOPS cost stays, and gp2 savings are missed.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html

---

### Q59
**Answer:** B

**Why B:** This is attribute-based access control (ABAC). IAM Identity Center can pass IdP attributes as session tags. One policy that compares the resource tag with the principal tag covers every project, including new ones, with no policy changes. Requiring aws:RequestTag/project on create keeps new resources tagged correctly.

**Why not the others:**
- A: A permission set per project means 400 or more policies to maintain and update every week. That is the RBAC overhead ABAC avoids.
- C: IAM users and groups per account bypass Identity Center, add long-term credentials and multiply the maintenance.
- D: SCPs only limit permissions and apply to whole accounts or OUs. They cannot grant access or tell users apart within an account.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/abac.html

---

### Q60
**Answer:** C, E

**Why C and E:** Amazon Transcribe turns speech recordings into text, and has call analytics features for contact centers. Amazon Comprehend runs natural language processing on the transcripts to find sentiment and key phrases. Both are fully managed and need no ML expertise.

**Why not the others:**
- A: Amazon Polly turns text into speech, which is the opposite direction.
- B: Amazon Rekognition analyzes images and video, not audio or text.
- D: Amazon Textract extracts text and data from scanned documents, not audio.

**Ref:** https://docs.aws.amazon.com/comprehend/latest/dg/how-sentiment.html

---

### Q61
**Answer:** C

**Why C:** AWS Compute Optimizer uses machine learning on CloudWatch utilization history to recommend better instance types and sizes. With organization-level opt-in, it covers all member accounts from one place. With memory metrics from the CloudWatch agent, the recommendations account for memory as well as CPU.

**Why not the others:**
- A: The Trusted Advisor check flags idle or low-utilization instances from CPU and network data only. It does not suggest target sizes that account for memory, and you check it one account at a time.
- B: Savings Plans lower the rate for the capacity you already run. Committing to oversized instances locks in the waste.
- D: Manual review across 600 instances takes a lot of effort, and different owners will judge sizes differently.

**Ref:** https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html

---

### Q62
**Answer:** A, D

**Why A and D:** Security groups can use another security group as the source. Any instance in the application tier's group, now or later, is allowed to reach the database on 3306, and only the ALB's group can reach the application on 8080. Security groups are stateful, so return traffic is allowed automatically, and nothing changes when instances scale.

**Why not the others:**
- B: Network ACLs are stateless. Denying outbound ephemeral ports blocks the database's responses and breaks connections.
- C: Allowing 0.0.0.0/0 lets anything in the VPC, or anything routed through it, reach port 8080. Being in a private subnet is not a substitute for least privilege.
- E: Tracking IP addresses with Lambda is fragile, lags behind scaling and is unnecessary when you can reference a security group.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html

---

### Q63
**Answer:** D

**Why D:** io2 Block Express volumes support up to 256,000 IOPS and 64 TiB per volume with sub-millisecond latency and 99.999% durability. They are built for large, critical databases such as SQL Server on Nitro instances.

**Why not the others:**
- A: gp3 now goes up to 80,000 IOPS per volume, still short of 150,000, and its durability is 99.8-99.9%.
- B: st1 HDD volumes are built for sequential throughput, with very low random IOPS and high latency.
- C: Instance store is fast but ephemeral. Data is lost when the instance stops or the hardware fails, which is not acceptable for a database's main storage.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/provisioned-iops.html

---

### Q64
**Answer:** A

**Why A:** Moving session state to a shared in-memory store, ElastiCache or DynamoDB, makes the instances stateless. Any instance can serve any request, scale-in no longer logs users out, and without stickiness the ALB spreads load evenly. ElastiCache gives sub-millisecond access.

**Why not the others:**
- B: Longer stickiness makes the imbalance worse and still loses sessions when an instance is terminated.
- C: EFS shares the data, but file-based sessions have higher latency and locking problems compared with an in-memory key-value store.
- D: A long deregistration delay only postpones the problem and slows scale-in. Sessions still disappear with the instance.

**Ref:** https://aws.amazon.com/caching/session-management/

---

### Q65
**Answer:** B

**Why B:** Redshift Serverless is a columnar data warehouse that scales automatically and charges per RPU-second only while queries run, so a few hours of use per week costs little. It supports PostgreSQL-compatible drivers, and there are no clusters to size or manage.

**Why not the others:**
- A: A provisioned cluster running 24/7 bills every hour, even with Reserved Nodes, for a warehouse that is idle most of the week.
- C: Aurora is a row-based OLTP engine that is not built for large analytic scans, and a large instance running all the time is expensive.
- D: A persistent EMR cluster costs money while idle and needs cluster management. Hive also gives slower ad hoc SQL than Redshift.

**Ref:** https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-whatis.html

---

## Domain and task map

| Q | Domain | Task |
|---|--------|------|
| 1 | D1 Secure | 1.1 |
| 2 | D2 Resilient | 2.2 |
| 3 | D3 High-Performing | 3.4 |
| 4 | D4 Cost-Optimized | 4.4 |
| 5 | D1 Secure | 1.2 |
| 6 | D2 Resilient | 2.1 |
| 7 | D1 Secure | 1.3 |
| 8 | D3 High-Performing | 3.1 |
| 9 | D4 Cost-Optimized | 4.1 |
| 10 | D1 Secure | 1.1 |
| 11 | D2 Resilient | 2.2 |
| 12 | D3 High-Performing | 3.3 |
| 13 | D4 Cost-Optimized | 4.2 |
| 14 | D1 Secure | 1.2 |
| 15 | D2 Resilient | 2.1 |
| 16 | D1 Secure | 1.3 |
| 17 | D3 High-Performing | 3.5 |
| 18 | D2 Resilient | 2.2 |
| 19 | D1 Secure | 1.1 |
| 20 | D3 High-Performing | 3.4 |
| 21 | D4 Cost-Optimized | 4.3 |
| 22 | D1 Secure | 1.2 |
| 23 | D2 Resilient | 2.1 |
| 24 | D3 High-Performing | 3.2 |
| 25 | D1 Secure | 1.3 |
| 26 | D2 Resilient | 2.2 |
| 27 | D4 Cost-Optimized | 4.1 |
| 28 | D1 Secure | 1.1 |
| 29 | D3 High-Performing | 3.3 |
| 30 | D2 Resilient | 2.1 |
| 31 | D1 Secure | 1.2 |
| 32 | D2 Resilient | 2.2 |
| 33 | D3 High-Performing | 3.5 |
| 34 | D4 Cost-Optimized | 4.4 |
| 35 | D1 Secure | 1.3 |
| 36 | D2 Resilient | 2.1 |
| 37 | D3 High-Performing | 3.1 |
| 38 | D1 Secure | 1.1 |
| 39 | D4 Cost-Optimized | 4.2 |
| 40 | D2 Resilient | 2.2 |
| 41 | D1 Secure | 1.2 |
| 42 | D3 High-Performing | 3.2 |
| 43 | D4 Cost-Optimized | 4.3 |
| 44 | D2 Resilient | 2.1 |
| 45 | D1 Secure | 1.3 |
| 46 | D3 High-Performing | 3.4 |
| 47 | D2 Resilient | 2.2 |
| 48 | D1 Secure | 1.1 |
| 49 | D4 Cost-Optimized | 4.1 |
| 50 | D3 High-Performing | 3.3 |
| 51 | D1 Secure | 1.2 |
| 52 | D2 Resilient | 2.1 |
| 53 | D2 Resilient | 2.2 |
| 54 | D3 High-Performing | 3.5 |
| 55 | D1 Secure | 1.3 |
| 56 | D4 Cost-Optimized | 4.4 |
| 57 | D3 High-Performing | 3.2 |
| 58 | D4 Cost-Optimized | 4.1 |
| 59 | D1 Secure | 1.1 |
| 60 | D2 Resilient | 2.2 |
| 61 | D4 Cost-Optimized | 4.2 |
| 62 | D1 Secure | 1.2 |
| 63 | D3 High-Performing | 3.1 |
| 64 | D2 Resilient | 2.1 |
| 65 | D4 Cost-Optimized | 4.3 |
