"""Terminal quiz over the question banks.

usage: python3 scripts/quiz.py                    # 20 random questions from all modules
       python3 scripts/quiz.py --module 05 07     # only those modules
       python3 scripts/quiz.py --exam 01          # a full mock exam, in order, timed
       python3 scripts/quiz.py --task 1.3 -n 30   # by exam task statement
       python3 scripts/quiz.py --domain 4         # by domain
       python3 scripts/quiz.py --missed           # re-drill questions you got wrong before
"""
import argparse, json, os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qbank import ROOT, parse_pair, banks

HIST = os.path.join(ROOT, ".quiz-history.json")


def load(args):
    pool = []
    for label, d in banks():
        if args.exam:
            if not (label.startswith("E") and label[1:] in args.exam):
                continue
        elif label.startswith("E") or (args.module and label[1:] not in args.module):
            continue
        qs, _ = parse_pair(os.path.join(d, "questions.md"), os.path.join(d, "answers.md"))
        for q in qs:
            if q["answer"]:
                q["id"] = f"{label}-Q{q['n']}"
                pool.append(q)
    if args.task:
        pool = [q for q in pool if q["task"] in args.task]
    if args.domain:
        pool = [q for q in pool if q["task"] and q["task"].split(".")[0] in args.domain]
    return pool


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--module", nargs="*"); ap.add_argument("--exam", nargs="*")
    ap.add_argument("--task", nargs="*"); ap.add_argument("--domain", nargs="*")
    ap.add_argument("-n", type=int, default=20); ap.add_argument("--missed", action="store_true")
    ap.add_argument("--no-shuffle", action="store_true")
    args = ap.parse_args()
    hist = json.load(open(HIST)) if os.path.exists(HIST) else {}
    pool = load(args)
    if args.missed:
        pool = [q for q in pool if hist.get(q["id"], {}).get("last") is False]
    if not pool:
        sys.exit("No answered questions match. Generate content first (see AGENTS.md) or loosen the filters.")
    if not args.exam and not args.no_shuffle:
        random.shuffle(pool)
        pool = pool[:args.n]
    start, right, misses = time.time(), 0, []
    for i, q in enumerate(pool, 1):
        print(f"\n[{i}/{len(pool)}] {q['id']}  task {q['task']}  {q['difficulty'] or ''}\n\n{q['stem']}\n")
        for k, v in sorted(q["options"].items()):
            print(f"  {k}. {v}")
        need = len(q["answer"])
        try:
            raw = input(f"\nAnswer{' (' + str(need) + ' letters)' if need > 1 else ''}: ")
        except (EOFError, KeyboardInterrupt):
            print(); break
        got = sorted(set(c for c in raw.upper() if c in "ABCDEF"))
        ok = got == sorted(q["answer"])
        right += ok
        h = hist.setdefault(q["id"], {"seen": 0, "right": 0})
        h["seen"] += 1; h["right"] += ok; h["last"] = ok
        print(("✅ Correct" if ok else f"❌ Wrong, answer: {', '.join(q['answer'])}") + "\n")
        if not ok:
            misses.append(q["id"])
            print(q["explanation"])
        elif q["explanation"]:
            print(q["explanation"].split("**Why not")[0].strip())
    json.dump(hist, open(HIST, "w"), indent=1)
    done = sum(1 for _ in misses) + right
    if done:
        pct = 100 * right / done
        print(f"\nScore: {right}/{done} ({pct:.0f}%)  ~scaled {int(100 + 900 * right / done)}/1000 "
              f"({'PASS' if pct >= 72 else 'below 720'})  time {int(time.time() - start) // 60} min")
        if misses:
            print("Missed: " + ", ".join(misses) + "\nRe-drill with: python3 scripts/quiz.py --missed")


if __name__ == "__main__":
    main()
