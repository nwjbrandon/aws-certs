# Exam-Guide Services Not Covered in the Slides

SAA-C03, Module 30

## Exam relevance

The official SAA-C03 exam guide lists these services as in scope, but most courses give them a line or skip them. Expect them mainly as **one correct answer among familiar distractors** or as **distractors** themselves. You rarely need deep configuration knowledge; you need to recognise the problem each one solves.

| Task | What the exam tests here |
|---|---|
| 1.1 Secure access | Sharing resources across accounts (RAM), governed self-service (Service Catalog), compliance reports (Artifact), license governance |
| 1.2 Secure workloads | Security posture and findings (Security Hub), investigations (Detective), remote user access (Client VPN) |
| 2.2 HA / fault tolerance | Workload visibility (X-Ray, Managed Grafana, Managed Prometheus), AWS Health events, scaling across services |
| 3.2 Elastic compute | AWS Auto Scaling scaling plans, Wavelength edge compute, Kinesis Video Streams, Device Farm, Serverless Application Repository, Proton |
| 4.1 / 4.2 / 4.4 Cost | Budgets, Cost and Usage Report, Compute Optimizer, License Manager, idle resources, sharing networks to cut cost |

## Core concepts

### Observability

**AWS X-Ray**: distributed tracing. Collects *traces* made of *segments* and *subsegments* as a request moves through API Gateway, Lambda, ECS/EKS, EC2, SQS, SNS, DynamoDB and HTTP calls. Produces a **service map / trace map** showing latency, errors (4xx), faults (5xx) and throttles per node, so you can find which downstream dependency is the bottleneck.
- Enable with one setting on **Lambda (active tracing)** and **API Gateway stages**; on EC2/ECS you run an agent/collector that sends segments to the X-Ray API.
- **Sampling rules** control how many requests are traced (default: first request each second plus 5% of additional requests), which keeps cost down.
- **Annotations** are indexed key-value pairs you can filter on; **metadata** is not indexed.
- Instrumentation is moving to **OpenTelemetry**: the X-Ray SDKs and X-Ray daemon entered maintenance mode on 25 Feb 2026 and reach end of support on 25 Feb 2027. New code should use the AWS Distro for OpenTelemetry (ADOT) or OpenTelemetry SDKs and the CloudWatch agent / OTel collector, which still send traces to X-Ray. The X-Ray *service* is not going away.

**Amazon Managed Service for Prometheus (AMP)**: serverless, Prometheus-compatible metrics store. You keep using Prometheus exporters and **PromQL**; data arrives by `remote_write` from a Prometheus server/ADOT collector or from an AWS-managed **agentless collector (scraper)** for EKS. Scales automatically, data is replicated across three AZs, IAM-authenticated. Typical fit: container/Kubernetes metrics at scale without running Prometheus storage yourself.

**Amazon Managed Grafana**: fully managed Grafana *workspaces* for dashboards and alerts. Data sources include CloudWatch, AMP, X-Ray, OpenSearch, Timestream, Athena, Redshift and many third-party sources. Users sign in with **IAM Identity Center** or a **SAML 2.0 IdP**. No servers to patch, scales automatically.

**AWS Health Dashboard** (combines the former Service Health Dashboard and Personal Health Dashboard):
- *Service health* view: public status of all AWS services in all Regions.
- *Your account health* view: events that affect **your** resources, such as scheduled EC2 instance retirement, scheduled maintenance, EBS volume issues, certificate expiry notices.
- AWS Health events are delivered to **Amazon EventBridge**, so you can automate responses (Lambda, SSM Automation, SNS).
- **Organizational view** aggregates Health events for all accounts in AWS Organizations (enable from the management account or a delegated admin).
- The **AWS Health API** needs a paid support plan at Business level or above.

### Cost management

**AWS Budgets**: set a target for spend or usage and get alerted.
- Budget types: **cost, usage, RI utilization, RI coverage, Savings Plans utilization, Savings Plans coverage**.
- Alerts on **actual** or **forecasted** values, to email or an SNS topic (and chat channels through Amazon Q Developer in chat applications, formerly AWS Chatbot).
- Filters: service, linked account, Region, **cost allocation tag**, cost category, and more.
- **Budget actions**: when a threshold is crossed, apply an IAM policy, apply an **SCP**, or stop specific EC2 or RDS instances, either automatically or after approval.
- Data refreshes several times a day (not real time). The first two action-enabled budgets are free; others have a small daily charge.

