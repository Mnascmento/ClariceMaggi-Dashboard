# Gera os dados do painel /vendas a partir de raw_vendas.py e grava na linha "const VD = ...;" de vendas/index.html
import json,sys,os,re
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from raw_vendas import P, UPDATED
FUN=[dict(key="bf",name="Black Friday 2026",color="#8E3B46",
      stages=[("Lead BF","lead"),("Carrinho abandonado","lead"),("Comprou 1","buy"),("Comprou 2","buy"),("Comprou 3","buy"),("Upgrade Completo","buy"),("Perdido/Reembolsado","refund")]),
     dict(key="di",name="Decoração Inteligente – DEZ26",color="#C8892B",
      stages=[("Inscritos","lead"),("Follow-Up","lead"),("Recuperação","lead"),("Compra Aprovada","buy"),("Reembolso","refund")])]
AK=["spend","impr","reach","clicks","link","lpv","cad","leads","conv","chk","buy"]
out={"updated":UPDATED,"periods":{}}
for k,p in P.items():
    n=len(p["weeks"])
    for s in p["ads_s"].values(): assert len(s)==n,(k,'ads_s')
    assert len(p["crm"])==n and len(p["partial"])==n,(k,'crm')
    ads=dict(zip(AK,p["ads"])); ads["prev"]=dict(zip(AK,p["ads_prev"])); ads["s"]=p["ads_s"]
    funs=[]
    for f in FUN:
        r=p["fun"][f["key"]]; assert len(r["c"])==len(f["stages"])
        st=[dict(name=s[0],kind=s[1],count=r["c"][i],value=r["v"][i],prevCount=r["prev_c"][i],prevValue=r["prev_v"][i]) for i,s in enumerate(f["stages"])]
        def agg(key,kind=None): return sum(x[key] for x in st if kind is None or x["kind"]==kind)
        funs.append(dict(key=f["key"],name=f["name"],color=f["color"],stages=st,
          opps=agg("count"),orders=agg("count","buy"),refunds=agg("count","refund"),value=agg("value"),orderValue=agg("value","buy"),
          prev=dict(opps=agg("prevCount"),orders=agg("prevCount","buy"),refunds=agg("prevCount","refund"),value=agg("prevValue"),orderValue=agg("prevValue","buy"))))
    out["periods"][k]=dict(label=p["label"],unit=p["unit"],period=p["period"],prevPeriod=p["prevtxt"],weeks=p["weeks"],partial=[bool(x) for x in p["partial"]],
      ads=ads,crm=dict(leads=sum(p["crm"]),prev=p["crm_prev"],s=p["crm"]),funnels=funs,
      camps=[dict(name=c[0],status=c[1],spend=c[2],impr=c[3],clicks=c[4]) for c in p["camps"]])
    print(k,"leads",sum(p["crm"]),"spend",ads["spend"],"orders",[f["orders"] for f in funs])
data=json.dumps(out,ensure_ascii=False,separators=(',',':'))
page=os.path.join(HERE,'..','..','vendas','index.html')
h=open(page).read()
h,n=re.subn(r'^const VD = .*;$',lambda m:'const VD = '+data+';',h,flags=re.M)
assert n==1,'linha const VD não encontrada'
open(page,'w').write(h); print('vendas/index.html atualizado')
