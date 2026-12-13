# Ficha de Empresa — Taiwan Semiconductor Manufacturing (TSM · NYSE ADR / 2330 · TWSE)

<!-- gerado:dados -->
<!-- dados {"ticker": "TSM", "metodo": "FCFF", "data": "2026-12-11", "preco": 330.97, "moeda": "USD", "fv": 226.6254, "upside": -0.315269, "wacc": 0.128886, "required": 0.1314, "irr_implicita": 0.09748219506815073, "cagr_exigido": 0.1963870024119969, "par": {"metodo": "C", "rf": 0.0488, "erp": 0.05, "erp_fonte": "Kroll US ERP 5,0% (reafirmado a 2-09-2026) — custo_capital.json versao 2026-10-30b"}, "decisao": "Esperar", "proximo_report": "2027-01-14", "quarter": "Q3-26", "invalidadores": "0 de 5 · 2 em vigilancia", "g23": "OK", "cenarios": {"Digestao 2028-29": 165.0314, "Ciclo normaliza": 226.6254, "O ciclo paga (consenso)": 298.9407}, "base_nome": "Ciclo normaliza", "ponderado": 229.3057, "irr_esperada": 0.09843934627994896, "t1": 223.6737, "t2": 221.0975, "cheia": 189.9808, "peso_max": 0.0367932532423152, "bear": 165.0314, "bull": 298.9407, "irr": 9.75, "perfil": ["capex", "ciclico"], "devolucao_fcf_max": 99.8, "divida_liquida_sobe": false} -->
<!-- /gerado:dados -->

`revista 13-12-2026` · `Q3-2026` · `fecho USD 330,97 (11-12-2026, ADR = 5 acções)` · `template v6 · plugin v2.3` · `modelo: TSM_DCF.xlsx, G12 verde no recálculo local — falta F9 no Excel do PC` · `fontes: CapIQ (Annual, Quarterly, Estimates, Comps, Charts) 13-12-2026; 20-F 2023-2025; ER e FS Q4-25 a Q3-26; transcript 3Q26; receita de Novembro (10-12-2026)`

---

## 1. Sumário executivo

| Preço | Fair value base @WACC | Ponderado | Retorno implícito vs required | Decisão | 1.ª tranche / cheia | Próximo catalisador |
|---|---|---|---|---|---|---|
| $330,97 | $226,63 | $229,31 | 9,75% vs 13,14% | Esperar | $223,67 / $189,98 | Q4-26 e guidance 2027 (14-01-2027) |

A TSMC é o fabricante único do leading edge e do packaging avançado da AI, com margem EBITDA de 73% e caixa líquida de $80 mM; o negócio não está em causa, o preço sim.
A $330,97 o preço rende 9,75% ao ano no nosso base — exige um CAGR de receita de 19,2% a 10 anos (base 12,5%) para render o WACC de 12,89%.
Mais de metade do fosso face ao preço-alvo do consenso ($590) é taxa de desconto (β 1,50 do sector + CRP de Taiwan), não plano de negócio: ao plano do consenso e a 9,5% o valor seria $462.
Maior risco: o capex de $78–95 mM/ano dos próximos dois anos comprar só 0,29 de receita por dólar (histórico 0,49) se a procura de AI abrandar em 2028 (G20 em atenção); o cenário "o ciclo paga" vale $299 contra $227 no base.
Reversão G15 vs factos −6,6%: o capex terminal (31%) está abaixo do histórico FY24-25 (33,2%), porque o crescimento terminal é 4,5%, não 30%.
Não é "entrada faseada" porque mesmo o cenário favorável @WACC ($299) fica abaixo do preço; não é "evitar" porque a 10% de retorno exigido o base vale $319 — é uma questão de preço, não de tese.

---

## 2. Negócio e modelo de receita

Foundry pura: fabrica, por encomenda, os chips desenhados pelos clientes (Nvidia, Apple, AMD, Broadcom, Qualcomm, hyperscalers) e não vende chips próprios. Unidade de receita: wafers × preço por wafer, que sobe a cada nó (N3 → N2 → A14), mais advanced packaging (CoWoS, SoIC). A procura lê-se nas encomendas e na capacidade reservada pelos clientes com 1–2 anos de antecedência; a TSMC não publica book-to-bill — a gestão diz que a procura continua acima da oferta e que não consegue dizer se a lacuna em 2027 será maior ou menor, porque os clientes continuam a subir pedidos (transcript 3Q26).

| Plataforma (% receita) | 2025 | Q3-26 | Crescimento QoQ Q3-26 | O que é e quem paga |
|---|---|---|---|---|
| HPC (AI, CPU, rede) | 58% | 68% | +22% | Aceleradores, CPU e switches — Nvidia, AMD, Broadcom, hyperscalers |
| Smartphone | 29% | 21% | +10% | SoC de telemóvel — Apple, Qualcomm, MediaTek |
| IoT | 5% | 4% | +5% | |
| Automóvel | 5% | 4% | +23% | |