**AWS Cost and Usage Report (CUR)**: the **most detailed** billing data: line items per hour/day/month, with resource IDs, tags, pricing, RI and Savings Plans details. Delivered as CSV or Parquet to an **S3 bucket** you own; query with **Athena**, Redshift, or visualise in Amazon Quick (formerly QuickSight). It is now created through **AWS Data Exports**, where **CUR 2.0** (fixed schema, SQL-selectable columns) is the recommended format; legacy CUR is still supported.

**Cost allocation tags** must be **activated** in the management (payer) account before they appear in Cost Explorer, Budgets and CUR. Tags are not retroactive: costs show only from activation onwards.

**AWS Compute Optimizer**: ML-based **right-sizing** recommendations using CloudWatch metrics. Covers EC2 instances, EC2 Auto Scaling groups, EBS volumes, Lambda functions (memory size), ECS services on Fargate (CPU/memory), RDS and Aurora DB instances, and commercial software licenses. It also flags **idle resources** (EC2, ASGs, EBS, ECS on Fargate, RDS/Aurora and, since Nov 2025, unused NAT gateways).
- Opt-in, free at the default level. Default lookback: **14 days**. **Enhanced infrastructure metrics** (paid) extend the lookback to **93 days**, useful for monthly or quarterly cycles.
- **Memory** utilization is only analysed for EC2 if the **CloudWatch agent** publishes memory metrics.
- Findings: *Under-provisioned*, *Over-provisioned*, *Optimized*.

**AWS License Manager**: track and govern software licenses (Microsoft, Oracle, SAP, IBM...) by vCPU, core, socket or instance count. Create **license configurations** with **hard limits** (block new launches that would exceed the count) or soft limits (alert), attach them to AMIs, launch templates or CloudFormation. Integrates with **EC2 Dedicated Hosts host resource groups** for BYOL that is licensed per socket/core, and works across accounts with AWS Organizations. Can also discover software on running instances through Systems Manager inventory.

### Security, compliance and governance

**AWS Security Hub CSPM** (this was "Security Hub" until Dec 2025): cloud security posture management. Runs automated checks against **standards** (AWS Foundational Security Best Practices, CIS AWS Foundations Benchmark, PCI DSS, NIST SP 800-53) using **AWS Config** rules, and **aggregates findings** from GuardDuty, Inspector, Macie, IAM Access Analyzer, Firewall Manager and partner tools in a standard format. Multi-account through Organizations with a **delegated administrator**; **cross-Region aggregation** gives a single view. Automation: EventBridge rules, automation rules.

**AWS Security Hub** (new, GA Dec 2025): a unified layer that correlates signals from GuardDuty, Inspector, Macie and Security Hub CSPM into exposure findings and risk prioritisation. For the exam, "aggregate security findings and check compliance against best-practice standards across accounts" still means Security Hub.

**Amazon Detective**: **investigation** service. Automatically builds a behaviour graph from **VPC Flow Logs, CloudTrail logs, GuardDuty findings**, EKS audit logs and more, and lets analysts visualise what happened around a finding (which IPs, roles, sessions, volume of API calls over time) to find the **root cause**. Requires GuardDuty. Remember: GuardDuty *detects*, Detective *investigates*, Security Hub *aggregates and scores posture*.

**AWS Artifact**: self-service portal for **AWS compliance documents**:
- *Artifact Reports*: SOC 1/2/3, PCI DSS attestation, ISO certifications, FedRAMP packages and others, to hand to auditors.
- *Artifact Agreements*: review and accept agreements such as the **HIPAA Business Associate Addendum (BAA)** for one account or, from the management account, for the whole organization.
- Artifact does not scan your resources: it documents AWS's side of the shared responsibility model.

