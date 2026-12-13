# Ficha de Empresa — Broadcom Inc. (AVGO · NasdaqGS)

<!-- dados {"preco": 350.80, "fv": 255.45, "bear": 129.46, "bull": 406.05, "t1": 236.11, "cheia": 182.98, "irr": 9.77, "upside": -0.272, "data": "11-12-2026", "decisao": "Esperar — preço acima da 1.ª tranche ($236); retorno 9,77% abaixo da régua e do required (13,35%); nome do semáforo de crédito de IA (🟠)", "quarter": "Q4-26 (FY26)", "invalidadores": "0 de 6 disparados · 2 em vigilância", "moeda": "USD", "par": {"rf": 0.0488, "erp": 0.05, "rf_metodo": "C", "erp_fonte": "Kroll"}, "proximo_report": "2027-03-04", "perfil": ["software", "ciclico"], "devolucao_fcf_max": 114, "divida_liquida_sobe": true} -->

`criada 13-12-2026` · `Q4-2026 (FY26, ER de 09-12-2026)` · `fecho $ 350,80 (11-12-2026)` · `template v6 · plugin v2.3` · `modelo: Excel citável (G12 verde, G15 OK, 0 células em erro); ficha nova, sem ponte` · `fontes: ER Q4-26, 10-Q Q3-26, 10-K FY25, 8-K 27-10-2026 (SEC), transcript do call de 09-12, CapIQ As Presented, Estimates e Comps (13-12-2026), Treasury.gov, Damodaran Jan-2026`

---

## 1. Sumário executivo

| Preço | Fair value base @WACC | Ponderado | Retorno implícito vs required | Decisão | 1.ª tranche / cheia | Próximo catalisador |
|---|---|---|---|---|---|---|
| $ 350,80 *(11-12)* | **$ 255,45** (−27%) | $ 261,60 @WACC · $ 236,11 @required | **9,77%** vs 13,35% *(−358 bp)* | **Esperar** | < $ 236,11 / < $ 182,98 | Q1-27 (04-03-2027): guidance de IA e margem bruta |

**Tese.** A Broadcom desenha os aceleradores à medida (XPU) dos grandes laboratórios de IA e a rede que os liga; a receita de IA triplicou em 2026 ($58 mM) e a guidance para 2027 é $125 mM. O software da VMware (30% da receita, margem de 81%) financia o ciclo.
**O que o preço exige:** a $350,80 rende 9,77% ao ano. Para render o WACC (12,35%) é preciso um CAGR de receita de 17,9% durante dez anos, contra 12,7% no base. O preço está entre o base ($255) e o cenário em que o consenso se cumpre ($406), e implica 63% de probabilidade nesse cenário.
**Maior risco:** a receita é a derivada do capex de 4 ou 5 clientes, dois deles financiados por veículos de terceiros cuja dívida a Broadcom garante em parte (backstops até $72 mM).
**Porque não é "1.ª tranche":** o retorno está 358 bp abaixo do required e 120 bp abaixo da régua da carteira (~11,0%), e o semáforo 🟠 bloqueia compras do nome. **Porque não é "evitar":** a $236 o ponderado rende o required, e as receitas de 2027 já estão contratadas (RPO de $179 mM e compras a fornecedores de $53 mM para o FY27).
**A distância ao sell-side (FV/PT 0,51) divide-se ao meio:** metade é crescimento (base contra consenso) e metade é a taxa (12,35% contra ~10%) — ver §10.

---

## 2. Negócio e modelo de receita

A Broadcom tem dois negócios. **Semicondutores (70% da receita do FY26):** XPU, os aceleradores desenhados à medida para um cliente (Google TPU e, desde 2025–26, outros laboratórios), switches Ethernet (Tomahawk, Jericho) e componentes de rede para data centers de IA, mais um negócio não-IA de banda larga, armazenamento, wireless e industrial. **Software de infraestrutura (30%):** VMware (VCF, virtualização de data centers privados), mainframe (CA), segurança (Symantec) e FC SAN, vendido em subscrição plurianual.

A unidade de receita é:

> **Receita de IA = programas XPU em produção × volume (racks/clusters) × preço por geração + rede por cada XPU/GPU** (um Tomahawk 6 por 15–20 GPUs em scale-out; 5–10 XPU por switch em scale-up).
> **Software = base instalada × preço por core em subscrição** (ARR a crescer "double digit", call de 09-12).

**Segmentos** *(ER Q4-26; margem operacional de segmento do call e do CapIQ Segments)*

| Segmento | FY26 | % | YoY | Margem op. FY26 | FY25 | Margem op. FY25 | O que é e quem paga |
|---|---|---|---|---|---|---|---|
| Semicondutores | $ 74.897 M | 70% | +103% | ~61% | $ 36.858 M | 57,6% | Hyperscalers e laboratórios (XPU, rede); OEM (não-IA) |
| — dos quais IA | ~$ 58,0 mM | 54% | +188% | n/d | ~$ 20,1 mM | n/d | 3 programas XPU em volume no FY26; 4 no FY27 |
| — não-IA | ~$ 16,9 mM | 16% | ~0% | n/d | ~$ 16,8 mM | n/d | Banda larga, armazenamento, wireless, industrial; plano no Q1-27 |
| Software de infraestrutura | $ 31.634 M | 30% | +17% | ~81% | $ 27.029 M | 76,8% | Empresas e governos (VMware VCF, CA, Symantec) |
| **Total** | **$ 106.531 M** | 100% | **+67%** | 67,0% non-GAAP | $ 63.887 M | 65,7% | |

*Fonte: ER Q4-26; call 09-12-2026 (IA FY26 $58 mM, +188%; margem de semis 61% e software 83% no Q4); CapIQ Segments (FY25). IA e não-IA são divulgação da gestão.*

**KPIs operacionais e encomendas** *(10-K, 10-Q, calls)*

| | FY22 | FY23 | FY24 | FY25 | FY26 | Q1-27 (guia) |
|---|---|---|---|---|---|---|
| Receita de IA ($ mM) | n/d | n/d | n/d | ~20,1 | ~58,0 | 26,0 |
| Programas XPU em volume / clientes | n/d | n/d | 1 / 1 | 2 / 2 | 3 / 3 | 4 / 4 no FY27 |
| Encomendas firmes (RPO) | n/d | n/d | n/d | $ 33,3 mM (35% a 12 m) | $ 179,2 mM em Ago-26 (25% a 12 m) | — |
| Compras firmes a fornecedores | n/d | n/d | n/d | n/d | $ 126,8 mM (FY27 $ 52,7; FY28 $ 73,0) | — |
| Software: ARR | n/d | n/d | VMware entra | "double digit" | "double digit" | +27% receita |
| Margem bruta (CapIQ Key Stats; Q1 non-GAAP) | 75,1% | 74,1% | 75,2% | 77,3% | 74,1% | ~71% |