| KPI operacional | Q4-25 | Q1-26 | Q2-26 | Q3-26 |
|---|---|---|---|---|
| Receita USD mM | 33,7 | 35,9 | 40,2 | 46,7 |
| Nós ≤7nm, % da wafer revenue | 77% | 74% | 77% | 79% |
| N2 / N3 / N5, % da wafer revenue | — / 28% / 35% | — / 25% / 36% | 3% / 30% / 33% | 8% / 33% / 28% |

Receita anual: NT$1.587 / 2.264 / 2.162 / 2.894 / 3.809 mM em 2021–25 (secção 4); 2025 = $122,4 mM.

*Fonte: releases Q4-25 a Q3-26, Annual Report 2025, 20-F. Receita mensal: Outubro NT$586,9 mM (+59,7% YoY), Novembro NT$561,9 mM (+63,5% YoY).*

**Geografia:** América do Norte 75% (2025) e 79% (Q3-26); China 9% em 2025 e 5% no Q3-26 — encolhe por controlos de exportação dos EUA (regra de 19-11-2026). **Concentração:** 10 maiores clientes 70/76/78% da receita em 2023/24/25; maior cliente 25/22/19%, segundo 11/12/17% (20-F 2025). Os 10 maiores pesavam 93% das contas a receber em 2024. **Fornecedores:** ASML é fornecedor único de EUV; High-NA só em 2030.

---

## 3. Moat e concorrência

Rival de referência: **Samsung Foundry** (chegou primeiro ao GAA no 3nm, perdeu clientes por yield) e **Intel Foundry** (18A/14A, a ameaça mais séria a 3–5 anos, com apoio político dos EUA). A vantagem aparece nos números: margem EBITDA de 73% contra ~57% da UMC, foundry de nós maduros (implícito nos múltiplos do Comps CapIQ: 3,7x receita / 6,5x EBITDA), quota de 40% em "Foundry 2.0" (definição larga, Annual Report 2025) e quase totalidade do leading edge. Não aparece onde a TSMC é tomadora de preço: nós maduros e custos das fábricas fora de Taiwan (diluição de 2% na margem bruta em 2026, 3–4% nos próximos anos). O que a erode: um concorrente com yield competitivo no 2nm/14A e clientes dispostos a uma segunda fonte por razões geopolíticas — a velocidade é de anos, porque mudar de foundry obriga a redesenhar o chip. Teste do capital ilimitado: dinheiro compra fábricas e máquinas, não compra a curva de aprendizagem de yield nem a confiança de clientes que não querem um fornecedor-concorrente.

---

## 4. Histórico: das vendas ao cash flow

| NT$ mM | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | LTM Set-26 |
|---|---|---|---|---|---|---|
| Receita | 1.587 | 2.264 | 2.162 | 2.894 | 3.809 | 4.945 |
| EBITDA (SBC dentro) · margem | 1.072 · 67,6% | 1.559 · 68,8% | 1.454 · 67,2% | 1.985 · 68,6% | 2.624 · 68,9% | 3.613 · 73,1% |
| EBIT · margem | 650 · 40,9% | 1.121 · 49,5% | 922 · 42,6% | 1.322 · 45,7% | 1.936 · 50,8% | 2.867 · 58,0% |
| NOPAT (ETR) | 581 (10,6%) | 973 (13,2%) | 801 (13,1%) | 1.088 (17,7%) | 1.607 (17,0%) | 2.394 (16,5%) |
| + D&A | 422 | 437 | 532 | 663 | 688 | 746 |
| − Capex (bruto) | −839 | −1.083 | −950 | −956 | −1.272 | −1.647 |
| − ΔNWC (clientes + inventários − fornecedores) | −100 | −53 | −1 | −89 | +1 | −279 |
| FCFF · margem | 65 · 4,1% | 275 · 12,2% | 383 · 17,7% | 706 · 24,4% | 1.024 · 26,9% | 1.215 · 24,6% |
| − SBC | ~0 | −0,3 | −0,5 | −1,2 | −1,2 | ~−0,4 |
| **FCF do dono (CFO − capex)** | 273 | 528 | 292 | 870 | 1.003 | 1.481 |
| FCF/EBITDA · FCF/lucro | 25% · 46% | 34% · 53% | 20% · 34% | 44% · 75% | 38% · 59% | 41% · 58% |

*Fonte: CapIQ As Presented Annual (TWD) e FS Q3-26; LTM = Q4-25 + 9M26. Subsídios governamentais de PP&E (NT$76 mM em FY25, NT$168 mM no 9M26) não deduzidos ao capex.*

