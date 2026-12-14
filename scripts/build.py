"""Build the study tree from the exam guide and the course slides.

usage: python3 scripts/build.py

Reads  _sources/exam-guide/saa-c03.json  (official exam guide, committed)
       _sources/slides/slides-v50.txt    (pdftotext of the course slides, gitignored; optional)
Writes certs/<cert>/README.md, cert.json, modules/NN-*/{README.md,module.json} and
       placeholder content.md / questions.md / answers.md (never overwrites existing ones),
       certs.json at the root.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = json.load(open(os.path.join(ROOT, "_sources/exam-guide/saa-c03.json"), encoding="utf-8"))
SLIDES_TXT = os.path.join(ROOT, "_sources/slides/slides-v50.txt")
CERT_DIR = os.path.join(ROOT, "certs", "saa-c03-solutions-architect-associate")
TODO = "<!-- STATUS: TODO -->"

# (slug, title, slide pages [start, end] or None, exam tasks, services, question target)
MODULES = [
    ("getting-started-global-infrastructure", "Getting Started: AWS Global Infrastructure", [14, 23], ["1.1", "2.2", "4.2"],
     ["AWS Regions", "Availability Zones", "Edge locations", "Shared responsibility model"], 20),
    ("iam", "AWS Identity and Access Management (IAM)", [24, 40], ["1.1"],
     ["IAM", "AWS STS", "AWS CLI"], 40),
    ("ec2-basics", "Amazon EC2: Basics", [41, 77], ["3.2", "4.2", "1.2"],
     ["Amazon EC2", "Security groups", "Savings Plans", "Spot Instances", "Reserved Instances"], 50),
    ("ec2-associate", "Amazon EC2: Associate (IPs, Placement Groups, ENI, Hibernate)", [78, 93], ["3.2", "3.4", "4.2"],
     ["Amazon EC2", "Elastic IP", "Placement groups", "ENI", "EC2 Hibernate"], 30),
    ("ec2-instance-storage", "EC2 Instance Storage: EBS, AMI, Instance Store, EFS", [94, 118], ["3.1", "4.1", "1.3"],
     ["Amazon EBS", "AMI", "EC2 instance store", "Amazon EFS"], 50),
    ("high-availability-scalability", "High Availability & Scalability: ELB and Auto Scaling", [119, 160], ["2.1", "2.2", "3.2", "3.4", "4.2"],
     ["Elastic Load Balancing", "Amazon EC2 Auto Scaling", "AWS Certificate Manager"], 60),
    ("rds-aurora-elasticache", "Amazon RDS, Aurora & ElastiCache", [161, 193], ["3.3", "2.2", "4.3", "1.3"],
     ["Amazon RDS", "Amazon Aurora", "Amazon Aurora Serverless", "Amazon RDS Proxy", "Amazon ElastiCache"], 60),
    ("route-53", "Amazon Route 53", [194, 227], ["2.2", "3.4", "4.4"],
     ["Amazon Route 53"], 45),
    ("classic-solutions-architecture", "Classic Solutions Architecture and Elastic Beanstalk", [228, 267], ["2.1", "2.2", "3.2"],
     ["AWS Elastic Beanstalk", "Elastic Load Balancing", "Amazon EC2 Auto Scaling", "Amazon ElastiCache", "Amazon EFS"], 30),
    ("s3-fundamentals", "Amazon S3: Fundamentals and Storage Classes", [268, 293], ["3.1", "4.1", "1.3", "2.2"],
     ["Amazon S3", "Amazon S3 Glacier", "S3 Express One Zone"], 50),
    ("s3-advanced", "Amazon S3: Advanced (Lifecycle, Events, Performance, Batch, Storage Lens)", [294, 313], ["4.1", "3.1", "2.1"],
     ["Amazon S3", "S3 Storage Lens", "S3 Batch Operations"], 40),
    ("s3-security", "Amazon S3: Security (Encryption, CORS, Object Lock, Access Points)", [314, 339], ["1.3", "1.1", "1.2"],
     ["Amazon S3", "AWS KMS", "S3 Object Lock", "S3 Access Points", "S3 Object Lambda"], 50),
    ("cloudfront-global-accelerator", "Amazon CloudFront & AWS Global Accelerator", [340, 354], ["3.4", "4.4", "1.2", "2.1"],
     ["Amazon CloudFront", "AWS Global Accelerator"], 35),
    ("storage-extras", "Storage Extras: Snow Family, FSx, Storage Gateway, Transfer Family, DataSync", [355, 379], ["3.1", "3.5", "4.1"],
     ["AWS Snow Family", "Amazon FSx (all types)", "AWS Storage Gateway", "AWS Transfer Family", "AWS DataSync"], 50),
    ("integration-messaging", "Integration & Messaging: SQS, SNS, Kinesis, Amazon MQ", [380, 418], ["2.1", "3.2", "3.5"],
     ["Amazon SQS", "Amazon SNS", "Amazon Kinesis", "Amazon Data Firehose", "Amazon MQ"], 60),
    ("containers", "Containers on AWS: ECS, Fargate, ECR, EKS", [419, 445], ["2.1", "3.2", "4.2"],
     ["Amazon ECS", "AWS Fargate", "Amazon ECR", "Amazon EKS", "Amazon ECS Anywhere", "Amazon EKS Anywhere", "Amazon EKS Distro"], 40),
    ("serverless-overview", "Serverless: Lambda, DynamoDB, API Gateway, Step Functions, Cognito", [446, 498], ["2.1", "3.2", "3.3", "1.2", "4.2"],
     ["AWS Lambda", "Amazon DynamoDB", "DynamoDB Accelerator (DAX)", "Amazon API Gateway", "AWS Step Functions", "Amazon Cognito", "CloudFront Functions", "Lambda@Edge"], 70),
    ("serverless-architectures", "Serverless Architectures", [499, 520], ["2.1", "3.4", "1.2"],
     ["AWS Lambda", "Amazon API Gateway", "Amazon DynamoDB", "Amazon CloudFront", "Amazon Cognito", "Amazon SES"], 30),
    ("databases", "Choosing the Right Database", [521, 534], ["3.3", "4.3"],
     ["Amazon RDS", "Amazon Aurora", "Amazon DynamoDB", "Amazon DocumentDB", "Amazon Neptune", "Amazon Keyspaces", "Amazon Timestream", "Amazon ElastiCache"], 40),
    ("data-analytics", "Data & Analytics", [535, 567], ["3.5", "4.3"],
     ["Amazon Athena", "Amazon Redshift", "Amazon OpenSearch Service", "Amazon EMR", "Amazon Quick", "AWS Glue", "AWS Lake Formation", "Amazon Managed Service for Apache Flink", "Amazon MSK"], 50),
    ("machine-learning", "Machine Learning Services", [568, 582], ["2.2", "3.5", "2.1"],
     ["Amazon Rekognition", "Amazon Transcribe", "Amazon Polly", "Amazon Translate", "Amazon Lex", "Amazon Connect", "Amazon Comprehend", "Amazon SageMaker AI", "Amazon Kendra", "Amazon Textract"], 30),
    ("monitoring-audit-performance", "Monitoring, Audit & Performance: CloudWatch, EventBridge, CloudTrail, Config", [583, 626], ["2.2", "1.3", "3.2", "1.1"],
     ["Amazon CloudWatch", "Amazon EventBridge", "AWS CloudTrail", "AWS Config"], 50),
    ("advanced-identity", "Advanced Identity: Organizations, SCPs, IAM Identity Center, Directory Service, Control Tower", [627, 655], ["1.1"],
     ["AWS Organizations", "IAM", "AWS IAM Identity Center", "AWS Directory Service", "AWS Control Tower"], 45),
    ("security-encryption", "Security & Encryption: KMS, SSM Parameter Store, Secrets Manager, ACM, CloudHSM, WAF, Shield, GuardDuty, Inspector, Macie", [656, 704], ["1.2", "1.3"],
     ["AWS KMS", "AWS Systems Manager Parameter Store", "AWS Secrets Manager", "AWS Certificate Manager", "AWS CloudHSM", "AWS WAF", "AWS Shield", "AWS Firewall Manager", "Amazon GuardDuty", "Amazon Inspector", "Amazon Macie"], 65),
    ("vpc", "Amazon VPC and Hybrid Networking", [705, 782], ["1.2", "3.4", "4.4"],
     ["Amazon VPC", "NAT gateway", "Network ACLs", "VPC peering", "VPC endpoints", "AWS PrivateLink", "VPC Flow Logs", "AWS Site-to-Site VPN", "AWS Direct Connect", "AWS Transit Gateway", "AWS Network Firewall"], 80),
    ("disaster-recovery-migrations", "Disaster Recovery & Migrations", [783, 809], ["2.2", "4.1", "4.3", "1.3"],
     ["AWS Elastic Disaster Recovery", "AWS DMS", "AWS Schema Conversion Tool", "AWS Backup", "AWS Application Discovery Service", "AWS Application Migration Service", "VMware Cloud on AWS"], 45),
    ("more-solutions-architecture", "More Solutions Architecture: Event Patterns, Caching, IP Blocking, HPC", [810, 831], ["2.1", "1.2", "3.2", "2.2"],
     ["Amazon SNS", "Amazon SQS", "Amazon EventBridge", "AWS WAF", "Elastic Fabric Adapter", "AWS ParallelCluster"], 30),
    ("other-services", "Other Services: CloudFormation, SES, Pinpoint, Systems Manager, Cost Explorer, Outposts, Batch, AppFlow, Amplify", [832, 859], ["2.2", "4.2", "3.2", "4.1"],
     ["AWS CloudFormation", "Amazon SES", "Amazon Pinpoint", "AWS Systems Manager", "AWS Cost Explorer", "AWS Cost Anomaly Detection", "AWS Outposts", "AWS Batch", "Amazon AppFlow", "AWS Amplify"], 40),
    ("well-architected-whitepapers", "Well-Architected Framework, Trusted Advisor & Whitepapers", [860, 866], ["2.2", "4.1", "4.2", "1.1"],
     ["AWS Well-Architected Tool", "AWS Trusted Advisor"], 25),
    ("exam-guide-gap-services", "Exam-Guide Services Not Covered in the Slides", None, ["1.1", "1.2", "2.2", "3.2", "4.1", "4.2", "4.4"],
     ["AWS X-Ray", "AWS Compute Optimizer", "AWS Budgets", "AWS Cost and Usage Report", "AWS Resource Access Manager", "AWS Security Hub", "Amazon Detective", "AWS Artifact", "AWS Client VPN", "AWS Wavelength", "Amazon Managed Grafana", "Amazon Managed Service for Prometheus", "AWS License Manager", "AWS Service Catalog", "AWS Proton", "AWS Data Exchange", "AWS Data Pipeline", "Amazon Kinesis Video Streams", "AWS Device Farm", "AWS Serverless Application Repository", "AWS Health Dashboard", "AWS Auto Scaling"], 50),
]

MOCK_EXAMS = 6


def task_index():
    out = {}
    for d in GUIDE["domains"]:
        for t in d["tasks"]:
            out[t["id"]] = {"domain": f"{d['id']}. {d['title']} ({d['weight']}%)", "task": f"{t['id']} {t['title']}"}
    return out


def slide_topics(pages):
    """Slide headings in a page range: a topic checklist, not the slide text."""
    if not pages or not os.path.exists(SLIDES_TXT):
        return []
    text = open(SLIDES_TXT, encoding="utf-8").read().split("\f")
    seen = []
    for i in range(pages[0], pages[1] + 1):
        lines = [l.strip() for l in text[i - 1].splitlines()
                 if l.strip() and "NOT FOR DISTRIBUTION" not in l and "Stephane Maarek" not in l]
        if lines:
            h = re.sub(r"\s{2,}.*", "", lines[0])
            if len(h) > 3 and h not in seen:
                seen.append(h)
    return seen[1:]  # drop the section title slide


def write_once(path, text):
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(text)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)


def placeholder(kind, title, num):
    return f"{TODO}\n# {kind}: {title}\n\nSAA-C03, Module {num:02d}\n\n_Not generated yet. See `module.json` and the root `AGENTS.md` for the spec._\n"


def main():
    tasks = task_index()
    fmt = GUIDE["format"]
    cert = {
        "code": GUIDE["code"], "title": GUIDE["title"], "guide_version": GUIDE["guide_version"],
        "guide_date": GUIDE["guide_date"], "format": fmt, "source_url": GUIDE["source_url"],
        "domains": GUIDE["domains"], "in_scope_services": GUIDE["in_scope_services"],
        "out_of_scope_services": GUIDE["out_of_scope_services"], "modules": [],
    }
    for n, (slug, title, pages, tids, services, target) in enumerate(MODULES, 1):
        mdir = os.path.join(CERT_DIR, "modules", f"{n:02d}-{slug}")
        prev_t = MODULES[n - 2][1] if n > 1 else None
        next_t = MODULES[n][1] if n < len(MODULES) else None
        mj = {
            "cert_code": GUIDE["code"], "cert_title": GUIDE["title"], "module_number": n, "module_title": title,
            "slide_pages": pages, "slide_topics": slide_topics(pages), "services": services,
            "exam_tasks": [tasks[t] for t in tids], "question_target": target,
            "previous_module": prev_t, "next_module": next_t,
            "exam_format": fmt, "exam_guide_url": GUIDE["source_url"],
        }
        write(os.path.join(mdir, "module.json"), json.dumps(mj, indent=2, ensure_ascii=False) + "\n")
        task_lines = "\n".join(f"- {tasks[t]['task']}  ({tasks[t]['domain']})" for t in tids)
        topic_lines = "\n".join(f"- {t}" for t in mj["slide_topics"]) or "- (see services above; not in the slides)"
        write(os.path.join(mdir, "README.md"), f"""# SAA-C03 · Module {n:02d}: {title}

