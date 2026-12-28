"""Packs the draft site into one file, ../draft-preview.html, that can be shared as a private preview.
Run: python3 build.py --draft && python3 preview.py"""
import base64, json, os, re
from posixpath import normpath, join, dirname
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "draft")
rd = lambda p, m="r": open(os.path.join(D, p), m).read()
pages = {}
for d, _, fs in os.walk(D):
    for f in fs:
        if not f.endswith(".html"): continue
        p = os.path.relpath(os.path.join(d, f), D).replace(os.sep, "/")
        s = rd(p)
        def fix(m):
            a, u = m.group(1), m.group(2)
            if re.match(r"https?:|tel:|mailto:", u): return m.group(0)
            if u.startswith("#"): return f'{a}="#{p[:-5]}" data-go="{p}{u}"'
            path, rest = re.match(r"([^?#]*)(.*)", u).groups()
            t = normpath(join(dirname(p), path))
            if t.startswith("assets/"): return f'{a}="{t}"'
            return f'{a}="#{t[:-5].replace("/", "-")}" data-go="{t}{rest}"'
        body = s[s.index("<body"):]; body = body[body.index(">")+1:body.rindex("<script src=")]
        body = re.sub(r'<script src=.*?</script>', '', body)
        pages[p] = [re.search(r"<title>(.*?)</title>", s).group(1), re.sub(r'\b(href|src)="([^"]*)"', fix, body)]
idx = pages["index.html"][1]
i, j = idx.index("<main"), idx.index("</main>") + 7
shell = [idx[:i], idx[j:]]
pages = {k: [t, b[b.index("<main"):b.index("</main>") + 7]] for k, (t, b) in pages.items()}
uri = lambda f, t: f"data:{t};base64," + base64.b64encode(rd("assets/" + f, "rb")).decode()
img = {"assets/logo.png": uri("logo.png", "image/png"), "assets/logo-white.png": uri("logo-white.png", "image/png"), "assets/house.svg": uri("house.svg", "image/svg+xml")}
js = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
router = '''{
const P=%s,S=%s,I=%s,boot=()=>{%s
};
const key=k=>k.slice(0,-5).replaceAll("/","-"),byHash={};for(const k in P)byHash[key(k)]=k;
let cur="";
function show(to,push){const m=to.match(/^([^?#]*)(\\?[^#]*)?(#.*)?$/),p=P[m[1]]?m[1]:"404.html";
  if(p!==cur||m[2]){cur=p;window.TECTORA_QUERY=m[2]||"";document.title=P[p][0].replace(/&amp;/g,"&");document.body.innerHTML=S[0]+P[p][1]+S[1];
    document.querySelectorAll("img").forEach(e=>{const s=e.getAttribute("src");if(I[s])e.src=I[s]});
    const map=document.getElementById("map");if(map)map.insertAdjacentHTML("afterend",'<p class="note" style="margin-top:8px">Street names and roads show on the live site, not in this preview.</p>');
    boot();}
  if(push)try{history.pushState(null,"","#"+key(p))}catch(e){}
  const t=m[3]&&document.getElementById(m[3].slice(1));if(t)t.scrollIntoView();else scrollTo({top:0,behavior:"instant"});}
document.addEventListener("click",e=>{const a=e.target.closest("a[data-go]");if(a&&!e.ctrlKey&&!e.metaKey){e.preventDefault();show(a.dataset.go,true)}});
const load=()=>show(byHash[location.hash.slice(1)]||"index.html");
addEventListener("popstate",load);load();}''' % (js(pages), js(shell), js(img), rd("assets/main.js"))
# links written by main.js (energy check, postcode checker) use data-quote
router = router.replace("box.dataset.quote+'\">Get a quote", "'#quote\" data-go=\"quote.html\">Get a quote").replace("quiz.dataset.quote+'?service='+encodeURIComponent(r[0])+'\"", "'#quote\" data-go=\"quote.html?service='+encodeURIComponent(r[0])+'\"")
assert "box.dataset.quote+" not in router and "quiz.dataset.quote+" not in router
out = f'''<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>Tectora website draft</title>
<meta name="claude:search" content="Clickable draft of a building services website with service categories, pages for each type of client, an AI setup page for builders, a price guide and enquiry forms that do not send. Orange boxes mark details to fill in. Green and white, with a section drawing of a house.">
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css"><style>:root{{color-scheme:light}}{rd("assets/style.css")}</style></head><body data-draft><p style="padding:40px">Loading the draft</p>
<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script><script>{rd("assets/areas.js")}{rd("assets/coverage.js")}</script><script>{router}</script></body></html>'''
open(os.path.join(D, "..", "draft-preview.html"), "w", encoding="utf-8").write(out)
print(len(pages), "pages,", len(out)//1024, "KB")