**AWS Resource Access Manager (RAM)**: share resources you own with other accounts, OUs or the whole organization (or, for some types, with accounts outside it). Commonly shared: **VPC subnets (VPC sharing)**, **Transit Gateways**, **Route 53 Resolver rules**, prefix lists, IPAM pools, Network Firewall policies, License Manager configurations, Aurora DB clusters (for cross-account cloning), Capacity Reservations, Dedicated Hosts, Service Catalog AppRegistry applications and others. Not shared through RAM: S3 buckets, KMS keys, IAM roles, SQS queues (those use resource-based policies).
- **VPC sharing**: the owner account owns the VPC and subnets; *participant* accounts launch their own resources (EC2, RDS, Lambda) into the shared subnets. Participants cannot modify or delete the subnets or route tables. It cuts the number of VPCs, NAT gateways, peering connections and Transit Gateway attachments.
- Sharing within an organization needs "sharing with AWS Organizations" enabled; then no invitation is required.

**AWS Service Catalog**: governed self-service. Admins create **products** (CloudFormation or Terraform templates) grouped in **portfolios**, and grant IAM principals access. **Constraints**:
- *Launch constraint*: an IAM role that Service Catalog assumes to provision the product, so end users need permission only for Service Catalog, not for the underlying resources (least privilege).
- *Template constraint*: limits parameter values (for example, allowed instance types).
- *Notification*, *StackSet* and *tag update* constraints; **TagOptions** enforce consistent tags.
- Portfolios can be **shared with other accounts or an organization**; recipients import them into local portfolios.

**AWS Proton**: managed deployment service for platform teams. Platform engineers publish versioned **environment templates** and **service templates** (infrastructure as code plus CI/CD) for containers and serverless; developers deploy self-service from approved templates; updates can be rolled out to all services. **Status:** closed to new customers since 7 Oct 2025 and reached **end of support on 7 Oct 2026**. For the exam, recognise the "platform team publishes templates, developers self-deploy containers/serverless" description.

### Networking and edge

**AWS Client VPN**: managed, OpenVPN-based (TLS) **remote-access** VPN for individual users' devices to reach VPCs and, through them, peered VPCs, Transit Gateway-connected networks, on-premises networks (via Site-to-Site VPN or Direct Connect) and the internet.
- The **endpoint** is associated with one or more **subnets (target networks)**; use subnets in two AZs for HA.
- **Authentication**: Active Directory (AWS Directory Service), **mutual certificate**, or **SAML 2.0 federation** (with MFA from the IdP). Mutual auth can be combined with AD or SAML. A **server certificate in ACM** is always required.
- **Authorization rules** control which networks (by CIDR, optionally by AD/IdP group) a user may reach; a **route table** on the endpoint must also include routes to those networks.
- A **client CIDR** range (between /12 and /22) is assigned to connecting clients and must not overlap the VPC.
- **Split tunnel**: only traffic for routes on the endpoint goes through the VPN; internet traffic leaves locally. Reduces data transfer through AWS and VPN bandwidth.
- Priced per endpoint subnet association hour plus per active connection hour.
- Compare: **Site-to-Site VPN** connects *networks* (customer gateway device to VGW/TGW), not individual laptops.

**AWS Wavelength**: AWS compute and storage (EC2, EBS, VPC subnets, some ECS/EKS) embedded in **telecom carriers' 5G networks**. Traffic from mobile devices on that carrier reaches the app without leaving the carrier network, for single-digit millisecond latency (AR/VR, game streaming, connected vehicles, live video analytics).
- Extend a VPC by creating a subnet in a **Wavelength Zone** (opt-in required).
- A **carrier gateway** connects the Wavelength subnet to the carrier network and the internet (NAT to *carrier IP* addresses); inbound internet traffic is not allowed through it, only traffic from the carrier's mobile devices.
- Compare: **Local Zones** = AWS infrastructure in metro areas for low latency to end users on any network; **Outposts** = AWS racks/servers in *your* data center.

### Analytics, data and media

