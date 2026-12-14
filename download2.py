import urllib.request, json, os, time
data=json.load(open("probe_result.json",encoding="utf-8"))
os.makedirs("assets_book",exist_ok=True)
def thumb(url,w=960):
    url=url.split("?")[0]; parts=url.split('/'); i=parts.index('commons')
    return '/'.join(parts[:i+1]+['thumb']+parts[i+1:])+ f'/{w}px-'+parts[-1]+'.png'
ok=0; fail=[]
for code,(title,url) in data["found"].items():
    dest=f"assets_book/{code}.png"
    if os.path.exists(dest) and os.path.getsize(dest)>1000:
        ok+=1; continue
    for attempt in range(4):
        try:
            req=urllib.request.Request(thumb(url), headers={"User-Agent":"signs-book/1.0 educational project"})
            with urllib.request.urlopen(req,timeout=60) as r: body=r.read()
            open(dest,"wb").write(body); ok+=1; print(code,len(body)); break
        except Exception as e:
            print(code,"try",attempt,e); time.sleep(2*(attempt+1))
    else:
        fail.append(code)
    time.sleep(0.5)
print("OK",ok,"FAIL",fail)
