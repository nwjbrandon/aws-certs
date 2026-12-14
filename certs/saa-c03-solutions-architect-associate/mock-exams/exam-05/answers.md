# Mock Exam 05: Answers

SAA-C03 · Mock Exam 05 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** An SCP limits what the organization's own principals can do. Denying S3 and KMS actions when aws:ResourceOrgID is not the bank's organization ID blocks access to any bucket or key owned outside the organization, wherever the request comes from. One policy at the root covers every current and future account. SCPs with aws:ResourceOrgID have been the identity-side data perimeter control since before 2024.

**Why not the others:**
- A: An RCP (November 2024) controls who can access the bank's resources. It does not control which external resources the bank's principals can reach, so it does not stop copying data to a third-party bucket.
- C: Block Public Access and Config deal with the bank's own buckets being exposed. They do not stop principals writing to external buckets.
- D: Endpoint policies apply only to traffic through those VPC endpoints. Requests from the console or over the internet bypass them, and maintaining them in 400 accounts is more work.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-resourceorgid

---

### Q2
**Answer:** A

**Why A:** Global tables in the default mode (multi-Region eventual consistency) are active-active. Each replica accepts local writes at single-region latency, replication is asynchronous and usually completes within a second, and transactions work within the Region where they are called. Losing a few seconds of writes in a Regional failure is within the stated tolerance. This design has worked since well before 2024.

**Why not the others:**
- B: Hourly backup copies mean an RPO of up to an hour, and the second Region would have no local writable table.
- C: Multi-Region strong consistency (GA June 2025) does not support DynamoDB transactions, and synchronous cross-Region replication adds write latency. It also needs a third Region (replica or witness).
- D: An Aurora global database has one writer Region, so the second Region cannot write locally, and it changes the database engine.

**Ref:** https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html

---

### Q3
**Answer:** A

**Why A:** Global Accelerator gives two static anycast IP addresses that clients can add to firewall allow lists. Traffic enters the AWS global network at the nearest edge location. It supports TCP and UDP listeners and Network Load Balancer endpoints, and it moves traffic to a healthy endpoint group in seconds without waiting for DNS caches to expire.

**Why not the others:**
- B: CloudFront handles HTTP and HTTPS (and WebSocket) only. It does not proxy a custom UDP protocol.
- C: DNS failover depends on client resolvers honoring TTLs, and NLB node IP addresses are not a short fixed list unless Elastic IPs are assigned in every Region. Traffic also crosses the public internet to the Region.
- D: Application Load Balancers do not support UDP and cannot have Elastic IP addresses.

**Ref:** https://docs.aws.amazon.com/global-accelerator/latest/dg/what-is-global-accelerator.html

---

### Q4
**Answer:** B, D

**Why B and D:** Object Lock compliance mode stops any user, including the root user, from deleting or overwriting a locked version, or shortening its retention, until the retention date passes. A default retention of 7 years applies it to every new version. Legal holds have no expiry date and can be placed and removed by users with s3:PutObjectLegalHold, which matches the open-ended litigation requirement. Object Lock needs versioning, which is enabled when Object Lock is turned on.

**Why not the others:**
- A: In governance mode, users with s3:BypassGovernanceRetention can delete objects or shorten retention, so it does not stop privileged users.
- C: A lifecycle rule and a bucket policy are not WORM. The root user or an administrator can change the bucket policy.
- E: MFA delete adds a step to deleting versions, but the root user who holds the MFA device can still delete them. It is not WORM retention.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

---

### Q5
**Answer:** D

**Why D:** Transit Gateway charges a per-GB data processing fee for every byte it carries, on top of attachment hours. A VPC peering connection has no hourly or processing charge. Data that stays in the same Availability Zone over peering is free, and data that crosses AZs pays only the normal inter-AZ rate. A peering connection with more specific routes (longest prefix wins) moves only this heavy flow off the transit gateway and leaves the other 28 VPCs unchanged.

**Why not the others:**
- A: A second transit gateway still charges per GB processed, so it saves nothing.
- B: NAT gateways are for outbound connections to the internet or other networks with address translation and charge their own per-GB processing fee. They cannot route between two VPCs directly.
- C: PrivateLink charges per GB processed by the interface endpoint as well as hourly charges. It costs less than Transit Gateway per GB but more than peering in the same AZ, and it exposes only one service.

**Ref:** https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-basics.html

---

### Q6
**Answer:** B

**Why B:** A bucket policy that denies all principals blocks every IAM user and role, but the account's root user can still delete the bucket policy. That has always been a root-only recovery task. The classic way is to sign in as the member account's root user. Since November 2024, centralized root access management also lets the management account or a delegated administrator start a short, task-scoped root session (sts:AssumeRoot) to do it. Both are the root user, so the answer is the same in either case.

**Why not the others:**
- A: An explicit Deny in the bucket policy overrides any Allow in identity policies, so more IAM permissions do not help.
- C: SCPs can only restrict permissions. They never grant access, and they cannot override a Deny in a bucket policy.
- D: The management account has no special access to member account buckets, and the bucket could not be deleted while its policy denies everyone.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-tasks.html

---

### Q7
**Answer:** C

**Why C:** A Standard workflow can run for up to one year and keeps an auditable execution history. A task with the .waitForTaskToken integration pauses the execution and passes a token to the reviewer's tool. When the officer decides, the tool calls SendTaskSuccess or SendTaskFailure with the token, and the workflow continues from that step. No polling code is needed.

**Why not the others:**
- A: Express workflows can run for at most 5 minutes and do not support the .waitForTaskToken callback pattern.
- B: A polling function has to be scheduled and kept running for days. That is custom code and wasted invocations, and it does not continue a workflow in a managed, auditable way. Lambda's maximum duration (15 minutes, raised to 30 minutes in Nov 2026) is far short of 5 days either way.
- D: The maximum SQS delivery delay is 15 minutes, and a delay is not a reaction to a decision.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html

---

### Q8
**Answer:** A

**Why A:** Lake Formation is built for central governance of a data lake. LF-Tags let you grant permissions by classification (for example, sensitivity=phi on certain columns), so new tables inherit the right access without new grants. Cross-account grants share the catalog objects without copying data. Consumer accounts create resource links and query with Athena, and Lake Formation enforces column-level access.

