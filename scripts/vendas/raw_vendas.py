# Dados brutos do painel de anúncios e vendas — editar a cada atualização
UPDATED="08/12/2026"
# ads tuple: spend, impr, reach, clicks, linkClicks, landingPageViews, completeRegistration, lead, conversasIniciadas, initiateCheckout, purchase
P={}
P["7"]=dict(label="7 dias",unit="dia",period="1 – 7 dez 2026",prevtxt="24 – 30 nov 2026",
 weeks=["ter 1","qua 2","qui 3","sex 4","sáb 5","dom 6","seg 7"],partial=[0,0,0,0,0,0,1],
 ads=(968.47,30780,13751,2638,1628,1489,312,268,6,0,0),
 ads_prev=(0,0,0,0,0,0,0,0,0,0,0),
 ads_s=dict(spend=[42.63,121.34,103.32,93.21,136.23,214.76,256.98],cad=[9,48,31,15,41,68,100],leads=[0,0,17,41,39,67,104],clicks=[124,438,361,286,312,485,632],impr=[3947,4313,3856,3188,3717,5517,6242]),
 crm=[312,329,308,362,337,360,318], crm_prev=2714,
 # funil: (contagens por etapa na ordem do funil, valores por etapa) atuais e anteriores
 fun=dict(bf=dict(c=[0,0,1,0,1,0,0],v=[0]*7,prev_c=[0,0,11,1,31,0,0],prev_v=[0]*7),
          di=dict(c=[597,0,0,0,0],v=[0]*5,prev_c=[0]*5,prev_v=[0]*5)),
 camps=[("[LEAD - DI - L2]","ACTIVE",968.47,30780,2638)])
P["30"]=dict(label="30 dias",unit="semana",period="7 nov – 7 dez 2026",prevtxt="7 out – 6 nov 2026",
 weeks=["7–8 nov","9–15 nov","16–22 nov","23–29 nov","30 nov–6 dez","7 dez"],partial=[1,0,0,0,0,1],
 ads=(968.47,30780,13751,2638,1628,1489,312,268,6,0,0),
 ads_prev=(0,0,0,0,0,0,0,0,0,0,0),
 ads_s=dict(spend=[0,0,0,0,711.49,256.98],cad=[0,0,0,0,212,100],leads=[0,0,0,0,164,104],clicks=[0,0,0,0,2006,632],impr=[0,0,0,0,24538,6242]),
 crm=[1378,4540,3096,2733,2398,318], crm_prev=3913,
 fun=dict(bf=dict(c=[0,0,47,3,59,0,0],v=[0]*7,prev_c=[0]*7,prev_v=[0]*7),
          di=dict(c=[597,0,0,0,0],v=[0]*5,prev_c=[0]*5,prev_v=[0]*5)),
 camps=[("[LEAD - DI - L2]","ACTIVE",968.47,30780,2638)])
P["90"]=dict(label="90 dias",unit="mês",period="9 set – 7 dez 2026",prevtxt="11 jun – 8 set 2026",
 weeks=["9–30 set","out","nov","1–7 dez"],partial=[1,0,0,1],
 ads=(3826.83,122677,45998,8527,5705,4602,1073,268,219,1,0),
 ads_prev=(5279.03,250024,37663,15849,9485,6798,688,0,1123,148,52),
 ads_s=dict(spend=[2858.36,0,0,968.47],cad=[761,0,0,312],leads=[0,0,0,268],clicks=[5889,0,0,2638],impr=[91897,0,0,30780]),
 crm=[1779,248,15813,2326], crm_prev=2563,
 fun=dict(bf=dict(c=[0,0,47,3,59,0,0],v=[0]*7,prev_c=[0]*7,prev_v=[0]*7),
          di=dict(c=[597,0,0,0,0],v=[0]*5,prev_c=[0]*5,prev_v=[0]*5)),
 camps=[("DECORAÇÃO INT_SET2026 [AUTO] [GERAL] - 02","PAUSED",1955.55,65566,3924),("[LEAD - DI - L2]","ACTIVE",968.47,30780,2638),("DECORAÇÃO INT_SET2026 [AUTO] [GERAL]","PAUSED",849.45,21398,1535),("[RMKT] [CARRINHO] [D1 SET26] 01","PAUSED",53.36,4933,430)])
