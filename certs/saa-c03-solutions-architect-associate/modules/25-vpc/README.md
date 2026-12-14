# SAA-C03 · Module 25: Amazon VPC and Hybrid Networking

Cert: [SAA-C03](../../README.md) · Previous: Security & Encryption: KMS, SSM Parameter Store, Secrets Manager, ACM, CloudHSM, WAF, Shield, GuardDuty, Inspector, Macie · Next: Disaster Recovery & Migrations

**Services:** Amazon VPC, NAT gateway, Network ACLs, VPC peering, VPC endpoints, AWS PrivateLink, VPC Flow Logs, AWS Site-to-Site VPN, AWS Direct Connect, AWS Transit Gateway, AWS Network Firewall

## Exam guide task statements this module serves

- 1.2 Design secure workloads and applications  (1. Design Secure Architectures (30%))
- 3.4 Determine high-performing and/or scalable network architectures  (3. Design High-Performing Architectures (24%))
- 4.4 Design cost-optimized network architectures  (4. Design Cost-Optimized Architectures (20%))

## Topic checklist

- VPC Components Diagram
- Understanding CIDR – IPv4
- Understanding CIDR – Subnet Mask
- Understanding CIDR – Little Exercise
- Public vs. Private IP (IPv4)
- Default VPC Walkthrough
- VPC in AWS – IPv4
- State of Hands-on
- Adding Subnets
- VPC – Subnet (IPv4)
- Internet Gateway (IGW)
- Adding Internet Gateway
- Editing Route Tables
- Bastion Hosts
- NAT Instance (outdated, but still at the exam)
- NAT Instance
- NAT Instance – Comments
- NAT Gateway
- NAT Gateway with High Availability
- NAT Gateway vs. NAT Instance
- Regional NAT Gateway (RNAT)
- Security Groups & NACLs
- Network Access Control List (NACL)
- NACLs
- Default NACL
- Ephemeral Ports
- NACL with Ephemeral Ports
- Create NACL rules for each
- Security Group vs. NACLs
- VPC Peering
- VPC Peering – Good to know
- VPC Endpoints
- VPC Endpoints (AWS PrivateLink)
- Types of Endpoints
- Gateway or Interface Endpoint for S3?
- Lambda in VPC accessing DynamoDB
- VPC Flow Logs
- VPC Flow Logs Syntax
- VPC Flow Logs – Troubleshoot SG & NACL issues
- VPC Flow Logs – Architectures
- VPC Flow Logs – CloudWatch Permissions
- AWS Site-to-Site VPN
- Site-to-Site VPN Connections
- AWS VPN CloudHub
- Direct Connect (DX)
- Direct Connect Diagram
- Direct Connect Gateway
- Direct Connect – Connection Types
- Direct Connect – Encryption
- Direct Connect - Resiliency
- Site-to-Site VPN connection as a backup
- Network topologies can become complicated
- Transit Gateway
- Transit Gateway: Site-to-Site VPN ECMP
- Transit Gateway: throughput with ECMP
- Transit Gateway – Share Direct Connect
- VPC – Traffic Mirroring
- What is IPv6?
- IPv6 in VPC
- IPv4 Troubleshooting
- Egress-only Internet Gateway
- IPv6 Routing
- VPC Section Summary (1/3)
- VPC Section Summary (2/3)
- VPC Section Summary (3/3)
- Networking Costs in AWS per GB - Simplified
- Minimizing egress traffic network cost
- S3 Data Transfer Pricing – Analysis for USA
- Pricing:
- Network Protection on AWS
- AWS Network Firewall
- Network Firewall – Fine Grained Controls

## Study files

| File | What it holds |
|------|---------------|
| [content.md](content.md) | Exam-focused notes: concepts, limits, decision tables |
| [questions.md](questions.md) | Scenario practice questions (80+), no answers |
| [answers.md](answers.md) | Answers with why-right / why-wrong explanations |

## My progress

- [ ] Read content
- [ ] Answered questions without looking
- [ ] Reviewed answers and re-did misses
- [ ] Scored 80%+ on a re-run (`python3 scripts/quiz.py --module 25`)