**Why not the others:**
- B: S3 and Glue resource policies give all-or-nothing access to objects. They cannot hide columns.
- C: Copying data to 12 accounts breaks the no-copy requirement and adds storage and sync work.
- D: Loading the lake into Redshift copies the data, and views per account do not use the existing Athena setup.

**Ref:** https://docs.aws.amazon.com/lake-formation/latest/dg/cross-account-permissions.html

---

### Q9
**Answer:** D

**Why D:** Without appliance mode, the transit gateway keeps traffic in the Availability Zone where it entered. The forward and return paths of a cross-AZ session can then go through different firewall endpoints. A stateful firewall drops packets it has no state for. Appliance mode on the inspection VPC attachment makes the transit gateway use a flow hash to send both directions of a flow through the same AZ and endpoint.

**Why not the others:**
- A: Security groups are stateful and are not the cause. The firewall drops the asymmetric return traffic.
- B: One endpoint removes the asymmetry but creates a single point of failure and cross-AZ charges.
- C: Route propagation does not control which AZ a flow uses.

**Ref:** https://docs.aws.amazon.com/vpc/latest/tgw/transit-gateway-appliance-scenario.html

---

### Q10
**Answer:** D

**Why D:** S3 Glacier Deep Archive is the lowest-cost storage class. Standard retrieval takes up to 12 hours and bulk retrieval up to 48 hours, both inside the 72-hour target. It stores data across at least three Availability Zones. The 180-day minimum storage duration is not a problem for 10-year retention.

**Why not the others:**
- A: Standard-IA costs many times more per GB than Deep Archive for data that is almost never read.
- B: One Zone-IA keeps data in a single AZ, so it does not survive the loss of that AZ.
- C: Glacier Instant Retrieval gives millisecond access, which is not needed, at a higher storage price than Deep Archive.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html

---

### Q11
**Answer:** A

**Why A:** Switchover (formerly managed planned failover) is designed for planned events such as DR drills and Regional rotation. It waits for the secondary to catch up, so no data is lost (RPO 0). It then swaps the roles and keeps the global database topology and replication intact. Running it again moves the primary back.

**Why not the others:**
- B: Detaching and promoting is the manual path for an unplanned outage. It breaks replication, can lose data that had not yet replicated, and needs the topology rebuilt afterwards.
- C: Restoring a snapshot loses all changes after the snapshot and takes much longer.
- D: The cluster is already part of a global database. A promoted cross-Region replica breaks replication, and the change needs rebuilding.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-disaster-recovery.html

---

### Q12
**Answer:** C, E

**Why C and E:** IAM Identity Center can use Entra ID as an external SAML 2.0 identity provider, which gives single sign-on with corporate identities. SCIM provisioning keeps users and group memberships in sync, so leavers lose access when they are disabled in Entra ID. Permission sets assigned to groups for selected accounts create and manage the roles in all 60 accounts for you.

**Why not the others:**
- A: A SAML provider and roles in each of 60 accounts works, but it means much more setup and maintenance than Identity Center.
- B: Managed Microsoft AD and a trust are not needed. Entra ID can connect to Identity Center directly.
- D: Cognito identity pools are for application end users, not workforce access to the AWS console and CLI.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-idp.html

---

### Q13
**Answer:** B

**Why B:** Write forwarding lets a secondary cluster in an Aurora global database accept write statements and forward them to the primary cluster. The application keeps using its local endpoint for both reads and occasional writes. Aurora MySQL and Aurora PostgreSQL both support it, and it suits read-heavy workloads with infrequent writes.

**Why not the others:**
- A: Read replicas reject writes, and the clusters are already secondaries of a global database.
- C: A cache does not replace durable storage of preferences, and it adds a second system to keep consistent.
- D: Moving to DynamoDB means rewriting the data access layer, which breaks the no-change requirement.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-write-forwarding.html

---

### Q14
**Answer:** D

**Why D:** A Compute Savings Plan applies to EC2 usage in any family, size, operating system or Region, and also to Fargate and Lambda. Bought in the management account with discount sharing on, it covers usage in all accounts in the organization. It is the only option whose discount follows all the described moves.

**Why not the others:**
- A: EC2 Instance Savings Plans are tied to one instance family in one Region, so they stop applying when workloads move.
- B: Standard RIs are tied to an instance family and Region and do not cover Fargate or Lambda.
- C: Convertible RIs can be exchanged, but only for EC2 and with manual work each time. They never cover Fargate or Lambda.

**Ref:** https://docs.aws.amazon.com/savingsplans/latest/userguide/plan-types.html

---

### Q15
**Answer:** A

**Why A:** Multi-Region keys share the same key ID and key material across Regions. Ciphertext produced with the primary key in us-east-1 can be decrypted with the replica key in eu-west-1 by a local call to KMS in eu-west-1, with no dependency on us-east-1. This is the purpose-built way to make client-side encryption work across Regions.

**Why not the others:**
- B: An alias is just a name. Two single-Region keys with the same alias have different key material, so neither can decrypt the other's ciphertext.
- C: Even with the same imported key material, single-Region keys are separate KMS keys and cannot decrypt each other's ciphertext. Only multi-Region keys are interoperable, and imported material adds key management work.
- D: Running and synchronizing CloudHSM clusters in two Regions is far more operational work than KMS.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html

---

### Q16
**Answer:** A, E

**Why A and E:** Transfer Family is a managed SFTP service with S3 as storage and SSH key authentication for service-managed users. A VPC-hosted, internet-facing endpoint lets you attach Elastic IP addresses, so partners get fixed IPs for their firewalls. With EventBridge notifications turned on for the bucket, an Object Created rule can start a Step Functions state machine for each new file, with no servers to manage.

**Why not the others:**
- B: SFTP on EC2 works but means patching, scaling and hardening servers, which the company wants to avoid.
- C: A public endpoint's IP addresses are managed by AWS and can change, so it cannot be relied on for a fixed allow list.
- D: DataSync agents would have to run in 200 partner data centers, and partners must keep using SFTP.

**Ref:** https://docs.aws.amazon.com/transfer/latest/userguide/create-server-in-vpc.html

---

### Q17
**Answer:** C

