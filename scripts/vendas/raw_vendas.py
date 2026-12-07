# Dados brutos do painel de anúncios e vendas — editar a cada atualização
UPDATED="07/12/2026"
# ads tuple: spend, impr, reach, clicks, linkClicks, landingPageViews, completeRegistration, lead, conversasIniciadas, initiateCheckout, purchase
P={}
P["7"]=dict(label="7 dias",unit="dia",period="30 nov – 6 dez 2026",prevtxt="23 – 29 nov 2026",
 weeks=["seg 30","ter 1","qua 2","qui 3","sex 4","sáb 5","dom 6"],partial=[0,0,0,0,0,0,1],
 ads=(711.28,24527,11259,2005,1229,1118,212,164,4,0,0),
 ads_prev=(0,0,0,0,0,0,0,0,0,0,0),
 ads_s=dict(spend=[0,42.63,121.34,103.32,93.21,136.23,214.52],cad=[0,9,48,31,15,41,68],leads=[0,0,0,17,41,39,67],clicks=[0,124,438,361,286,312,484],impr=[0,3947,4313,3856,3188,3717,5505]),
 crm=[390,312,329,308,362,337,360], crm_prev=2733,
 # funil: (contagens por etapa na ordem do funil, valores por etapa) atuais e anteriores
 fun=dict(bf=dict(c=[0,0,5,0,6,0,0],v=[0]*7,prev_c=[0,0,7,1,26,0,0],prev_v=[0]*7),
          di=dict(c=[428,0,0,0,0],v=[0]*5,prev_c=[0]*5,prev_v=[0]*5)),
 camps=[("[LEAD - DI - L2]","ACTIVE",711.28,24527,2005)])
P["30"]=dict(label="30 dias",unit="semana",period="6 nov – 6 dez 2026",prevtxt="6 out – 5 nov 2026",
 weeks=["6–8 nov","9–15 nov","16–22 nov","23–29 nov","30 nov–6 dez"],partial=[1,0,0,0,1],
 ads=(711.28,24527,11259,2005,1229,1118,212,164,4,0,0),
 ads_prev=(0,0,0,0,0,0,0,0,0,0,0),
 ads_s=dict(spend=[0,0,0,0,711.28],cad=[0,0,0,0,212],leads=[0,0,0,0,164],clicks=[0,0,0,0,2005],impr=[0,0,0,0,24527]),
 crm=[1757,4540,3096,2733,2398], crm_prev=3536,
 fun=dict(bf=dict(c=[0,0,47,3,59,0,0],v=[0]*7,prev_c=[0]*7,prev_v=[0]*7),
          di=dict(c=[428,0,0,0,0],v=[0]*5,prev_c=[0]*5,prev_v=[0]*5)),
 camps=[("[LEAD - DI - L2]","ACTIVE",711.28,24527,2005)])
P["90"]=dict(label="90 dias",unit="mês",period="8 set – 6 dez 2026",prevtxt="10 jun – 7 set 2026",
 weeks=["8–30 set","out","nov","1–6 dez"],partial=[1,0,0,1],
 ads=(3708.64,121687,45107,8246,5536,4421,1020,164,222,2,0),
 ads_prev=(5172.13,246327,36624,15594,9303,6641,641,0,1128,147,52),
 ads_s=dict(spend=[2997.36,0,0,711.28],cad=[808,0,0,212],leads=[0,0,0,164],clicks=[6241,0,0,2005],impr=[97160,0,0,24527]),
 crm=[1894,248,15813,2008], crm_prev=2450,
 fun=dict(bf=dict(c=[0,0,47,3,59,0,0],v=[0]*7,prev_c=[0]*7,prev_v=[0]*7),
          di=dict(c=[428,0,0,0,0],v=[0]*5,prev_c=[0]*5,prev_v=[0]*5)),
 camps=[("DECORAÇÃO INT_SET2026 [AUTO] [GERAL] - 02","PAUSED",1955.55,65566,3924),("DECORAÇÃO INT_SET2026 [AUTO] [GERAL]","PAUSED",988.45,26661,1887),("[LEAD - DI - L2]","ACTIVE",711.28,24527,2005),("[RMKT] [CARRINHO] [D1 SET26] 01","PAUSED",53.36,4933,430)])
