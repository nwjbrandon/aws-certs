# Answers: Exam-Guide Services Not Covered in the Slides

SAA-C03 · Module 30 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** AWS X-Ray traces individual requests across services and builds a trace map that shows the latency, errors and faults of each downstream call. That is exactly what is needed to find which dependency slows down checkout when each service looks healthy on its own.

**Why not the others:**
- A: CloudTrail records AWS API calls for auditing, not the latency of application requests between microservices.
- C: Logs Insights queries logs one service at a time; without a trace ID propagated across services it cannot show the request path and per-hop latency.
- D: VPC Flow Logs capture IP traffic metadata (accept/reject, bytes), not application-level timing; Lambda calls would not even appear.

**Ref:** https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html

---

### Q2
**Answer:** B, E

**Why B and E:** API Gateway can send trace data to X-Ray when tracing is enabled on the stage, and Lambda active tracing records the function invocation and the downstream AWS SDK calls to DynamoDB. Both are console or configuration switches, so the effort is minimal and the traces join into one end-to-end view.

**Why not the others:**
- A: Flow Logs show network packets metadata, not request traces, and Lambda-to-DynamoDB calls are not linked to a request.
- C: DynamoDB data events in CloudTrail are audit records of API calls; they do not connect the API request to the function and give no latency breakdown.
- D: Streaming logs to Firehose moves log data somewhere else; it does not produce traces.

**Ref:** https://docs.aws.amazon.com/xray/latest/devguide/xray-services-apigateway.html

---

### Q3
**Answer:** A

**Why A:** OpenTelemetry is the open, vendor-neutral instrumentation standard, and ADOT is AWS's supported distribution of it. Traces go through an OpenTelemetry-compatible collector to X-Ray and can later be exported to other backends without re-instrumenting. This answer holds regardless of timing; it is reinforced by AWS moving the X-Ray SDKs and daemon to maintenance mode on 25 February 2026 (end of support 25 February 2027).

**Why not the others:**
- B: The X-Ray SDK and daemon use an AWS-specific format, so sending the same traces to a third-party tool would need re-instrumentation; they are also now in maintenance mode.
- C: Network Load Balancers do not generate X-Ray traces; X-Ray integration exists for API Gateway and Application Load Balancer request IDs, not NLB tracing.
- D: Metric filters on logs do not create distributed traces or a service map.

**Ref:** https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-migration.html

---

### Q4
**Answer:** C

**Why C:** Compute Optimizer analyses CloudWatch utilization metrics with machine learning and recommends instance types and sizes (over-provisioned, under-provisioned, optimized) for each instance. You only need to opt in.

**Why not the others:**
- A: Budgets alerts on spend; it does not analyse utilization or suggest instance types.
- B: CUR provides detailed billing line items but no sizing recommendations; you would have to build analysis yourself.
- D: License Manager tracks software licenses, not instance sizing.

**Ref:** https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html

---

### Q5
**Answer:** B

**Why B:** EC2 does not report memory utilization to CloudWatch by default because it is an in-guest metric. When the CloudWatch agent publishes memory metrics, Compute Optimizer includes them in its EC2 recommendations.

**Why not the others:**
- A: Detailed monitoring increases the frequency of hypervisor metrics to one minute; it still does not include memory.
- C: AWS Config records configuration changes, not performance metrics.
- D: Enhanced networking improves network throughput and has nothing to do with memory metrics.

**Ref:** https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html

---

### Q6
**Answer:** D

**Why D:** Compute Optimizer produces memory-size recommendations for Lambda functions based on their invocation and duration history, and flags both over-provisioned and under-provisioned functions across all 400 functions without custom tooling.

**Why not the others:**
- A: Provisioned concurrency removes cold starts and adds cost; it does not fix wrong memory sizes or time-outs caused by too little memory and CPU.
- B: Trusted Advisor has Lambda checks for things like high error rates and excessive timeouts, but it does not recommend memory sizes for every function.
- C: Manually reviewing 400 dashboards is high effort and not data-driven sizing.

**Ref:** https://docs.aws.amazon.com/compute-optimizer/latest/ug/view-lambda-recommendations.html

---

### Q7
**Answer:** C

**Why C:** By default Compute Optimizer looks at 14 days of metrics, which can miss a monthly peak. Enhanced infrastructure metrics is a paid feature that extends the lookback period up to 93 days for EC2 and Auto Scaling groups, so month-end cycles are included.

**Why not the others:**
- A: CloudWatch already keeps metrics for 15 months; the limit is Compute Optimizer's analysis window, not metric retention.
- B: A usage budget alerts on instance hours but gives no sizing recommendation.
- D: More frequent data points do not extend the window that Compute Optimizer analyses.

**Ref:** https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html

---

### Q8
**Answer:** A

**Why A:** Trusted Advisor has long included cost optimization checks for idle load balancers and unassociated Elastic IP addresses. With Business Support or higher, all cost optimization checks are available, and the organizational view covers every account. No custom code is needed.