A margem EBITDA andou em 67–69% durante quatro anos, incluindo o downcycle de 2023 (receita −4,5%), e só agora está em 73% — o LTM é pico de ciclo, não normalização. O FCF do dono quintuplicou de FY21 para o LTM porque o capex caiu de 53% para 33% da receita depois da vaga do N3/N5. Não há non-GAAP: a TSMC reporta só em TIFRS e não exclui nada (G23 a zero); o SBC é irrelevante (prémio de participação nos lucros pago em dinheiro, já dentro do opex). O dinheiro não vem de dívida nem de emissão: o CFO de NT$2.275 mM em FY25 pagou o capex e NT$467 mM de dividendos.

---

## 5. Investimento e retorno

| | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | LTM |
|---|---|---|---|---|---|---|
| Capex / receita | 52,9% | 47,8% | 43,9% | 33,0% | 33,4% | 33,3% |
| D&A / receita | 26,6% | 19,3% | 24,6% | 22,9% | 18,1% | 15,1% |
| Capex / D&A | 2,0x | 2,5x | 1,8x | 1,4x | 1,8x | 2,2x |
| ROIC médio (NOPAT / PP&E + NWC) | 25,1% | 31,5% | 23,1% | 29,2% | 38,5% | 45,0% |
| ROIC incremental FY22→FY25 | | | | | 58% (ΔNOPAT 634 / Δcapital 1.087) | |

Fase do ciclo de capex: **novo ciclo a começar**. Orçamento 2026 de $60–64 mM, e a gestão diz que 2026–28 será "significativamente" mais alto que os três anos anteriores (transcript 3Q26); o consenso CapIQ tem capex de NT$1.986 / 2.562 / 2.959 mM em FY26/27/28 (35,6% / 33,2% / 30,3% da receita). É estrutural, não transitório: cada nó custa mais por wafer e a maquinaria deprecia em 5 anos (20-F, nota 15), por isso o capex nunca desceu abaixo de 30% da receita na última década.

**Receita nova por dólar de capex:** 0,49 de FY22 a FY25. O base compra 0,43 até ao Y5 e 0,29 até ao Y10, com ROIC marginal implícito de 32% (Y5) e 28% (Y10) — acima do WACC, mas abaixo do histórico: **G20 em atenção**. Consequência aplicada: o cenário "o ciclo paga" (crescimento e capex do consenso) está na matriz e vale +$72 sobre o base. ROIC marginal implícito > WACC em todos os anos: o ciclo cria valor, a questão é quanto.

---

## 6. Balanço e estrutura de capital

Caixa e aplicações correntes NT$4.017 mM ($121,6 mM ao câmbio de 33,044); dívida financeira NT$1.032 mM (obrigações 770 + parte corrente 213 + bancos 48), leases IFRS 16 NT$34 mM, dividendos declarados por pagar NT$363 mM (tratados como dívida: pertencem a accionistas registados). **Caixa líquida ajustada ≈ $80 mM** (ponte do modelo, com investimentos de LP a 50% e minoritários). Sem covenants relevantes; rating n/d nos documentos (soberano de Taiwan Aa3, Damodaran). Recompras irrelevantes; acções em circulação estáveis em 25.932 M há 5 anos. Activos não operacionais: investimentos de longo prazo NT$225 mM (participações e aplicações não correntes).

### Alocação de capital

| Ano | CFO | Dívida nova (líq.) | Capex | M&A | Recompras | Dividendos | Devolução/FCF do dono | Preço médio de recompra vs FV |
|---|---|---|---|---|---|---|---|---|
| 2023 | 1.242 | +70 | −950 | — | — | −292 | 100% | n/a |
| 2024 | 1.826 | +56 | −956 | — | −3 | −363 | 42% | n/a |
| 2025 | 2.275 | +40 | −1.272 | — | — | −467 | 47% | n/a |

*NT$ mM. Fonte: CapIQ Annual.* Devolução máxima de 100% do FCF do dono em 2023 (o ano de pior ciclo), sem subir a dívida líquida: a caixa líquida cresceu todos os anos. Custo da dívida ~1,8% (juros pagos NT$19 mM em FY25 sobre ~NT$1.064 mM) contra retorno implícito de 9,75% e FCF yield de 2,6% LTM — a dívida é marginal. Stress do pior ano do ciclo: um 2023 aplicado a hoje (receita −5%, margem EBITDA 67%) ainda deixa CFO > capex de 33% da receita.

---

## 7. Projecções

