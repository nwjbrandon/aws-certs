# Questions: Getting Started: AWS Global Infrastructure

SAA-C03 · Module 01 · 25 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 2.2 · **Difficulty:** easy

A retailer runs its order website on Amazon EC2 instances in one AWS Region. The business requires the site to keep serving customers if a single data center loses power. The company wants the simplest and most cost-effective design that meets this requirement. What should a solutions architect recommend?

- A. Move the application to a larger EC2 instance type with more memory in the same Availability Zone.
- B. Run EC2 instances in at least two Availability Zones in the Region behind a load balancer.
- C. Serve the website from AWS edge locations by placing EC2 instances in them.
- D. Run a full copy of the application in a second AWS Region with active-active DNS routing.

---

### Q2
**Task:** 1.1 · **Difficulty:** easy

A German hospital group is building a patient portal on AWS. Regulations require that patient records are stored and processed only in Germany. Most portal users are clinicians who work in the UK and Germany. Which Region choice meets the requirement?

- A. Europe (London), because it is closest to the UK clinicians.
- B. The EU Region with the lowest EC2 On-Demand price.
- C. Europe (Frankfurt), with no replication of patient data to other Regions.
- D. Europe (London) as the origin, with an Amazon CloudFront distribution serving German users.

---

### Q3
**Task:** 2.2 · **Difficulty:** medium

A startup with no regulatory constraints is choosing an AWS Region for a new latency-sensitive API used mainly by customers in Brazil. Which factors should the startup evaluate when choosing the Region? (Choose two.)

- A. Network proximity of the Region to the customers.
- B. The number of IAM users the Region can hold.
- C. Whether every AWS service the design needs is offered in that Region.
- D. Whether the Region's Availability Zone names start with the letter "a".
- E. Whether the Region hosts the AWS Organizations management account.

---

### Q4
**Task:** 1.1 · **Difficulty:** easy

A company runs a custom application on Amazon EC2 Linux instances. Under the AWS shared responsibility model, which task belongs to the company?

- A. Replacing failed disks in the physical host servers.
- B. Patching the hypervisor that runs the instances.
- C. Controlling physical access to the data center.
- D. Applying security patches to the guest operating system.

---

### Q5
**Task:** 1.1 · **Difficulty:** medium

A company migrates its MySQL database to Amazon RDS. The security team wants to know which control remains the company's job. Which of the following is the company responsible for?

- A. Configuring the security groups and database user permissions that control who can connect.
- B. Patching the operating system of the host that runs the database instance.
- C. Replacing failed storage hardware used by the database volumes.
- D. Maintaining the physical network links between Availability Zones.

---

### Q6
**Task:** 2.2 · **Difficulty:** medium

A news site hosted on EC2 in us-east-1 has readers in Europe, Asia and Australia who complain about slow page loads for images and videos. The company wants to improve global load times with the least operational overhead. What should the solutions architect do?

- A. Copy the full application stack into every AWS Region and keep the copies in sync.
- B. Launch EC2 instances in AWS edge locations near each group of readers.
- C. Put an Amazon CloudFront distribution in front of the existing origin.
- D. Move the application to a larger instance size to reduce response time.

---

### Q7
**Task:** 2.2 · **Difficulty:** medium

A visual effects studio in Los Angeles needs single-digit millisecond latency between artist workstations and its rendering instances. The nearest AWS Region is several hundred miles away. The studio does not want to buy or manage hardware in its own facility. Which AWS infrastructure option should it use?

- A. AWS Outposts racks in the studio's office.
- B. AWS Wavelength Zones in a 5G carrier network.
- C. An Amazon CloudFront distribution with the nearest Region as origin.
- D. An AWS Local Zone in the Los Angeles metro area.

---

### Q8
**Task:** 2.2 · **Difficulty:** easy

A company builds an augmented reality app for smartphones on 5G networks. Processing must happen with the lowest possible latency to the mobile devices. Which AWS offering is designed for this?

- A. AWS Wavelength
- B. AWS Outposts
- C. AWS Global Accelerator
- D. Amazon CloudFront

---