*Fonte: 10-K FY25 (RPO a 02-11-2025); 10-Q Q3-26 (RPO a 02-08-2026 e compras, nota 10); calls (IA do FY25 derivada do crescimento de +188% do FY26; programas XPU por ano, call de 09-12). O RPO não inclui contratos com rescisão por conveniência.*

*O que isto mostra:* o RPO passou de $33 mM para $179 mM em nove meses por causa de **um contrato de longo prazo de XPU** assinado no Q2-26 — é a encomenda, não o consumo. As compras a fornecedores para FY27–FY28 ($126 mM, sobretudo wafers TSMC, HBM e componentes de rack) são coerentes com o consenso de receita até ao FY28 e confirmam que a Broadcom já se comprometeu com o volume: se a procura falhar, o risco é inventário. A margem bruta desce porque o XPU tem margem de ~60–65% contra 90%+ do software, e cada geração leva mais memória.

**Geografia e concentração.** A receita faturada na Ásia-Pacífico é ~70% (fabricantes e montadores por conta dos clientes finais, que são sobretudo americanos). **Concentração extrema e a subir:** os 5 maiores clientes finais pesam ~55% da receita no Q3-26 (40% no FY25); um distribuidor pesou 50% da receita do Q3-26 (32% no FY25) e 44% das contas a receber no FY25. Fornecedores: TSMC (wafers e CoWoS), memória HBM (3 fornecedores), ASE, Amkor e Foxconn.

---

## 3. Moat e concorrência

**Rival de referência: a Nvidia** (GPU "de prateleira" + NVLink + rede própria), e no XPU a **Marvell** e a **MediaTek** como alternativas de desenho, mais a hipótese de o cliente desenhar sozinho (customer-owned tooling, COT).
**Onde a vantagem aparece nos números:** margem operacional de 66% como parceira de desenho do TPU da Google desde a primeira geração; é o único switch de 100T em volume (Tomahawk 6); XPU de 4 clientes em produção no FY27, de 1 no FY24; quota de rede Ethernet em data centers de IA dominante. No software, a margem operacional do segmento subiu de 77% (FY25) para 81% (FY26) com a passagem da VMware a subscrição, subida de preços e corte de custos.
**Onde não aparece:** o XPU é desenhado com o cliente, que fica com a arquitectura; a Broadcom vende **SerDes, packaging, IP de rede e execução** — vantagens reais mas replicáveis por quem tiver tempo e talento (Google, Meta e OpenAI contratam equipas próprias). A margem bruta de semis desce (~65% no Q4) e o call não comentou COT nem Nvidia.
**O que a erode e a que velocidade:** (1) o cliente internalizar o desenho (3–5 anos por geração); (2) a Nvidia baixar o preço do GPU num ciclo de digestão; (3) a VMware perder clientes para nuvem pública ou Nutanix depois da subida de preços (lento: renovações de 3 anos).
**Teste do capital ilimitado:** com $100 mM um concorrente compra fábricas e engenheiros, mas não compra a biblioteca de SerDes e o historial de execução, a relação de co-desenho com o TPU, nem a base instalada da VMware em governos e bancos. O que o dinheiro compra é paciência: um laboratório grande pode desenhar o seu XPU em 2–3 gerações.

---

## 4. Histórico: das vendas ao cash flow

| $ M | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 |
|---|---|---|---|---|---|---|
| Receita | 27.450 | 33.203 | 35.819 | 51.574 | 63.887 | 106.531 |
| Crescimento | +15% | +21% | +8% | +44% | +24% | +67% |
| EBITDA (SBC dentro) · margem | 14.461 · 52,7% | 19.113 · 57,6% | 19.956 · 55,7% | 23.323 · 45,2% | 34.120 · 53,4% | 63.359 · 59,5% |
| EBIT ex-amortização de adquiridos | 13.922 | 18.584 | 19.454 | 22.730 | 33.546 | 62.690 |
| NOPAT *(taxa non-GAAP)* | 12.112 | 16.168 | 16.925 | 19.707 | 28.850 | 52.722 |
| + Depreciação | 539 | 529 | 502 | 593 | 574 | 669 |
| − Capex | −443 | −424 | −452 | −548 | −623 | −1.958 |
| − ΔNWC (clientes + inventário + fornecedores) | +159 | −1.576 | +49 | +2.598 | −3.345 | −11.731 |
| **FCFF** | 12.367 | 14.697 | 17.024 | 22.350 | 25.456 | 39.702 |
| FCF reportado (CFO − capex) | 13.321 | 16.312 | 17.633 | 19.414 | 26.914 | 45.281 |
| − SBC | −1.704 | −1.533 | −2.171 | −5.741 | −7.568 | −8.328 |
| **FCF do dono** · % receita | 11.617 · 42,3% | 14.779 · 44,5% | 15.462 · 43,2% | 13.673 · 26,5% | 19.346 · 30,3% | 36.953 · 34,7% |
| FCF/EBITDA · FCF/lucro GAAP | 0,92 · 1,98 | 0,85 · 1,42 | 0,88 · 1,25 | 0,83 · 3,29 | 0,79 · 1,16 | 0,71 · 1,00 |

*Fonte: CapIQ Annual As Presented (FY21–FY25), ER Q4-26 (FY26). EBITDA = EBIT GAAP + amortização de intangíveis adquiridos + depreciação; SBC e reestruturação dentro. NOPAT com a taxa non-GAAP do ano (13% FY21–FY24, 14% FY25, 15,9% FY26). FCF reportado inclui o SBC somado de volta (é o "FCF" da Broadcom).*

**Cascata do FY26** *(o que é contabilidade e o que é caixa)*

| $ M | FY26 | % receita |
|---|---|---|
| Lucro operacional GAAP | 54.742 | 51,4% |
| + Amortização de intangíveis adquiridos (VMware, CA, Symantec) | 7.948 | 7,5% |
| = EBIT ex-amortização *(base do modelo)* | 62.690 | 58,8% |
| + SBC | 8.328 | 7,8% |
| + Reestruturação e aquisição | 382 | 0,4% |
| = **Lucro operacional non-GAAP (o que a gestão reporta)** | **71.400** | **67,0%** |

