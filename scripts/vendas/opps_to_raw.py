# Converte as respostas da busca de oportunidades do funil Black Friday (JSON salvos da operação
# search-opportunities-advanced, com ou sem o envelope "data") em scripts/vendas/raw_vendas.py.
# Uso: python3 -I scripts/vendas/opps_to_raw.py "DD/MM/AAAA HH:MM" pagina1.json pagina2.json ...
import json,sys,os,datetime as dt
HERE=os.path.dirname(os.path.abspath(__file__))
STAGES=[("a399ffc4-0e93-4cc7-9c28-9525241c9f19","Lead BF","lead"),("b0a63330-aa55-4be3-9f38-4550b3c8ec62","Carrinho abandonado","lead"),
        ("4f80d6be-5cfa-49d7-a44e-257f7e78090d","Comprou 1","buy"),("b772987a-8abf-4805-b84f-ef90dbee0484","Comprou 2","buy"),
        ("f82f4ff1-2c21-4dc4-a53c-0886b81ba237","Comprou 3","buy"),("dfa37f22-c9ff-467c-b1f5-1caf0ed767fc","Upgrade Completo","buy"),
        ("3693bb6a-d570-4b1f-9c9a-664b489e694d","Perdido/Reembolsado","refund")]
# Oportunidades criadas à mão depois da compra: usar a data real da venda na Hotmart (horário de Brasília)
DATA_VENDA={"8qdtPaMGlNYIiuO38aE1":"2026-11-13","pTI4suqjFtLk1HIi5pqo":"2026-11-14","zwChufKqdwJHwtWyWn3E":"2026-11-19","s1DNfKiNgCWH45IALSR2":"2026-11-28"}
updated=sys.argv[1]; opps={}; total=None
for f in sys.argv[2:]:
    d=json.load(open(f)); d=d.get('data',d)
    total=d.get('total',total)
    for o in d['opportunities']: opps[o['id']]=o
assert total is None or len(opps)==total, f"faltam páginas: {len(opps)} de {total}"
known={s[0] for s in STAGES}
unk={o['pipelineStageId'] for o in opps.values()}-known
assert not unk, f"etapa desconhecida: {unk}"
brt=lambda s: (dt.datetime.fromisoformat(s.replace('Z','+00:00'))-dt.timedelta(hours=3)).date().isoformat()
st={i:[0,0.0] for i,_,_ in STAGES}; days={}; noval=0
kind={i:k for i,_,k in STAGES}
for o in opps.values():
    v=float(o.get('monetaryValue') or 0); s=o['pipelineStageId']
    st[s][0]+=1; st[s][1]+=v
    if kind[s]=="buy":
        d=DATA_VENDA.get(o['id']) or brt(o['createdAt']); days.setdefault(d,[0,0.0]); days[d][0]+=1; days[d][1]+=v
        if not v: noval+=1
lines=["# Gerado por opps_to_raw.py — não editar à mão",f"UPDATED={updated!r}",
 "# etapas do funil Black Friday: (nome, tipo, quantidade, valor)",
 "STAGES="+repr([(n,k,st[i][0],round(st[i][1],2)) for i,n,k in STAGES]),
 "# vendas (oportunidades nas etapas de compra) por dia de entrada no funil: data -> [quantidade, valor]",
 "DAYS="+repr({d:[c,round(v,2)] for d,(c,v) in sorted(days.items())}),
 "# vendas sem valor preenchido",f"NOVAL={noval}"]
open(os.path.join(HERE,'raw_vendas.py'),'w').write("\n".join(lines)+"\n")
print(len(opps),"oportunidades;",sum(c for c,_ in days.values()),"vendas; valor",round(sum(v for _,v in days.values()),2),"; sem valor",noval)