**Why not the others:**
- B: CUR and Athena can find this data, but only with the custom queries the company wants to avoid.
- C: Flow logs plus Detective are for security investigation, not finding idle billable resources, and they need a lot of setup.
- D: Compute Optimizer rightsizing recommendations cover instance sizing, not load balancers or Elastic IP addresses. Its idle resource recommendations (from November 2024, with NAT gateways added in November 2025) cover other resource types.

**Ref:** https://docs.aws.amazon.com/awssupport/latest/user/cost-optimization-checks.html

---

### Q9
**Answer:** B

**Why B:** AWS Budgets can alert on forecasted spend, which warns before the threshold is actually reached. Creating a cost budget with a forecasted alert takes a few clicks.

**Why not the others:**
- A: The EstimatedCharges billing metric reflects actual charges so far, not a forecast, so the alert fires only after spend passes USD 5,000.
- C: Cost Anomaly Detection finds unusual spend patterns with ML; it is not a fixed monthly threshold with a forecast.
- D: Querying CUR daily is custom work and still requires building a forecast yourself.

**Ref:** https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html

---

### Q10
**Answer:** D

**Why D:** Budget actions can apply an IAM policy or an SCP (or stop specific EC2/RDS instances) when a threshold is exceeded, automatically or after approval. An SCP that denies ec2:RunInstances blocks new launches but leaves running instances alone, with no code to maintain.

**Why not the others:**
- A: A custom Lambda poller is more overhead, and terminating instances violates the requirement to leave running workloads alone.
- B: Compute Optimizer recommends sizes; it does not act on budgets or stop launches.
- C: Weekly reports do not prevent anything.

**Ref:** https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-controls.html

---

### Q11
**Answer:** A

**Why A:** A Savings Plans utilization budget tracks what percentage of the purchased commitment is being used and alerts when it drops below the threshold, which shows wasted commitment.

**Why not the others:**
- B: Coverage measures how much of eligible usage is covered by Savings Plans. Low coverage means you could buy more, not that the existing commitment is wasted.
- C: Anomaly Detection looks for unusual spend spikes, not under-use of a commitment.
- D: Lambda concurrency says nothing about Savings Plans usage.

**Ref:** https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-create.html

---

### Q12
**Answer:** C

**Why C:** Budgets can filter on cost allocation tags, so one cost budget per team with an alert at 80% of actual cost matches a fixed allowance.

**Why not the others:**
- A: Anomaly Detection alerts on unusual spend learned by ML, not on reaching a fixed allowance.
- B: Compute Optimizer gives sizing recommendations, not spend tracking.
- D: Storage Lens reports storage usage and activity metrics for S3 only and does not alert on cost allowances that include compute.

**Ref:** https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-create-filters.html

---

### Q13
**Answer:** B

**Why B:** The Cost and Usage Report is the most detailed billing dataset, with hourly line items and optional resource IDs. CUR 2.0 is created in AWS Data Exports, delivered to S3, and can be queried with SQL in Athena.

**Why not the others:**
- A: Cost Explorer resource-level data covers only the last 14 days and a subset of services, and manual CSV downloads are not a SQL dataset.
- C: Budgets reports summarise budget status; they do not contain line items.
- D: Invoices are monthly summaries without per-resource line items.

**Ref:** https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html

---

### Q14
**Answer:** A, C

**Why A and C:** CUR (now created as a CUR 2.0 export) is the most granular billing data and is delivered automatically to S3 and refreshed during the month. Athena queries the files in place, and most BI tools connect to Athena, so reports refresh without manual downloads.

**Why not the others:**
- B: Cost Explorer reports are aggregated and emailed reports are not the most detailed data or a BI feed.
- D: Trusted Advisor gives optimization checks, not billing data.
- E: Budgets reports show budget status, not line items.

**Ref:** https://docs.aws.amazon.com/cur/latest/userguide/cur-query-athena.html

---

### Q15
**Answer:** D

**Why D:** User-defined tags appear in billing tools only after they are activated as cost allocation tags in the management (payer) account. Data then appears from activation onwards (it can take up to 24 hours).

**Why not the others:**
- A: Billing tools do not depend on AWS Config.
- B: Hyphens are allowed in tag keys.
- C: Cost Explorer supports both AWS-generated and user-defined cost allocation tags once activated.

**Ref:** https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/activating-tags.html

---

### Q16
**Answer:** C

**Why C:** VPC sharing uses AWS RAM to share subnets with other accounts in the organization. Participants launch their own resources into the shared subnets, while the owner account keeps sole control of the VPC, subnets and route tables.

**Why not the others:**
- A: Peering connects separate VPCs; it does not let other accounts launch resources into the central VPC's subnets.
- B: Resources launched through an assumed role belong to the networking account, so the application teams would not own them in their accounts.
- D: Service Catalog could deploy a new VPC per team, which is the opposite of using the central VPC.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-sharing.html

