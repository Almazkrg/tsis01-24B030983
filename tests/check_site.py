#!/usr/bin/env python3
"""Static checks for TSIS #01. Usage: python3 tests/check_site.py [--release]
--release also fails on [TODO] placeholders and empty submission fields."""
import csv, json, re, sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RELEASE = "--release" in sys.argv
errors, warns = [], []
def err(m): errors.append(m)
def warn(m): (errors if RELEASE else warns).append(m)

# ---- site ----
html = (ROOT / "src/index.html").read_text(encoding="utf-8")
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.testids=set(); s.sections=set(); s.imgs=[]; s.urls=[]; s.meta={}; s.title=False; s.title_text=""; s.htmllang=None
    def handle_starttag(s, tag, a):
        a = dict(a)
        if "data-testid" in a: s.testids.add(a["data-testid"])
        if "data-section" in a: s.sections.add(a["data-section"])
        if tag=="img": s.imgs.append(a)
        if tag=="html": s.htmllang=a.get("lang")
        if tag=="meta":
            if "charset" in a: s.meta["charset"]=a["charset"].lower()
            if a.get("name")=="viewport": s.meta["viewport"]=a.get("content")
        if tag=="title": s.title=True
        for k in ("src","href"):
            if k in a: s.urls.append(a[k])
    def handle_endtag(s, tag):
        if tag=="title": s.title=False
    def handle_data(s, d):
        if s.title: s.title_text += d
p = P(); p.feed(html)
for t in ("lang-kk","lang-ru","lang-en","menu"):
    if t not in p.testids: err(f"missing data-testid={t}")
for s in ("intro","education","subjects","activities","projects","plans","contact","privacy"):
    if s not in p.sections: err(f"missing data-section={s}")
if p.meta.get("charset")!="utf-8": err("missing <meta charset=utf-8>")
if "viewport" not in p.meta: err("missing viewport meta")
if not p.title_text.strip(): err("empty <title>")
if not p.htmllang: err("<html> has no lang")
for i in p.imgs:
    if not i.get("alt"): err(f"img without alt: {i.get('src')}")
for u in p.urls:
    if u.startswith("http://"): err(f"insecure url in HTML: {u}")
    elif not re.match(r"^(https://|#|mailto:)", u):
        f = ROOT/"src"/u
        if not f.exists(): err(f"missing local file: {u}")
for f in ("style.css","app.js","content.js"):
    t = (ROOT/"src/assets"/f).read_text(encoding="utf-8")
    if re.search(r"http://(?!www\.w3\.org)", t): err(f"insecure http:// in {f}")

# ---- content: same keys in all three languages ----
raw = (ROOT/"src/assets/content.js").read_text(encoding="utf-8")
m = re.search(r"window\.SITE\s*=\s*(\{.*\});", raw, re.S)
site = json.loads(m.group(1))
def shape(x):
    if isinstance(x, dict): return {k: shape(v) for k,v in sorted(x.items())}
    if isinstance(x, list): return [shape(x[0])] if x else []
    return "s"
def flat(x, pre=""):
    if isinstance(x, dict):
        for k,v in x.items(): yield from flat(v, pre+k+".")
    elif isinstance(x, list):
        for i,v in enumerate(x): yield from flat(v, pre+str(i)+".")
    else: yield pre.rstrip("."), x
L = site["langs"]
if set(L)!={"kk","ru","en"}: err("content.js must have kk, ru, en")
base = {k:v for k,v in flat(L["en"])}
for lg in ("kk","ru"):
    other = {k:v for k,v in flat(L[lg])}
    for k in base:
        if k not in other: err(f"[{lg}] missing key {k}")
    for k in other:
        if k not in base: err(f"[{lg}] extra key {k}")
    for k,v in other.items():
        if not str(v).strip(): err(f"[{lg}] empty {k}")
todo = sum(1 for lg in L for _,v in flat(L[lg]) if "[TODO" in str(v))
if todo: warn(f"{todo} [TODO] placeholders remain in content.js")
for lg in ("kk","ru"):
    if not re.search(r"[А-Яа-яӘәҒғҚқҢңӨөҰұҮүҺһІі]", json.dumps(L[lg], ensure_ascii=False)): err(f"{lg} has no Cyrillic")
for k in ("ә","ғ","қ","ң","ө","ұ","ү","і"):
    pass
if not re.search(r"[әғқңөұүһі]", json.dumps(L["kk"], ensure_ascii=False)): err("kk text has no Kazakh-specific letters")