**AWS Data Exchange**: find, subscribe to and use **third-party data** (financial, weather, healthcare, location...). Data set types: **files** (exported to your S3 bucket, including automatic export of new revisions), **APIs**, **Amazon Redshift datashares**, **Amazon S3 data access** (query the provider's bucket in place, no copy), and Lake Formation permissions (preview). Billing through AWS Marketplace.

**AWS Data Pipeline**: orchestrates scheduled **data movement and transformation** between S3, DynamoDB, RDS, Redshift and on-premises sources, running activities on EC2 or EMR it manages, with retries, preconditions and failure notifications. **Status:** maintenance mode; **closed to new customers since 25 July 2024**; no new features. Existing customers can keep using it. AWS recommends **AWS Glue**, **AWS Step Functions** or Amazon MWAA instead.

**Amazon Kinesis Video Streams (KVS)**: ingest, durably store, and process **video, audio and time-encoded data** from millions of devices (cameras, smartphones, drones, dashcams).
- Producer SDKs on devices; data is indexed by time and retained for a period you choose.
- **Playback** via HLS or MPEG-DASH, clip extraction, image extraction.
- Integrates with **Amazon Rekognition Video** (face/object detection on live streams) and SageMaker AI for custom ML.
- **WebRTC** support for real-time, two-way, low-latency audio/video (baby monitors, video doorbells, telemedicine).
- Do not confuse with Kinesis Data Streams (records up to 10 MiB, not video framing) or Amazon IVS (live broadcast to large audiences; out of scope).

### Developer, front-end and compute helpers

**AWS Device Farm**: application testing on **real physical Android and iOS devices** hosted by AWS, plus **desktop browser testing** (Chrome, Firefox, Edge) with Selenium. Run automated test frameworks (Appium, Espresso, XCUITest) in parallel or open a remote-access session to a real device. Collects logs, videos and performance data. Runs in us-west-2.

**AWS Serverless Application Repository (SAR)**: catalog of **serverless applications** packaged with AWS SAM templates. Publish once; apps are **private by default** and can be shared with specific accounts, with your organization, or publicly. Consumers deploy them as CloudFormation stacks, or embed them as **nested applications** (`AWS::Serverless::Application`) in their own SAM templates.

**AWS Auto Scaling (scaling plans)**: one console/API to configure scaling for **multiple scalable resources** of an application together: EC2 Auto Scaling groups, **ECS services, Spot Fleets, DynamoDB tables and global secondary indexes, Aurora replicas**. Discovers resources from a CloudFormation stack, tags or ASGs, and creates **target-tracking** policies using a scaling strategy (optimise for availability, balance, or cost, or custom). Scaling plans also offered predictive scaling for ASGs; AWS now recommends configuring **predictive scaling policies directly on the Auto Scaling group** instead. Underneath, it uses **EC2 Auto Scaling** and **Application Auto Scaling**.

## Decision tables

### "If the scenario says X, pick Y"

| Scenario says | Pick |
|---|---|
| Find which microservice adds latency; end-to-end request tracing; service map | AWS X-Ray |
| Managed Prometheus-compatible metrics, PromQL, EKS metrics at scale | Amazon Managed Service for Prometheus |
| Managed dashboards across CloudWatch, Prometheus, X-Ray and third-party sources with SSO | Amazon Managed Grafana |
| Get notified/automate when AWS schedules maintenance on *my* instances | AWS Health (Your account health) + EventBridge |
| Alert when spend or forecast passes a threshold; per team/tag budgets | AWS Budgets |
| Automatically restrict launches when a budget is exceeded | Budget action (IAM policy or SCP) |
| Alert when Savings Plans/RI utilization drops | Budgets: SP/RI utilization budget |
| Most granular line-item cost data, hourly, with resource IDs, into S3 for Athena/BI | Cost and Usage Report (CUR 2.0 via Data Exports) |
| Unusual spend detection without setting thresholds | Cost Anomaly Detection (Module 28) |
| Right-size EC2/ASG/EBS/Lambda/Fargate/RDS from utilization | Compute Optimizer |
| Find idle resources and unused NAT gateways | Compute Optimizer idle recommendations (also Trusted Advisor checks) |
| Enforce a maximum number of licensed cores/instances; BYOL on Dedicated Hosts | License Manager |
| Share subnets/TGW/Resolver rules with other accounts | AWS RAM |
| Aggregate findings, check CIS/FSBP compliance across accounts | Security Hub (CSPM) |
| Investigate root cause of a GuardDuty finding, visualise behaviour | Amazon Detective |
| Auditor wants SOC 2 / PCI report; accept HIPAA BAA | AWS Artifact |
| Remote employees' laptops need access to VPC/on-prem | AWS Client VPN |
| Ultra-low latency to 5G mobile devices | AWS Wavelength |
| Low latency to metro-area users on regular networks | Local Zones |
| Approved, pre-configured products for self-service with least privilege | AWS Service Catalog |
| Platform team versioned environment/service templates for containers/serverless | AWS Proton (end of support Oct 2026) |
| Subscribe to third-party datasets | AWS Data Exchange |
| Scheduled data movement between data stores (legacy) | AWS Data Pipeline (closed to new customers; use Glue/Step Functions) |
| Ingest and analyse camera video; WebRTC two-way video | Kinesis Video Streams |
| Test mobile apps on real devices | AWS Device Farm |
| Share/deploy reusable serverless apps (SAM) | Serverless Application Repository |
| Scale ASG + DynamoDB + Aurora replicas + ECS of one app together | AWS Auto Scaling scaling plan |

### Security services trio

| | GuardDuty | Detective | Security Hub (CSPM) |
|---|---|---|---|
| Job | Detect threats | Investigate root cause | Aggregate findings, check posture vs standards |
| Inputs | CloudTrail, VPC Flow Logs, DNS logs, more | Same logs + GuardDuty findings, as a graph | Findings from many services; AWS Config for checks |
| Output | Findings | Visual investigations | Security score, prioritised findings |

### Cost tools

| Need | Cost Explorer | Budgets | CUR | Compute Optimizer | Cost Anomaly Detection |
|---|---|---|---|---|---|
| Visualise trends, forecast | Yes | Forecast alerts | No (raw data) | No | No |
| Alert on threshold | No | **Yes** | No | No | ML-based, no threshold |
| Line-item, resource-level, export to S3 | Limited | No | **Yes** | No | No |
| Right-sizing | Basic EC2 | No | No | **Yes, broad** | No |

### Remote access options

| | Client VPN | Site-to-Site VPN | Direct Connect |
|---|---|---|---|
| Connects | Individual users' devices | Networks | Networks (private line) |
| Client side | OpenVPN-based client | Customer gateway device | Router at DX location |
| Auth | AD, mutual cert, SAML | IPsec PSK or certificates | BGP, MACsec optional |

## Architecture patterns

**Central networking account with VPC sharing**

```
Networking account (owner)
  VPC 10.0.0.0/16 ── NAT GWs, TGW, endpoints
   ├─ subnet app-a  ──RAM share──> App account A (launches EC2/RDS here)
   └─ subnet app-b  ──RAM share──> App account B
```
One set of NAT gateways and interface endpoints, no peering between app accounts, billing for resources stays with each participant.

**Observability for EKS without running servers**

```
EKS pods ──metrics──> AMP managed collector ──> Amazon Managed Service for Prometheus
         ──traces───> ADOT collector ─────────> AWS X-Ray
                                     Amazon Managed Grafana (IAM Identity Center SSO) reads both
```

**Cost guardrail**

```
AWS Budgets (forecast > 100%) ──> SNS email
        └── budget action (approval) ──> attach SCP denying ec2:RunInstances to sandbox OU
Data Exports CUR 2.0 ──> S3 ──> Athena / Amazon Quick for chargeback by cost allocation tag
```

**Health-driven automation**

```
AWS Health event (EC2 scheduled retirement) ──> EventBridge rule ──> SSM Automation stop/start
                                                                 └─> SNS to on-call
```

**Remote workforce access**

```
Laptop (VPN client, SAML SSO + MFA) ──TLS──> Client VPN endpoint (subnets in 2 AZs)
   ── VPC ── Transit Gateway ── Site-to-Site VPN ── on-premises
   split tunnel ON: internet traffic stays local
```

## Recent changes

Exam lag: items are written months before use, so no answer key in this module depends on a change from mid-2026 onwards (such as Proton's October 2026 end of support or the Data Exchange Lake Formation preview). Changes in that window are listed here for awareness only.

- **AWS Proton**: closed to new customers on 7 Oct 2025; **end of support 7 Oct 2026** (console and resources no longer accessible; deployed CloudFormation stacks keep running). The exam guide still lists it, so know what it does.
- **AWS Data Pipeline**: closed to new customers since 25 July 2024, in maintenance mode (no new features or Regions). Console access was removed in 2023; existing customers use the CLI/API. Alternatives: AWS Glue, Step Functions, Amazon MWAA.
- **AWS Security Hub**: the original service was renamed **AWS Security Hub CSPM**, and a new **AWS Security Hub** with correlation and risk prioritisation became GA on 2 Dec 2025. The new one uses OCSF instead of ASFF for findings.
- **AWS X-Ray**: X-Ray SDKs and daemon entered maintenance mode on 25 Feb 2026 and reach end of support on 25 Feb 2027; instrument with OpenTelemetry/ADOT. The X-Ray service continues to accept traces.
- **Cost and Usage Report**: now managed through **AWS Data Exports**; **CUR 2.0** is the recommended format (fixed schema, SQL column selection). Legacy CUR is still available.
- **Compute Optimizer**: idle resource recommendations (Nov 2024), RDS/Aurora recommendations, and **unused NAT gateway** recommendations (Nov 2025).
- **AWS Health Dashboard** replaced the separate Service Health Dashboard and Personal Health Dashboard.
- **AWS Chatbot** is now **Amazon Q Developer in chat applications** (used for Budgets and Health notifications to Slack/Teams).
- **AWS Auto Scaling scaling plans**: AWS recommends predictive scaling policies directly on Auto Scaling groups rather than scaling plans that are used only for predictive scaling.
- **AWS Data Exchange**: added Amazon S3 data access and Lake Formation (preview) data set types alongside files, APIs and Redshift.
- **Amazon QuickSight** is now **Amazon Quick**.

## Exam traps

- **Detective vs GuardDuty**: "investigate", "root cause", "visualise" = Detective. "Detect malicious activity" = GuardDuty.
- **Security Hub vs Config**: Security Hub uses Config rules underneath, but "single pane of findings plus CIS/FSBP score across accounts" is Security Hub.
- **Artifact vs Audit Manager vs Config**: Artifact gives *AWS's* compliance reports; it does not assess *your* resources.
- **Budgets vs Cost Explorer vs Cost Anomaly Detection**: thresholds and alerts = Budgets; analysis and forecast graphs = Cost Explorer; ML anomaly alerts without thresholds = Cost Anomaly Detection.
- **CUR vs Cost Explorer**: "most granular", "line items", "query with Athena", "load into a data warehouse" = CUR.
- **Compute Optimizer and memory**: no memory-based recommendation for EC2 unless the CloudWatch agent sends memory metrics.
- **Compute Optimizer vs Trusted Advisor**: both flag low-utilisation EC2; only Compute Optimizer gives ML right-sizing across instance families, Lambda memory and Fargate sizes.
- **Client VPN vs Site-to-Site VPN**: individual users = Client VPN. Remember both an **authorization rule** and a **route** are needed to reach a network.
- **Wavelength vs Local Zones vs Outposts**: 5G carrier network = Wavelength; city-level latency on normal networks = Local Zones; your own data center or data residency = Outposts.
- **RAM vs resource policies**: S3 buckets, KMS keys and SQS queues are shared with resource-based policies, not RAM. VPC subnets and Transit Gateways are shared with RAM.
- **VPC sharing vs VPC peering**: sharing puts multiple accounts' resources in the same VPC (no peering, no extra NAT gateways); participants cannot change the network.
- **Service Catalog vs Proton vs CloudFormation StackSets**: governed self-service catalog of approved products = Service Catalog; platform templates for microservice deployments = Proton; deploying the same stack to many accounts/Regions = StackSets.
- **Kinesis Video Streams vs Kinesis Data Streams**: video/audio from cameras = KVS.
- **AWS Auto Scaling vs EC2 Auto Scaling**: multiple resource types of one application in a single plan = AWS Auto Scaling; just EC2 fleets = EC2 Auto Scaling.
- **Data Pipeline in new designs**: if the question says a new account or "currently available", pick Glue/Step Functions; if it describes Data Pipeline's capabilities as the exam guide does, recognise them.

## Key takeaways

- X-Ray = distributed tracing and service map; enable active tracing on Lambda and tracing on API Gateway stages; new instrumentation uses OpenTelemetry.
- AMP = managed Prometheus storage and PromQL; Managed Grafana = managed dashboards with SSO.
- AWS Health "Your account health" + EventBridge = automate responses to AWS events affecting you; organizational view for all accounts.
- Budgets: cost, usage, RI/SP utilization and coverage; actual or forecasted alerts; budget actions can apply IAM policies/SCPs or stop EC2/RDS.
- CUR (CUR 2.0 via Data Exports) = most granular billing data in S3; analyse with Athena.
- Activate cost allocation tags in the payer account before they appear in reports.
- Compute Optimizer = ML right-sizing for EC2, ASG, EBS, Lambda, Fargate, RDS; 14-day default, 93 days with enhanced metrics; memory needs the CloudWatch agent.
- License Manager = license counts with hard limits, BYOL, Dedicated Host resource groups.
- RAM = share subnets, Transit Gateways, Resolver rules and more across accounts; VPC sharing reduces VPC/NAT/peering sprawl.
- Security Hub (CSPM) = aggregate findings and run CIS/FSBP/PCI checks; delegated admin and cross-Region aggregation.
- Detective = investigate GuardDuty findings with graphs.
- Artifact = AWS compliance reports and agreements (HIPAA BAA).
- Client VPN = managed OpenVPN for users; AD, mutual cert or SAML; authorization rules + routes; split tunnel.
- Wavelength = AWS compute inside 5G carrier networks; carrier gateway.
- Service Catalog = approved products, launch constraints for least privilege, share portfolios.
- Proton = platform templates (end of support Oct 2026); Data Pipeline = scheduled data movement (closed to new customers 2024).
- Data Exchange = subscribe to third-party data (files to S3, APIs, Redshift, S3 in place).
- Kinesis Video Streams = camera video ingest, Rekognition Video, HLS playback, WebRTC.
- Device Farm = test on real mobile devices and desktop browsers; SAR = share and deploy SAM serverless apps.
- AWS Auto Scaling scaling plans = scale ASGs, ECS, Spot Fleet, DynamoDB and Aurora replicas together.

## Further reading

- X-Ray: https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html
- X-Ray SDK/daemon support timeline: https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-daemon-timeline.html
- Managed Service for Prometheus: https://docs.aws.amazon.com/prometheus/latest/userguide/what-is-Amazon-Managed-Service-Prometheus.html
- Managed Grafana: https://docs.aws.amazon.com/grafana/latest/userguide/what-is-Amazon-Managed-Service-Grafana.html
- AWS Health: https://docs.aws.amazon.com/health/latest/ug/what-is-aws-health.html
- AWS Budgets: https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html
- Data Exports and CUR 2.0: https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html
- Compute Optimizer: https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html
- License Manager: https://docs.aws.amazon.com/license-manager/latest/userguide/license-manager.html
- AWS RAM shareable resources: https://docs.aws.amazon.com/ram/latest/userguide/shareable.html
- Security Hub: https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html
- Detective: https://docs.aws.amazon.com/detective/latest/userguide/what-is-detective.html
- Artifact: https://docs.aws.amazon.com/artifact/latest/ug/what-is-aws-artifact.html
- Client VPN: https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/what-is.html
- Wavelength: https://docs.aws.amazon.com/wavelength/latest/developerguide/what-is-wavelength.html
- Service Catalog: https://docs.aws.amazon.com/servicecatalog/latest/adminguide/introduction.html
- Proton end of support: https://docs.aws.amazon.com/proton/latest/userguide/proton-end-of-support.html
- Data Exchange: https://docs.aws.amazon.com/data-exchange/latest/userguide/what-is.html
- Data Pipeline: https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/what-is-datapipeline.html
- Kinesis Video Streams: https://docs.aws.amazon.com/kinesisvideostreams/latest/dg/what-is-kinesis-video.html
- Device Farm: https://docs.aws.amazon.com/devicefarm/latest/developerguide/welcome.html
- Serverless Application Repository: https://docs.aws.amazon.com/serverlessrepo/latest/devguide/what-is-serverlessrepo.html
- AWS Auto Scaling scaling plans: https://docs.aws.amazon.com/autoscaling/plans/userguide/what-is-a-scaling-plan.html