---

### Q17
**Answer:** A

**Why A:** Transit gateways are shared across accounts with AWS RAM. After the share is accepted (automatic within an organization when sharing with Organizations is enabled), each account can create VPC attachments to it.

**Why not the others:**
- B: Transit gateways do not support resource-based policies for cross-account access.
- C: Peering attachments connect two transit gateways, usually across Regions; they are not how VPCs in other accounts attach.
- D: Endpoint services (PrivateLink) expose an NLB- or GWLB-fronted service, not a transit gateway.

**Ref:** https://docs.aws.amazon.com/vpc/latest/tgw/tgw-transit-gateways.html

---

### Q18
**Answer:** B

**Why B:** Route 53 Resolver rules can be shared through AWS RAM. The consuming accounts associate the shared rules with their VPCs, and queries are forwarded through the central outbound endpoint, so rules are managed once.

**Why not the others:**
- A: Duplicating endpoints and rules in 50 accounts multiplies cost and management.
- C: A public hosted zone publishes records on the internet and does not forward to on-premises DNS.
- D: Peering does not carry Resolver forwarding rules to other VPCs, and 50 peering connections are hard to manage.

**Ref:** https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-rules-managing.html

---

### Q19
**Answer:** D

**Why D:** VPC sharing keeps separate accounts (each pays for its own resources and has its own IAM) but puts them in one VPC, so the 40 NAT gateways and 100 interface endpoints shrink to one set, and transit gateway attachment and processing charges largely disappear.

**Why not the others:**
- A: Peering removes transit gateway charges but each VPC still needs its own NAT gateways and endpoints, and a 20-VPC mesh is complex.
- B: NAT instances may be cheaper per hour but add management, are a single point of failure, and the endpoint costs remain.
- C: Merging accounts breaks the billing and IAM boundary requirement.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/vpc-sharing.html

---

### Q20
**Answer:** B

**Why B:** Security Hub (now also called Security Hub CSPM for its posture features) aggregates findings from GuardDuty, Inspector, Macie and other services and runs automated checks against standards such as the CIS AWS Foundations Benchmark.

**Why not the others:**
- A: Detective helps investigate findings; it does not aggregate them from all services or check compliance standards.
- C: Artifact provides AWS's own compliance reports, not checks of your accounts.
- D: Trusted Advisor runs best-practice checks but does not aggregate GuardDuty, Inspector and Macie findings or evaluate the CIS benchmark.

**Ref:** https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html

---

### Q21
**Answer:** C

**Why C:** Security Hub integrates with AWS Organizations: a delegated administrator account manages all member accounts, can auto-enable Security Hub in new accounts, and cross-Region aggregation brings findings and control results from linked Regions into one home Region.

**Why not the others:**
- A: AWS recommends not using the management account for security tooling, and enabling it there alone gives no view of member accounts or other Regions.
- B: Manual daily exports are high effort, delayed and do not enroll new accounts.
- D: Detective is for investigating findings, not for a consolidated posture view of control results.

**Ref:** https://docs.aws.amazon.com/securityhub/latest/userguide/finding-aggregation.html

---

### Q22
**Answer:** A

**Why A:** Detective automatically builds a behavior graph from CloudTrail, VPC Flow Logs and GuardDuty findings, so an analyst can pivot from the finding to the role and IP address, see related resources and compare activity with baselines, without writing queries.

**Why not the others:**
- B: Security Hub aggregates and prioritises findings but does not provide the entity-level investigation graphs.
- C: Inspector scans for software vulnerabilities and network exposure, not for API activity of a role.
- D: Config records resource configuration history, not API calls from IP addresses.

**Ref:** https://docs.aws.amazon.com/detective/latest/userguide/what-is-detective.html

---

### Q23
**Answer:** B, E

**Why B and E:** GuardDuty is the managed threat detection service that finds activity such as crypto mining and credential exfiltration. Detective takes GuardDuty findings and log data and provides visual investigation of the root cause. Both are fully managed.

**Why not the others:**
- A: Artifact provides compliance reports and agreements; it detects nothing.
- C: Trusted Advisor checks configuration best practices, not active threats.
- D: Macie discovers sensitive data in S3; it is not a general threat detection or investigation tool.

**Ref:** https://docs.aws.amazon.com/detective/latest/userguide/detective-source-data-about.html

---

### Q24
**Answer:** D

**Why D:** AWS Artifact Reports gives on-demand access to AWS's third-party audit reports, including SOC 1, SOC 2 and SOC 3, PCI and ISO reports, which can be given to auditors.

**Why not the others:**
- A: Security Hub checks your own resources against standards; it does not provide AWS's audit reports.
- B: Audit Manager collects evidence about your own use of AWS for your audits; AWS's SOC reports come from Artifact.
- C: Trusted Advisor gives best-practice recommendations for your account.

**Ref:** https://docs.aws.amazon.com/artifact/latest/ug/what-is-aws-artifact.html

