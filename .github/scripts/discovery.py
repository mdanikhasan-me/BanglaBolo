"""Check search discovery assets without a browser; submit only changed live URLs."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import xml.etree.ElementTree as ET
import json, hashlib, sys, time, zipfile

ROOT = Path("website")
BASE = "https://mdanikhasan-me.github.io/bangla-humanizer/"
KEY = "e8c294d7a50f4b9cbac4197f08592d3e"
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
URLS = [x.text for x in ET.parse(ROOT/"sitemap.xml").findall("s:url/s:loc", NS)]

def disk(url):
    rel = urlsplit(url).path[len(urlsplit(BASE).path):]
    return ROOT / (rel + "index.html" if not rel or rel.endswith("/") else rel)

class Document(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.canonical=[]; self.title=""; self.h1=0; self.meta={}; self.links=[]
        self.schemas=[]; self.inside_title=False; self.inside_schema=False; self.schema=""
        self.feed(html)
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="title": self.inside_title=True
        if tag=="h1": self.h1+=1
        if tag=="meta": self.meta[a.get("name",a.get("property",""))]=a.get("content","")
        if tag=="link" and a.get("rel")=="canonical": self.canonical.append(a.get("href"))
        if tag=="a" and a.get("href"): self.links.append(a["href"])
        if tag=="script" and a.get("type")=="application/ld+json": self.inside_schema=True; self.schema=""
    def handle_data(self, data):
        if self.inside_title:self.title+=data
        if self.inside_schema:self.schema+=data
    def handle_endtag(self, tag):
        if tag=="title":self.inside_title=False
        if tag=="script" and self.inside_schema:
            self.inside_schema=False; self.schemas.append(json.loads(self.schema))

checks=[]
def check(ok,label):
    checks.append(bool(ok)); print(("PASS " if ok else "FAIL ")+label)

def registry():
    """Package the exact current skill; ZIP paths are flat relative to SKILL.md."""
    directory=ROOT/".well-known/agent-skills"
    directory.mkdir(parents=True,exist_ok=True)
    archive=directory/"bangla-humanizer.zip"
    allowed=[
        "SKILL.md",
        "LICENSE",
        "scripts/check_punctuation.py",
        "references/bd-composition.md",
        "references/contextual-decisions.md",
        "references/natural-bangla.md",
        "references/chat-expressions.md",
        "references/region-usage.md",
    ]
    with zipfile.ZipFile(archive,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for rel in sorted(allowed):
            info=zipfile.ZipInfo(rel,date_time=(2020,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o100644 << 16
            z.writestr(info,Path(rel).read_bytes())
    description=next(s.split(": ",1)[1] for s in Path("SKILL.md").read_text(encoding="utf-8").splitlines() if s.startswith("description: "))
    digest="sha256:"+hashlib.sha256(archive.read_bytes()).hexdigest()
    index={"$schema":"https://schemas.agentskills.io/discovery/0.2.0/schema.json","skills":[{"name":"bangla-humanizer","type":"archive","description":description,"url":"bangla-humanizer.zip","digest":digest}]}
    (directory/"index.json").write_text(json.dumps(index,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    with zipfile.ZipFile(archive) as z:
        check(sorted(z.namelist())==sorted(allowed),"registry archive contains only eight allowlisted skill files")
        check(all(z.read(p)==Path(p).read_bytes() for p in allowed),"registry archive exactly matches source files")
    check(index["skills"][0]["digest"]=="sha256:"+hashlib.sha256(archive.read_bytes()).hexdigest(),"registry archive SHA-256 digest")
    print("AGENT SKILL REGISTRY",digest,archive.stat().st_size,"bytes")
    return digest

def audit():
    titles=set(); descriptions=set(); digest={}; docs={}
    check(len(URLS)==len(set(URLS))==17,"17 distinct canonical URLs in sitemap")
    for url in URLS:
        check(url.startswith(BASE),"project-scope URL: "+url)
        path=disk(url)
        check(path.is_file(),"HTML exists: "+url)
        if not path.is_file():continue
        source=path.read_text(encoding="utf-8")
        d=Document(source);docs[url]=d;digest[url]=hashlib.sha256(path.read_bytes()).hexdigest()
        check(bool(d.title.strip()) and d.title not in titles,"unique title: "+url);titles.add(d.title)
        desc=d.meta.get("description","")
        check(50<=len(desc)<=180 and desc not in descriptions,"unique descriptive snippet: "+url);descriptions.add(desc)
        check(d.canonical==[url],"self canonical: "+url)
        check(d.h1==1,"one H1: "+url)
        check("noindex" not in d.meta.get("robots","").lower() and "nofollow" not in d.meta.get("robots","").lower(),"index and link following allowed: "+url)
        check(bool(d.schemas),"parseable JSON-LD: "+url)
        check(d.meta.get("og:url")==url and bool(d.meta.get("og:image")),"social identity: "+url)
        check(not ("__WATCH_MP4__" in source or "__WATCH_WEBM__" in source),"no unresolved media placeholder: "+url)
    reached={BASE};pending=[BASE]
    while pending:
        current=pending.pop()
        for href in docs.get(current, Document("")).links:
            target=urljoin(current,href).split("#",1)[0].split("?",1)[0]
            if target in docs and target not in reached:reached.add(target);pending.append(target)
    check(reached==set(URLS),"all canonical pages reachable by static HTML links")
    for rel in ("SKILL.md","references/bd-composition.md","references/natural-bangla.md","references/chat-expressions.md","references/region-usage.md","references/contextual-decisions.md"):
        check((ROOT/rel).read_bytes()==Path(rel).read_bytes(),"exact source mirror: "+rel)
    for name in ("skill.json","examples.json"):
        check(bool(json.loads((ROOT/name).read_text(encoding="utf-8"))),"valid "+name)
    check(len(json.loads((ROOT/"examples.json").read_text(encoding="utf-8"))["examples"])==9,"nine curated examples")
    check("not independently" in (ROOT/"examples.json").read_text(encoding="utf-8"),"examples not mislabeled as independent evidence")
    check((ROOT/(KEY+".txt")).read_text(encoding="utf-8").strip()==KEY,"IndexNow ownership key")
    check("User-agent: *" in (ROOT/"robots.txt").read_text(encoding="utf-8"),"project open-crawl preference")
    check("## When to use" in (ROOT/"llms.txt").read_text(encoding="utf-8"),"llms.txt includes agent when-to-use guidance")
    challenge=json.loads((ROOT/"evaluation/challenge.json").read_text(encoding="utf-8"))
    check(len(challenge["cases"])==len({c["id"] for c in challenge["cases"]})==20,"20 unique writing challenge prompts")
    check(all(c["task"] and c["input"] and c["invariant"] for c in challenge["cases"]),"all challenge prompts have explicit criteria")
    registry_digest=registry()
    print(f"DISCOVERY GATE: {sum(checks)}/{len(checks)} checks passed")
    if not all(checks):sys.exit(1)
    (ROOT/"discovery-manifest.json").write_text(json.dumps({"pages":digest,"skillRegistryDigest":registry_digest},indent=2)+"\n",encoding="utf-8")

def fetch(url,agent="BanglaHumanizer-Discovery-Audit"):
    with urlopen(Request(url,headers={"User-Agent":agent,"Cache-Control":"no-cache"}),timeout=15) as r:
        return r.read()

def snapshot():
    try: previous=json.loads(fetch(BASE+"discovery-manifest.json"))["pages"]
    except Exception: previous={}
    Path("/tmp/bangla-humanizer-previous-discovery.json").write_text(json.dumps(previous),encoding="utf-8")

def submit():
    expected=json.loads((ROOT/"discovery-manifest.json").read_text(encoding="utf-8"))
    for i in range(8):
        try:
            live=json.loads(fetch(BASE+"discovery-manifest.json?revision="+hashlib.sha256((ROOT/"discovery-manifest.json").read_bytes()).hexdigest()[:12]))
            if live==expected:break
        except Exception:pass
        time.sleep(8)
    else:raise RuntimeError("Latest discovery manifest not yet publicly visible; no notification submitted")
    old=json.loads(Path("/tmp/bangla-humanizer-previous-discovery.json").read_text(encoding="utf-8"))
    changed=[u for u,h in expected["pages"].items() if old.get(u)!=h]
    for u in URLS:
        raw=fetch(u+"?discovery="+expected["pages"][u][:12])
        doc=Document(raw.decode("utf-8"))
        assert doc.canonical==[u] and doc.h1==1, "Live HTML verification failed: "+u
        print("LIVE 200",u)
    assert fetch(BASE+KEY+".txt").decode().strip()==KEY
    live_index=json.loads(fetch(BASE+".well-known/agent-skills/index.json?digest="+expected["skillRegistryDigest"][7:19]))
    entry=live_index["skills"][0]
    live_archive=fetch(urljoin(BASE+".well-known/agent-skills/index.json",entry["url"]))
    assert entry["digest"]==expected["skillRegistryDigest"]=="sha256:"+hashlib.sha256(live_archive).hexdigest(), "Public registry archive digest mismatch"
    print("LIVE REGISTRY verified",entry["digest"],len(live_archive),"bytes")
    if not changed:print("No changed canonical pages; skip IndexNow");return
    payload={"host":urlsplit(BASE).hostname,"key":KEY,"keyLocation":BASE+KEY+".txt","urlList":changed}
    req=Request("https://api.indexnow.org/indexnow",data=json.dumps(payload).encode(),headers={"Content-Type":"application/json; charset=utf-8"},method="POST")
    try:
        with urlopen(req,timeout=25) as r:print("IndexNow HTTP",r.status,"URLs",len(changed))
    except HTTPError as e:
        print("IndexNow HTTP",e.code,e.read().decode(errors="replace")[:400])
        raise

if __name__=="__main__":
    mode=sys.argv[1] if len(sys.argv)>1 else "audit"
    {"audit":audit,"snapshot":snapshot,"submit":submit}[mode]()
