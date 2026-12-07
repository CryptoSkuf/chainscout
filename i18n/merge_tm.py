import json,glob,os
for lang in ("hi","tr"):
    p=f"tm_{lang}.json"
    tm=json.load(open(p,encoding="utf-8")) if os.path.exists(p) else {}
    n=0
    for f in sorted(glob.glob(f"done/{lang}_p1_*.json")):
        d=json.load(open(f,encoding="utf-8"))
        for k,v in d.items():
            if v and v.strip(): tm[k]=v; n+=1
    json.dump(tm,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=0,sort_keys=True)
    print(lang,n,len(tm))