---

### Q25
**Answer:** C

**Why C:** AWS Artifact Agreements lets the management account accept an organization agreement such as the BAA, which then applies to all current and future member accounts in the organization.

**Why not the others:**
- A: BAAs are accepted self-service in Artifact; a support case per account is unnecessary effort.
- B: Security Hub standards check configurations; they do not create a legal agreement.
- D: Tags do not establish a BAA.

**Ref:** https://docs.aws.amazon.com/artifact/latest/ug/managing-agreements.html

---

### Q26
**Answer:** A

**Why A:** AWS Client VPN is a managed, elastic remote-access VPN service. Employees run an OpenVPN-based client on their laptops and connect to a Client VPN endpoint that gives access to the VPC; AWS manages the servers.

**Why not the others:**
- B: Site-to-Site VPN connects a whole network through a customer gateway device, not individual laptops.
- C: Direct Connect is a dedicated network connection from a data center or colocation facility, not for individual remote users.
- D: Exposing internal applications to the internet through an NLB does not provide private, authenticated VPN access.

**Ref:** https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/what-is.html

---

### Q27
**Answer:** D

**Why D:** Client VPN supports SAML 2.0 federated authentication: you create an IAM SAML identity provider and associate it with the endpoint, MFA is enforced by the IdP, and authorization rules can reference IdP group names to grant access to specific networks.

**Why not the others:**
- A: Mutual certificate authentication identifies devices by certificates; it does not reuse the IdP identities or enforce the IdP's MFA, and it has no group-based rules.
- B: Active Directory authentication would use AD credentials rather than the existing SAML IdP.
- C: Client VPN does not authenticate IAM users.

**Ref:** https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/federated-authentication.html

---

### Q28
**Answer:** C

**Why C:** With split-tunnel, only traffic to routes on the Client VPN endpoint route table goes through the tunnel; internet traffic goes directly from the user's local connection. This cuts the VPN data and NAT gateway processing charges.

**Why not the others:**
- A: More subnet associations increase availability and hourly cost; they do not reduce traffic.
- B: A NAT instance adds management and a single point of failure, and all traffic would still flow through AWS.
- D: The client CIDR size affects how many clients can connect, not which traffic uses the tunnel.

**Ref:** https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/split-tunnel-vpn.html

---

### Q29
**Answer:** A

**Why A:** For Client VPN to reach a network, two things are required: a route in the endpoint route table for the destination CIDR (targeting an associated subnet, from where VPC routing sends it to the transit gateway) and an authorization rule that allows users to access that CIDR. Users only reach VPC A today, so both entries for 10.50.0.0/16 are missing.

**Why not the others:**
- B: The client CIDR is the range assigned to VPN clients and must not overlap networks they need to reach.
- C: Split-tunnel controls which traffic uses the VPN; it does not add access to new networks.
- D: VPC peering cannot be created to an on-premises network.

**Ref:** https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/scenario-onprem.html

---

### Q30
**Answer:** D

**Why D:** Wavelength Zones embed AWS compute and storage inside telecom carriers' 5G networks, so traffic from mobile devices reaches the application without leaving the carrier network, giving single-digit millisecond latency.

**Why not the others:**
- A: Outposts run AWS infrastructure in the customer's own data center, not in the carrier's mobile network.
- B: CloudFront edge locations cache and run lightweight edge functions; they do not host game servers.
- C: Global Accelerator improves the path to a Region over the AWS backbone, but traffic still travels to the Region.

**Ref:** https://docs.aws.amazon.com/wavelength/latest/developerguide/what-is-wavelength.html

---

### Q31
**Answer:** C

**Why C:** Local Zones place AWS compute, storage and selected services in large metropolitan areas so that end users on ordinary networks get single-digit millisecond latency, without the customer hosting hardware. This is the documented pattern for media rendering workstations.

**Why not the others:**
- A: Wavelength gives low latency only to devices on the partner carrier's 5G network, not wired office connections through a regular ISP.
- B: Outposts would require hosting AWS hardware on site, which the studio does not want.
- D: Global Accelerator optimises the route but cannot overcome 1,200 km of distance to achieve single-digit milliseconds.

**Ref:** https://docs.aws.amazon.com/local-zones/latest/ug/what-is-aws-local-zones.html

---

### Q32
**Answer:** A

**Why A:** A carrier gateway connects Wavelength Zone subnets to the carrier network. It performs NAT from instance private IP addresses to carrier IP addresses for traffic to mobile devices and the internet.

**Why not the others:**
- B: Internet gateways serve Region and Local Zone subnets; Wavelength subnets use a carrier gateway.
- C: NAT gateways provide outbound-only access for private subnets and do not connect to the carrier network.
- D: A virtual private gateway terminates Site-to-Site VPN or Direct Connect, not carrier traffic.

**Ref:** https://docs.aws.amazon.com/vpc/latest/userguide/Carrier_Gateway.html