**O que mudou e porquê.**
1. **O ciclo da IA mudou a escala, não o modelo.** A receita quase quadruplicou entre FY23 e FY26 ($35,8 → $106,5 mM). A margem EBITDA (SBC dentro) voltou ao nível pré-VMware (57–60%) e está no máximo de seis anos, porque o software subiu de margem ao mesmo tempo que os semis cresciam.
2. **O FY24 é a VMware**: receita +44%, mas a margem caiu para 45% (reestruturação de $1,8 mM e SBC de $5,7 mM, que triplicou) e o FCF do dono caiu para 26,5% da receita. Em dois anos a VMware passou a ser o negócio mais rentável do grupo.
3. **A conversão em caixa está a piorar no ciclo da IA**: FCF/EBITDA 0,92 → 0,71. Em 2026 o working capital consumiu $11,7 mM (clientes +$12,7 mM, inventário +$3,5 mM): os prazos são de ~51 dias de vendas e os clientes de IA pagam por entrega. Não é factoring nem antecipação; é crescimento com 27% da receita nova presa em balanço.
4. **O imposto pago é muito menor do que o contabilístico:** $2,5 mM pagos no FY26 contra $11,0 mM na conta non-GAAP (16%) e $6,8 mM GAAP. O modelo usa 16–18% (prudente); a diferença vem de deduções da VMware e de diferimentos que a empresa avisa poderem reverter (risco fiscal da VMware, 10-Q).

**GAAP vs non-GAAP.** Os add-backs do FY26 somam $16,7 mM (amortização $7,9 mM + SBC $8,3 mM + outros $0,4 mM), **23% do lucro operacional non-GAAP**. A amortização de adquiridos é legítima de excluir (não é caixa e está fora do modelo). **O SBC não**: é 7,8% da receita e ~$8,3 mM por ano, e a Broadcom compensa-o com recompras ($8,5 mM no FY26) — o "FCF" reportado de $45,3 mM paga o SBC duas vezes no bolso do accionista. O modelo trata o SBC como custo. A reestruturação ($380 M no FY26, $667 M no FY25) recorre desde a VMware (G23: 0,6% da receita, já dentro das margens GAAP).

**Ciclo: margens a meio do ciclo.** Nos semis não-IA (banda larga, armazenamento, industrial) o ciclo de 2023–2025 foi uma descida de ~$17 mM para ~$16 mM com a margem do segmento a 57–58%; o ciclo da IA ainda não teve uma descida. A margem "normalizada" que o modelo usa no terminal (EBITDA 58%, SBC dentro) é a média do FY22–FY23 e do FY26, não o pico.

---

## 5. Investimento e retorno

| | FY21 | FY22 | FY23 | FY24 | FY25 | FY26 |
|---|---|---|---|---|---|---|
| Capex / receita | 1,6% | 1,3% | 1,3% | 1,1% | 1,0% | 1,8% |
| Depreciação / receita | 2,0% | 1,6% | 1,4% | 1,1% | 0,9% | 0,6% |
| Capital investido (equity + dívida líquida) | 52.529 | 49.808 | 49.028 | 125.896 | 130.250 | 141.087 |
| ROIC médio (NOPAT / capital médio) | — | 31,6% | 34,2% | 22,5% | 22,5% | 38,9% |
| ROIC incremental (ΔNOPAT / Δcapital) | — | n/s | n/s | **3,6%** | **210%** | **220%** |

*Fonte: cálculo sobre a tabela da §4 e os balanços CapIQ. Capital investido inclui o goodwill ($98 mM) e os intangíveis das aquisições. n/s = capital a descer.*

**Não há ciclo de capex próprio:** capex de 1–2% da receita, fabless. O capital investido é quase todo goodwill e intangíveis de aquisições (VMware, Nov-2023). **ROIC incremental:** a VMware rendeu 3,6% no primeiro ano (FY23 → FY24) e o crescimento orgânico da IA rende mais de 200% (FY24 → FY26: +$33 mM de NOPAT com +$15 mM de capital, quase todo working capital). Do FY23 ao FY26, com a aquisição incluída, o ROIC incremental é **39%** — a VMware criou valor ao preço pago, ao contrário do que o primeiro ano sugeria.

**Receita nova por $ de capex:** FY26 $42,6 mM de receita nova com $2,0 mM de capex (21x). O G20 não se aplica (capex marginal). No modelo, o ROIC sobe de 60% no Y1 para ~80% no Y10, porque o capital adicional é sobretudo working capital (20% da receita nova).

**De onde veio o dinheiro:** do CFO. A VMware foi paga com ~$40 mM de dívida nova (FY24) e ~$46 mM em acções (aumento do capital pago); desde então a dívida desce ($67,6 → $58,8 mM de principal) e as recompras compensam o SBC.

**Investimento fora do balanço — o que muda o risco:** a plataforma **AI XPV** (Jun-26, com Apollo e Blackstone) financia racks de XPU de clientes através de veículos onde a Broadcom dá **garantias de valor residual** (§6). É "capex" dos clientes que a Broadcom garante sem o ter no balanço.

---

## 6. Balanço e estrutura de capital

| $ M | 01-11-2026 |
|---|---|
| Dívida (principal, senior notes + term loans) | 58.827 |
| Caixa | −28.624 |
| **Dívida líquida** | **30.203** (0,48x o EBITDA do FY26) |
| Perda esperada dos backstops (na ponte) | 2.000 |
| **Dívida líquida ajustada** | **32.203** |
| Exposição máxima dos backstops (não descontada, fora do balanço) | até ~72.000 |
| Notas convertíveis de um cliente que a Broadcom pode ter de subscrever | até 42.000 |

*Fonte: 10-Q Q3-26 (nota 6 e nota 10), call de 09-12 (reembolso de $2,3 mM no Q4; $58,8 mM a 4,0% de cupão médio e 7,3 anos), 8-K de 27-10-2026.*

**Dívida e maturidades.** Toda a dívida é a taxa fixa, cupão médio 4,0%, sem nada a vencer no FY27 e ~$5,1 mM no FY28 (notas de Jan, Fev, Abr e Ago-2028 e term loans de Mai-2028). Revolving de $7,5 mM sem uso; papel comercial até $4 mM sem uso. Covenants: só os de incorrência habituais; nenhum de rácio relevante a este nível de alavancagem. Investment grade (rating por confirmar no PC; o Bank of America cortou a recomendação sobre a dívida em Ago-26 por causa das garantias).