### Q9
**Task:** 1.1 · **Difficulty:** medium

A manufacturer must keep production data inside its own factory because of a contract with a defence customer. The IT team still wants to use the same AWS APIs, tools and services for EC2 and EBS that it uses in the cloud. Which solution meets these requirements?

- A. An AWS Local Zone in the nearest metro area.
- B. AWS Outposts installed in the factory.
- C. An AWS Region in the same country with data encryption enabled.
- D. AWS Wavelength through the factory's mobile provider.

---

### Q10
**Task:** 2.2 · **Difficulty:** medium

Two AWS accounts in the same company run tightly coupled services that must sit in the same physical Availability Zone to keep latency low. Account A runs in `us-east-1a`. A new engineer launches account B's resources in `us-east-1a` too, but latency is higher than expected. What should the team use to make sure both accounts use the same physical zone?

- A. The same Availability Zone name in both accounts, after a short wait for names to synchronise.
- B. The Availability Zone ID (for example `use1-az2`) for placement in each account.
- C. A support case asking AWS to rename the zones in account B.
- D. An edge location in us-east-1 shared by both accounts.

---

### Q11
**Task:** 1.1 · **Difficulty:** easy

Which of the following AWS services are global rather than Regional in scope? (Choose two.)

- A. Amazon EBS
- B. AWS Identity and Access Management (IAM)
- C. Amazon VPC
- D. Amazon Route 53
- E. Amazon RDS

---

### Q12
**Task:** 2.2 · **Difficulty:** easy

An administrator with full EC2 permissions opens the EC2 console and cannot see the five instances a colleague launched yesterday. The colleague confirms the instances are running. What is the MOST likely reason?

- A. The console is set to a different Region than the one where the instances were launched.
- B. EC2 instances are hidden from other users for 24 hours after launch.
- C. The instances were launched in an edge location, which the console does not list.
- D. The administrator's IAM user was created in another Region.

---

### Q13
**Task:** 2.2 · **Difficulty:** hard

A financial services company runs a trading platform in one AWS Region across three Availability Zones. A new requirement says the platform must recover within one hour if the entire Region becomes unavailable, with data loss of no more than a few minutes. Which design meets the new requirement?

- A. Add a fourth Availability Zone to the existing deployment.
- B. Increase the number of EC2 instances in each existing Availability Zone.
- C. Cache the platform's pages in Amazon CloudFront edge locations.
- D. Replicate data continuously to a second Region and use DNS failover to a standby stack there.

---

### Q14
**Task:** 4.2 · **Difficulty:** medium

A research lab runs nightly batch simulations that are not latency sensitive and have no data residency requirements. The lab wants to reduce compute cost without changing instance types. What should the solutions architect evaluate FIRST?

- A. Moving the jobs to the Region closest to the lab's office.
- B. Spreading the jobs across as many Availability Zones as possible.
- C. Running the jobs in a Region where the same instance type has a lower price.
- D. Running the jobs in an AWS Local Zone.

---

### Q15
**Task:** 4.2 · **Difficulty:** medium

A tightly coupled analytics cluster of EC2 instances exchanges terabytes of data between nodes every day. The cluster is rebuilt from source data if it fails, so it does not need high availability. The company wants to minimise data transfer charges. How should the nodes be deployed?

- A. In a single Availability Zone, communicating over private IP addresses.
- B. Across three Availability Zones, communicating over private IP addresses.
- C. In a single Availability Zone, communicating over public IP addresses.
- D. Across two Regions connected by inter-Region VPC peering.

---

### Q16
**Task:** 2.2 · **Difficulty:** easy

Which statement correctly describes an AWS Availability Zone?

- A. A cache site in a large city that stores copies of content for Amazon CloudFront.
- B. A geographic area that contains several isolated Regions.
- C. One or more discrete data centers with redundant power, networking and connectivity within a Region.
- D. A rack of AWS hardware installed in a customer's data center.

---

### Q17
**Task:** 2.2 · **Difficulty:** medium

A developer tries to deploy resources into an AWS Region that launched recently. The Region does not appear as usable for the account even though the developer has administrator access. What must be done?