---

### Q33
**Answer:** D

**Why D:** Amazon Managed Service for Prometheus is a serverless, Prometheus-compatible metrics store that scales automatically and supports PromQL. Existing Prometheus servers or the AWS managed collector send metrics with remote write, so the team keeps exporters and queries and stops managing storage and HA.

**Why not the others:**
- A: Rewriting every query for Logs Insights loses PromQL and is significant effort.
- B: Bigger instances still leave the team managing scaling, storage and HA.
- C: A custom Lambda pipeline into Timestream adds code and loses Prometheus compatibility.

**Ref:** https://docs.aws.amazon.com/prometheus/latest/userguide/what-is-Amazon-Managed-Service-Prometheus.html

---

### Q34
**Answer:** C

**Why C:** Amazon Managed Grafana provides managed Grafana workspaces with built-in data sources for CloudWatch, Amazon Managed Service for Prometheus and X-Ray, supports IAM Identity Center or SAML sign-in, and AWS handles patching and scaling.

**Why not the others:**
- A: Self-managed Grafana on EC2 requires patching and scaling, which the team wants to avoid.
- B: Public sharing links do not use IAM Identity Center, and CloudWatch dashboards do not natively combine Prometheus metrics stored in AMP.
- D: Amazon Quick is a BI service for business analytics, not an operational dashboard for metrics and traces.

**Ref:** https://docs.aws.amazon.com/grafana/latest/userguide/what-is-Amazon-Managed-Service-Grafana.html

---

### Q35
**Answer:** A, D

**Why A and D:** Amazon Managed Service for Prometheus stores and queries Prometheus metrics with PromQL, and Amazon Managed Grafana provides managed Grafana dashboards. Together they keep the open-source tooling without monitoring servers to run.

**Why not the others:**
- B: OpenSearch Service is a search and log analytics engine with OpenSearch Dashboards, not a Prometheus or Grafana replacement.
- C: X-Ray is for distributed tracing, not metrics storage or dashboards.
- E: Synthetics runs canary scripts against endpoints; it does not store Prometheus metrics.

**Ref:** https://docs.aws.amazon.com/grafana/latest/userguide/prometheus-data-source.html

---

### Q36
**Answer:** D

**Why D:** License Manager license configurations count licenses by vCPU, core, socket or instance. With a hard limit, launches that would exceed 96 vCPUs are blocked. Associating the configuration with the AMI applies it to every instance launched from it.

**Why not the others:**
- A: A budget alerts after usage happens; it cannot block a launch based on a license count.
- B: An SCP on instance types cannot count total vCPUs across instances; many small instances would still exceed the license.
- C: A weekly report detects the problem after the fact and does not block launches.

**Ref:** https://docs.aws.amazon.com/license-manager/latest/userguide/license-configurations.html

---

### Q37
**Answer:** A

**Why A:** License Manager host resource groups let EC2 automatically allocate Dedicated Hosts, place instances on them, and release hosts when empty, while the attached license configuration tracks core/socket usage for BYOL.

**Why not the others:**
- B: Dedicated Instances run on single-tenant hardware but do not give visibility of physical cores and sockets needed for per-core BYOL, and budgets do not track licenses.
- C: License-included RIs mean paying AWS for new licenses instead of bringing existing ones.
- D: Manual allocation and spreadsheets are the most manual option.

**Ref:** https://docs.aws.amazon.com/license-manager/latest/userguide/host-resource-groups.html

---

### Q38
**Answer:** C

**Why C:** AWS Service Catalog lets administrators publish approved products (CloudFormation or Terraform templates) in portfolios that users launch self-service, enforcing standards and governance.

**Why not the others:**
- A: RAM shares existing resources across accounts; it is not a catalog of deployable architectures.
- B: Artifact provides compliance reports and agreements.
- D: The Serverless Application Repository shares serverless SAM applications, without the portfolio governance, constraints and access control that a central IT catalog needs.

**Ref:** https://docs.aws.amazon.com/servicecatalog/latest/adminguide/introduction.html

---

### Q39
**Answer:** D

**Why D:** A launch constraint assigns an IAM role that Service Catalog assumes when provisioning the product. Developers only need permission to use Service Catalog, so they do not need direct rights to create RDS, security groups or KMS grants, which keeps least privilege.

**Why not the others:**
- A: TagOptions enforce tags; they do not affect who provisions resources.
- B: Template constraints limit parameter values; developers would still need underlying permissions without a launch role.
- C: Granting rds:* gives developers the very permissions the company wants to avoid.

**Ref:** https://docs.aws.amazon.com/servicecatalog/latest/adminguide/constraints-launch.html

---

### Q40
**Answer:** A

**Why A:** Service Catalog can share a portfolio with an organization, OU or account through AWS Organizations. Accounts added to the organization or OU later get access automatically, and the central account keeps ownership, so product updates propagate.

