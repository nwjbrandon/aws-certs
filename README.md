# AWS Certification Self-Study

Self-study tree for AWS certifications: exam-focused notes, large banks of original scenario practice
questions with full explanations, and timed mock exams. Scope comes from the **official exam guide**
(fetched 2026-12-14); topic coverage is cross-checked against a course slide deck kept locally.

| Code | Certification | Modules | Mock exams | Status |
|------|---------------|---------|------------|--------|
| [SAA-C03](certs/saa-c03-solutions-architect-associate/README.md) | AWS Certified Solutions Architect – Associate | 30 | 6 × 65 | [PROGRESS.md](PROGRESS.md) |

SAA-C03 format: 65 questions (50 scored + 15 unscored), 130 minutes, pass 720/1000.
Domains: Secure 30% · Resilient 26% · High-Performing 24% · Cost-Optimized 20%.

## Practise

```bash
python3 scripts/quiz.py                    # 20 random questions across all modules
python3 scripts/quiz.py --module 25 -n 40  # drill one module (VPC)
python3 scripts/quiz.py --domain 1         # drill a domain
python3 scripts/quiz.py --task 4.4         # drill one exam task statement
python3 scripts/quiz.py --exam 01          # full timed mock exam
python3 scripts/quiz.py --missed           # re-drill everything you got wrong
```

History is kept in `.quiz-history.json` (gitignored).

## Layout

```
certs/<code>-<name>/
  README.md            exam format, official domains + task statements, in/out-of-scope services
  cert.json            same data, machine-readable
  modules/NN-<topic>/
    README.md          services, task statements served, topic checklist, progress checklist
    module.json        context for the generating agent
    content.md         exam-focused notes            (generated)
    questions.md       scenario question bank        (generated)
    answers.md         answers + why/why-not + refs  (generated)
  mock-exams/exam-NN/
    questions.md       65 questions weighted by domain (generated)
    answers.md         answers + domain/task map      (generated)
certs.json             every cert in one file
AGENTS.md              spec for the agent that writes notes, questions and answers
PROGRESS.md            generation status + question counts (scripts/status.py)
_sources/exam-guide/   official exam guide data (JSON)
_sources/slides/       slide text per module (local only, gitignored)
scripts/               build.py, status.py, quiz.py, qbank.py, refresh.sh
```

Generated files start with `<!-- STATUS: TODO -->` until the agent fills them.

## Notes

- Questions are **original**. They are not copied from exam dumps, which break the AWS Certification
  Program Agreement, and not copied from course material. Facts were checked against current AWS docs.
- The slide PDF and its extracted text are gitignored because they are marked "not for distribution".
- Module 30 covers services in the official exam guide that the slides skip (X-Ray, Compute Optimizer,
  Budgets, RAM, Security Hub, Detective, Client VPN, Wavelength and others).
- `scripts/refresh.sh` rebuilds READMEs and JSON. It never overwrites `content.md`, `questions.md` or `answers.md`.
