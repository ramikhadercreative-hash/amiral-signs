import urllib.request, json, os, time
data=json.load(open("probe_result.json",encoding="utf-8"))
os.makedirs("assets_book",exist_ok=True)
for code,(title,url) in data["found"].items():
    url=url.split("?")[0]
    dest=f"assets_book/{code}.svg"
    if os.path.exists(dest) and os.path.getsize(dest)>200:
        continue
    req=urllib.request.Request(url, headers={"User-Agent":"signs-book/1.0 educational project"})
    try:
        with urllib.request.urlopen(req,timeout=60) as r:
            body=r.read()
        open(dest,"wb").write(body)
        print(code,len(body))
    except Exception as e:
        print(code,"FAIL",e)
    time.sleep(0.25)
print("done", len(os.listdir("assets_book")))
