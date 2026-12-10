# Vendas por produto da campanha Black Friday — relatório de vendas da Hotmart (exportado em 10/12/2026),
# casado com as oportunidades do funil. Atualizar só quando chegar um relatório novo.
REPORT="10/12/2026"
# (produto, vendas, valor bruto = preço do produto, valor líquido = o que a Clarice recebe depois da taxa da Hotmart)
PRODUTOS=[
 ('Kit 3 combos (Estar/TV, Jantar e Quarto)', 58, 34626.01, 28569.65),
 ('Combo Sala de Estar e TV', 20, 5940.0, 4878.0),
 ('Curadoria Casa Inteligente', 12, 3007.6, 2485.7),
 ('Kit 2 combos (Estar/TV e Quarto)', 4, 1988.0, 1638.72),
 ('Kit 2 combos (Estar/TV e Jantar)', 3, 1491.0, 1229.04),
 ('Guia de medidas e ergonomia', 8, 776.0, 645.28),
 ('Combo Quarto de Casal', 2, 594.0, 487.8),
 ('Combo Sala de Jantar', 1, 297.0, 243.9),
 ('Guia prático da Decoração Inteligente', 4, 231.6, 188.8),
]
# Pedidos de reembolso no período da Black (painel da Hotmart, 03/11 a 10/12/2026): taxa geral 12,33%
REEMBOLSOS=[('Kit 3 combos', 11), ('Curadoria Casa Inteligente', 3), ('Combo Sala de Estar e TV', 2), ('Guia de medidas e ergonomia', 1), ('Combo Quarto de Casal', 1)]
REEMBOLSO_TAXA=12.33
# Tráfego pago de novembro (Meta Ads, conta conectada act_889325445906453): nenhum gasto registrado de 1 a 30/11/2026
ADS_NOV=dict(spend=0.0,impr=0,clicks=0)
# Conciliação com o painel da Hotmart (receita líquida de 03/11 a 10/12/2026, status Aprovada + Completa)
HOTMART_LIQUIDO=39938.88
CONCILIACAO=[  # (descrição, valor líquido, sinal: -1 = está na Hotmart e não no funil; +1 = o funil conta a mais)
 ("compras de teste do Sérgio", 20.98, -1),
 ("parcelas de compras antigas, feitas antes da campanha", 349.53, -1),
 ("uma venda de 07/11, antes do início da Black", 47.20, -1),
 ("2 vendas do Kit 3 no parcelamento inteligente: a Hotmart conta só a parcela já recebida e o funil conta o valor cheio", 845.72, +1),
]