**Why C:** FSx for NetApp ONTAP serves the same volumes over SMB and NFS at the same time (multiprotocol access). NetApp SnapMirror replicates volumes to another FSx for ONTAP file system in a different Region on schedules as short as a few minutes, which meets the RPO.

**Why not the others:**
- A: FSx for Windows File Server serves SMB only, so the Linux clusters would need SMB clients. Backup copies also give an RPO of hours.
- B: Amazon EFS is NFS only and cannot serve the Windows workstations over SMB.
- D: FSx for Lustre is a high-performance scratch or HPC file system for Linux, not a shared SMB and NFS file service.

**Ref:** https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/what-is-fsx-ontap.html

---

### Q18
**Answer:** B, D

**Why B and D:** A gateway endpoint keeps S3 traffic on the AWS network without an internet path. Its endpoint policy is evaluated for every request through it, so allowing only resources where aws:ResourceOrgID matches the organization stops workloads from writing to outside buckets. The bucket policy deny with aws:SourceVpce makes the bucket refuse any request that did not come through that endpoint. Together these form both sides of a data perimeter.

**Why not the others:**
- A: A NAT gateway sends traffic to S3's public endpoints over the internet path, and it does nothing to stop copies to outside buckets.
- C: The S3 prefix list covers every bucket in the Region, so a security group cannot tell your buckets from someone else's.
- E: A KMS endpoint is useful, but it does not limit which buckets can be reached or force bucket access through the VPC.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-vpc-endpoint.html

---

### Q19
**Answer:** B

**Why B:** A Multi-Region Access Point gives one global endpoint over buckets in several Regions. In an active-passive configuration, its failover controls move all request routing to the passive bucket, and the change takes effect within minutes. Two-way replication keeps both buckets in sync so that writes made after failover replicate back. The application keeps the same endpoint.

**Why not the others:**
- A: S3 API requests are signed and addressed to a specific bucket host name, so pointing a CNAME at another bucket does not work for SigV4 API traffic. It also requires a change to the application endpoint.
- C: CloudFront origin failover applies to GET, HEAD and OPTIONS requests only. It does not fail over writes.
- D: Changing a parameter means the application must reload configuration and change the bucket it calls, which the requirement rules out.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/MrapFailover.html

---

### Q20
**Answer:** C

**Why C:** For a steady workload that will not change engine, family or Region, 3-year Reserved Instances give the largest discount. All Upfront RIs save roughly 60% or more compared with On-Demand. Size flexibility covers instance size changes within the family. This was true before 2024 and still is.

**Why not the others:**
- A: Database Savings Plans (December 2025) offer flexibility across engines, families and Regions, but only with a 1-year term and a smaller discount than 3-year RIs. This retailer doesn't need that flexibility.
- B: DynamoDB reserved capacity covers DynamoDB provisioned throughput only, not Aurora.
- D: Compute Savings Plans cover EC2, Fargate and Lambda. They do not cover managed database services.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_WorkingWithReservedDBInstances.html

---

### Q21
**Answer:** D

**Why D:** A permissions boundary sets the maximum permissions an identity-based policy can grant to a role. Allowing iam:CreateRole only with a condition on iam:PermissionsBoundary that names the boundary means every role a developer creates is capped. Denying changes to the boundary policy, and denying removal of the boundary from roles, stops developers from lifting the cap.

**Why not the others:**
- A: Denying iam:CreateRole stops developers from doing the task at all.
- B: Weekly reviews are detective. Roles with excess permissions exist until someone finds them.
- C: IAMFullAccess lets developers create administrator roles. Alerts only report it.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html

---

### Q22
**Answer:** C

**Why C:** An AWS Outposts rack brings AWS infrastructure, EC2 instance types, EBS and the same APIs and tools into the customer's own data center. Data stays in the country, and the services sit next to the mainframe, so latency is single-digit milliseconds. The Outpost is managed through its parent AWS Region.

**Why not the others:**
- A: Running in a Region in another country breaks data residency, and the distance adds latency.
- B: Wavelength Zones put compute inside carrier 5G networks for mobile users. They do not sit in the bank's data center, and the scenario says there is no AWS presence in the country.
- D: Snowball Edge is for edge processing and data transfer in disconnected sites. It is not a platform for core banking services that need the full EC2 range.

**Ref:** https://docs.aws.amazon.com/outposts/latest/userguide/what-is-outposts.html

---

### Q23
**Answer:** B

**Why B:** EventBridge can send events from one account's bus to a bus in another account. A resource policy on the audit bus with an aws:PrincipalOrgID condition accepts events from any account in the organization, so new producer accounts need only a rule, not a policy change. Rules on the central bus then route each event to the consumers.

**Why not the others:**
- A: SNS works, but every new account means a new topic, cross-account subscriptions and policy changes.
- C: CloudWatch Logs subscriptions move logs, not routable business events, and need a destination set up for each account.
- D: Polling 40 queues (and more each month) from the audit account adds code and delay.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-cross-account.html

---

### Q24
**Answer:** A

**Why A:** Shield Advanced adds 24/7 access to the Shield Response Team, cost protection credits for scaling charges caused by DDoS attacks, and automatic application layer DDoS mitigation. That feature uses the WAF web ACL associated with the protected CloudFront distribution to create and apply rules during an HTTP flood. Route 53 health checks can be associated to improve detection.

**Why not the others:**
- B: Shield Standard protects against common layer 3 and 4 attacks at no cost, but it gives no response team access, no cost protection and no automatic layer 7 mitigation.
- C: GuardDuty detects threats from logs. It does not mitigate DDoS attacks.
- D: Network Firewall protects VPC traffic. It cannot sit in front of CloudFront, and it is not a DDoS service.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/ddos-advanced-summary.html

---

### Q25
**Answer:** C

**Why C:** Service quotas, such as the EC2 On-Demand vCPU quota, are set per account and per Region. The production Region's quota was raised over time, but us-west-2 kept its default. The DR Region must have quotas that match the full failover size, which you request through Service Quotas and confirm in drills.

**Why not the others:**
- A: Reserved Instances give a billing discount (and a zonal capacity reservation for zonal RIs), but launches still count against the vCPU quota. Buying a full fleet also removes the cost advantage of pilot light.
- B: Spot Instances have their own vCPU quota per Region, and Spot capacity can be reclaimed during a disaster.
- D: Placement groups control how instances are placed. They do not reserve capacity or raise quotas.