**Os backstops — o passivo que o balanço não mostra.** No **Jun-26** (10-Q, "Financial Guarantee") a Broadcom pôs um parceiro financeiro a comprar racks de XPU e a alugá-los a um cliente por 5 anos, garantindo a diferença entre **85%** das rendas em dívida e o valor de revenda dos racks, até **$29 mM**. No **Out-26** (8-K de 27-10) repetiu com outro veículo: garantia até **$43 mM** com limiar de **72,5%**. Segundo a imprensa (Reuters, Bloomberg) os dois veículos servem a Anthropic. A exposição sobe com as entregas e desce com as rendas: $1,5 mM a 01-11-2026, **~$50 mM no fim do FY27** (call de 09-12). Há ainda notas convertíveis do cliente até $42 mM que a Broadcom pode ter de comprar (nenhuma emitida a Ago-26).

**Stress do backstop** *(aritmética, não previsão)*: se o cliente falhar com $50 mM de rendas em dívida e os racks valerem 1/3 do custo (a Fitch modela TPU a perder ~2/3 do valor em 2 anos), a perda é 85% × 50 − 33% × 50 ≈ **$26 mM ($5,3 por acção, 1,5% do preço)**. Com os $72 mM máximos, ~$37 mM ($7,6 por acção). O que custa mais não é o backstop: é a receita desse cliente desaparecer ao mesmo tempo (cenário "Os clientes não pagam o ciclo", §10).

### Alocação de capital

| Ano | CFO | Dívida nova (líquida) | Capex | M&A | Recompras (+ retenção de impostos) | Dividendos | Devolução / FCF reportado | Preço médio de recompra vs FV ($255) |
|---|---|---|---|---|---|---|---|---|
| FY24 | 19.962 | +20.346 | −548 | −25.978 (VMware, caixa) | −12.392 | −9.814 | **114%** | n/d |
| FY25 | 27.537 | −2.812 | −623 | +300 | −6.310 | −11.142 | 65% | **$153** (16 M acções por $2,45 mM) — abaixo do FV |
| FY26 | 47.239 | −8.306 | −1.958 | −435 | −10.293 | −12.390 | 50% | **$338** (25 M acções por $8,45 mM) — **32% acima do FV** |
| FY27 (guia) | — | — | ~$3,3 mM (consenso) | — | até $20 mM | ~$13,8 mM ($2,88/acção) | ~40% do FCF do consenso | — |

*Fonte: CapIQ Cash Flow As Presented; 10-Q Q3-26 (recompras); call 09-12 (FY27).*

1. **Devolução vs FCF:** passou 100% só no FY24 (114%), ano da VMware, com dívida. Desde então 50–65%, e a dívida desce.
2. **Recompras contra o FV:** as do FY26 foram feitas a ~$338, 32% acima do FV base desta ficha — pelo meu modelo, destruíram valor por acção. As do FY25 ($153) criaram.
3. **Custo da dívida:** 4,0% de cupão (3,4% depois de imposto) contra um retorno implícito de 9,77% e um FCF yield do dono de 2,2% (FCF do dono $37,0 mM / market cap $1.713 mM). Reduzir dívida rende 3,4%; recomprar a este preço rende ~9,8% se o base estiver certo — a gestão está a fazer as duas coisas.
4. **Caixa livre vs operacional:** os $28,6 mM são livres (sem caixa regulatória nem float de clientes). Os depósitos de clientes compensam os pré-pagamentos a fornecedores no FY27–FY28 (call), por isso não os desconto. **Dívida líquida ajustada: $32,2 mM** (com a perda esperada dos backstops).
5. **Trajectória a 2–3 anos:** com o FCF do consenso (~$86 mM no FY27, $135 mM no FY28) e devoluções de ~$34 mM por ano, a Broadcom fica com caixa líquida no FY28 mesmo a pagar as maturidades. A alavancagem não é o risco; os backstops são.
6. **Stress do pior ano do ciclo:** no cenário adverso (receita −20% no Y3 e −15% no Y4, margem EBITDA 52%), a receita do Y4 é $135 mM e o EBITDA $70 mM — a dívida líquida de hoje fica a 0,4x. Somando a perda máxima dos backstops ($37 mM) a dívida líquida ajustada vai a ~$67 mM, ~1,0x esse EBITDA. Aguenta sem cortar o dividendo; cortaria recompras.

---

## 7. Projecções

| | FY26 (base) | Y1 FY27 | Y2 FY28 | Y3 FY29 | Y4 FY30 | Y5 FY31 | Terminal (Y10) |
|---|---|---|---|---|---|---|---|
| Receita ($ M) | 106.531 | 176.841 | 256.420 | 287.191 | 264.215 | 274.784 | 352.244 |
| Crescimento | +67% | +66% | +45% | +12% | **−8%** | +4% | 3,5% → g 2,5% |
| Consenso CapIQ (receita) | — | 179.153 (+68%) | 280.089 (+56%) | 366.041 (+31%) | 444.874 (+22%, n=4) | 466.308 (n=1) | — |
| Margem EBITDA (SBC dentro) | 59,5% | 60,8% | 60,5% | 60,0% | 57,5% | 57,5% | 58,0% |
| Capex / receita | 1,8% | 2,5% | 2,2% | 1,8% | 1,6% | 1,5% | 1,5% |
| Imposto | 15,9% | 16% | 16% | 16% | 17% | 17% | 18% |
| FCFF ($ M) | 39.702 | 72.042 | 109.105 | 133.873 | 127.085 | 125.552 | 160.638 |
| ROIC | 38,9% | 60% | 76% | 78% | 67% | 70% | 81% |

*Fonte: `AVGO_DCF.xlsx` (Projecoes) e `relatorio_AVGO.md`; consenso CapIQ Estimates de 13-12-2026.*

