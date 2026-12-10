# Gera os dados do painel /vendas (campanha Black Friday) e grava a linha "const BF = ...;" de vendas/index.html
import json,sys,os,re,datetime as dt
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from raw_vendas import UPDATED,STAGES,DAYS,NOVAL
from raw_produtos import REPORT,PRODUTOS,ADS_NOV
MES=["jan","fev","mar","abr","mai","jun","jul","ago","set","out","nov","dez"]
ds=sorted(DAYS); s=dt.date.fromisoformat(ds[0])
e=dt.datetime.strptime(UPDATED[:10],"%d/%m/%Y").date()
days=[(s+dt.timedelta(i)).isoformat() for i in range((e-s).days+1)]
cnt=[DAYS.get(d,[0,0])[0] for d in days]; val=[DAYS.get(d,[0,0])[1] for d in days]
buy=[x for x in STAGES if x[1]=="buy"]
assert sum(cnt)==sum(x[2] for x in buy), "dias e etapas não batem"
per=f"{s.day} {MES[s.month-1]} – {e.day} {MES[e.month-1]} {e.year}" if s.month!=e.month else f"{s.day} – {e.day} {MES[e.month-1]} {e.year}"
out=dict(updated=UPDATED,period=per,days=days,cnt=cnt,val=val,noval=NOVAL,
  stages=[dict(name=n,kind=k,count=c,value=v) for n,k,c,v in STAGES],
  report=REPORT,ads=ADS_NOV,produtos=[dict(name=n,qty=q,value=v) for n,q,v in PRODUTOS])
print("vendas",sum(cnt),"valor",round(sum(val),2),"dias",len(days))
data=json.dumps(out,ensure_ascii=False,separators=(',',':'))
page=os.path.join(HERE,'..','..','vendas','index.html')
h=open(page).read()
h,n=re.subn(r'^const BF = .*;$',lambda m:'const BF = '+data+';',h,flags=re.M)
assert n==1,'linha const BF não encontrada'
open(page,'w').write(h); print('vendas/index.html atualizado')