**Ref:** https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html

---

### Q26
**Answer:** D

**Why D:** Neptune is a managed graph database. Multi-hop traversals across relationships, such as card to device to IP address to other cards, are what graph queries in Gremlin, openCypher or SPARQL do in milliseconds. Fraud ring detection is a standard graph use case.

**Why not the others:**
- A: Redshift is a data warehouse for analytical scans, not millisecond lookups for each transaction.
- B: Adjacency lists in DynamoDB need one round trip per hop and become complex beyond one or two hops.
- C: Recursive SQL joins get slower as the number of hops and the data grow.

**Ref:** https://docs.aws.amazon.com/neptune/latest/userguide/intro.html

---

### Q27
**Answer:** B

**Why B:** Macie finds sensitive data such as health information and national ID numbers in S3. With a delegated administrator, it covers every account in the organization. Automated sensitive data discovery samples objects across the S3 estate each day and keeps an up-to-date sensitivity score per bucket, without the cost of full scans.

**Why not the others:**
- A: GuardDuty S3 Protection finds suspicious access to S3. It does not classify data.
- C: Inspector scans EC2, ECR images and Lambda for vulnerabilities. It does not scan S3 objects for personal data.
- D: Encryption settings say nothing about what data a bucket contains.

**Ref:** https://docs.aws.amazon.com/macie/latest/user/discovery-asdd.html

---

### Q28
**Answer:** C

**Why C:** A replication rule can filter by prefix or tag, so only the 60 TB under regulated/ is replicated and charged for. The rule can set the replica storage class. Glacier Instant Retrieval costs much less than Standard for data that is almost never read, and it still allows millisecond reads during a disaster.

**Why not the others:**
- A: Replicating all 900 TB pays inter-Region transfer and request costs for 840 TB that is then deleted.
- B: A nightly Batch Operations copy gives an RPO of a day, copies the same objects again unless you build tracking, and costs more to run.
- D: A Multi-Region Access Point routes requests. It does not choose what to replicate, and it adds per-GB routing charges.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html

---

### Q29
**Answer:** D

**Why D:** ARC routing controls are simple on/off switches tied to Route 53 health checks. Changing their state uses a cluster of five Regional data plane endpoints, so failover works even when a Region or the Route 53 control plane is impaired. Operators decide when to flip the switch, which meets the manual decision requirement.

**Why not the others:**
- A: Changing Route 53 records is a control plane operation, which is the dependency the exchange wants to avoid.
- B: Health-check failover is automatic, so operators do not decide when it happens.
- C: Changing weights in the console also uses the Route 53 control plane and console, and is slow and error-prone during an incident.

**Ref:** https://docs.aws.amazon.com/r53recovery/latest/dg/routing-control.html

---

### Q30
**Answer:** A

**Why A:** A cross-account role gives the vendor temporary credentials through sts:AssumeRole, so no long-term credentials exist. The sts:ExternalId condition with a value unique to the hospital stops another customer of the vendor from tricking the vendor into using the hospital's role (the confused deputy problem).

**Why not the others:**
- B: Access keys for an IAM user are long-term credentials that can leak and must be rotated.
- C: Without an external ID, the role is exposed to the confused deputy problem.
- D: Sharing a password for a human user is not how a service should get access, and it is still a long-term credential.

**Ref:** https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html

---

### Q31
**Answer:** B

**Why B:** With shared-throughput consumers, all consumers share 2 MB/s of read throughput per shard (and 5 GetRecords calls per second per shard). Five consumers exceed it, and reads are throttled. Enhanced fan-out gives each registered consumer its own 2 MB/s per shard with push delivery over SubscribeToShard, which lowers latency. Producers are not affected.

**Why not the others:**
- A: Firehose delivers to destinations such as S3. It does not support five custom real-time consumer applications reading the same events.
- C: Longer retention does not add read throughput.
- D: In an SQS queue each message is consumed once, so five applications could not each read every event.

**Ref:** https://docs.aws.amazon.com/streams/latest/dev/enhanced-consumers.html

---

### Q32
**Answer:** C

**Why C:** A private API can be reached only through execute-api interface VPC endpoints, never from the internet. The endpoints can be in other accounts. The API's resource policy that allows only the listed aws:SourceVpce IDs limits callers to those three VPCs.

**Why not the others:**
- A: An edge-optimized API is public. An IP allow list still leaves it reachable from the internet.
- B: A Regional API is public as well. Checking source IPs in a Lambda authorizer is custom code and still exposes the endpoint.
- D: VPC peering does not make a public Regional API private.

**Ref:** https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-private-apis.html

---

### Q33
**Answer:** C, D

**Why C and D:** A transit virtual interface connects the Direct Connect connection to a Direct Connect gateway, which is a global object. Associating the gateway with a transit gateway in each Region reaches every VPC attached to those transit gateways, so one VIF serves all 45 VPCs and new ones. Sharing each transit gateway through AWS RAM lets VPC owners in other accounts attach their VPCs.

**Why not the others:**
- A: A private VIF per VPC means 45 VIFs (a dedicated connection supports up to 50), and each new VPC needs another.
- B: More circuits add port and partner costs that the company wants to avoid. A Direct Connect gateway already reaches other Regions.
- E: One VPN per VPC adds cost and work, and it does not use the Direct Connect link.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-transit-gateways.html

---

### Q34
**Answer:** B

**Why B:** Secrets Manager can replicate a secret to other Regions. The replicas are kept in sync with the primary, including new versions created by rotation. The DR application reads the replica from us-west-2 without calling us-east-1, and a replica can be promoted to a standalone secret if needed.

**Why not the others:**
- A: A custom sync function is more code to run, and it fails if us-east-1 is impaired during a rotation.
- C: A separately rotated secret holds different credentials from the ones the database uses.
- D: Credentials in a container image are insecure and go stale after the first rotation.

**Ref:** https://docs.aws.amazon.com/secretsmanager/latest/userguide/create-manage-multi-region-secrets.html

---

### Q35
**Answer:** A