**Âncoras e divergências.**
- **Y1 (+66%)** é quase guidance: IA $125 mM + não-IA ~$16,5 mM (plano) + software ~$36 mM (+14%; Q1 guiado a +27%) = ~$177 mM. Consenso $179 mM: diferença de 1,3%.
- **Y2 (+45%, $256 mM)** fica 8% abaixo do consenso ($280 mM). A gestão recusou confirmar os objectivos do FY28 ("I'm not answering that question") e falou de ~40 sites com ~60% a avançar. As compras firmes a fornecedores para o FY28 ($73 mM) suportam uma receita de ~$230–280 mM à margem bruta guiada.
- **Y3–Y4 (+12% e −8%)** é a escolha que define o base, e é minha: **a receita de um fornecedor de IA segue a derivada do capex dos clientes, não o nível**. Quando o capex dos laboratórios deixar de crescer, a receita da Broadcom cai, mesmo com o capex alto. O consenso não tem nenhum ano negativo. Este desvio é a maior diferença face ao sell-side (§10).
- **Margem terminal (EBITDA 58%, cash opex 42%)** = média do FY22–FY23 e do FY26, abaixo do non-GAAP actual (67%) porque o SBC fica dentro e o mix vai para XPU com HBM (margem bruta do consenso: 70% no FY27 → 63% no FY31). **Âncora do G15:** quartil superior da margem EBITDA dos pares de desenho e analógicos nos Comps (51,75%, cash opex 48,25%): o meu terminal está **11,7% acima** dela, do lado favorável, dentro dos 15%. Defesa: a Broadcom está acima desse quartil hoje (59,5%) e esteve entre 52,7% e 57,6% no FY21–FY23, antes da IA.
- **NWC:** 20% da receita nova (média das linhas reportadas, sem o FY24). **Capex:** 2,5% → 1,5% (média própria 1,3%).
- **G21 não se aplica** (sem ciclo de capex próprio). **G14:** o último trimestre acelerou (+97%) e o base desacelera a partir do Y2 — não há driver a melhorar contra a evidência; há o contrário, e é deliberado.

---

## 8. Métricas do sector e múltiplos

**Porque estas:** semis fabless com software — **EV/EBITDA forward** (comparável com os pares, o EBITDA é caixa porque o capex é 1–2%), **P/E non-GAAP forward** (o que o mercado usa) e **EV/FCF do dono** (o SBC de 8% da receita fica dentro).

| Métrica | LTM (FY26) | Forward (FY27) | Mediana própria 3a / 5a / 10a | Pares (NTM, Comps 13-12) |
|---|---|---|---|---|
| EV/EBITDA *(CapIQ, LTM)* | 26,7x | 14,3x (consenso, ex-SBC) · 16,2x (base, SBC dentro) | 39,4x / 31,9x / 17,4x | NVDA 7,0x · TSM 9,2x · QCOM 12,5x · MRVL 16,6x · AMD 24,8x · mediana 14,1x |
| P/E non-GAAP | 29,9x (EPS $11,72) | 17,8x (EPS $19,76) | n/d | NVDA 8,8x · TSM 14,1x · MRVL 19,8x · mediana 19,9x |
| EV/FCF do dono | 47,2x | ~22,7x (FCF consenso − SBC ~$9 mM) | — | — |
| FCF yield do dono | 2,2% | ~4,5% | — | — |

*Fonte: CapIQ Comps e Charting (13-12-2026); ER; cálculo próprio. EV de $1.744,8 mM = market cap $1.712,6 mM (4.882 M acções diluídas) + dívida líquida $30,2 mM + backstops $2,0 mM.*

*O que isto mostra:* contra a própria história a Broadcom está barata no LTM (26,7x contra 32–39x a 3–5 anos), porque o EBITDA dobrou. Contra os pares está no meio (14,3x forward, mediana 14,1x), mas a **Nvidia, com o mesmo risco de ciclo, está a metade do múltiplo** (7,0x). O mercado paga a diferença pela diversificação (software) e pelos contratos. O múltiplo de 10 anos (17,4x) é o de uma Broadcom de semis maduros e software: a mediana de 10 anos aplicada ao EBITDA do FY27 do consenso (ex-SBC) dá ~$419 por acção.

---

## 9. Custo de capital

| Rf (UST 10Y, 11-12-2026) | ERP (Kroll) | CRP | β desalavancado (Damodaran US, Jan-26) | β sensibilidade | β realavancado | Kd | D/(D+E) | Ke | WACC | Required (nível 2) |
|---|---|---|---|---|---|---|---|---|---|---|
| 4,88% *(Treasury.gov)* | 5,0% | 0 | **1,50 — Semiconductor** (N=66) | 1,43 (70/30 com Software) · 1,25 (Software) | 1,55 | 5,5% (3,4% líquido) | 3,3% | 12,62% | **12,35%** | **13,35%** |

*Fonte: Treasury.gov Par Yield Curve (10 Yr a 11-12); `_ferramentas/custo_capital.json` (Kroll 5,0%); `_ferramentas/Damodaran/Damodaran_Betas_US_2026-01-07.xls`; regressão CapIQ a 5 anos 1,50 (Comps).*

**Beta.** A empresa cabe em dois sectores (70% semis, 30% software). Pela regra de 27-11-2026 governa o mais conservador, **Semiconductor 1,50**; a regressão própria do CapIQ dá o mesmo número (1,50 levered a 5 anos), o que tira o argumento de que a mega-cap tem beta abaixo do sector. Sensibilidades: **β 1,43 (ponderação 70/30) → WACC 11,98%, FV $265,91**; **β 1,25 (só Software) → WACC 11,08%, FV $295,22**. Nenhum dos dois põe o FV acima do preço.

**Required = WACC + 100 bp (nível 2):** moat estabelecido e FCF consistente, mas concentração de clientes (top 5 = 55%) e dependência do ciclo de capex de IA. Não subo para nível 3 porque o risco de ciclo já está no beta de 1,50 e a perda esperada dos backstops já está na ponte (premiar outra vez seria duplo prémio).

**Prémios aplicados**

| Prémio | Aplicado? | Valor | Risco que cobre | Sobrepõe-se a outro? |
|---|---|---|---|---|
| CRP | Não | 0 | — | — |
| Hurdle (nível 2) | Sim | +100 bp | Concentração de clientes, governance de uma gestão com historial de aquisições | Não: o beta mede volatilidade, não concentração |
| Fade terminal abaixo da âncora estrutural | Não | — (terminal 11,7% **acima** da âncora) | — | — |
| Backstops na ponte | Sim | −$2,0 mM (−$0,41/acção) | Perda esperada de crédito dos clientes da AI XPV | Não: o beta não mede crédito de clientes |

**Ke a ±100 bp:** 11,62% → FV ~$286 · 12,62% → $255 · 13,62% → ~$231.

---

## 10. Valuation