# ---- submission.json ----
sj = json.loads((ROOT/"submission.json").read_text(encoding="utf-8"))
need = ["student_id","full_name","group","site_url","repo_url","release_tag","vibe_platform","vibe_project_url","languages","has_auth","known_limitations"]
for k in need:
    if k not in sj: err(f"submission.json missing {k}")
if sj.get("group") not in ("Tue, 13 - 16","Tue, 16 - 19","Thu, 14 - 17"): err("submission.json: invalid group")
for k in ("student_id","full_name","vibe_platform"):
    if not str(sj.get(k,"")).strip(): warn(f"submission.json: {k} is empty")
for k,pre in (("site_url","https://"),("repo_url","https://github.com/")):
    v = sj.get(k,"")
    if v in (pre,"") : warn(f"submission.json: {k} not filled")
    elif not v.startswith("https://"): err(f"submission.json: {k} must be https")

# ---- requirements.csv ----
rows = list(csv.DictReader(open(ROOT/"docs/requirements.csv", encoding="utf-8", newline="")))
cnt = lambda t: sum(r["type"]==t for r in rows)
if cnt("FR")<8: err(f"need >=8 FR, have {cnt('FR')}")
if cnt("NFR")<6: err(f"need >=6 NFR, have {cnt('NFR')}")
if cnt("US")<6: err(f"need >=6 US, have {cnt('US')}")
ids = {r["id"] for r in rows}
us = {r["id"] for r in rows if r["type"]=="US"}
acs = {r["id"] for r in rows if r["type"]=="AC"}
for u in us:
    if not any(r["type"]=="AC" and r["parent"]==u for r in rows): err(f"{u} has no AC")
for r in rows:
    if r["parent"] and r["parent"] not in ids: err(f"{r['id']}: unknown parent {r['parent']}")
if len({r["iteration"] for r in rows if r["iteration"]})<2: err("need >=2 iterations")

# ---- tests.csv ----
trows = list(csv.DictReader(open(ROOT/"docs/tests.csv", encoding="utf-8", newline="")))
if len(trows)<12: err(f"need >=12 tests, have {len(trows)}")
covered = {r["ac_id"] for r in trows}
for a in acs - covered: err(f"{a} has no test")
done = [r for r in trows if r["result"] in ("PASS","FAIL")]
if len(done)<len(trows): warn(f"{len(trows)-len(done)} tests have no result yet (run them for real and fill result/actual/date/evidence)")

# ---- AI exchanges / review ----
ex = sorted((ROOT/"ai").glob("exchange-*.md"))
if len(ex)<6: err("need >=6 ai/exchange-NN.md")
stages = set()
for f in ex:
    t = f.read_text(encoding="utf-8")
    ms = re.search(r"^stage:\s*(\S+)", t, re.M); 
    if ms: stages.add(ms.group(1))
    body = re.search(r"## Exact prompt\s*(.*?)\s*## Complete response", t, re.S)
    if not body or not body.group(1).strip(): warn(f"{f.name}: Exact prompt is empty")
need_st = {"planning","implementation","testing","debugging","refactoring","review"}
if need_st-stages: err(f"exchange stages missing: {sorted(need_st-stages)}")
rv = (ROOT/"docs/05_ai_review.md").read_text(encoding="utf-8").lower()
for d,n in (("accepted",3),("corrected",1),("rejected",1)):
    c = len(re.findall(r"\|\s*"+d+r"\s*\|", rv))
    if c<n: warn(f"05_ai_review.md: need >={n} '{d}' rows, have {c}")

# ---- required files ----
for f in ("README.md","AGENTS.md","LICENSES.md","submission.json","docs/01_requirements.md","docs/02_content_privacy.md","docs/03_design.md","docs/04_testing.md","docs/05_ai_review.md","docs/06_deployment.md","docs/07_reflection.md","docs/08_checkpoints.md"):
    if not (ROOT/f).exists(): err(f"missing {f}")
for f in ("01_Report.pdf","02_Source.txt","03_AI_Evidence.pdf","04_Demo.txt","05_presentation.pptx"):
    if not (ROOT/"submission"/f).exists(): warn(f"submission/{f} missing")
rf = ROOT/"docs/07_reflection.md"
if rf.exists():
    t = re.sub(r"^#.*$","",rf.read_text(encoding="utf-8"),flags=re.M)
    w = len(t.split())
    if not 400<=w<=600: warn(f"07_reflection.md has {w} words (need 400-600)")

for w in warns: print("WARN ", w)
for e in errors: print("FAIL ", e)
print(f"\n{len(errors)} errors, {len(warns)} warnings" + ("  [release mode]" if RELEASE else ""))
sys.exit(1 if errors else 0)
