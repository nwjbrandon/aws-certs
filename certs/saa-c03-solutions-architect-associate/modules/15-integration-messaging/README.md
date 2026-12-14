# SAA-C03 · Module 15: Integration & Messaging: SQS, SNS, Kinesis, Amazon MQ

Cert: [SAA-C03](../../README.md) · Previous: Storage Extras: Snow Family, FSx, Storage Gateway, Transfer Family, DataSync · Next: Containers on AWS: ECS, Fargate, ECR, EKS

**Services:** Amazon SQS, Amazon SNS, Amazon Kinesis, Amazon Data Firehose, Amazon MQ

## Exam guide task statements this module serves

- 2.1 Design scalable and loosely coupled architectures  (2. Design Resilient Architectures (26%))
- 3.2 Design high-performing and elastic compute solutions  (3. Design High-Performing Architectures (24%))
- 3.5 Determine high-performing data ingestion and transformation solutions  (3. Design High-Performing Architectures (24%))

## Topic checklist

- Section Introduction
- Amazon SQS
- Amazon SQS – Standard Queue
- SQS – Producing Messages
- SQS – Consuming Messages
- SQS – Multiple EC2 Instances Consumers
- SQS with Auto Scaling Group (ASG)
- SQS to decouple between application tiers
- Amazon SQS - Security
- SQS – Message Visibility Timeout
- Amazon SQS - Long Polling
- Amazon SQS – FIFO Queue
- If the load is too big,
- SQS as a buffer to database writes
- Amazon SNS
- SNS integrates with a lot of AWS services
- Amazon SNS – How to publish
- Amazon SNS – Security
- SNS + SQS: Fan Out
- Application: S3 Events to multiple queues
- Application: SNS to Amazon S3 through
- Amazon SNS – FIFO Topic
- SNS FIFO + SQS FIFO: Fan Out
- SNS – Message Filtering
- Amazon Kinesis Data Streams
- Kinesis Data Streams
- Kinesis Data Streams – Capacity Modes
- Amazon Data Firehose
- Kinesis Data Streams vs Amazon Data Firehose
- SQS vs SNS vs Kinesis
- Amazon MQ
- Amazon MQ – High Availability

## Study files

| File | What it holds |
|------|---------------|
| [content.md](content.md) | Exam-focused notes: concepts, limits, decision tables |
| [questions.md](questions.md) | Scenario practice questions (60+), no answers |
| [answers.md](answers.md) | Answers with why-right / why-wrong explanations |

## My progress

- [ ] Read content
- [ ] Answered questions without looking
- [ ] Reviewed answers and re-did misses
- [ ] Scored 80%+ on a re-run (`python3 scripts/quiz.py --module 15`)
