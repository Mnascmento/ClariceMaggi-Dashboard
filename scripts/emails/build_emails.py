# Gera os dados do painel /emails a partir de raw_emails.py e grava na linha "const ED = ...;" de emails/index.html
import json,sys,os,re,datetime as dt
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from raw_emails import UPDATED,TODAY,CAMPS,SCHEDULED,AUTOS,SUBS
K=["sent","accepted","delivered","opened","clicked","unsub","complained","bounce","temp","rejected","failed"]
MES=["jan","fev","mar","abr","mai","jun","jul","ago","set","out","nov","dez"]
def d(s): return dt.date.fromisoformat(s)
def txt(a,b):
    if a.year!=b.year: return f"{a.day} {MES[a.month-1]} {a.year} – {b.day} {MES[b.month-1]} {b.year}"
    if a.month==b.month: return f"{a.day} – {b.day} {MES[b.month-1]} {b.year}"
    return f"{a.day} {MES[a.month-1]} – {b.day} {MES[b.month-1]} {b.year}"
def rec(st): return dict(zip(K,st))
def agg(rows):
    t={k:0 for k in K}
    for r in rows:
        for k in K: t[k]+=r[k]
    t["n"]=len(rows); return t
end=d(TODAY); out={"updated":UPDATED,"scheduled":SCHEDULED,"periods":{},
  "autos":[dict(name=n,active=a,**rec(s)) for n,a,s in AUTOS]}
camps=[dict(date=c[0],name=c[1],**rec(c[2])) for c in CAMPS]
for c in camps:
    assert c["sent"]>=c["accepted"]>=c["delivered"]>=c["opened"]>=c["clicked"],c["name"]
for k,days in (("7",7),("30",30),("90",90)):
    s=end-dt.timedelta(days=days-1); pe=s-dt.timedelta(days=1); ps=pe-dt.timedelta(days=days-1)
    cur=[c for c in camps if s<=d(c["date"])<=end]; prev=[c for c in camps if ps<=d(c["date"])<=pe]
    cur.sort(key=lambda c:c["date"])
    out["periods"][k]=dict(label=f"{days} dias",period=txt(s,end),prevPeriod=txt(ps,pe),
      camps=cur,tot=agg(cur),prev=agg(prev),subs=SUBS[k][0],subsPrev=SUBS[k][1])
    print(k,len(cur),"disparos",out["periods"][k]["tot"]["sent"],"enviados; anterior",len(prev))
data=json.dumps(out,ensure_ascii=False,separators=(',',':'))
page=os.path.join(HERE,'..','..','emails','index.html')
h=open(page).read()
h,n=re.subn(r'^const ED = .*;$',lambda m:'const ED = '+data+';',h,flags=re.M)
assert n==1,'linha const ED não encontrada'
open(page,'w').write(h); print('emails/index.html atualizado')
