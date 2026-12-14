"""Parse questions.md / answers.md pairs in the format defined in AGENTS.md."""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CERT_DIR = os.path.join(ROOT, "certs", "saa-c03-solutions-architect-associate")
TODO = "<!-- STATUS: TODO -->"

Q_SPLIT = re.compile(r"^### Q(\d+)\s*$", re.M)
OPT = re.compile(r"^- ([A-F])\. (.+)$", re.M)
META = re.compile(r"\*\*Task:\*\*\s*([\d.]+)(?:.*?\*\*Difficulty:\*\*\s*(\w+))?")
ANS = re.compile(r"\*\*Answer:\*\*\s*([A-F](?:\s*,\s*[A-F])*)")
CHOOSE = re.compile(r"\(Choose (two|three|four)\.?\)", re.I)
NUM = {"two": 2, "three": 3, "four": 4}


def is_done(path):
    return os.path.exists(path) and TODO not in open(path, encoding="utf-8").read(200)


def blocks(text):
    parts = Q_SPLIT.split(text)
    return {int(parts[i]): parts[i + 1].strip().rstrip("-").strip() for i in range(1, len(parts), 2)}


def parse_pair(qpath, apath):
    """Return (questions, errors). Each question: n, task, difficulty, stem, options, answer, explanation."""
    errors, out = [], []
    if not is_done(qpath):
        return out, errors
    qs = blocks(open(qpath, encoding="utf-8").read())
    ans = blocks(open(apath, encoding="utf-8").read()) if is_done(apath) else {}
    nums = sorted(qs)
    if nums != list(range(1, len(nums) + 1)):
        errors.append(f"question numbering has gaps or duplicates: {nums[:5]}...")
    for n in nums:
        body = qs[n]
        opts = dict(OPT.findall(body))
        meta = META.search(body)
        stem = OPT.split(body)[0]
        stem = META.sub("", stem).strip()
        q = {"n": n, "task": meta.group(1) if meta else None, "difficulty": meta.group(2) if meta else None,
             "stem": stem, "options": opts, "answer": None, "explanation": None}
        if len(opts) < 4:
            errors.append(f"Q{n}: fewer than 4 options")
        if not meta:
            errors.append(f"Q{n}: missing **Task:** line")
        if ans:
            a = ans.get(n)
            m = ANS.search(a or "")
            if not m:
                errors.append(f"Q{n}: no answer block")
            else:
                letters = [x.strip() for x in m.group(1).split(",")]
                q["answer"], q["explanation"] = letters, a[m.end():].strip()
                if any(l not in opts for l in letters):
                    errors.append(f"Q{n}: answer {letters} not in options {sorted(opts)}")
                c = CHOOSE.search(stem)
                want = NUM[c.group(1).lower()] if c else 1
                if len(letters) != want:
                    errors.append(f"Q{n}: expects {want} answer(s), key has {len(letters)}")
        out.append(q)
    if ans and set(ans) - set(qs):
        errors.append(f"answers without questions: {sorted(set(ans) - set(qs))}")
    return out, errors


def banks():
    """Yield (label, dir) for every module and mock exam."""
    for d in sorted(glob.glob(os.path.join(CERT_DIR, "modules", "*"))):
        yield "M" + os.path.basename(d)[:2], d
    for d in sorted(glob.glob(os.path.join(CERT_DIR, "mock-exams", "*"))):
        yield "E" + os.path.basename(d)[-2:], d