**Why A:** AWS Elastic Disaster Recovery replicates source servers continuously at the block level to a staging area of low-cost instances and EBS volumes, which gives an RPO of seconds. During failover or a drill, it launches right-sized recovery instances in minutes. Full-size servers are paid for only when they run.

**Why not the others:**
- B: Application Migration Service is for one-time migrations, not ongoing disaster recovery.
- C: Daily backups give an RPO of up to 24 hours.
- D: Hourly snapshots give an RPO of up to an hour, and Volume Gateway covers volumes, not whole servers.

**Ref:** https://docs.aws.amazon.com/drs/latest/userguide/what-is-drs.html

---

### Q36
**Answer:** C

**Why C:** Geolocation routing answers based on where the user's DNS query comes from (continent, country or US state). A Europe continent record sends European users to eu-central-1 every time. The default record catches all locations that have no specific record, so everyone else goes to us-east-1.

**Why not the others:**
- A: Latency routing picks the Region with the lowest measured latency. A European user is usually but not always sent to the EU, so it cannot guarantee residency.
- B: Geoproximity routes by distance with a bias. It does not follow political borders, so users near the boundary can go to the wrong Region.
- D: Weighted routing splits traffic randomly, and a CloudFront geo restriction blocks users. It does not route them.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geo.html

---

### Q37
**Answer:** D

**Why D:** Cross-account copy puts recovery points in a vault outside the production account, where a compromised production administrator cannot reach them. Vault Lock in compliance mode makes them immutable until their retention ends, even for the backup account's own root user. The isolated backup account can restore from that vault. Both features predate 2024. Since August 2024, a logically air-gapped vault shared through AWS RAM is another way to get this isolation.

**Why not the others:**
- A: Governance mode can be removed by users with enough permissions, and the vault stays in the account that might be compromised.
- B: Snapshots in the same account can be deleted by an attacker who controls the account, and Recycle Bin retention rules can be changed by that attacker too.
- C: An S3 bucket in the production account is exposed to the same compromise, and versioning alone does not stop permanent version deletes.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html

---

### Q38
**Answer:** A, C

**Why A and C:** Production runs steadily all the time, which is where a Savings Plan commitment pays off. A Compute Savings Plan also stays flexible across instance families and Regions. Development instances that are used only about 50 of 168 hours a week cost about 70% less if they are stopped when idle. The Quick Setup Resource Scheduler stops and starts tagged instances on a schedule across accounts.

**Why not the others:**
- B: 3-year RIs bill every hour whether the instance runs or not, which removes the savings from stopping development instances.
- D: Dedicated Hosts cost more. They are for licensing or compliance needs, not savings.
- E: Spot Instances can be interrupted, which puts production availability at risk.

**Ref:** https://docs.aws.amazon.com/systems-manager/latest/userguide/quick-setup-scheduler.html

---

### Q39
**Answer:** C

**Why C:** FIFO queues keep strict order within a message group and remove duplicates within the 5-minute deduplication interval, which gives exactly-once processing. Using the customer account ID as the group ID keeps each account in order while different groups are processed in parallel by many workers. High throughput mode raises the FIFO throughput quota (partitioned per message group) to well above 8,000 messages per second.

**Why not the others:**
- A: Standard queues can deliver messages out of order and more than once. Checking sequence numbers in the workers is custom code and still does not give exactly-once processing.
- B: A single message group forces every message through one ordered stream. Workers cannot receive more messages from the group while earlier ones are in flight, so parallel processing across accounts is lost.
- D: One shard limits writes to 1,000 records per second, and one consumer cannot process 8,000 per second in parallel.

**Ref:** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/high-throughput-fifo.html

---

### Q40
**Answer:** B

**Why B:** Proactive controls in Control Tower are implemented as AWS CloudFormation hooks. They check resource properties before CloudFormation provisions the resource, and fail the operation if it does not comply. AWS supplies ready-made controls, such as requiring S3 versioning or RDS encryption, so no custom code is needed.

**Why not the others:**
- A: Detective controls find noncompliant resources after they exist, which the security team wants to avoid.
- C: An SCP can check only the condition keys that a service provides in the request. It cannot inspect resource settings such as whether a new bucket will have versioning.
- D: Conformance packs with remediation also act after creation, and must be built and maintained in every account.

**Ref:** https://docs.aws.amazon.com/controltower/latest/controlreference/proactive-controls.html

---

### Q41
**Answer:** A

**Why A:** S3 File Gateway presents SMB (or NFS) shares on premises and stores each file as an object in Amazon S3, where analytics tools can use it. Its local cache gives low-latency access to recently written and read files.

**Why not the others:**
- B: FSx File Gateway stores data in FSx for Windows File Server, not S3, and it is no longer available to new customers (since October 2024).
- C: Volume Gateway presents iSCSI block volumes, not SMB shares, and stores data as EBS snapshots, not as S3 objects that analytics can read.
- D: A nightly copy means files arrive up to a day late, and DataSync itself gives the lab no local access.

**Ref:** https://docs.aws.amazon.com/filegateway/latest/files3/what-is-file-s3.html

---

### Q42
**Answer:** B, E

**Why B and E:** This is a warm standby design. An Aurora global database replicates with lag typically under 1 second, which meets the 1-minute RPO, and the secondary can be promoted in minutes. A small running copy of the application tier can scale out within the 15-minute RTO, and it costs much less than a full-size copy.

**Why not the others:**
- A: Full-scale active-active meets the targets but costs as much as production, against the cost requirement.
- C: Snapshots every 12 hours give an RPO of up to 12 hours.
- D: Building the whole stack from templates only (backup-and-restore style) is cheaper, but creating and warming the infrastructure risks missing the 15-minute RTO, and it says nothing about the database copy.

**Ref:** https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html

---

### Q43
**Answer:** B

**Why B:** An AWS Backup plan can have several rules with different schedules and retention. A daily rule kept for 30 days and a monthly rule kept for 7 years meet both requirements without code. Recovery points are RDS snapshots, which restore as working databases.

**Why not the others:**
- A: The RDS automated backup retention period has a maximum of 35 days.
- C: A custom Lambda function works but adds code, error handling and monitoring to maintain.
- D: A Parquet export cannot be restored as a database. Reloading it would take far more than a few hours, and Deep Archive retrieval adds up to 12 or 48 hours.

