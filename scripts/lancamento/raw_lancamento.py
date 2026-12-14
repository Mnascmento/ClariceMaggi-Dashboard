# Dados brutos do painel do lançamento Decoração Inteligente – DEZ26 — editar a cada atualização
UPDATED="14/12/2026 07:52"
START="2026-12-01"
TODAY="2026-12-14"   # dia corrente (parcial)
# inscritos que entraram no funil DI-DEZ26 por dia (data de entrada, horário de Brasília)
INSCRITOS={"2026-12-01":26,"2026-12-02":77,"2026-12-03":81,"2026-12-04":76,"2026-12-05":54,
           "2026-12-06":114,"2026-12-07":169,"2026-12-08":153,"2026-12-09":135,"2026-12-10":127,
           "2026-12-11":106,"2026-12-12":144,"2026-12-13":282,"2026-12-14":17}
# etapas do funil hoje: (nome, tipo, quantidade)
ETAPAS=[("Inscritos","lead",1561),("Follow-Up","lead",0),("Recuperação","lead",0),("Compra Aprovada","buy",0),("Reembolso","refund",0)]
# stats: sent, accepted, delivered, opened, clicked, unsubscribed, complained, permanentFail, temporaryFail, rejected, failed
CAMPS=[
 ("2026-12-01","CV1 | DI-DEZ26",(4843,4843,4637,451,26,3,0,206,0,0,0)),
 ("2026-12-04","CV3 | DI-DEZ26",(4783,4783,4575,444,10,3,0,208,0,0,0)),
 ("2026-12-04","CV2 | DI-DEZ26",(5003,4961,4740,458,18,3,1,221,0,0,42)),
 ("2026-12-05","AQ1 | DI-DEZ26",(246,246,242,23,0,0,0,4,0,0,0)),
 ("2026-12-06","CV2-L | DI-DEZ26",(4955,4955,4731,474,21,6,0,224,0,0,0)),
 ("2026-12-07","CV4 | DI-DEZ26",(4544,4544,4532,453,11,6,1,12,0,0,0)),
 ("2026-12-07","AQ2 | DI-DEZ26",(247,247,242,30,0,1,0,5,0,0,0)),
 ("2026-12-08","AQ3 | DI-DEZ26",(557,557,536,46,0,0,0,21,0,0,0)),
 ("2026-12-09","CV5 | DI-DEZ26",(4460,4460,4450,356,4,3,0,10,0,0,0)),
 ("2026-12-09","AQ4 | DI-DEZ26",(557,557,535,34,0,0,0,22,0,0,0)),
 ("2026-12-11","AQ5 | DI-DEZ26",(558,558,535,38,0,0,0,23,0,0,0)),
 ("2026-12-12","CV6 | DI-DEZ26",(4410,4410,4383,339,6,6,0,27,0,0,0)),
]
SCHEDULED=["AQ6 | DI-DEZ26","CV7 | DI-DEZ26"]
# automação de e-mail do lançamento (criada em 1/12): acumulado
AUTOS=[("Automação DI-DEZ26 – Inscritos",(2882,2877,2652,174,44,2,0,225,0,0,5))]
# tráfego pago (Meta Ads, conta conectada) de 1/12 até agora — todo o investimento de dezembro é do DI-DEZ26
ADS=dict(spend=3033.11,impr=86295,reach=38527,clicks=8135,link=5053,lpv=4685,cad=1156,leads=976)
ADS_DAYS={"2026-12-01":(42.63,9),"2026-12-02":(121.34,48),"2026-12-03":(103.32,31),"2026-12-04":(93.21,15),"2026-12-05":(136.23,41),
          "2026-12-06":(214.81,68),"2026-12-07":(259.23,100),"2026-12-08":(263.97,134),"2026-12-09":(242.06,124),"2026-12-10":(186.61,85),
          "2026-12-11":(163.61,91),"2026-12-12":(328.71,128),"2026-12-13":(858.42,277),"2026-12-14":(18.96,5)}  # (investimento, cadastros do pixel)
ADS_CAMPS=[("[LEAD - DI - L2]","Ativa",3033.11,86295,8135)]