**Why not the others:**
- B: Copying templates creates 80 separately maintained portfolios.
- C: Portfolios are not shared as VPC resources through RAM.
- D: The Serverless Application Repository is not a governed product catalog.

**Ref:** https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_sharing.html

---

### Q41
**Answer:** B

**Why B:** AWS Proton lets platform teams define versioned environment and service templates (IaC plus CI/CD pipelines) for container and serverless deployments; developers deploy self-service, and template updates can be rolled out to all services. Note that Proton has been closed to new customers since October 2025 (AWS announced end of support for 7 October 2026), but the exam guide still lists it, so recognise the description.

**Why not the others:**
- A: The Serverless Application Repository shares SAM applications; it has no environment/service template model or fleet-wide template updates.
- C: Data Pipeline orchestrates data movement, not application deployments.
- D: License Manager tracks software licenses.

**Ref:** https://docs.aws.amazon.com/proton/latest/userguide/Welcome.html

---

### Q42
**Answer:** C

**Why C:** Service Catalog provides a governed self-service catalog of any approved infrastructure: products are versioned CloudFormation (or Terraform) templates, portfolios can be shared across accounts, and launch constraints let users provision without permissions on the underlying resources.

**Why not the others:**
- A: Proton service templates target deploying containerized and serverless microservices, not a general catalog of approved databases, buckets and VPCs with launch constraints. Proton has also been closed to new customers since 7 October 2025.
- B: Data Pipeline is for data workflows and is also closed to new customers.
- D: AdministratorAccess violates least privilege and S3 template sharing gives no governance or versioned catalog.

**Ref:** https://docs.aws.amazon.com/servicecatalog/latest/adminguide/introduction.html

---

### Q43
**Answer:** B

**Why B:** AWS Data Exchange is the catalog for finding and subscribing to third-party data products, billed through AWS Marketplace. File-based data sets can be exported to S3, including automatic export of new revisions.

**Why not the others:**
- A: AppFlow moves data between SaaS applications you already use (such as Salesforce) and AWS; it is not a marketplace of third-party datasets.
- C: DataSync transfers data between storage systems you control.
- D: The Glue Data Catalog stores metadata about your own datasets.

**Ref:** https://docs.aws.amazon.com/data-exchange/latest/userguide/what-is.html

---

### Q44
**Answer:** D

**Why D:** With AWS Data Exchange for Amazon S3, subscribers get direct access to the provider's S3 objects and query them in place, for example with Athena. There is no copy to store, and data is always the provider's current version.

**Why not the others:**
- A: Exporting file revisions creates and stores a copy of 400 TB, which costs more and can lag behind updates.
- B: Hourly DataSync copies double the storage and add transfer charges.
- C: Shipping Snowball devices monthly is slow, manual and stale.

**Ref:** https://docs.aws.amazon.com/data-exchange/latest/userguide/data-sets.html

---

### Q45
**Answer:** B

**Why B:** AWS Data Pipeline defines data-driven workflows that move and transform data between DynamoDB, RDS, Redshift, S3 and on-premises sources on a schedule, launching EC2 or EMR resources and handling preconditions and retries. It is in maintenance mode and closed to new customers since July 2024, but the exam guide still lists it.

**Why not the others:**
- A: Step Functions orchestrates workflows of AWS service calls with state machines; it does not provide Data Pipeline's built-in data nodes, preconditions and managed EC2/EMR resources.
- C: DataSync transfers files and objects between storage systems; it is not a scheduled transformation workflow on EMR.
- D: Firehose delivers streaming data to destinations; it is not schedule-based.

**Ref:** https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/what-is-datapipeline.html

---

### Q46
**Answer:** C

**Why C:** AWS Glue is serverless ETL: a Glue job can read from RDS through a JDBC connection, write Parquet to S3, and run on a scheduled trigger. You pay only for the minutes the job runs.

**Why not the others:**
- A: Data Pipeline has been closed to new customers since 25 July 2024, so a new account cannot use it; AWS recommends Glue instead.
- B: A long-running EMR cluster costs money 24 hours a day for a 20-minute job and needs management.
- D: An always-on EC2 instance is not serverless and wastes cost and operations effort.

**Ref:** https://docs.aws.amazon.com/glue/latest/dg/how-it-works.html

---

### Q47
**Answer:** B

**Why B:** Kinesis Video Streams ingests and durably stores live video from millions of devices and supports playback. Amazon Rekognition Video integrates with Kinesis Video Streams to detect and recognise faces in live streams.

**Why not the others:**
- A: Kinesis Data Streams is for data records, not video framing and playback, and Comprehend analyses text.
- C: Firehose delivers data records to destinations, and Textract extracts text from documents.
- D: SQS is a message queue and Polly converts text to speech.

**Ref:** https://docs.aws.amazon.com/kinesisvideostreams/latest/dg/what-is-kinesis-video.html

---

### Q48
**Answer:** D