Probabilidades **declaradas antes de ver os valores: 25 / 50 / 25.**

| Cenário | p | História | Cresc. Y1–Y4 · CAGR 10a | EBITDA Y10 | FV @WACC | FV @required | IRR ao preço |
|---|---|---|---|---|---|---|---|
| **Os clientes não pagam o ciclo** | 25% | O FY27 entrega-se (+62%), mas os laboratórios financiados por terceiros não sustentam o capex: o FY28 cresce 15% e o FY29–FY30 caem 20% e 15%. Margem a 52% com o XPU a perder preço. Backstops pagam-se em parte | +62/+15/−20/−15% · 4,8% | 54,0% | $ 129,46 | $ 118,18 | 6,00% |
| **Encomendas entregues, depois digestão** *(base)* | 50% | Guidance de 2027 cumprida e o FY28 8% abaixo do consenso; um ano de digestão no FY30 (−8%) quando o capex dos clientes deixa de crescer; software a 8–10%; margem 58% | +66/+45/+12/−8% · 12,7% | 58,0% | **$ 255,45** | $ 230,86 | 9,77% |
| **Cinco laboratórios, consenso cumprido** | 25% | Os cinco laboratórios em produção no FY28–FY29, rede em scale-up, consenso do FY27–FY29 cumprido e sem ano negativo; margem 60% | +68/+56/+30/+15% · 18,5% | 60,0% | $ 406,05 | $ 364,52 | 13,73% |
| **Ponderado** | | | | | **$ 261,60** | **$ 236,11** | 9,96% |

*Fonte: `07_cenarios.py` via `pipeline.py` (relatorio_AVGO.md, 13-12-2026).*

**Peso do terminal: 43%** do EV (WACC alto e FCFF próximos grandes). **Ponte EV → equity:** EV $1.279.323 M − dívida $58.827 M + caixa $28.624 M − backstops $2.000 M = equity $1.247.120 M / 4.882 M acções = **$255,45**.

**Reverse DCF.** A $350,80 o preço **rende 9,77% ao ano** (motor A), contra 12,35% de WACC e 13,35% exigidos. Para render o WACC, o preço exige (um pressuposto de cada vez): **CAGR de receita de 17,9% a 10 anos** (base 12,7%), ou **margem EBITDA de 77,9% no Y10** (base 58%; impossível com SBC dentro), ou WACC de 9,77%. Para render o required: CAGR de 19,8% (motor B). Antes dos resultados ($316,37, 09-12) o preço pedia 16,2% e rendia 10,53%: a reacção de +10,9% **alargou o prémio** face ao base. Probabilidade implícita do cenário favorável: **63%**.

**Em números falsificáveis — o Y4 (FY30) que o preço exige para render 13,35%:**

| Y4 (FY30) | Preço exige | Base | Consenso |
|---|---|---|---|
| Receita | $ 312,0 mM | $ 264,2 mM | $ 444,9 mM (n=4) |
| EBITDA (SBC dentro) | $ 179,4 mM | $ 151,9 mM | $ 265,5 mM (ex-SBC, n=1) |
| FCFF | $ 144,1 mM | $ 127,1 mM | — |

*Leitura:* o preço **não exige o consenso**: exige um FY30 70% do que o sell-side projecta. O que exige é que **não haja um ano de digestão** — e é isso que se testa no FY29–FY30.

**Teste às estimativas e decomposição da distância ao sell-side** *(FV/PT 0,51; PT médio $503,98, n=47)*:

| Passo | FV | Δ |
|---|---|---|
| Base ao WACC 12,35% | $ 255,45 | — |
| + receita do consenso até ao FY31 (margens do base) | $ 385,30 | +$ 129,85 (**crescimento**) |
| + margens de consenso (~60–61% com SBC dentro) | $ 398,49 | +$ 13,19 |
| + taxa de 10% em vez de 12,35% | $ 535,88 | +$ 137,39 (**taxa**) |

*Fonte: `modelo_calc` sobre o config de 13-12-2026.* A distância ao PT é **metade crescimento e metade taxa**. Com o consenso e uma taxa de ~10% chega-se ao PT. O meu WACC é o da regra da carteira (β 1,50, ERP 5%); o do sell-side, implicitamente, é ~2,4 pp mais baixo. **Calibração:** FV/PT 0,51 conta para a calibração entre nomes (< 0,70), mas a diferença de taxa é de base (regra da carteira), não pessimismo do modelo.

**G15 (reversão).** Contra factos (capex, imposto, NWC): **+3,0%**, OK. Contra a âncora (opex terminal): **−11,7%**, favorável, dentro dos 15%. Contra o consenso: **+14,4%** só pelo crescimento do Y1 deslocado em toda a curva — divulgado e decomposto acima.

**Ponte do FV:** ficha nova, sem versão anterior. **Matriz business plan × taxa:**

| Cenário ＼ taxa | WACC −100 bp (11,35%) | WACC (12,35%) | Required (13,35%) | β Software (11,08%) |
|---|---|---|---|---|
| Os clientes não pagam o ciclo | $ 143 | $ 129 | $ 118 | $ 148 |
| **Encomendas entregues, depois digestão** | $ 286 | **$ 255** | $ 231 | $ 295 |
| Cinco laboratórios, consenso cumprido | **$ 457** | **$ 406** | **$ 365** | **$ 473** |

*(A negrito: acima do preço de $350,80.)* Só o cenário do consenso passa o preço, a qualquer taxa; o base fica abaixo mesmo com o beta de software.

---

## 11. Sensibilidades

**Tornado (G13)** — bandas definidas antes de ver o resultado:

| Driver | Banda | Favorável | Adverso | Amplitude |
|---|---|---|---|---|
| Crescimento da receita | ±4 pp/ano | $ 326,45 | $ 200,91 | $ 125,54 |
| WACC *(taxa)* | ∓1 pp | $ 285,66 | $ 230,86 | $ 54,79 |
| Cash opex / receita | ∓3 pp | $ 269,79 | $ 241,11 | $ 28,68 |
| Taxa de imposto | ∓3 pp | $ 265,40 | $ 245,50 | $ 19,90 |
| g perpétuo *(taxa)* | ±0,5 pp | $ 262,08 | $ 249,46 | $ 12,62 |
| Capex / receita | −0,5 / +1,5 pp | $ 258,01 | $ 247,78 | $ 10,23 |
| NWC / Δreceita | ∓10 pp | $ 260,00 | $ 250,91 | $ 9,09 |

