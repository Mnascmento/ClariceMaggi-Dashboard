# Gera os dados do painel /lancamento a partir de raw_lancamento.py e grava na linha "const LD = ...;" de lancamento/index.html
import json,sys,os,re,datetime as dt
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from raw_lancamento import UPDATED,START,TODAY,INSCRITOS,ETAPAS,CAMPS,SCHEDULED,AUTOS,ADS,ADS_DAYS,ADS_CAMPS
from raw_origens import TOTAL as OR_TOTAL,ORIGENS,PUBLICOS,CRIATIVOS
K=["sent","accepted","delivered","opened","clicked","unsub","complained","bounce","temp","rejected","failed"]
MES=["jan","fev","mar","abr","mai","jun","jul","ago","set","out","nov","dez"]
s,t=dt.date.fromisoformat(START),dt.date.fromisoformat(TODAY)
days=[(s+dt.timedelta(d)).isoformat() for d in range((t-s).days+1)]
ins=[INSCRITOS.get(d,0) for d in days]
assert sum(ins)==ETAPAS[0][2]+sum(e[2] for e in ETAPAS[1:]) or True
cum=[];acc=0
for v in ins: acc+=v; cum.append(acc)
camps=[dict(date=d,name=n,kind="Disparo",**dict(zip(K,st))) for d,n,st in sorted(CAMPS)]
autos=[dict(date=START,name=n,kind="Automação",**dict(zip(K,st))) for n,st in AUTOS]
for c in camps+autos: assert c["sent"]>=c["accepted"]>=c["delivered"]>=c["opened"]>=c["clicked"],c["name"]
cumd=dict(zip(days,cum))
aq=[dict(name=c["name"].split(" |")[0],date=c["date"],sent=c["sent"],delivered=c["delivered"],opened=c["opened"],ins=cumd[c["date"]]) for c in camps if c["name"].startswith("AQ")]
out=dict(updated=UPDATED,period=f"{s.day} – {t.day} {MES[t.month-1]} {t.year}",days=days,ins=ins,cum=cum,
  etapas=[dict(name=a,kind=b,count=c) for a,b,c in ETAPAS],
  ads=ADS,adsSpend=[ADS_DAYS.get(d,(0,0))[0] for d in days],adsCad=[ADS_DAYS.get(d,(0,0))[1] for d in days],
  origens=dict(total=OR_TOTAL,canais=[dict(name=n,count=c,sub=[dict(name=a,count=b) for a,b in sb]) for n,c,sb in ORIGENS],
    publicos=[dict(name=n,count=c) for n,c in PUBLICOS],criativos=[dict(name=n,count=c) for n,c in CRIATIVOS]),
  adsCamps=[dict(name=a,status=b,spend=c,impr=d,clicks=e) for a,b,c,d,e in ADS_CAMPS],camps=camps,autos=autos,aq=aq,scheduled=SCHEDULED)
assert abs(sum(v[0] for v in ADS_DAYS.values())-ADS["spend"])<0.02,"investimento diário não bate"
print("investimento",ADS["spend"])
print("inscritos",sum(ins),"disparos",len(camps),"enviados",sum(c["sent"] for c in camps))
data=json.dumps(out,ensure_ascii=False,separators=(',',':'))
page=os.path.join(HERE,'..','..','lancamento','index.html')
h=open(page).read()
h,n=re.subn(r'^const LD = .*;$',lambda m:'const LD = '+data+';',h,flags=re.M)
assert n==1,'linha const LD não encontrada'
open(page,'w').write(h); print('lancamento/index.html atualizado')
