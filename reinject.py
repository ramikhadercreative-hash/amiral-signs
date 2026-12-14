import re, os
s=open('index.html',encoding='utf-8').read()
snippet=open('book_snippet.js',encoding='utf-8').read()
pat=re.compile(r'const BOOK_SIGNS = \[.*?\n        \];',re.S)
assert pat.search(s)
s2=pat.sub('const BOOK_SIGNS = [\n'+snippet+'        ];',s,count=1)
open('index.html','w',encoding='utf-8').write(s2)
files=sorted(set(re.findall(r'assets_book/[A-Za-z0-9._-]+',s2)))
missing=[f for f in files if not os.path.exists(f)]
print('refs',len(files),'missing',missing)
m=re.search(r'<script>(.*?)</script>',s2,re.S)
open('check.js','w',encoding='utf-8').write(m.group(1))
# QA page 2: codes from draw_missing not yet visually checked + fixed ones
codes=['A21b','B9c','B27','C21a','C22','C1b','CE5','CE6','A6','A24','B17','B18a','B34','B34a','C201','C209','C210','C211','C212','C213','D1','D3','D6b','D7','D8','E1a','E1b','E1c','E1d','F1','F2','F2N7','F2a','F3','G1','G1a','G1bis','G1abis','H1','H1bis','H2a','H2b','H2c','H2d']
cells=''.join(f'<figure style="margin:4px;text-align:center"><img style="width:100%" src="assets_book/{c}.svg"><figcaption style="font-family:Arial;font-size:15px;font-weight:bold">{c}</figcaption></figure>' for c in codes if os.path.exists(f'assets_book/{c}.svg'))
html='<html><body style="margin:0;background:white"><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:4px">'+cells+'</div></body></html>'
open('qa2.html','w',encoding='utf-8').write(html)
print('qa2 written, cells:',cells.count('<figure'))
