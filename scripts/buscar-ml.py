import json,urllib.request,urllib.parse,re,os
links=[l.strip() for l in open('links-ml.txt') if l.strip().startswith('http')]
out=[]
for link in links:
    try:
        u='https://api.microlink.io/?url='+urllib.parse.quote(link,safe='')
        d=json.load(urllib.request.urlopen(u,timeout=30)).get('data',{})
        t=re.sub(r'\s*-\s*R\$.*$','',d.get('title','')).strip()
        m=re.search(r'R\$\s*([\d.]+,\d{2})',d.get('title',''))
        if t: out.append({'titulo':t,'preco':m.group(1) if m else '','foto':(d.get('image') or {}).get('url',''),'link':link})
    except Exception as e: print(link,e)
os.makedirs('docs',exist_ok=True)
json.dump(out,open('docs/ml.json','w'),ensure_ascii=False)
print(len(out))