**Ref:** https://docs.aws.amazon.com/aws-backup/latest/devguide/creating-a-backup-plan.html

---

### Q44
**Answer:** C

**Why C:** MACsec (IEEE 802.1AE) encrypts traffic at layer 2 between the customer's router and the AWS Direct Connect device at line rate. It is supported on dedicated connections at selected speeds, including 100 Gbps, and needs no appliances in AWS.

**Why not the others:**
- A: Each VPN tunnel has a limited bandwidth (1.25 Gbps, or up to 5 Gbps for large-bandwidth tunnels on a transit gateway). Reaching close to 100 Gbps would need many tunnels with ECMP, which adds a lot of complexity.
- B: TLS depends on each application and does not cover all traffic on the link, which the regulation requires.
- D: There is no AWS KMS encryption setting for a virtual interface, and moving to a hosted connection does not add link encryption.

**Ref:** https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html

---

### Q45
**Answer:** D

**Why D:** AWS Batch is a managed batch scheduler. Job queues with different priorities make regulatory jobs run first, job dependencies control order, and compute environments can mix Spot and On-Demand capacity on EC2 or Fargate. Batch scales the capacity up and down by itself.

**Why not the others:**
- A: Jobs of up to 2 hours exceed Lambda's maximum duration (15 minutes, or 30 minutes after the Nov 2026 increase). Lambda also has no job dependencies or priority queues.
- B: The jobs are containers, not Spark steps, and a long-running cluster pays for idle capacity.
- C: ECS services keep long-running tasks alive. They are not a job scheduler with dependencies and priorities.

**Ref:** https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html

---

### Q46
**Answer:** B

**Why B:** An EventBridge global endpoint gives producers one endpoint that sends events to the primary bus. A Route 53 health check, usually tied to a CloudWatch alarm, moves ingestion to the secondary Region's bus when the primary is unhealthy. Event replication also sends events to the secondary Region in normal operation. No custom code is needed.

**Why not the others:**
- A: Publishing to SNS changes the integration, and the SNS topic is itself in one Region.
- C: Dual publishing puts failover and retry logic in every producer.
- D: Copying events through SQS with Lambda is custom code that has to be built and kept running.

**Ref:** https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-global-endpoints.html

---

### Q47
**Answer:** A

**Why A:** AWS Private CA provides a managed private certificate authority. Sharing it through AWS RAM lets other accounts issue certificates from the same CA, so one CA stays under central control. ACM renews private certificates that it issued automatically before they expire.

**Why not the others:**
- B: Self-signed certificates have no common trust chain, so each service must trust every other certificate. Writing rotation functions is custom work.
- C: Public CAs do not issue certificates for internal-only names, and public certificates are not meant for mTLS between private services.
- D: Building a CA on CloudHSM with scripts is a large amount of operational work.

**Ref:** https://docs.aws.amazon.com/privateca/latest/userguide/pca-ram.html

---

### Q48
**Answer:** C

**Why C:** Tag policies define allowed tag keys and values, including capitalization, and can be set to enforce compliance for chosen resource types, which stops bad values. A user-defined tag becomes visible in Cost Explorer and the Cost and Usage Report only after it is activated as a cost allocation tag in the management account.

**Why not the others:**
- A: One account per cost center means a large reorganization, and moving resources between accounts is hard.
- B: Manual allocation each month is ongoing work and error-prone.
- D: Budgets track spend against a limit. They do not fix tags or allocate costs.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html

---

### Q49
**Answer:** D

**Why D:** An Aurora global database replicates storage to secondary Regions with typically under a second of lag (RPO about 1 second). It supports managed cross-Region failover, usually completed within minutes. Write forwarding lets applications in the secondary Region send writes to their local endpoint, which forwards them to the primary. It is full Aurora PostgreSQL, so foreign keys and PostGIS work. All of this was available before 2024.

**Why not the others:**
- A: Aurora DSQL (GA May 2025) is PostgreSQL-compatible but does not support foreign key constraints or extensions such as PostGIS.
- B: DynamoDB is not a relational, PostgreSQL-compatible database.
- C: A cross-Region read replica is read-only, cannot forward writes, and must be promoted manually during an outage.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database-write-forwarding.html

---

### Q50
**Answer:** A, D

**Why A and D:** The usual Region restriction SCP denies everything except global services (listed with NotAction) when aws:RequestedRegion is outside the approved Regions. Global services such as IAM, CloudFront, Route 53 and Support send requests to us-east-1, which is why they must be exempted. Adding an ArnNotLike condition on aws:PrincipalARN for the break-glass role exempts only that role.

**Why not the others:**
- B: SCPs never affect users or roles in the management account, so attaching the SCP there has no effect on them.
- C: Permissions boundaries on every role in every account are a lot of work, and an administrator in a member account can change them. The SCP is the central control.
- E: An AWS Config rule only reports resources in other Regions. It does not stop them being created.

**Ref:** https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples_general.html

---

### Q51
**Answer:** C

**Why C:** Route 53 health checks can monitor the state of a CloudWatch alarm instead of an endpoint. An alarm on the custom success metric reflects the internal service's health, and the health check (and so the failover record) goes unhealthy when the alarm is in ALARM. Nothing needs to be exposed to the internet.

**Why not the others:**
- A: Exposing an internal service to the internet to allow health checks weakens security.
- B: A calculated health check combines other health checks. With no children it measures nothing.
- D: Deleting DNS records from a script is fragile, depends on the Route 53 control plane, and is custom code.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-types.html

---

### Q52
**Answer:** D

**Why D:** Redshift data sharing gives consumers live, read-only access to data in the producer's managed storage without copying it. It works across accounts and across Regions for RA3 clusters and Redshift Serverless, and the producer controls which schemas or objects are shared.

**Why not the others:**
- A: Hourly unloads create copies that are up to an hour old and must be kept in sync.
- B: Restoring snapshots each day creates full copies, and the data is up to a day old.
- C: DMS replication to many clusters creates copies and adds clusters to run and pay for.

**Ref:** https://docs.aws.amazon.com/redshift/latest/dg/datashare-overview.html

---

### Q53
**Answer:** B