<!-- gerado:cascata -->
| $ M | Y1 | % receita | Y10 | % receita |
|---|---|---|---|---|
| Receita | 222.301 | 100,0% | 510.498 | 100,0% |
| Cash opex *(SBC dentro)* | −58.910 | 26,5% | −160.807 | 31,5% |
| **EBITDA** | 163.391 | 73,5% | 349.691 | 68,5% |
| D&A | −32.124 | 14,5% | −126.459 | 24,8% |
| **EBIT** | 131.267 | 59,0% | 223.232 | 43,7% |
| Imposto operacional | −22.315 | 10,0% | −40.182 | 7,9% |
| **NOPAT** | 108.952 | 49,0% | 183.051 | 35,9% |
| + D&A | 32.124 | 14,5% | 126.459 | 24,8% |
| Capex | −77.805 | 35,0% | −158.255 | 31,0% |
| Δ NWC | −3.945 | 1,8% | −1.319 | 0,3% |
| **FCFF** | 59.325 | 26,7% | 149.936 | 29,4% |

*Receita LTM de partida $156.550 M. Conversão FCFF/EBITDA: Y1 36% · Y10 43%.*

*G23 — exclusões de caixa que recorrem: 0,00% da receita nos últimos 8 trimestres; margens do base em GAAP, já dentro do cash opex.*
<!-- /gerado:cascata -->

| $ mM (base "Ciclo normaliza") | Y1 (Set-27) | Y2 | Y3 | Y4 | Y5 | Terminal (Y10) |
|---|---|---|---|---|---|---|
| Receita (cresc.) | 222,3 (+42%) | 277,9 (+25%) | 316,8 (+14%) | 348,5 (+10%) | 379,8 (+9%) | 510,5 (+4,5%; g 3%) |
| Margem EBITDA | 73,5% | 73,0% | 72,5% | 71,5% | 71,0% | 68,5% |
| Capex / receita | 35% | 34% | 33% | 33% | 32% | 31% |
| FCFF | 59,3 | 78,5 | 93,6 | 100,6 | 113,6 | 149,9 |
| ROIC marginal implícito | | | | | 32% | 28% |

**Âncoras.** Crescimento Y1 = consenso (+41,7% em USD, CapIQ FY26/FY27 a ~32,5 TWD/USD; o 4.º trimestre está 68% feito com Outubro e Novembro). Y2 (+25%) = consenso FY28 (+26,6% em TWD). A partir do Y3 fica abaixo do consenso (FY29 +16%, n=3) e desce até 4,5%: a curva de procura da AI é o pressuposto mais discutível e o mais sensível (G13). Margem EBITDA a descer de 73,5% para 68,5% = média FY22–25 (facto próprio): diluição das fábricas no estrangeiro (3–4 pp de margem bruta, guidance) e fim do pico. Capex de 35% a 31% (facto FY24–25 33,2%; consenso FY28 30,3%). Imposto 17–18% (guidance FY26). D&A por classe: maquinaria 5 anos (75% do capex novo), edifícios 15 anos (25%), carteira em três tranches calibradas ao run-rate do Q3-26. **G21:** margem EBIT Y10 de 43,7% contra média pré-ciclo FY22–24 de 45,9% — dentro dos 5 pp. **G15:** âncora estrutural por par dispensada (proposta, a confirmar pelo Hugo) porque o Comps não tem foundry de leading edge; o terminal ancora no facto próprio.

---

## 8. Métricas do sector e múltiplos

| Métrica (porquê esta) | LTM | Forward (NTM) | Mediana 5a (própria) | Pares (mediana Comps CapIQ) |
|---|---|---|---|---|
| EV/EBITDA (capital intensivo: o EBITDA mede a capacidade antes do capex) | 13,6x | 9,2x | 12,9x (3a 14,4x; 10a 11,1x) | 12,2x LTM · 8,9x NTM |
| EV/(EBITDA − capex) (perfil capex: o que sobra depois de investir) | — | 19,1x | n/d | n/d |
| P/E (o mercado taiwanês e o sell-side negociam em P/E) | 20,6x | 14,1x | n/d | 18,2x LTM · 14,4x NTM |
| EV/receita | 10,0x | 6,7x | n/d | 3,4x LTM · 2,6x NTM |

*Fonte: CapIQ Comps (USD, 13-12-2026) e Charts (EV/EBITDA LTM da 2330.TW, diário, Dez-2016 a 11-12-2026). Pares do CapIQ: UMC, MediaTek, Broadcom, Micron, SK hynix, Novatek, Realtek, AMD, ASE, ChipMOS — só a UMC é foundry; a comparação é contexto, não âncora.*

Contra a própria história a TSMC está na mediana (13,6x contra 12,9x a 5 anos), não barata: o "P/E forward de 13x contra 18x de média" que circulou em Novembro mistura um forward com lucros de pico. O ADR negoceia com **prémio de 8,8%** sobre a 2330.TW (NT$2.010 × 5 / 33,044 = $304,14 por ADR): a fundamentais iguais, Taipé é mais barata.

