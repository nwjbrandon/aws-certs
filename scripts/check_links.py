"""Check every **Ref:** URL in the answer banks.
docs.aws.amazon.com answers HTTP 200 for missing pages and redirects them client-side,
so a page counts as broken on a non-200 status, a meta-refresh redirect, or a "not found" title.
usage: python3 scripts/check_links.py [--workers 16]"""
import concurrent.futures as cf, glob, os, re, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = re.compile(r"\*\*Ref:\*\*\s*(\S+)")
urls = {}
for f in glob.glob(os.path.join(ROOT, "certs/*/*/*/answers.md")):
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        for u in REF.findall(line):
            u = u.strip("<>()[],.")
            urls.setdefault(u, []).append(f"{os.path.relpath(f, ROOT)}:{i}")

def check(u):
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (link-check)"})
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read(60000).decode("utf-8", "ignore")
            if r.status != 200: return u, f"HTTP {r.status}"
            if re.search(r'http-equiv=["\']?refresh', body, re.I): return u, "meta-refresh (missing page)"
            t = re.search(r"<title>(.*?)</title>", body, re.I | re.S)
            if t and re.search(r"not found|404|page not available", t.group(1), re.I): return u, f"title: {t.group(1).strip()[:60]}"
            return u, None
    except Exception as e:
        return u, f"{type(e).__name__}: {str(e)[:60]}"

workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 16
bad = []
with cf.ThreadPoolExecutor(workers) as ex:
    for u, err in ex.map(check, urls):
        if err: bad.append((u, err))
print(f"{len(urls)} unique Ref URLs, {len(bad)} broken")
for u, err in sorted(bad):
    print(f"- {u}  [{err}]  used at: {', '.join(urls[u][:3])}{' …' if len(urls[u]) > 3 else ''}")