**O crescimento pesa 4,4 vezes a margem.** Os dois drivers do negócio são crescimento e cash opex; a grelha a dois eixos:

| CAGR 10a ＼ EBITDA Y10 | 52% | 55% | 58% | 60% | 63% |
|---|---|---|---|---|---|
| 9,7% | $ 189 | $ 201 | $ 213 | $ 221 | $ 233 |
| 11,2% | $ 207 | $ 220 | $ 233 | $ 242 | $ 255 |
| **12,7%** | $ 227 | $ 241 | **$ 255** | $ 265 | $ 279 |
| 14,2% | $ 248 | $ 264 | $ 280 | $ 290 | $ 306 |
| 15,7% | $ 272 | $ 290 | $ 307 | $ 319 | $ 336 |

Nenhuma célula chega ao preço: com a margem de 63% (non-GAAP de hoje menos SBC) é preciso um CAGR de ~16,5%.

**WACC × g:**

| WACC ＼ g | 1,5% | 2,0% | 2,5% | 3,0% | 3,5% |
|---|---|---|---|---|---|
| 10,35% | $ 303 | $ 313 | $ 324 | $ 336 | $ 350 |
| 11,35% | $ 271 | $ 278 | $ 286 | $ 295 | $ 305 |
| **12,35%** | $ 244 | $ 250 | **$ 255** | $ 262 | $ 270 |
| 13,35% | $ 222 | $ 226 | $ 231 | $ 236 | $ 242 |
| 14,35% | $ 204 | $ 207 | $ 211 | $ 214 | $ 219 |

**Stress de downside** *(aritmético)*: receita −5 pp/ano, cash opex +4 pp, capex +2 pp, WACC +100 bp → **$ 153,06 (−56%)**.

---

## 12. Decisão

**Esperar.** Não há posição. O preço está 48% acima da 1.ª tranche, o retorno (9,77%) está abaixo da régua da carteira (~11,0%) e do required (13,35%), e o nome está no semáforo de crédito de IA (🟠), que bloqueia compras novas de NVDA, AVGO, TSM, MU, ORCL e CRWV.

| Degrau | Preço | Retorno nesse preço | Base |
|---|---|---|---|
| 1.ª tranche | **< $ 236,11** | 13,35% (ponderado) | ponderado @required |
| 2.ª tranche | **< $ 230,86** | 13,35% (base) | base @required |
| Cheia | **< $ 182,98** | 13,35% com crescimento −4 pp | adverso de eixo único (crescimento) |

**Peso máximo: 3,0%** da carteira (2% de perda / −66% no cenário adverso a WACC +1 pp). Conta para o tecto de IA directa (45%). A 5 anos, comprar a $236 rende 14,1% com re-rating; a $350,80 rende 5,5%, porque o DCF implica sair a 9,0x EBITDA contra 16,2x hoje.

**Invalidadores** *(falsificáveis sem estimar; o principal é o 1)*

| # | Afirmação | Invalidador | Threshold | Valor actual | Estado | Fonte |
|---|---|---|---|---|---|---|
| **1** | A IA de 2027 entrega-se | Guidance de IA do FY27 cortada | < $ 110 mM em qualquer call | $ 125 mM (subiu de $115 mM) | OK | Call 09-12-2026 |
| 2 | A margem aguenta o mix de XPU | Margem operacional non-GAAP trimestral | < 62% | 66,4% (Q4); 66% (guia Q1) | OK | ER Q4-26 |
| 3 | As encomendas firmes não encolhem | RPO firme no 10-K / 10-Q | < $ 150 mM | $ 179,2 mM (Ago-26) | OK | 10-Q Q3-26 |
| 4 | Os backstops não se materializam | Pagamento sob um backstop, default de um cliente da AI XPV, ou exposição máxima total > $ 100 mM | qualquer pagamento · > $100 mM | $ 0 pagos · ~$ 72 mM máximo · ~$ 50 mM no fim do FY27 | **Vigiar** | 10-Q Q3-26, 8-K 27-10, call |
| 5 | A concentração é gerível | Top 5 clientes finais em % da receita | > 65% | ~55% (Q3-26) | **Vigiar** | 10-Q Q3-26 |
| 6 | Alocação de capital disciplinada | Devolução (recompras + dividendos) > 100% do FCF reportado num ano, ou dívida líquida a subir sem aquisição | > 100% · dívida a subir | 50% (FY26) · dívida líquida −$20,4 mM no FY26 | OK | Cash flow FY26 |

**Regra de venda aplicada:** sem posição — a regra aplica-se se entrar. (1) Tese partida: 0 de 6. (2) Tecto: peso máximo 3% contra 15% por nome; conta para a IA directa (45%). (3a) Overvalued: acima do favorável @WACC (**$406,05**) **e** retorno implícito < 8%, o que acontece a partir de **$468** — a esse preço reduzir 1/3, contra o custo fiscal.

**Catalisadores**

| Data | Evento | O que decide |
|---|---|---|
| ~meados Dez-2026 | 10-K FY26 | RPO do fim do ano, concentração do FY26, exposição dos backstops |
| 14-12-2026 | Resultados da Oracle | Semáforo (Oracle fallen angel = 🔴) |
| 31-12-2026 | Refinanciamento da CoreWeave | Semáforo |
| 26–27-01-2027 | Capex dos hyperscalers (Q4) | Derivada do capex: o FY28 do base |
| **04-03-2027** | **Q1-27 (CapIQ)** | IA trimestral vs $26 mM; guidance do Q2 e margem bruta (~71%) — invalidadores 1 e 2 |
| FY27 | Exposição dos backstops a caminho dos $50 mM | Invalidador 4 |

---

## A. Séries completas e reconciliações

**Trimestres** *(ER e CapIQ As Presented; Q4 = ano − 9 meses)*

| $ M | Q1-25 | Q2-25 | Q3-25 | Q4-25 | Q1-26 | Q2-26 | Q3-26 | Q4-26 |
|---|---|---|---|---|---|---|---|---|
| Receita | 14.916 | 15.004 | 15.952 | 18.015 | 19.311 | 22.187 | 29.591 | 35.442 |
| — Semicondutores | 8.212 | 8.408 | 9.166 | 11.072 | 12.515 | 15.009 | 20.839 | 26.534 |
| — Software | 6.704 | 6.596 | 6.786 | 6.943 | 6.796 | 7.178 | 8.752 | 8.908 |
| Lucro operacional GAAP | 6.260 | 5.829 | 5.887 | 7.508 | 8.563 | 10.788 | 15.955 | 19.436 |
| Lucro operacional non-GAAP | n/d | n/d | n/d | 11.921 | n/d | n/d | 20.095 | 23.551 |
| SBC | 1.280 | 1.771 | 2.322 | 2.195 | 2.176 | 2.092 | 2.019 | 2.041 |
| CFO | 6.113 | 6.555 | 7.166 | 7.703 | 8.260 | 10.493 | 14.197 | 14.289 |