---

## 9. Custo de capital

| Rf (10Y, data) | ERP (Kroll) | CRP | β (sector, data) | β sensibilidade | Kd | D/(D+E) | WACC | Required (nível) |
|---|---|---|---|---|---|---|---|---|
| 4,88% (UST, 11-12-2026) | 5,0% | 0,55% (Taiwan 0,78% − EUA 0,23%, Damodaran 05-01-2026) | 1,50 (Damodaran US Semiconductor, Jan-2026, N=66) | 1,36 (regressão 5a ADR vs SPY) → FV $244,72 | 5,0% | 2,5% | 12,89% | 13,14% (nível 2 desce a 1 com CRP: WACC + 25 bp) |

Ke 13,11%. A ±100 bp no Ke o FV vai de $206,17 a $251,76. Com o β de regressão de 5 anos (1,36, R² 0,39) o FV é $244,72; a 2 anos (1,65, R² 0,58) seria mais baixo — governa o sector, que é o mais conservador dos defensáveis. Sem CRP: $239,43. A β 1,0 (WACC 10,4%) o base valeria $302,90. A regressão foi calculada sobre preços semanais do Alpha Vantage, não sobre o export do CapIQ (não veio nas Key Stats).

---

## 10. Valuation

<!-- gerado:cenarios -->
| | Digestao 2028-29 | **Ciclo normaliza** | O ciclo paga (consenso) | Ponderado |
|---|---|---|---|---|
| Probabilidade | 25% | 50% | 25% | — |
| Valor @WACC | $165,03 | $226,63 | $298,94 | $229,31 |
| Valor @required | $161,26 | $221,10 | $291,24 | $223,67 |
| IRR ao preço de hoje | 7,75% | 9,75% | 11,97% | 9,84% |
| CAGR 10a · EBITDA Y10 | 8,30% · 68,5% | 12,55% · 68,5% | 14,79% · 71,0% | |

| Cenário ＼ taxa | WACC -100bp 11,89% | WACC actual 12,89% | Required 13,14% |
|---|---|---|---|
| Digestao 2028-29 | ▼ $182 | ▼ $165 | ▼ $161 |
| **Ciclo normaliza** | ▼ $252 | ▼ $227 | ▼ $221 |
| O ciclo paga (consenso) | $334 | ▼ $299 | ▼ $291 |

*(▼ abaixo do preço actual.)* Probabilidade implícita do favorável: 100%.
<!-- /gerado:cenarios -->

| Cenário (nome) | p | História | Cresc. | Margem Y10 | FV @WACC | FV @required |
|---|---|---|---|---|---|---|
| Digestão 2028-29 | 25% | Os hyperscalers param para digerir: receita +10% e −8% em 2028-29, margem a 67%, capex a cair para 29% | CAGR 8,3% | EBITDA 68,5% | $165,03 | $161,26 |
| **Ciclo normaliza** | 50% | 2027 como o consenso, depois o crescimento desce para 4,5% e a margem volta à média de 2022-25 | CAGR 12,5% | EBITDA 68,5% | **$226,63** | $221,10 |
| O ciclo paga (consenso) | 25% | O capex de 2026-28 compra o crescimento que o consenso modela e a margem fica em 71% | CAGR 14,8% | EBITDA 71,0% | $298,94 | $291,24 |

Probabilidades 25/50/25 declaradas antes dos valores. Ponderado $229,31. Peso do terminal no EV 45%. **Ponte EV → equity:** EV $1.095.025 M + caixa 121.565 + 50% de investimentos de LP 3.399 − dívida e dividendos por pagar 43.247 − minoritários 1.372 = equity $1.175.370 M ÷ 5.186,4 M ADR = **$226,63**.

<!-- gerado:reverse -->
**A $330,97 o preço rende 9,75% ao ano** — contra 12,89% de WACC e 13,14% exigidos. O nosso base vale **$226,63** (−31,5%).

*O que o preço implica, um pressuposto de cada vez (os outros no base, ao WACC):*

| Pressuposto | Nosso base | O preço implica | Diferença | Valor/acção por passo | Âncora |
|---|---|---|---|---|---|
| Crescimento da receita *(CAGR 10a)* | 12,5% | **19,2%** | +6,6 pp | ±1 pp/ano → +$13,10 / −$12,27 | — |
| Margem EBITDA *(Y10)* | 68,5% | **86,1%** | +17,6 pp | ±1 pp → +$5,92 / −$5,92 | — |
| Capex / receita *(Y10)* | 31,0% | **14,7%** | −16,3 pp | ∓1 pp → +$6,39 / −$6,39 | — |
| Taxa de desconto *(WACC)* | 12,89% | **9,75%** | −314 bp | ∓50 bp → +$11,89 / −$10,73 | — |
| Crescimento perpétuo *(g)* | 3,00% | **7,94%** | +494 bp | ±50 bp → +$5,56 / −$5,02 | — |