- A. Open a support case to request a service quota increase for EC2.
- B. Create new IAM users inside the new Region.
- C. Move the account into a new AWS Organizations organizational unit.
- D. Enable (opt in to) the Region in the account settings.

---

### Q18
**Task:** 1.1 · **Difficulty:** medium

A company stores customer documents in Amazon S3. Under the shared responsibility model, which tasks are the company's responsibility? (Choose two.)

- A. Maintaining the durability of the storage hardware that holds the objects.
- B. Patching the software that runs the S3 service.
- C. Choosing and configuring encryption for the objects.
- D. Managing physical access logs for the data centers.
- E. Writing bucket policies and IAM permissions that control who can read the documents.

---

### Q19
**Task:** 2.2 · **Difficulty:** medium

A multiplayer game uses UDP traffic to game servers in one AWS Region. Players around the world see unstable latency over the public internet. The company wants traffic to enter the AWS network at the nearest edge location using static IP addresses. Which service should be used?

- A. Amazon CloudFront
- B. AWS Global Accelerator
- C. AWS Local Zones
- D. Amazon Route 53 latency-based routing alone

---

### Q20
**Task:** 2.2 · **Difficulty:** hard

A government agency must keep all citizen data inside its country, which has only one AWS Region. The agency wants the highest availability it can get while meeting the residency rule. What should the solutions architect recommend?

- A. Deploy the application across multiple Availability Zones in the in-country Region.
- B. Replicate the database to a Region in a neighbouring country for disaster recovery.
- C. Use one Availability Zone with the largest available instance sizes.
- D. Cache citizen records in CloudFront edge locations worldwide for resilience.

---

### Q21
**Task:** 1.1 · **Difficulty:** easy

An auditor asks who is responsible for the physical security of the facilities that host a company's Amazon EC2 instances. What is the correct answer?

- A. The customer, because it owns the EC2 instances.
- B. The customer and AWS equally, under shared controls.
- C. The customer's internet service provider.
- D. AWS, as part of security of the cloud.

---

### Q22
**Task:** 1.1 · **Difficulty:** medium

A team runs its API on AWS Lambda. Which of the following are the team's responsibility under the shared responsibility model? (Choose two.)

- A. Security of the function code and its third-party libraries.
- B. Patching the operating system of the servers that run the functions.
- C. Scaling the fleet of servers that run the functions.
- D. The permissions granted to the function's execution role.
- E. Maintaining the virtualization layer.

---

### Q23
**Task:** 2.2 · **Difficulty:** medium

A company in South Africa wants to use a managed AWS service that is not yet available in the Africa (Cape Town) Region. The company has no data residency requirement but wants the best latency it can get for its local users. What should the solutions architect recommend?

- A. Deploy the service in the Cape Town Region using the AWS CLI, which bypasses console availability.
- B. Run the service on AWS Outposts in the company's office.
- C. Use the nearest Region where the service is available and keep the rest of the design close to it.
- D. Use edge locations in South Africa to host the service.

---

### Q24
**Task:** 2.2 · **Difficulty:** hard

A company is designing a web application that must remain available if any one Availability Zone fails. Which design choices support this requirement? (Choose three.)

- A. Launch all EC2 instances in one Availability Zone and use larger instance sizes.
- B. Place an Elastic Load Balancer in front of instances spread across multiple Availability Zones.
- C. Configure an Auto Scaling group that spans subnets in multiple Availability Zones.
- D. Store the only copy of session data on the local disk of one instance.
- E. Use a single-AZ database with nightly snapshots.
- F. Use a database deployment with a synchronous standby in another Availability Zone.

---

### Q25
**Task:** 1.1 · **Difficulty:** medium

A company created its IAM users and roles while the console was set to us-east-1. It now deploys a workload in ap-southeast-2. The same users need to manage the new resources. What must the administrator do?

- A. Recreate the IAM users in ap-southeast-2.
- B. Nothing Region-specific; IAM identities are global and permissions are controlled by policy.
- C. Enable IAM replication from us-east-1 to ap-southeast-2.
- D. Create a VPC peering connection so IAM can reach the new Region.

---