**Why B:** Each read across Regions pays inter-Region transfer again. Replicating the bucket to us-east-1 pays that transfer once (plus small updates). After that, reads within us-east-1 from S3 to EC2 have no transfer charge. The extra storage costs less than transferring 50 TB several times a month.

**Why not the others:**
- A: Gateway endpoints work only for buckets in the same Region as the VPC. They cannot reach a bucket in eu-west-1.
- C: Transfer Acceleration speeds up transfers over long distances and adds a per-GB charge. It does not reduce cost.
- D: A NAT gateway adds a per-GB processing charge, and the inter-Region transfer charge remains.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html

---

### Q54
**Answer:** B, C

**Why B and C:** Firewall Manager requires the account to be in AWS Organizations, a Firewall Manager administrator account designated from the management account, and AWS Config enabled in every account and Region where it applies policies. With these in place, a WAF policy applies the web ACL rules automatically to in-scope ALBs and CloudFront distributions, including those in new accounts.

**Why not the others:**
- A: Shield Advanced is needed only for Shield Advanced policies, not for WAF policies.
- D: Firewall Manager creates and associates the web ACLs. Manual web ACLs are what it replaces.
- E: Security Hub can receive Firewall Manager findings, but it is not a prerequisite.

**Ref:** https://docs.aws.amazon.com/waf/latest/developerguide/fms-prereq.html

---

### Q55
**Answer:** A

**Why A:** Amazon EFS is a Regional, elastic NFS file system that many Fargate tasks in different Availability Zones can mount at the same time. Data persists independently of the tasks, and EFS volumes are configured directly in the ECS task definition.

**Why not the others:**
- B: ECS-managed EBS volumes attach one volume to one task in one AZ. They are not shared by tasks.
- C: Fargate ephemeral storage belongs to a single task and is deleted when the task stops.
- D: S3 is object storage. It cannot be attached as a block device, and it does not give full POSIX file semantics.

**Ref:** https://docs.aws.amazon.com/AmazonECS/latest/developerguide/efs-volumes.html

---

### Q56
**Answer:** B

**Why B:** AWS PrivateLink exposes a service behind a Network Load Balancer as an endpoint service. Each customer creates an interface endpoint with an IP address from its own VPC, so overlapping CIDRs do not matter. Traffic stays on the AWS network, and the provider can accept or reject each connection.

**Why not the others:**
- A: VPC peering does not work with overlapping CIDRs, and 500 peering connections are too many to manage (the default quota is 50 active peering connections per VPC, adjustable to 125).
- C: Transit Gateway cannot route between VPCs whose CIDRs overlap.
- D: An internet-facing load balancer sends traffic over the internet, which is not allowed.

**Ref:** https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-share-your-services.html

---

### Q57
**Answer:** C

**Why C:** Compute Optimizer analyzes CloudWatch utilization metrics and recommends right-sizing for EC2 instances, Auto Scaling groups, EBS volumes, Lambda functions and more. Opting in at the organization level from the management account lets that account, or a delegated administrator, see recommendations for every member account in one place.

**Why not the others:**
- A: A dashboard of CPU metrics shows usage but gives no recommendations, and it misses memory and storage.
- B: RI recommendations are about purchase commitments, not instance size.
- D: Basic Support gives only a few core Trusted Advisor checks, and only per account.

**Ref:** https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html

---

### Q58
**Answer:** D

**Why D:** A KMS custom key store backed by CloudHSM creates and keeps the key material in a single-tenant CloudHSM cluster that the customer controls, validated at FIPS 140 Level 3. S3, EBS and other services still use the normal KMS API, so encryption stays transparent.

**Why not the others:**
- A: KMS HSMs are validated at FIPS 140-3 Level 3, but they are multi-tenant and managed by AWS, which fails the single-tenant requirement.
- B: Imported key material is still held in the shared KMS HSMs once imported.
- C: AWS managed keys are controlled by AWS, not by the bank, and use the shared KMS HSMs.

**Ref:** https://docs.aws.amazon.com/kms/latest/developerguide/keystore-cloudhsm.html

---

### Q59
**Answer:** A

**Why A:** Amazon Comprehend detects personal data such as names, addresses and bank account numbers in text with pre-trained models, and it can redact them. Batch jobs can process the transcripts in S3. No machine learning expertise or model training is needed.

**Why not the others:**
- B: Training a custom model in SageMaker AI needs ML skills and labeled data, which the bank does not have.
- C: Textract extracts text and data from scanned documents and images. The transcripts are already text, and Textract does not redact personal data.
- D: Macie finds sensitive data in S3, but it does not redact it, and deleting the transcripts defeats the purpose.

**Ref:** https://docs.aws.amazon.com/comprehend/latest/dg/how-pii.html

---

### Q60
**Answer:** B

**Why B:** io2 Block Express volumes deliver up to 256,000 IOPS per volume with sub-millisecond latency and 99.999% durability, which suits large, latency-sensitive databases such as Oracle.

**Why not the others:**
- A: gp3 tops out at 80,000 IOPS per volume (raised from 16,000 in September 2025), well short of 200,000.
- C: st1 is an HDD volume for sequential throughput. It cannot deliver high IOPS or sub-millisecond latency.
- D: Instance store is very fast but temporary. Data is lost when the instance stops or fails, so it is not durable.

**Ref:** https://docs.aws.amazon.com/ebs/latest/userguide/provisioned-iops.html

---

### Q61
**Answer:** C

**Why C:** This is attribute-based access control (ABAC). With attributes for access control enabled, IAM Identity Center passes user attributes from the identity provider as session tags. One permission set whose policy allows actions only when aws:PrincipalTag/project equals aws:ResourceTag/project works for every project, including new ones, with no policy changes.

**Why not the others:**
- A: A permission set per project means a new policy and assignment every week, which the team wants to avoid.
- B: IAM groups do not apply to federated Identity Center users, and creating them in every account adds more work.
- D: SCPs limit permissions but do not grant them, and one SCP per project would reach the SCP limits quickly.

**Ref:** https://docs.aws.amazon.com/singlesignon/latest/userguide/abac.html

---

### Q62
**Answer:** D