**Grelha — valor por acção ao WACC** *(CAGR de receita 10a × margem EBITDA Y10; base a negrito; ▼ abaixo do preço de $330,97)*

| CAGR 10a ＼ EBITDA Y10 | 62,5% | 65,5% | 68,5% | 70,5% | 73,5% |
|---|---|---|---|---|---|
| 9,5% | ▼ $162,8 | ▼ $177,5 | ▼ $192,1 | ▼ $201,9 | ▼ $216,6 |
| 11,0% | ▼ $176,3 | ▼ $192,4 | ▼ $208,5 | ▼ $219,3 | ▼ $235,4 |
| **12,5%** | ▼ $191,1 | ▼ $208,9 | **▼ $226,6** | ▼ $238,5 | ▼ $256,2 |
| 14,1% | ▼ $207,5 | ▼ $227,0 | ▼ $246,6 | ▼ $259,7 | ▼ $279,2 |
| 15,6% | ▼ $225,5 | ▼ $247,1 | ▼ $268,7 | ▼ $283,0 | ▼ $304,6 |

*Na linha do base, com capex/receita constante:*

| Capex/receita ＼ EBITDA Y10 | 62,5% | 65,5% | 68,5% | 70,5% | 73,5% |
|---|---|---|---|---|---|
| 30,0% | ▼ $202,2 | ▼ $220,0 | ▼ $237,8 | ▼ $249,6 | ▼ $267,4 |
| 31,0% | ▼ $195,9 | ▼ $213,6 | ▼ $231,4 | ▼ $243,2 | ▼ $261,0 |
| 33,0% | ▼ $183,1 | ▼ $200,8 | ▼ $218,6 | ▼ $230,5 | ▼ $248,2 |

**Em números falsificáveis — o Y4 que o preço exige para render 13,14%** *(Y1–Y2 no base; fade deslocado +915 bp; CAGR 10a 20,1%)*

| Y4 | Preço exige | Nosso base | Consenso |
|---|---|---|---|
| Receita | $407.759 M | $348.457 M | — |
| EBITDA *(SBC dentro)* | $291.548 M | $249.147 M | — |
| FCFF | $114.556 M | $100.647 M | — |
| NOPAT por acção | $34,99 | $28,73 | — |
<!-- /gerado:reverse -->

<!-- gerado:reverse-motores -->
**Motor A — retorno que o preço oferece** *(IRR ao preço de hoje, sem re-rating)*

| | IRR |
|---|---|
| Digestao 2028-29 | 7,75% |
| **Ciclo normaliza** | 9,75% |
| O ciclo paga (consenso) | 11,97% |
| Ponderado | 9,84% |
| Base com crescimento −3 pp · cash opex +3 pp · g −1 pp | 8,54% · 9,20% · 9,17% |

**Motor B — crescimento exigido** *(CAGR de receita 10a, por retorno exigido × margem EBITDA Y10)*

| Retorno exigido ＼ EBITDA Y10 | 62,5% | 65,5% | 68,5% | 71,5% |
|---|---|---|---|---|
| WACC 12,89% | 22,3% | 20,6% | 19,2% | 17,8% |
| WACC + 25 bp (nivel 1) 13,14% | 22,8% | 21,1% | 19,6% | 18,3% |
| Required 13,14% | 22,8% | 21,1% | 19,6% | 18,3% |
| 9,00% | 13,5% | 12,0% | 10,7% | 9,5% |
| 10,00% | 16,0% | 14,5% | 13,1% | 11,9% |
<!-- /gerado:reverse-motores -->

**Teste às estimativas.** O consenso para 2026-27 é exequível: o Q4 está 68% feito com Outubro e Novembro, e a capacidade de N2 duplica em 2027. Para 2028 em diante é opinião: o consenso tem margem bruta de 66,9% em FY28 apesar da diluição de 3–4 pp que a gestão anunciou, e só 2–3 estimativas para 2029-30. **Fosso face ao preço-alvo** ($590, n=20; FV/PT 0,38): plano de negócio +$72 (base → "o ciclo paga"), taxa +$163 (12,89% → 9,5%), resto +$128 (múltiplos de saída do sell-side). Mais de metade é taxa.

**Ponte do fair value:** primeira avaliação com modelo; a ficha de 23-11-2026 era uma triagem sem FV (não há config anterior para o `08_ponte.py`). **Matriz business plan × taxa:** no bloco de cenários acima.

---

## 11. Sensibilidades

