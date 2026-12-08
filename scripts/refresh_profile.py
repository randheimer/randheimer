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
def esc(v):
    return html.escape(str(v), quote=True)

def text(x, y, value, size=14, color="#aab8ca", weight=400):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}">{esc(value)}</text>'

def rect(x,y,w,h,fill,rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'

def save(name,w,h,body,aria):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(aria)}"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="#111722" stroke="#303b4e"/>{body}</svg>\n'
    (ASSETS/name).write_text(svg,encoding="utf-8")

def project_card(index,r):
    name=r["name"]
    title=name if len(name)<=31 else name[:30]+"…"
    detail=r["language"] or "Repository"
    stars=r["stargazers_count"]
    if stars: detail += f"  ·  {stars} " + ("star" if stars==1 else "stars")
    body=rect(15,18,3,64,"#a99af4",1.5)+text(31,35,"PUBLIC REPOSITORY",10,"#9fadd0",700)+text(31,59,title,16 if len(title)>25 else 21,"#edf1fa",700)+text(31,81,detail,13)+text(398,59,"↗",19,"#a99af4",700)
    save(f"project-{index}.svg",440,100,body,name)

def main():
    profile=api(f"/users/{USER}")
    public=[r for r in pages(f"/users/{USER}/repos?type=owner") if not r["private"]]
    active=[r for r in public if not r["fork"] and not r["archived"] and r["name"].lower()!=USER]
    languages=collections.Counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for counts in pool.map(lambda r:api(f"/repos/{USER}/{r['name']}/languages"),active):
            languages.update(counts)
    items=[("Repositories",len(public)),("Stars",sum(r["stargazers_count"] for r in public if not r["fork"])),("Forks",sum(r["forks_count"] for r in public if not r["fork"])),("Followers",profile["followers"])]
    body=text(26,35,"PUBLIC GITHUB ACTIVITY",13,"#b6a4ff",700)
    for i,(name,value) in enumerate(items):
        x=26+i*216
        body+=text(x,91,value,37,"#f1f5f9",700)+text(x,115,name,15)
    body+='<path d="M26 137H874" stroke="#303b4e" stroke-width="1"/>'+text(26,165,"LANGUAGE DISTRIBUTION",13,"#b6a4ff",700)
    palette=["#b6a4ff","#62bde4","#e7ab78","#7dceb5","#d895ba","#8292ab"]
    top=languages.most_common(5)
    total=sum(languages.values())
    if total and len(languages)>5: top.append(("Other",total-sum(v for _,v in top)))
    x=26
    if total:
        for i,(name,v) in enumerate(top):
            w=848*v/total
            body+=rect(round(x,3),181,round(w,3),10,palette[i])
            x+=w
            lx=26+(i%3)*289
            ly=213+(i//3)*34
            body+=rect(lx,ly,9,9,palette[i],2)+text(lx+17,ly+9,f"{name[:20]}  ·  {100*v/total:.1f}%",15,"#dbe4f2",500)
    else:
        body+=text(26,222,"No language data available")
    save("stats.svg",900,282,body,"Public GitHub activity and languages by code size")
    featured=sorted(active,key=lambda r:(r["stargazers_count"],r["pushed_at"] or ""),reverse=True)[:6]
    lines=["<!-- projects:start -->",'<div align="center">']
    for i,r in enumerate(featured,1):
        project_card(i,r)
        name=esc(r["name"])
        lines.append(f'  <a href="https://github.com/{USER}/{name}"><img width="49%" src="./assets/project-{i}.svg" alt="{name}" /></a>')
    lines+=["</div>","<!-- projects:end -->"]
    path=ROOT/"README.md"
    readme=path.read_text(encoding="utf-8")
    a=readme.index("<!-- projects:start -->")
    b=readme.index("<!-- projects:end -->")+len("<!-- projects:end -->")
    path.write_text(readme[:a]+"\n".join(lines)+readme[b:],encoding="utf-8")

if __name__=="__main__":
    main()
