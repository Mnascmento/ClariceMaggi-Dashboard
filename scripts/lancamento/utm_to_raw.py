# Gera scripts/lancamento/raw_origens.py (ranking de origem dos inscritos do DI-DEZ26) a partir das respostas
# da busca de contatos (search-contacts-advanced com a tag "di-dez26-inscrita", JSON com ou sem o envelope "data").
# A origem vem dos campos da pasta de rastreamento do contato (utm_source, utm_medium, utm_content).
# Também aceita páginas da busca de oportunidades do funil (search-opportunities-advanced): nesse caso a origem vem das
# UTMs em "attributions" — a última atribuição com utm_source; se não houver, a primeira. Não misture os dois formatos.
# Uso: python3 -I scripts/lancamento/utm_to_raw.py pagina1.json pagina2.json ...
import json,sys,os,collections
HERE=os.path.dirname(os.path.abspath(__file__))
PIPE="hIpF0Yc4sLmqIEjhODQI"
F={'KdNOFjJ3wHzp2OQMi0zp':'src','maKBwvAWy5oUXmupwZuV':'med','06vDm4SNnUeOv03ei00c':'camp','23mvzmjazXVMsz8UbIcI':'cont'}
A={'utmSource':'src','utmMedium':'med','utmCampaign':'camp','utmContent':'cont'}
def da_oportunidade(o):
    a=o.get('attributions') or []
    f=next((i for i in a if i.get('isFirst')),{}); l=next((i for i in a if i.get('isLast')),{})
    p=l if l.get('utmSource') else f if f.get('utmSource') else {}
    inv={v:k for k,v in F.items()}
    return dict(id=o['id'],opportunities=[dict(pipelineId=o['pipelineId'])],
        customFields=[dict(id=inv[v],value=p[k]) for k,v in A.items() if p.get(k)],
        attributionSource=dict(sessionSource=(f or l).get('utmSessionSource')))
C={}; total=None; formatos=set()
for f in sys.argv[1:]:
    d=json.load(open(f)); d=d.get('data',d); total=max(total or 0,d.get('total') or 0) or None
    formatos.add('opportunities' in d)
    for c in (map(da_oportunidade,d['opportunities']) if 'opportunities' in d else d['contacts']): C[c['id']]=c
assert len(formatos)==1,"não misture páginas de contatos e de oportunidades"
assert total is None or len(C)==total, f"faltam páginas: {len(C)} de {total}"
rows=[]
for c in C.values():
    if not any(o.get('pipelineId')==PIPE for o in c.get('opportunities') or []): continue
    cf={F[x['id']]:str(x.get('value','')).strip() for x in c.get('customFields',[]) if x['id'] in F}
    rows.append((cf,(c.get('attributionSource') or {}).get('sessionSource')))
def canal(cf,sess):
    s=cf.get('src','').lower(); m=cf.get('med','').lower(); ct=cf.get('cont','').lower()
    if s=='facebook' or (s in('ig','instagram') and m=='paid'): return "Anúncios Meta (Facebook/Instagram)",None
    if s in('ig','instagram'): return "Instagram orgânico","Stories" if ct=='stories' else "Link na bio"
    if s=='email': return "E-mail marketing",None
    if s=='whatsapp': return "WhatsApp (comunidade)",None
    if s=='tiktok': return "TikTok (bio)",None
    if s=='youtube': return "YouTube (descrição)",None
    if s: return s.capitalize(),None
    sub={"Social media":"veio de rede social","Direct traffic":"acesso direto","CRM Workflows":"automação do CRM","CRM UI":"cadastro manual","Organic Search":"busca no Google","Referral":"outro site"}.get(sess,"não identificado")
    return "Sem UTM",sub
can=collections.Counter(); sub=collections.defaultdict(collections.Counter); pub=collections.Counter(); cri=collections.Counter()
for cf,sess in rows:
    k,s=canal(cf,sess); can[k]+=1
    if s: sub[k][s]+=1
    if k.startswith("Anúncios"):
        m=cf.get('med',''); pub["Remarketing (engajados e seguidores)" if m.startswith('[RMK]') else "Público aberto (Advantage+)" if m.startswith('[ABERTO]') else "Campanhas anteriores (setembro)"]+=1
        cri[cf.get('cont') if cf.get('cont','').upper().startswith('CRIATIVO') else "Outros (campanhas anteriores)"]+=1
L=["# Gerado por utm_to_raw.py — não editar à mão",
 "# inscritos com oportunidade no funil DI-DEZ26, pela origem gravada "+("nas UTMs da oportunidade" if True in formatos else "na pasta de rastreamento do contato"),
 f"TOTAL={len(rows)}",
 "ORIGENS="+repr([(k,n,sorted(sub[k].items(),key=lambda x:-x[1])) for k,n in can.most_common()]),
 "PUBLICOS="+repr(pub.most_common()),
 "CRIATIVOS="+repr(cri.most_common())]
open(os.path.join(HERE,'raw_origens.py'),'w').write("\n".join(L)+"\n")
print(len(rows),"inscritos;",can.most_common())
