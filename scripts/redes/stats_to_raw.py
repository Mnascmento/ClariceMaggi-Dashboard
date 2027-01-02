# Gera scripts/redes/raw_redes.py a partir das respostas de get-statistics.
# Uso: python3 -I scripts/redes/stats_to_raw.py AAAA-MM-DD(ontem) c7.json p7.json c30.json p30.json c90.json p90.json
#  cN = chamada com currentRange+prevRange; pN = chamada só do período anterior (currentRange = período anterior).
import json,sys,os
from datetime import date,timedelta as T
O=date.fromisoformat(sys.argv[1]); F=sys.argv[2:]
MES=["jan","fev","mar","abr","mai","jun","jul","ago","set","out","nov","dez"]; DS=["seg","ter","qua","qui","sex","sáb","dom"]
NETS=["facebook","instagram","tiktok","pinterest","youtube"]
def load(f): return json.load(open(f))["data"]["results"]
def d1(d): return f"{d.day} {MES[d.month-1]}"
def rng(a,b):
    if a==b: return d1(a)
    if a.month==b.month: return f"{a.day}–{b.day} {MES[b.month-1]}"
    return f"{d1(a)}–{d1(b)}"
def per(a,b):
    if a.year!=b.year: return f"{d1(a)} {a.year} – {d1(b)} {b.year}"
    return (f"{a.day} – {b.day} {MES[b.month-1]} {b.year}" if a.month==b.month else f"{d1(a)} – {d1(b)} {b.year}")
def buckets(a,b,unit):
    out=[];d=a
    while d<=b:
        if unit=="dia": e=d
        elif unit=="semana": e=min(b,d+T(6-d.weekday()))
        else:
            nm=date(d.year+(d.month==12),d.month%12+1,1); e=min(b,nm-T(1))
        out.append((d,e)); d=e+T(1)
    return out
def ch(x): return x if isinstance(x,str) else ("%.2f"%x if x else 0)
def num(x): return x
R={}
for key,n,unit,label,(cf,pf) in [("7",7,"dia","7 dias",F[0:2]),("30",31,"semana","30 dias",F[2:4]),("90",90,"mês","90 dias",F[4:6])]:
    a=O-T(n-1); pb=a-T(1); pa=pb-T(n-1)
    c=load(cf); p=load(pf); bk=buckets(a,O,unit)
    if unit=="dia": weeks=[f"{DS[d.weekday()]} {d.day}" for d,_ in bk]; part=[0]*(len(bk)-1)+[1]
    elif unit=="semana":
        weeks=[rng(x,y) for x,y in bk]; part=[int((y-x).days<6) for x,y in bk]; part[-1]=1
    else:
        weeks=[MES[x.month-1] if (x.day==1 and (y+T(1)).day==1) else rng(x,y) for x,y in bk]
        part=[int(not(x.day==1 and (y+T(1)).day==1)) for x,y in bk]; part[-1]=1
    assert len(c["dayRange"])==len(bk),(key,c["dayRange"],weeks)
    B=c["breakdowns"]; PT=c["platformTotals"]; PP=c["postPerformance"]["posts"]; L=len(bk)
    def g(d,net,default): return (d or {}).get(net,default)
    nets={}
    for net in NETS:
        po=g(B["posts"]["platforms"],net,{"value":0,"change":"-100.00"}); im=g(B["impressions"]["platforms"],net,{"value":0,"change":0})
        re_=g(B["reach"]["platforms"],net,{"value":0,"change":"-100.00"}); en=g(B["engagement"],net,{"likes":0,"comments":0,"shares":0,"change":"-100.00"})
        s=lambda k: (g(PT[k],net,{}) or {}).get("series") or [0]*L
        fol=(g(PT["followers"],net,{}) or {}).get("total",0)
        nets[net]=[(po["value"],ch(po["change"])),(im["value"],ch(im["change"])),(re_["value"],ch(re_["change"])),
                   (en["likes"],en["comments"],en["shares"],ch(en["change"])),fol,s("impressions"),s("followers"),s("likes"),g(PP,net,None) or [0]*L]
    pB=p["breakdowns"]; pPT=p["platformTotals"]
    pn={}
    for net in NETS:
        e=g(pB["engagement"],net,{"likes":0,"comments":0,"shares":0})
        pn[net]=(g(pB["posts"]["platforms"],net,{"value":0})["value"],g(pB["impressions"]["platforms"],net,{"value":0})["value"],g(pB["reach"]["platforms"],net,{"value":0})["value"],
                 e["likes"],e["comments"],e["shares"],(g(pPT["followers"],net,{}) or {}).get("total",0))
    t=c["totals"]; pt=p["totals"]
    R[key]=dict(label=label,unit=unit,period=per(a,O),prevtxt=per(pa,pb),weeks=weeks,partial=part,
        tot=dict(posts=(t["posts"],ch(B["posts"]["totalChange"])),impr=(t["impressions"],ch(B["impressions"]["totalChange"])),reach=(B["reach"]["total"],ch(B["reach"]["totalChange"])),
                 likes=t["likes"],comments=t["comments"],followers=t["followers"]),
        n=nets,prev=dict(tot=dict(posts=pt["posts"],impr=pt["impressions"],reach=pB["reach"]["total"],likes=pt["likes"],comments=pt["comments"],followers=pt["followers"]),n=pn))
    print(key,R[key]["period"],"|",R[key]["prevtxt"],weeks,part)
HERE=os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE,"raw_redes.py"),"w") as f:
    f.write("# Dados brutos do painel de redes sociais (get-statistics), gerados por stats_to_raw.py. Formato por rede:\n")
    f.write("# [(posts,ch),(impr,ch),(reach,ch),(likes,comments,shares,engCh),followers,s_impr,s_fol,s_likes,s_posts]\n# prev: (posts,impr,reach,likes,comments,shares,followers)\n")
    f.write("R="+repr(R)+"\n")
print("raw_redes.py gravado")