**Why D:** Kinesis Video Streams with WebRTC provides managed signaling channels and managed STUN/TURN endpoints for real-time, two-way, peer-to-peer audio and video with low latency, which is the telehealth use case.

**Why not the others:**
- A: Kinesis Data Streams handles data records, not real-time two-way media sessions.
- B: CloudFront delivers content to viewers; it does not provide WebRTC signaling and NAT traversal for peer-to-peer calls.
- C: SNS push sends notifications, not live media.

**Ref:** https://docs.aws.amazon.com/kinesisvideostreams-webrtc-dg/latest/devguide/what-is-kvswebrtc.html

---

### Q49
**Answer:** A

**Why A:** Kinesis Video Streams stores video for a configurable retention period, a Rekognition Video stream processor analyses live streams for faces, and HLS playback sessions let browsers play live or recent footage. All are managed integrations with almost no custom code.

**Why not the others:**
- B: Sending frames as data records and calling image APIs from Lambda requires substantial custom code and loses native video playback.
- C: Batch uploads every 10 minutes are not live analysis and require more orchestration.
- D: Self-managed EC2 workers and an open-source model mean the most custom code and operations.

**Ref:** https://docs.aws.amazon.com/rekognition/latest/dg/streaming-video.html

---

### Q50
**Answer:** B

**Why B:** AWS Device Farm runs automated tests and remote interactive sessions on real Android and iOS phones and tablets hosted by AWS, so the team needs no device lab.

**Why not the others:**
- A: WorkSpaces provides virtual desktops, not real mobile devices.
- C: Amplify Hosting builds and hosts web front ends; it does not test on physical devices.
- D: Mac instances can run simulators for iOS only; they are not real phones and tablets and do not cover Android devices.

**Ref:** https://docs.aws.amazon.com/devicefarm/latest/developerguide/welcome.html

---

### Q51
**Answer:** C

**Why C:** Device Farm desktop browser testing runs existing Selenium tests in parallel against managed Chrome, Firefox and Edge browsers and captures logs, screenshots and video, without a grid to manage.

**Why not the others:**
- A: A self-managed Selenium Grid on ECS is exactly the infrastructure the team wants to avoid.
- B: Synthetics canaries monitor endpoints with scripted checks; converting a large Selenium suite into canaries is not the intended use and does not cover Firefox and Edge.
- D: Batch with Spot could parallelise the runs but the team would build and maintain browser images and test infrastructure.

**Ref:** https://docs.aws.amazon.com/devicefarm/latest/testgrid/what-is-testgrid.html

---

### Q52
**Answer:** D

**Why D:** Applications published in the Serverless Application Repository are private by default and can be shared with specific AWS account IDs. Partners can then find and deploy the app in their own accounts.

**Why not the others:**
- A: Public publishing makes the application visible to everyone.
- B: A public bucket exposes the code to the internet.
- C: StackSets deploy from the company's account into the partner accounts, which requires cross-account deployment permissions and is not partner self-service discovery.

**Ref:** https://docs.aws.amazon.com/serverlessrepo/latest/devguide/serverless-app-publishing-applications.html

---

### Q53
**Answer:** B

**Why B:** SAM supports nested applications: an AWS::Serverless::Application resource pointing to a Serverless Application Repository application deploys it as a nested stack within the team's own application.

**Why not the others:**
- A: Copying code creates a fork that no longer receives updates from the publishing team.
- C: Lambda functions are not shared through AWS RAM.
- D: Proton deploys services from its own platform templates; it is not a way to consume SAR applications as part of a SAM stack.

**Ref:** https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-template-nested-applications.html

---

### Q54
**Answer:** A

**Why A:** AWS Health publishes account-specific events, including EC2 scheduled retirement, to EventBridge. A rule can start an SSM Automation runbook to stop and start the instance (moving it to healthy hardware) and notify through SNS, with no polling.

**Why not the others:**
- B: Polling every instance is custom code and does not clearly expose scheduled events in an easy way.
- C: The recover action responds to a failed system status check after the fact; it does not act on scheduled retirement notices.
- D: A weekly report is not automated remediation.

**Ref:** https://docs.aws.amazon.com/health/latest/ug/cloudwatch-events-health.html

---

### Q55
**Answer:** B

**Why B:** AWS Health organizational view aggregates Health events from all accounts in the organization, viewable from the management account or a delegated administrator.

**Why not the others:**
- A: CloudTrail records API calls; AWS Health events are not CloudTrail events.
- C: The public service health view shows general Region-wide status, not events tied to the company's accounts and resources.
- D: Config aggregators collect configuration and compliance data, not Health events.

**Ref:** https://docs.aws.amazon.com/health/latest/ug/aggregate-events.html

---

### Q56
**Answer:** D

**Why D:** The "Your account health" view shows events that affect the account's own resources, including open issues and scheduled maintenance for specific RDS instances.