**Why D:** This is a heterogeneous migration, so the schema and stored procedures must be converted first. DMS Schema Conversion (or AWS SCT) converts Oracle objects to PostgreSQL and flags what needs manual work. A DMS full load followed by CDC keeps Aurora in sync with the live source, so cutover only needs a short stop to let the last changes apply, well within 30 minutes.

**Why not the others:**
- A: Data Pump moves to RDS for Oracle, which keeps the Oracle license, and there is no in-place upgrade from Oracle to PostgreSQL.
- B: Shipping 6 TB with Snowball takes days, and the changes made meanwhile would be lost without CDC.
- C: A full load of 6 TB cannot finish in 30 minutes, and without schema conversion the stored procedures do not move.

**Ref:** https://docs.aws.amazon.com/dms/latest/userguide/CHAP_SchemaConversion.html

---

### Q63
**Answer:** D

**Why D:** A read replica gets asynchronous updates from the primary, usually within seconds, which the reports accept. Pointing the reporting tool at the replica endpoint moves the heavy reads off the primary with only a connection string change.

**Why not the others:**
- A: The standby in a Multi-AZ DB instance deployment cannot serve reads. (A Multi-AZ DB cluster has readable standbys, but that is a different deployment.)
- B: A bigger instance costs more and the reports still compete with trading on the same instance.
- C: Ad hoc reports touch many different rows, so cached results rarely help, and the application would need caching code.

**Ref:** https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html

---

### Q64
**Answer:** A

**Why A:** Backlog per instance is the metric AWS recommends for scaling SQS workers. At 20 messages per minute, an instance clears about 100 messages in 5 minutes, so a target of 100 messages per instance meets the pickup goal. Target tracking adds or removes instances to keep the ratio near the target as the queue grows or shrinks.

**Why not the others:**
- B: CPU does not track the backlog, because the jobs wait on I/O.
- C: Scheduled scaling ignores the actual queue size.
- D: Queue depth alone ignores how many instances are already working, and adding one instance per alarm reacts slowly to large spikes.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-using-sqs-queue.html

---

### Q65
**Answer:** A, C, E

**Why A, C and E:** A lifecycle transition after 90 days moves rarely read logs to a Glacier storage class at a fraction of the S3 Standard price. The 2 MB objects are above the 128 KB size below which lifecycle transitions are skipped by default. An expiration action at 7 years stops paying for logs past the required retention. The first copy of management events in each account and Region is free, but every additional trail that delivers them is charged. Removing the per-account trails removes the duplicate copies, and the organization trail still covers every account.

**Why not the others:**
- B: Intelligent-Tiering adds a monitoring charge per object and only reaches archive tiers if you opt in. Lifecycle rules into Glacier are cheaper for a known access pattern.
- D: Data events are charged per event and greatly increase cost. They are not required here.
- F: EBS volumes cost more per GB than Glacier, are tied to one Availability Zone, and need an instance to read them.

**Ref:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html

---

## Domain and task map

| Question | Domain | Task |
|---|---|---|
| 1 | D1 Secure | 1.1 |
| 2 | D2 Resilient | 2.2 |
| 3 | D3 High-Performing | 3.4 |
| 4 | D1 Secure | 1.3 |
| 5 | D4 Cost-Optimized | 4.4 |
| 6 | D1 Secure | 1.1 |
| 7 | D2 Resilient | 2.1 |
| 8 | D3 High-Performing | 3.5 |
| 9 | D1 Secure | 1.2 |
| 10 | D4 Cost-Optimized | 4.1 |
| 11 | D2 Resilient | 2.2 |
| 12 | D1 Secure | 1.1 |
| 13 | D3 High-Performing | 3.3 |
| 14 | D4 Cost-Optimized | 4.2 |
| 15 | D1 Secure | 1.3 |
| 16 | D2 Resilient | 2.1 |
| 17 | D3 High-Performing | 3.1 |
| 18 | D1 Secure | 1.2 |
| 19 | D2 Resilient | 2.2 |
| 20 | D4 Cost-Optimized | 4.3 |
| 21 | D1 Secure | 1.1 |
| 22 | D3 High-Performing | 3.2 |
| 23 | D2 Resilient | 2.1 |
| 24 | D1 Secure | 1.2 |
| 25 | D2 Resilient | 2.2 |
| 26 | D3 High-Performing | 3.3 |
| 27 | D1 Secure | 1.3 |
| 28 | D4 Cost-Optimized | 4.1 |
| 29 | D2 Resilient | 2.2 |
| 30 | D1 Secure | 1.1 |
| 31 | D3 High-Performing | 3.5 |
| 32 | D2 Resilient | 2.1 |
| 33 | D4 Cost-Optimized | 4.4 |
| 34 | D1 Secure | 1.2 |
| 35 | D2 Resilient | 2.2 |
| 36 | D3 High-Performing | 3.4 |
| 37 | D1 Secure | 1.3 |
| 38 | D4 Cost-Optimized | 4.2 |
| 39 | D2 Resilient | 2.1 |
| 40 | D1 Secure | 1.1 |
| 41 | D3 High-Performing | 3.1 |
| 42 | D2 Resilient | 2.2 |
| 43 | D4 Cost-Optimized | 4.3 |
| 44 | D1 Secure | 1.2 |
| 45 | D3 High-Performing | 3.2 |
| 46 | D2 Resilient | 2.1 |
| 47 | D1 Secure | 1.3 |
| 48 | D4 Cost-Optimized | 4.1 |
| 49 | D3 High-Performing | 3.3 |
| 50 | D1 Secure | 1.1 |
| 51 | D2 Resilient | 2.2 |
| 52 | D3 High-Performing | 3.5 |
| 53 | D4 Cost-Optimized | 4.4 |
| 54 | D1 Secure | 1.2 |
| 55 | D2 Resilient | 2.1 |
| 56 | D3 High-Performing | 3.4 |
| 57 | D4 Cost-Optimized | 4.2 |
| 58 | D1 Secure | 1.3 |
| 59 | D2 Resilient | 2.2 |
| 60 | D3 High-Performing | 3.1 |
| 61 | D1 Secure | 1.1 |
| 62 | D4 Cost-Optimized | 4.3 |
| 63 | D2 Resilient | 2.1 |
| 64 | D3 High-Performing | 3.2 |
| 65 | D4 Cost-Optimized | 4.1 |