Cert: [SAA-C03](../../README.md) · Previous: {prev_t or '—'} · Next: {next_t or '—'}

**Services:** {', '.join(services)}

## Exam guide task statements this module serves

{task_lines}

## Topic checklist

{topic_lines}

## Study files

| File | What it holds |
|------|---------------|
| [content.md](content.md) | Exam-focused notes: concepts, limits, decision tables |
| [questions.md](questions.md) | Scenario practice questions ({target}+), no answers |
| [answers.md](answers.md) | Answers with why-right / why-wrong explanations |

## My progress

- [ ] Read content
- [ ] Answered questions without looking
- [ ] Reviewed answers and re-did misses
- [ ] Scored 80%+ on a re-run (`python3 scripts/quiz.py --module {n:02d}`)
""")
        if pages and os.path.exists(SLIDES_TXT):  # per-module slide text for the content agent (gitignored)
            text = open(SLIDES_TXT, encoding="utf-8").read().split("\f")
            write(os.path.join(ROOT, "_sources/slides/modules", f"{n:02d}-{slug}.txt"),
                  "\n\f".join(text[pages[0] - 1:pages[1]]))
        write_once(os.path.join(mdir, "content.md"), placeholder("Content", title, n))
        write_once(os.path.join(mdir, "questions.md"), placeholder("Questions", title, n))
        write_once(os.path.join(mdir, "answers.md"), placeholder("Answers", title, n))
        cert["modules"].append({"number": n, "slug": f"{n:02d}-{slug}", "title": title, "tasks": tids, "question_target": target})

    for e in range(1, MOCK_EXAMS + 1):
        edir = os.path.join(CERT_DIR, "mock-exams", f"exam-{e:02d}")
        write_once(os.path.join(edir, "questions.md"), f"{TODO}\n# Mock Exam {e:02d}: Questions\n\n_Not generated yet. See the root `AGENTS.md`._\n")
        write_once(os.path.join(edir, "answers.md"), f"{TODO}\n# Mock Exam {e:02d}: Answers\n\n_Not generated yet. See the root `AGENTS.md`._\n")

    write(os.path.join(CERT_DIR, "cert.json"), json.dumps(cert, indent=2, ensure_ascii=False) + "\n")
    write(os.path.join(ROOT, "certs.json"), json.dumps([{"code": cert["code"], "title": cert["title"],
          "path": os.path.relpath(CERT_DIR, ROOT), "modules": len(MODULES), "mock_exams": MOCK_EXAMS}], indent=2) + "\n")

    # cert README
    dom = []
    for d in GUIDE["domains"]:
        dom.append(f"\n### Domain {d['id']}: {d['title']} ({d['weight']}%)\n")
        for t in d["tasks"]:
            dom.append(f"\n**Task {t['id']}: {t['title']}**\n\n_Knowledge of:_\n" + "\n".join(f"- {k}" for k in t["knowledge"])
                       + "\n\n_Skills in:_\n" + "\n".join(f"- {s}" for s in t["skills"]) + "\n")
    mods = "\n".join(f"| {n:02d} | [{t}](modules/{n:02d}-{s}/README.md) | {', '.join(ti)} | {q} |"
                     for n, (s, t, _, ti, _, q) in enumerate(MODULES, 1))
    svc = "\n".join(f"- **{k}:** {', '.join(v)}" for k, v in GUIDE["in_scope_services"].items())
    write(os.path.join(CERT_DIR, "README.md"), f"""# {GUIDE['title']} ({GUIDE['code']})

Official exam guide v{GUIDE['guide_version']} ({GUIDE['guide_date']}): {GUIDE['source_url']}

## Exam format

- {fmt['total_questions']} questions ({fmt['scored_questions']} scored + {fmt['unscored_questions']} unscored, not identified), {fmt['minutes']} minutes
- Scaled score {fmt['score_range']}, pass at **{fmt['passing_score']}**; {fmt['scoring']}
- Question types: {'; '.join(fmt['question_types'])}

## Modules

| # | Module | Exam tasks | Question target |
|---|--------|-----------|-----------------|
{mods}

## Mock exams

{MOCK_EXAMS} full-length exams of {fmt['total_questions']} questions, weighted by domain: [mock-exams/](mock-exams/).

## Content domains (official)
{''.join(dom)}
## In-scope services (official, non-exhaustive)

{svc}

## Out of scope (official, notable)

{', '.join(GUIDE['out_of_scope_services'])}
""")
    print(f"built {len(MODULES)} modules + {MOCK_EXAMS} mock exams in {os.path.relpath(CERT_DIR, ROOT)}")


if __name__ == "__main__":
    main()
