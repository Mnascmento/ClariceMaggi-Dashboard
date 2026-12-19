# Gera a linha `const PERIODS = ...;` e o `updated:` do index.html (painel de redes) a partir de raw_redes.py
# Uso: python3 -I scripts/redes/build_redes.py DD/MM/AAAA [arquivo_posts.json AAAA-MM-DD]
import json,sys,os,re,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('raw',os.path.join(HERE,'raw_redes.py')); raw=importlib.util.module_from_spec(spec); spec.loader.exec_module(raw)
NETS=[("instagram","Instagram","@claricemaggi.arquiteta","#8E3B46"),("facebook","Facebook","Clarice Maggi Arquiteta","#3A73B0"),
      ("tiktok","TikTok","@claricemaggiarquiteta","#C8892B"),("youtube","YouTube","@claricemaggiarquitetura4916","#B05C9A"),
      ("pinterest","Pinterest","@claricemaggiarquiteta","#5C9A47")]
NULL={"youtube":["impr","imprCh"],"tiktok":["reach","reachCh"],"pinterest":["reach","reachCh","engCh"]}
f=lambda c: float(c)
out={}
for k,p in raw.R.items():
    n=len(p["weeks"]); assert len(p["partial"])==n
    nets=[]; shares=0; pshares=0
    for key,name,handle,color in NETS:
        r=p["n"][key]; pv=p["prev"]["n"][key]
        (po,poc),(im,imc),(re_,rec),(li,co,sh,ec),fol,si,sf,sl,sp=r
        for s in (si,sf,sl,sp): assert len(s)==n,(k,key)
        d=dict(key=key,name=name,handle=handle,color=color,posts=po,postsCh=f(poc),impr=im,imprCh=f(imc),reach=re_,reachCh=f(rec),
               likes=li,comments=co,shares=sh,engCh=f(ec),followers=fol,s=dict(impr=si,fol=sf,likes=sl,posts=sp),
               prev=dict(zip(["posts","impr","reach","likes","comments","shares","followers"],pv)))
        for z in NULL.get(key,[]):
            d[z]=None
            if z in d["prev"]: d["prev"][z]=None
        shares+=sh; pshares+=pv[5]; nets.append(d)
    t=p["tot"]; pt=p["prev"]["tot"]
    total=dict(posts=t["posts"][0],postsCh=f(t["posts"][1]),impr=t["impr"][0],imprCh=f(t["impr"][1]),reach=t["reach"][0],reachCh=f(t["reach"][1]),
               likes=t["likes"],comments=t["comments"],shares=shares,followers=t["followers"],
               prev=dict(posts=pt["posts"],impr=pt["impr"],reach=pt["reach"],likes=pt["likes"],comments=pt["comments"],shares=pshares,followers=pt["followers"]))
    ig=nets[0]; calc=round((ig["impr"]/ig["prev"]["impr"]-1)*100,2)
    assert abs(calc-ig["imprCh"])<0.05,(k,'checagem IG',calc,ig["imprCh"])
    out[k]=dict(label=p["label"],unit=p["unit"],period=p["period"],prevPeriod=p["prevtxt"],weeks=p["weeks"],partial=[bool(x) for x in p["partial"]],nets=nets,total=total)
    print(k,'ok IG',calc)
page=os.path.join(HERE,'..','..','index.html'); h=open(page).read()
h,a=re.subn(r'^const PERIODS = .*;$',lambda m:'const PERIODS = '+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';',h,flags=re.M)
h,c=re.subn(r'updated: "[^"]*"','updated: "%s"'%sys.argv[1],h)
b=1
if len(sys.argv)>3:
    posts=open(sys.argv[2]).read().strip(); assert json.loads(posts)
    h,b=re.subn(r'^const POSTS = .*;$',lambda m:'const POSTS = {"ref":"%s","items":%s};'%(sys.argv[3],posts),h,flags=re.M)
assert a==1 and c==1 and b==1,(a,b,c)
open(page,'w').write(h); print('index.html atualizado')
