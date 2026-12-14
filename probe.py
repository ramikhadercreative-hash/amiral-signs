import urllib.request, urllib.parse, json, time

codes = [
 "A1a","A1b","A1c","A1d","A2","A3","A3a","A3b","A4","A6","A7","A8","A14","A17","A18","A19","A20","A21a","A21b","A23","A24",
 "B0","B1","B2a","B2b","B2c","B3","B3a","B4","B5a","B5b","B5c","B6a","B6d","B7a","B7b","B8",
 "B9a","B9b","B9c","B9d","B9e","B9f","B9g","B10a","B11","B12","B13","B13a","B14","B15","B16","B17","B18a","B18b","B18c","B19",
 "B21-1","B21-2","B21a1","B21a2","B21b","B21c1","B21c2","B21d1","B21d2","B21e","B21f",
 "B22a","B22b","B22c","B25","B26","B27","B29","B31","B33","B34","B34a","B35","B40","B41","B42","B43","B44","B45","B49","B50a",
 "C1a","C1b","C1c","C2","C3","C4a","C4b","C5","C6","C7","C12","C13a","C13b","C18","C20","C21a","C21b","C22","C107","C108",
 "CE1","CE2a","CE2b","CE3","CE4a","CE4b","CE4c","CE5","CE6","CE7",
 "C201","C207","C208","C209","C210","C211","C212","C213",
 "D1","D3","D6b","D7","D8","E1a","E1b","E1c","E1d","F1","F2","F2a","F3","G1","G1a","G1bis","G1abis","H1","H1bis","H2a","H2b","H2c","H2d",
]
vals = {"B11":["2,5m","2.5m"],"B12":["3,5m","3.5m"],"B13":["12t"],"B13a":["6t"],"B14":["50"],"B25":["30"],"B33":["60"],"B43":["30"],"B17":["70m"],"B10a":["10m"]}

def cand(code):
    ts=[f"File:France road sign {code}.svg", f"File:Panneau {code}.svg"]
    for v in vals.get(code,[]):
        ts.append(f"File:France road sign {code} ({v}).svg")
    return ts

def api(titles):
    q=urllib.parse.urlencode({"action":"query","titles":"|".join(titles),"prop":"imageinfo","iiprop":"url","format":"json"})
    for attempt in range(5):
        try:
            req=urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+q, headers={"User-Agent":"signs-book/1.0 educational project"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            print("HTTP",e.code,"retry"); time.sleep(3*(attempt+1))
    raise RuntimeError("api fail")

found={}; missing=[]
# batches of 8 codes (<= ~24 titles)
for i in range(0,len(codes),8):
    batch=codes[i:i+8]
    all_t=[]
    mp={}
    for c in batch:
        for t in cand(c):
            all_t.append(t); mp[t]=c
    data=api(all_t)
    pages=data.get("query",{}).get("pages",{})
    for p in pages.values():
        if "missing" not in p and "imageinfo" in p:
            code=mp.get(p["title"]) or mp.get("File:"+p["title"])
            if code and code not in found:
                found[code]=(p["title"], p["imageinfo"][0]["url"])
    for c in batch:
        print(c, "OK "+found[c][0] if c in found else "MISS")
    time.sleep(0.4)

missing=[c for c in codes if c not in found]
json.dump({"found":found,"missing":missing}, open("probe_result.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("FOUND",len(found),"MISSING",missing)
