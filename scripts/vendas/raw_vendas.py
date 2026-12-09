# Dados brutos do painel de anúncios e vendas — editar a cada atualização
UPDATED="09/12/2026"
# ads tuple: spend, impr, reach, clicks, linkClicks, landingPageViews, completeRegistration, lead, conversasIniciadas, initiateCheckout, purchase
P={}
P["7"]=dict(label="7 dias",unit="dia",period="2 – 8 dez 2026",prevtxt="25 nov – 1 dez 2026",
 weeks=["qua 2","qui 3","sex 4","sáb 5","dom 6","seg 7","ter 8"],partial=[0,0,0,0,0,0,1],
 ads=(1190.09,33436,15815,3234,2042,1860,437,401,12,0,0),
 ads_prev=(42.63,3947,795,124,76,69,9,0,0,0,0),
 ads_s=dict(spend=[121.34,103.32,93.21,136.23,214.81,259.2,261.98],cad=[48,31,15,41,68,100,134],leads=[0,17,41,39,67,104,133],clicks=[438,361,286,312,485,635,717],impr=[4313,3856,3188,3717,5518,6285,6559]),
 crm=[329,308,362,337,360,318,370], crm_prev=2696,
 # funil: (contagens por etapa na ordem do funil, valores por etapa) atuais e anteriores
 fun=dict(bf=dict(c=[0,0,1,0,1,0,0],v=[0]*7,prev_c=[0,0,10,1,29,0,0],prev_v=[0]*7),
          di=dict(c=[724,0,0,0,0],v=[0]*5,prev_c=[26,0,0,0,0],prev_v=[0]*5)),
 camps=[("[LEAD - DI - L2]","ACTIVE",1190.09,33436,3234)])
P["30"]=dict(label="30 dias",unit="semana",period="8 nov – 8 dez 2026",prevtxt="8 out – 7 nov 2026",
 weeks=["8 nov","9–15 nov","16–22 nov","23–29 nov","30 nov–6 dez","7–8 dez"],partial=[1,0,0,0,0,1],
 ads=(1232.72,37383,16277,3358,2118,1929,446,401,12,0,0),
 ads_prev=(0,0,0,0,0,0,0,0,0,0,0),
 ads_s=dict(spend=[0,0,0,0,711.54,521.18],cad=[0,0,0,0,212,234],leads=[0,0,0,0,164,237],clicks=[0,0,0,0,2006,1352],impr=[0,0,0,0,24539,12844]),
 crm=[477,4540,3096,2733,2398,688], crm_prev=2631,
 fun=dict(bf=dict(c=[0,0,47,3,59,0,0],v=[0]*7,prev_c=[0]*7,prev_v=[0]*7),
          di=dict(c=[750,0,0,0,0],v=[0]*5,prev_c=[0]*5,prev_v=[0]*5)),
 camps=[("[LEAD - DI - L2]","ACTIVE",1232.72,37383,3358)])
P["90"]=dict(label="90 dias",unit="mês",period="10 set – 8 dez 2026",prevtxt="12 jun – 9 set 2026",
 weeks=["10–30 set","out","nov","1–8 dez"],partial=[1,0,0,1],
 ads=(3735.86,118262,47380,8586,5725,4700,1137,401,206,1,0),
 ads_prev=(5604.26,259648,40088,16413,9904,7091,758,0,1131,147,51),
 ads_s=dict(spend=[2503.14,0,0,1232.72],cad=[691,0,0,446],leads=[0,0,0,401],clicks=[5228,0,0,3358],impr=[80879,0,0,37383]),
 crm=[1675,248,15813,2696], crm_prev=2666,
 fun=dict(bf=dict(c=[0,0,47,3,59,0,0],v=[0]*7,prev_c=[0]*7,prev_v=[0]*7),
          di=dict(c=[750,0,0,0,0],v=[0]*5,prev_c=[0]*5,prev_v=[0]*5)),
 camps=[("DECORAÇÃO INT_SET2026 [AUTO] [GERAL] - 02","PAUSED",1740.07,58820,3536),("[LEAD - DI - L2]","ACTIVE",1232.72,37383,3358),("DECORAÇÃO INT_SET2026 [AUTO] [GERAL]","PAUSED",709.71,17126,1262),("[RMKT] [CARRINHO] [D1 SET26] 01","PAUSED",53.36,4933,430)])
