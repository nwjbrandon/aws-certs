# Agent spec: generating SAA-C03 study notes and practice questions

You are filling in a self-study tree for the AWS Certified Solutions Architect – Associate exam
(SAA-C03). Each module folder needs exam-focused notes, a bank of scenario practice questions,
and answers with explanations. Mock exams combine everything. This file defines what to produce.

## Inputs

Read these before writing anything for a module:

1. `certs/saa-c03-solutions-architect-associate/modules/<NN-topic>/module.json`: title, services,
   the exam-guide task statements it serves, a slide topic checklist, the question target, and the
   previous and next modules.
2. `certs/saa-c03-solutions-architect-associate/README.md`: the official domains, task statements
   (Knowledge of / Skills in), and in-scope and out-of-scope services. These define the scope.
3. `_sources/slides/modules/<NN-topic>.txt` (local only, gitignored): the course slide text for the
   section. Use it as a **topic map** to make sure coverage is complete. Never copy its wording.
4. Earlier modules' `content.md`, so you build on them and do not re-teach the same thing.
5. **Current AWS documentation and announcements.** Search the web to confirm facts that change,
   such as limits, quotas, storage classes, renamed services, new features and defaults. Prefer
   docs.aws.amazon.com, aws.amazon.com/about-aws/whats-new, the service FAQs, and AWS blogs.

## Ground rules

- **Write original material.** The slides are copyrighted ("not for distribution"). Use them only
  to see which topics to cover. Do not reproduce slide text, and do not copy questions from
  exam dumps (ExamTopics and similar). Using real exam questions breaks the AWS Certification
  Program Agreement. Write every question yourself.
- **Accurate as of today.** Where AWS has renamed a service, use the current name and give the
  old name once in brackets the first time. Examples: Amazon Data Firehose (Kinesis Data
  Firehose), Amazon Quick (QuickSight), Amazon SageMaker AI. If a slide fact is outdated, go with
  the docs and add a line in `content.md` under "Recent changes".
- **Mind the exam lag.** Exam items are written months or years before they are used. A feature
  or limit that changed from 2024 onwards goes under "Recent changes" in `content.md`. Examples:
  gp3 at 80,000 IOPS, RCPs, Database Savings Plans, and the Lambda timeout rising from 15 to 30
  minutes in Nov 2026. Do not build an answer key on it; it may appear as a distractor or in
  explanations. Write the scenario so the same answer is correct
  under both the old and the new behaviour. For example, a 2-hour job needs Fargate or Batch
  under either Lambda limit. Where it matters, the explanation names both values.
- **Stay in scope.** Do not write questions whose answer depends on an out-of-scope service, such
  as Amazon Personalize or AWS CDK. These can still appear as distractors.
- **Exam style, not trivia.** Most questions are 2-5 sentence scenarios with a requirement
  qualifier: MOST cost-effective, LEAST operational overhead, MOST secure, highest availability,
  lowest latency, minimal code changes. About 15% can be direct concept checks.
- **Plausible distractors.** Every wrong option must be a real AWS feature that someone might
  pick, and wrong for a specific reason (cost, overhead, wrong layer, doesn't meet RPO, doesn't
  exist in that combination). Do not write joke options. Do not make the correct answer the
  longest option every time. Spread correct letters roughly evenly across A-D.
- **Multiple response.** About 15% of questions are "(Choose two.)" or "(Choose three.)" with
  5 or 6 options.
- **Difficulty mix.** About 30% easy, 50% medium, 20% hard. Hard means multi-service designs,
  subtle qualifiers, or two options that both work where only one meets the qualifier.

## Output per module

Replace each placeholder file. Remove the `<!-- STATUS: TODO -->` line when the file is complete.
`scripts/status.py` uses that marker, and counts the questions.

### `content.md`: exam-focused notes

```
# <Module title>
## Exam relevance            which task statements, what the exam tends to test here
## Core concepts             per service or feature: what it is, how it works, key limits and numbers
## Decision tables           "if the scenario says X, pick Y" tables and comparisons (markdown tables)
## Architecture patterns     common designs, ASCII or mermaid diagrams where they help
## Recent changes            features or renames from roughly 2023 onwards that the slides may miss
## Exam traps                wording and look-alike services that catch people
## Key takeaways             10-20 bullet one-liners for last-minute review
## Further reading           docs.aws.amazon.com and FAQ links
```

### `questions.md`: the question bank

Use exactly this format: `scripts/quiz.py` parses it.

```
# Questions: <Module title>

SAA-C03 · Module NN · <count> questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 3.1 · **Difficulty:** medium

A media company stores ... Which solution meets these requirements MOST cost-effectively?

- A. Option text
- B. Option text
- C. Option text
- D. Option text

---

### Q2
**Task:** 1.3 · **Difficulty:** hard

A company needs ... Which combination of steps will meet these requirements? (Choose two.)

- A. ...
- B. ...
- C. ...
- D. ...
- E. ...

---
```

Rules:
- Number questions from Q1 with no gaps. The heading is exactly `### Q<n>`.
- Options are list items `- A. `, `- B. ` and so on, one line each.
- `**Task:**` is the exam task id from `module.json` that the question tests most.
- Meet or exceed `question_target`. More is better, as long as you are not repeating a question.
  Cover every item in the topic checklist and every service in `services` at least once.

### `answers.md`: answers and explanations

```
# Answers: <Module title>

SAA-C03 · Module NN · questions in [questions.md](questions.md)

---

### Q1
**Answer:** C

**Why C:** 2-4 sentences on why it meets every requirement, including the qualifier.

**Why not the others:**
- A: the specific reason it fails
- B: ...
- D: ...

**Ref:** https://docs.aws.amazon.com/...

---

### Q2
**Answer:** A, D
...
```

Rules:
- One `### Q<n>` block per question, with the same numbering as `questions.md`.
- `**Answer:**` holds the letters, comma-separated and in alphabetical order for multi-response.
- Explain every wrong option. This is where most of the learning happens.
- `**Ref:**` is a real, specific documentation or FAQ URL. Do not invent paths. If you are
  unsure of the deep link, use the service's user guide or FAQ root.
- Check every answer against current documentation. A wrong answer key is worse than no question.

## Mock exams

`certs/saa-c03-solutions-architect-associate/mock-exams/exam-NN/{questions.md,answers.md}`

- 65 questions in the same format as the modules, with the header line
  `SAA-C03 · Mock Exam NN · 65 questions · 130 minutes · pass 720/1000 (≈72%)`.
- Domain mix, matching the official weights: Domain 1 = 20, Domain 2 = 17, Domain 3 = 15,
  Domain 4 = 13. Shuffle domains through the exam. Do not group them.
- Harder than the module banks: mostly medium and hard, multi-service scenarios, about 15%
  multi-response.
- New scenarios. Do not reuse module questions or questions from other mock exams.
- End `answers.md` with a table mapping each question to its domain and task, so the learner can
  find weak areas.

## Workflow

1. Work through modules in order. Later modules can assume earlier ones.
2. For each module, write `content.md`, then `questions.md`, then `answers.md`. Before you finish,
   check that each question has exactly one block in answers, that the answer letters exist in the
   options, and that the multi-response count matches "Choose two" or "Choose three".
3. Run `python3 scripts/status.py`. It validates the format and updates `PROGRESS.md`.
4. Practise with `python3 scripts/quiz.py`.