*Fonte: CapIQ Quarterly As Presented (CF em YTD descumulado); ER Q4-26.*

**Reconciliação GAAP → non-GAAP do FY26:** ver §4 (cascata). Imposto non-GAAP $11.029 M contra GAAP $6.789 M e pago $2.538 M.

## B. Gráficos de suporte

Série para o gráfico da página (preço no fecho do ano fiscal contra fundamentais):

| Período | Preço | Receita | EBITDA (SBC dentro) | Lucro GAAP | FCF reportado |
|---|---|---|---|---|---|
| FY21 | $ 53,17 | 27.450 | 14.461 | 6.736 | 13.321 |
| FY22 | $ 47,29 | 33.203 | 19.113 | 11.495 | 16.312 |
| FY23 | $ 83,84 | 35.819 | 19.956 | 14.082 | 17.633 |
| FY24 | $ 168,92 | 51.574 | 23.323 | 5.895 | 19.414 |
| FY25 | $ 369,63 | 63.887 | 34.120 | 23.126 | 26.914 |
| FY26 | $ 326,08 | 106.531 | 63.359 | 45.466 | 45.281 |

*Leitura:* o preço multiplicou por 7 entre FY22 e FY25 com o EBITDA a multiplicar por 1,8 (expansão do múltiplo); no FY26 o EBITDA quase dobrou e o preço caiu 12% — o múltiplo está a devolver o FY25.

## C. SWOT e legal, regulatório e fiscal

| Forças | Fraquezas |
|---|---|
| Rede Ethernet dominante; 4 XPU em volume; VMware com 81% de margem; FCF de $45 mM | Concentração (top 5 = 55%; um distribuidor = 50%); SBC de 8% da receita; margem bruta a descer |
| **Oportunidades** | **Ameaças** |
| 5 laboratórios no FY28–FY29; scale-up Ethernet; software a 2 dígitos | Derivada do capex; clientes a desenharem sozinhos (COT); backstops; Nvidia a baixar preço num ciclo |

**Legal, regulatório e fiscal:** (1) risco fiscal da VMware e $1,8 mM de benefícios fiscais não reconhecidos (10-Q); (2) controlos de exportação EUA–China (a Ásia faturada é ~70%, mas o cliente final é sobretudo americano); (3) processos sobre o backlog da VMware anterior à aquisição (10-K, não quantificados); (4) contestação de clientes europeus à mudança de licenças da VMware (sem multa conhecida; a confirmar). Exposição máxima quantificável: backstops ~$72 mM (**4,2% do market cap**), perda esperada $2 mM.

## D. Sentimento

- **Consenso:** recomendação média Buy (1,28): 39 Buy, 8 Outperform, 3 Hold, 0 Sell; 47 preços-alvo, PT médio $503,98 (alto $690, baixo $350). Revisões de receita do FY27 em alta depois do Q4.
- **Insiders (12 meses, Form 4):** vendas de ~$0,97 mM, sem compras relevantes. Henry Samueli (fundador) $878 M em 10b5-1; Hock Tan $101 M (Dez-25 a Jan-26, parte para impostos e um exchange fund); outros executivos vendas de retenção de impostos. *(Fonte: agregadores de Form 4 — confirmar no EDGAR.)*
- **Short interest:** n/d (por obter no PC).
- **Preço:** −27% do máximo de 52 semanas ($481,57, 02-06-2026), +20% do mínimo ($291,53, 05-11-2026).

## E. Log de fair value e decisões

| Data | Preço | FV @WACC | Par Rf/ERP | IRR implícita | Decisão | Racional |
|---|---|---|---|---|---|---|
| 13-12-2026 | $ 350,80 (11-12) | $ 255,45 | 4,88% / 5,0% (C) | 9,77% | Esperar | Ficha nova. O preço exige 17,9% de CAGR sem ano de digestão; base 12,7%. Semáforo 🟠 |

## F. Changelog

| Data | Quarter | O que mudou | Secções |
|---|---|---|---|
| 13-12-2026 | Q4-26 | Ficha criada (template v6, perfis software + ciclico, plugin v2.3). Pasta arrumada (Financials, _docs, _arquivo). Modelo novo com o pipeline (G12 verde, G15 OK com âncora dos Comps). | Todas |

## G. Notas de método e gates

| Gate | Resultado |
|---|---|
| G17 | **OK** — preço de 11-12 posterior ao ER de 09-12 (último documento em `_docs`). |
| G18 | Dívida: principal $58.827 M (filing) contra CapIQ $57.223 M (contabilístico) → principal. Capex de caixa = CapIQ. D&A: só depreciação ($669 M); a amortização de ROU fica no opex. Acções: 4.882 M diluídas. |
| G19 | Método C: Treasury.gov 4,88% + Kroll 5,0%. O `custo_capital.py` não chegou ao Treasury.gov desta sessão (proxy); o valor foi lido no Treasury.gov por outra via e bate com o comité. |
| G12 | Verde (desvio dos motores < 1e-9); 0 células em erro; config embutido sincronizado. **Abrir no Excel do PC e F9** antes de citar como "Excel citável". |
| G15 | Factos +3,0% · âncora −11,7% (favorável) · consenso +14,4% (divulgado e decomposto em §10). |
| G15 — âncora | Comps só com LTM, sem mediana de 5 anos; subconjunto de desenho e analógicos (fora MU, TSM e INTC, com a razão escrita). Âncora fraca: no pico do ciclo da IA. |
| G13 | Crescimento domina (amplitude $125,5 contra $28,7 do opex). A grelha viva do Excel cruza capex × crescimento; a grelha margem × crescimento está aqui (§11). |
| G23 | 0,6% da receita (reestruturação e aquisição), dentro das margens GAAP. |
| Faltou | 10-K FY26 (por sair); backlog do Q4; short interest; rating confirmado; mediana de 5 anos dos pares. |