**Why not the others:**
- A: The service health view shows the general status of AWS services, not whether the company's resources are affected.
- B: Trusted Advisor gives best-practice checks, not service event notifications.
- C: CloudTrail event history shows API calls in the account.

**Ref:** https://docs.aws.amazon.com/health/latest/ug/aws-health-dashboard-status.html

---

### Q57
**Answer:** C

**Why C:** AWS Auto Scaling scaling plans configure scaling for multiple scalable resources of an application (Auto Scaling groups, ECS services, Spot Fleets, DynamoDB tables and indexes, Aurora replicas) from one place, with a strategy such as balancing availability and cost.

**Why not the others:**
- A: EC2 Auto Scaling scales only EC2 instances in Auto Scaling groups.
- B: Compute Optimizer recommends sizes but does not configure scaling.
- D: Anomaly detection creates alarm bands; it does not configure scaling for multiple services.

**Ref:** https://docs.aws.amazon.com/autoscaling/plans/userguide/what-is-a-scaling-plan.html

---

### Q58
**Answer:** A, C

**Why A and C:** Scaling plans support Aurora DB cluster replicas (adding and removing replicas) and DynamoDB tables and global secondary indexes (provisioned read and write capacity), as well as Auto Scaling groups, ECS services and Spot Fleets.

**Why not the others:**
- B: Changing an RDS DB instance class is vertical scaling that scaling plans do not perform.
- D: EBS volume size is not a scalable target in scaling plans.
- E: Lambda memory is a function configuration, not a scaling plan target.

**Ref:** https://docs.aws.amazon.com/autoscaling/plans/userguide/what-is-a-scaling-plan.html

---

### Q59
**Answer:** B

**Why B:** Predictive scaling uses machine learning on historical load to forecast daily and weekly patterns and launches capacity ahead of the forecast, adjusting as the pattern drifts. Combined with target tracking, it handles unexpected changes too. AWS recommends configuring predictive scaling directly on the Auto Scaling group.

**Why not the others:**
- A: Step scaling still reacts after load arrives, and the 8-minute launch time means users still wait.
- C: Scheduled actions work but need manual updates as the pattern shifts, which is ongoing effort.
- D: The grace period delays health checks; it does not add capacity earlier.

**Ref:** https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-predictive-scaling.html

---

### Q60
**Answer:** A, B, C

**Why A, B and C:** The tag must be activated as a cost allocation tag in the management account to appear in billing data. CUR 2.0 gives line-item detail with tag columns that finance can query in Athena. Budgets filtered on the tag alert each business unit when its spend passes its allowance.

**Why not the others:**
- D: Compute Optimizer gives right-sizing recommendations, not chargeback data or spend alerts.
- E: Health organizational view reports AWS service events.
- F: Detective investigates security findings.

**Ref:** https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html

---

### Q61
**Answer:** A, C

**Why A and C:** The launch constraint gives Service Catalog an IAM role to provision the product, so developers need no EC2 permissions. A template constraint limits the allowed values of the instance type parameter to the two approved types.

**Why not the others:**
- B: Granting ec2:* breaks the requirement that developers have no direct launch permissions.
- D: A Proton environment template is a separate service's construct, not a Service Catalog feature, and it does not restrict instance types for a Service Catalog product.
- E: Sharing an AMI does not restrict instance types or remove the need for launch permissions.

**Ref:** https://docs.aws.amazon.com/servicecatalog/latest/adminguide/constraints.html

---

### Q62
**Answer:** A

**Why A:** X-Ray sampling rules control what percentage of requests is traced, with a reservoir and fixed rate per rule. A low default rate keeps a representative sample at lower cost, and a matching rule for the critical path traces more of those requests.

**Why not the others:**
- B: CloudTrail does not trace application requests, so latency analysis is lost.
- C: Annotations add indexed data to traces; they do not reduce the number of traces recorded.
- D: Lambda memory does not change trace size or count.

**Ref:** https://docs.aws.amazon.com/xray/latest/devguide/xray-console-sampling.html

---

### Q63
**Answer:** A, C

**Why A and C:** Every Client VPN endpoint needs a server certificate in ACM, whatever the authentication type. The endpoint passes traffic to a VPC only after it is associated with at least one subnet (target network); associating subnets in two AZs adds availability.

**Why not the others:**
- B: Customer gateways are for Site-to-Site VPN, not individual users.
- D: A virtual private gateway is for Site-to-Site VPN or Direct Connect, not Client VPN.
- E: Direct Connect is not required; users connect over the internet.

**Ref:** https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-getting-started.html

---

### Q64
**Answer:** B, E

**Why B and E:** VPC subnets (VPC sharing) and License Manager license configurations are among the resource types that AWS RAM can share.

**Why not the others:**
- A: S3 buckets are shared with bucket policies or access points, not RAM.
- C: KMS keys are shared through key policies and grants.
- D: IAM roles are used cross-account through trust policies and role assumption.

**Ref:** https://docs.aws.amazon.com/ram/latest/userguide/shareable.html

---
