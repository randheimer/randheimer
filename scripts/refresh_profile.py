import os, json, urllib.request, collections, html, concurrent.futures
from pathlib import Path
from datetime import datetime, timezone

USER = "randheimer"
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)
def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={"Accept":"application/vnd.github+json","Authorization":"Bearer "+os.environ["GH_TOKEN"],"User-Agent":"profile-refresh","X-GitHub-Api-Version":"2022-11-28"})
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)
def pages(path):
    result = []
    for page in range(1, 100):
        batch = api(path + ("&" if "?" in path else "?") + f"per_page=100&page={page}")
        result.extend(batch)
        if len(batch) < 100:
            return result
    raise RuntimeError("Pagination limit reached")
def esc(v): return html.escape(str(v), quote=True)
def label(x,y,v,size=13,color="#c2cce2",weight="normal"):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}">{esc(v)}</text>'
def rect(x,y,w,h,color,rx=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{color}"/>'
def svg(name,title,w,h,body):
    data = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="10" fill="#101722" stroke="#35405a"/>{label(20,32,title,17,"#f1f5f9","bold")}{body}</svg>\n'
    (ASSETS / name).write_text(data,encoding="utf-8")
def main():
    profile = api(f"/users/{USER}")
    public = [r for r in pages(f"/users/{USER}/repos?type=owner") if not r["private"]]
    active = [r for r in public if not r["fork"] and not r["archived"] and r["name"].lower()!=USER]
    languages = collections.Counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for counts in pool.map(lambda r:api(f"/repos/{USER}/{r['name']}/languages"), active):
            languages.update(counts)
    items = [("Public repositories",len(public)),("Stars earned",sum(r["stargazers_count"] for r in public if not r["fork"])),("Repository forks",sum(r["forks_count"] for r in public if not r["fork"])),("Followers",profile["followers"])]
    body = ""
    for i,(name,value) in enumerate(items):
        x=20+(i%2)*210; y=83+(i//2)*71
        body += label(x,y,value,29,"#b8a2ff","bold")+label(x,y+21,name,12)
    body += label(20,207,"Public GitHub data",11,"#8b9ab2")
    svg("stats.svg","GitHub stats",440,220,body)
    palette=["#a78bfa","#48bce3","#f3ac6e","#77d6ba","#f18caa","#a5b4ce"]
    top=languages.most_common(5); total=sum(languages.values())
    if total and len(languages)>5: top.append(("Other",total-sum(v for _,v in top)))
    body=""
    x=20
    if total:
        for i,(name,v) in enumerate(top):
            w=400*v/total
            body+=rect(round(x,2),48,round(w,2),9,palette[i],0); x+=w
            lx=20+(i%2)*210; ly=87+(i//2)*36
            body+=rect(lx,ly-9,9,9,palette[i])+label(lx+15,ly,f"{name[:19]} {100*v/total:.1f}%",12)
    else: body+=label(20,85,"No language data available")
    body+=label(20,207,"Code bytes · active original public repositories",11,"#8b9ab2")
    svg("languages.svg","Top languages",440,220,body)
    recent=sorted(active,key=lambda r:r["pushed_at"] or "",reverse=True)[:6]
    body=""
    for i,r in enumerate(recent):
        x=20+(i%3)*293; y=73+(i//3)*53
        body+=label(x,y,r["name"][:31],14,"#dbe6f8","bold")+label(x,y+20,"Last push: "+(r["pushed_at"] or "Unknown")[:10],12,"#8b9ab2")
    svg("activity.svg","Recent public repository activity",900,162,body)
    featured=sorted(active,key=lambda r:(r["stargazers_count"],r["pushed_at"] or ""),reverse=True)[:6]
    lines=["<!-- projects:start -->","| Project | Language | Stars |","| --- | --- | ---: |"]
    for r in featured:
        name=r["name"]
        lines.append(f"| [{name}](https://github.com/{USER}/{name}) | {r['language'] or '—'} | {r['stargazers_count']} |")
    lines.append("<!-- projects:end -->")
    path=ROOT/"README.md"
    readme=path.read_text(encoding="utf-8")
    a=readme.index("<!-- projects:start -->"); b=readme.index("<!-- projects:end -->")+len("<!-- projects:end -->")
    path.write_text(readme[:a]+"\n".join(lines)+readme[b:],encoding="utf-8")
if __name__=="__main__":
    main()