<!-- gerado:g13 -->
| Driver | Banda | Favorável | Adverso | Amplitude |
|---|---|---|---|---|
| Crescimento da receita | +3,0 / -3,0 pp | $268,66 | $192,12 | $76,54 |
| Capex / receita | -5,0 / +5,0 pp | $258,55 | $194,70 | $63,86 |
| WACC *(taxa — não é eixo)* | -1,0 / +1,0 pp | $251,76 | $206,17 | $45,58 |
| Cash opex / receita | -3,0 / +3,0 pp | $244,39 | $208,86 | $35,53 |
| Taxa de imposto | -5,0 / +5,0 pp | $243,53 | $209,72 | $33,81 |
| g perpetuo *(taxa — não é eixo)* | +1,0 / -1,0 pp | $238,36 | $217,04 | $21,32 |
| NWC / delta receita | -2,0 / +4,0 pp | $227,79 | $224,29 | $3,50 |
| Vida do capex novo | +2,7 / -1,8 anos | $223,22 | $229,18 | $-5,96 |
<!-- /gerado:g13 -->

O crescimento da receita move o valor mais do que qualquer outro driver ($77 de amplitude a ±3 pp/ano), seguido do capex ($64 a ±5 pp) e do WACC ($46 a ±100 bp). Stress test aritmético (receita −5 pp/ano, cash opex +4 pp, capex +2 pp, WACC +100 bp): $134,60, −59% face ao preço.

---

## 12. Decisão

<!-- gerado:escada -->
| Banda | Preço | Assimetria fav:adv @WACC |
|---|---|---|
| Preco actual | $330,97 | -0,19x |
| Fair value base @WACC | $226,63 | 1,17x |
| 1a tranche — ponderado @req | $223,67 | 1,28x |
| 2a tranche — base @req | $221,10 | 1,39x |
| Posicao cheia — base com o driver dominante adverso @req | $189,98 | 4,37x |

Fronteira de 2,0x: $209,67 · peso máximo 3,7% (cauda: Digestao 2028-29 @WACC+1pp = $151,06)
<!-- /gerado:escada -->

| Degrau | Preço | Retorno | Base |
|---|---|---|---|
| 1.ª tranche | $223,67 | 13,14% | ponderado @required |
| 2.ª tranche | $221,10 | 13,14% | base @required |
| Cheia | $189,98 | 13,14% | base com capex +5 pp @required |

Contra a régua do plano (índice + 250 bp = 10,5%), o base só rende o mínimo abaixo de $297,94 — é aí que a TSM entra no ranking, ainda acima da escada do método. Peso máximo: 3,7% da carteira (perda de 2% no cenário "Digestão 2028-29" @WACC+1pp, $151,06). O risco de bloqueio de Taiwan não está no modelo (é binário) e é mais uma razão para não passar este peso.

| # | Invalidador (falsificável) | Threshold | Valor actual | Estado | Fonte |
|---|---|---|---|---|---|
| 1 | Margem bruta guiada para 2027 | < 63% | Q4-26 guia 65–67% | OK | ER 3Q26; call de 14-01-2027 |
| 2 | Crescimento de receita 2027 guiado (USD) | < 20% | Consenso FY27 +38% (TWD) | Vigiar | call de 14-01-2027 |
| 3 | Hyperscalers a cortar capex de 2027 face a 2026 | ≥ 2 dos 4 | Alphabet, Amazon, Meta a subir; Microsoft cortou 2026 por capacidade | OK | resultados do Q4, Jan–Fev 2027 |
| 4 | Problema contabilístico material confirmado no maior cliente (Nvidia) | Reexpressão ou acção da SEC | Exame reportado pela Reuters em Nov-2026, não confirmado | Vigiar | 10-Q/10-K da Nvidia |
| 5 | Alocação de capital: dividendos acima do FCF do dono com dívida líquida a subir | Devolução > 100% e caixa líquida a cair | 47% (FY25), caixa líquida a subir | OK | Annual / FS trimestrais |

**Regra de venda aplicada:** não detida. Tese partida = invalidadores 1 e 2, ou o 4. Tecto 15% por nome e 45% em IA directa (NVDA, ASML, GOOGL, META, AMZN já lá estão) e peso máximo da ficha 3,7%. Overvalued acima do favorável @WACC ($298,94) **e** retorno implícito < 8% — a partir de $446,57.

**Catalisadores:** ~10-01-2027 — receita de Dezembro · 14-01-2027 — Q4-26 e guidance de 2027 (receita, margem, capex) · finais de Jan/Fev 2027 — capex 2027 dos hyperscalers · finais de Fev 2027 — resultados da Nvidia.

---

## A. Séries completas e reconciliações

| NT$ mM | Q4-25 | Q1-26 | Q2-26 | Q3-26 |
|---|---|---|---|---|
| Receita | 1.046,1 | 1.134,1 | 1.270,4 | 1.494,2 |
| Receita USD mM | 33,7 | 35,9 | 40,2 | 46,7 |
| Margem bruta | 62,3% | 66,2% | 67,7% | 66,4% |
| Margem operacional | 54,0% | 58,1% | 60,3% | 58,7% |
| D&A | 162,1 | 165,5 | 198,5 | 220,2 |
| Capex (bruto) | 356,9 | 350,8 | 496,0 | 443,2 |
| CFO | 725,5 | 699,0 | 783,4 | 919,8 |

*Fonte: FS condensadas Q4-25 a Q3-26. Reconciliação do G10: no export trimestral do CapIQ, Q1–Q3 vêm em milhares de TWD e o Q4 em milhões, e o cash flow é acumulado no ano; usaram-se os releases.*

## B. Gráficos de suporte

EV/EBITDA LTM da 2330.TW: 13,6x hoje, mediana 12,9x a 5 anos, mínimo 6,3x, máximo 21,9x (CapIQ Charts). Leitura: o múltiplo já desceu do pico de Outubro, mas não para baixo da média.

## C. SWOT e legal, regulatório e fiscal

**Forças:** monopólio de facto no leading edge e no CoWoS; caixa líquida; clientes presos por anos de design. **Fraquezas:** concentração (10 clientes = 78%); fábricas fora de Taiwan diluem a margem. **Oportunidades:** N2 e A14; agentic AI e CPUs para AI; aumentos de preço. **Ameaças:** bloqueio ou quarentena de Taiwan (exercícios com 100+ navios em Nov-2026); controlos de exportação dos EUA (regra de 19-11-2026, China 5% da receita); Intel 18A/14A com apoio dos EUA; tool inflation. Subsídios recebidos dos EUA, Japão, Alemanha e China (NT$168 mM no 9M26) têm cláusulas de devolução (20-F, risk factors).

## D. Sentimento

Consenso CapIQ 13-12-2026: PT do ADR $590,09 (n=20, máx. $1.000, mín. $440); PT da 2330.TW NT$3.417 (n=35); recomendação média Buy (1,5). EPS ADR FY26/27/28 $17,50 / $23,42 / $29,88. Insiders e short interest: n/d (não pedidos no export).

## E. Log de fair value e decisões

| Data | Preço | FV | Par Rf/ERP | Decisão |
|---|---|---|---|---|
| 23-11-2026 | $318,71 | — (triagem 13/16) | — | Comprar por tranches com T1 reduzida (triagem, sem modelo) |
| 13-12-2026 | $330,97 | $226,63 | C · 4,88% / 5,0% · CRP 0,55% | Esperar — 1.ª tranche < $223,67 |

## F. Changelog

- 13-12-2026 — ficha refeita em template v6 com modelo (`TSM_DCF.xlsx`, pipeline v2.x verde). A decisão de 23-11 (comprar por tranches) fica revogada: assentava em múltiplos de agregador; com o custo de capital da carteira (β 1,50 + CRP) o preço rende 9,75% contra 13,14% exigidos. Versão anterior em `_arquivo/TSM_Ficha_20261123.md`.
- 13-12-2026 — o cenário favorável passou de "A AI continua a pagar" (capex do base) para "O ciclo paga (consenso)" por obrigação do G20 (capex e crescimento a andar juntos); probabilidades não mudaram.

## G. Notas de método e gates

- **G17** OK: preço de 11-12-2026 posterior à receita de Novembro (10-12) e às FS do Q3. **G18** OK: tabela no `Leia-me` do Excel (dívida com leases e dividendos por pagar; capex bruto; 5.186,4 M ADR).
- **G10** disparou — resolvido (unidades do export trimestral). **G15** reversão vs factos −6,6% (capex terminal) — frase no sumário; vs consenso −1,7%. **Âncora estrutural dispensada — PROPOSTA, por confirmar pelo Hugo.** **G20** atenção (0,29 vs 0,49), cenário "o ciclo paga" na matriz. **G21** OK. **G23** OK (sem exclusões).
- **G19:** o `custo_capital.py` não chegou ao Treasury.gov (proxy da sessão); o Rf de 4,88% a 11-12-2026 foi lido no CSV do Treasury.gov e escrito à mão no config com a fonte. Beta de regressão calculado sobre Alpha Vantage, não CapIQ — pedir o export para confirmar.
- **Excel:** recalculado localmente (1.145 células, 0 erros, G12 verde); falta abrir e fazer F9 no Excel do PC antes de citar como "Excel citável".
- Em falta: short interest, insiders, consenso FY29-30 com mais de 3 estimativas.
