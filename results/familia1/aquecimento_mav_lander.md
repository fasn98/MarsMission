# Aquecimento do MAV pelo lander na espera da família 1 (gerado por tools/aquecimento_mav_lander.py)

Decisão do Fabio no portão da Etapa 2 (2026-11-30), risco térmico, opção 1. **Calculado, não verificado; NÃO validado.**

## Pergunta

O lander fornece a energia que falta para manter o MAV aquecido, inclusive durante a tempestade global, e com que margem?

## Entradas

- **Espera:** do pouso (2029-09-20, results/etapa7.2/rotas_mav.yaml) ao lançamento do MAV de cada configuração do orbitador só elétrico que fecha a 380 km (as soluções gravadas verificadas de tools/orbitador_so_eletrico.py); 503 sóis simulados, até 2031-02-18.
- **RHUs do MAV:** até o teto da P-126 (24, NÃO VALIDADA), com a potência do ano do lançamento do MAV ([F155] p. 1); o resto do calor (modelo da P-027) é elétrico, pelo lander (P-130, NÃO VALIDADA, aprovada pelo Fabio em 2026-12-01: toda a energia entregue ao MAV vira calor nele; as perdas de distribuição ficam do lado do lander e não entram na conta, pendência registrada na P-130).
- **Fonte de energia do lander, como está no estudo:** solar com sobrevivência, opção C + RHU, a linha de base do ADR 0015 (nota do 2º portão da Etapa 4.1, 2026-10-31; números vigentes desde a nota da Etapa 4.2); a opção C sem RHU (alternativa do mesmo ADR) ao lado. Área do painel e bateria de results/etapa4.1/energia.yaml; a demanda troca o aquecimento do MAV antigo da Etapa 4.1 pelo elétrico de cada caso.
- **Céu:** operação normal com τ = 0,4 em todos os sóis; sobrevivência (P-056) com τ = 8,5 (usado até 6, o limite do modelo) nos sóis com Ls de 180° a 340° (P-124): a tempestade pode começar em qualquer um deles. Poeira acumulada sol a sol desde o pouso.
- **Margem:** produção / (demanda × 1,125) − 1 no pior sol (P-029, como na Etapa 4.1).

| Lander | Área (m²) | Bateria (kg) | Bateria útil (Wh) | RHUs do próprio lander | Sobrevivência sem o MAV (Wh/sol) |
| :- | -: | -: | -: | -: | -: |
| C + RHU (linha de base, ADR 0015) | 32,8 | 105 | 2 572 | 35 | 503 |
| C sem RHU (alternativa, ADR 0015) | 46,8 | 105 | 2 572 | 0 | 1 357 |

## Resposta

Todas as configurações que fecham a 380 km; o pior caso de cada MAV e lander (a margem mínima entre as configurações). Margem na tempestade com τ ≤ 6 (o limite do modelo); acima disso, ver a coluna da P-057 e os Limites.

| MAV | Lander | RHUs só com RHU | RHUs do MAV | Elétrico (W) | RHUs da missão | Margem normal | Margem na tempestade | Com a P-059 | Cobertura com τ = 10,8 | O lander fornece (τ ≤ 6)? |
| :- | :- | :- | :- | :- | :- | -: | -: | -: | -: | :- |
| Sólido, lei A da P-113, com a margem da P-014 | C + RHU (linha de base, ADR 0015) | 28 | 24 | 2,5–2,8 | 59 | 87 % | 371 % | 274 % | 69 % | sim |
| Sólido, lei A da P-113, com a margem da P-014 | C sem RHU (alternativa, ADR 0015) | 28 | 24 | 2,5–2,8 | 24 | 166 % | 170 % | 114 % | 40 % | sim |
| Sólido, lei A da P-113, sem margem | C + RHU (linha de base, ADR 0015) | 24 | 24 | 0,0 | 59 | 90 % | 435 % | 325 % | 79 % | sim |
| Sólido, lei A da P-113, sem margem | C sem RHU (alternativa, ADR 0015) | 24 | 24 | 0,0 | 24 | 171 % | 183 % | 125 % | 42 % | sim |
| Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | C + RHU (linha de base, ADR 0015) | 44–45 | 24 | 14,8–15,0 | 59 | 72 % | 208 % | 145 % | 45 % | sim |
| Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | C sem RHU (alternativa, ADR 0015) | 44–45 | 24 | 14,8–15,0 | 24 | 145 % | 122 % | 77 % | 33 % | sim |
| Hipergólico 4 × 164:1, 380 km, sem margem | C + RHU (linha de base, ADR 0015) | 37 | 24 | 9,0–9,3 | 59 | 78 % | 268 % | 192 % | 54 % | sim |
| Hipergólico 4 × 164:1, 380 km, sem margem | C sem RHU (alternativa, ADR 0015) | 37 | 24 | 9,0–9,3 | 24 | 155 % | 142 % | 93 % | 36 % | sim |

**Conflito com a P-126:** a linha de base C + RHU já tem 35 RHUs no próprio lander, acima do teto de 24. Com os RHUs do MAV, a missão chega a 59 RHUs. Só com o lander C sem RHU a missão fica dentro do teto. Se o teto vale para a missão inteira, a fonte do lander deixa de ser a C + RHU (decisão do Fabio).

**Decisão do Fabio (2026-12-01):** o teto da P-126 vale para a missão inteira. As linhas com o lander C + RHU ficam acima do teto; dentro dele ficam as do lander C sem RHU, cuja sobrevivência já inclui os aquecedores elétricos do próprio lander. O ADR 0015 não mudou; o que mudaria no lander está na issue #86.

## Por configuração

| Propulsor | Ativos | Lançamento do MAV | Dias | MAV | Calor (W) | RHUs só com RHU | RHUs do MAV | Elétrico (W) | Lander | RHUs da missão | Margem normal (pior sol, Ls) | Margem na tempestade, τ ≤ 6 (pior sol, Ls) | Com a P-059 | Cobertura com τ = 10,8 (P-057) | Bateria: normal / tempestade |
| :- | -: | :- | -: | :- | -: | -: | -: | -: | :- | -: | :- | :- | -: | -: | :- |
| NEXT-C | 3 | 2031-01-02 | 469 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 106 % (2031-01-02, 82°) | 371 % (2030-03-16, 299°) | 274 % | 69 % | 39 % / 799 % |
| NEXT-C | 3 | 2031-01-02 | 469 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,8 | C sem RHU (alternativa, ADR 0015) | 24 | 194 % (2031-01-02, 82°) | 170 % (2030-03-16, 299°) | 114 % | 40 % | 39 % / 261 % |
| NEXT-C | 3 | 2031-01-02 | 469 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 110 % (2031-01-02, 82°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| NEXT-C | 3 | 2031-01-02 | 469 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 200 % (2031-01-02, 82°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| NEXT-C | 3 | 2031-01-02 | 469 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 45 | 24 | 15,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 90 % (2031-01-02, 82°) | 208 % (2030-03-16, 299°) | 145 % | 45 % | 28 % / 489 % |
| NEXT-C | 3 | 2031-01-02 | 469 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 45 | 24 | 15,0 | C sem RHU (alternativa, ADR 0015) | 24 | 171 % (2031-01-02, 82°) | 122 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 198 % |
| NEXT-C | 3 | 2031-01-02 | 469 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,3 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 97 % (2031-01-02, 82°) | 268 % (2030-03-16, 299°) | 192 % | 54 % | 33 % / 603 % |
| NEXT-C | 3 | 2031-01-02 | 469 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,3 | C sem RHU (alternativa, ADR 0015) | 24 | 181 % (2031-01-02, 82°) | 142 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 224 % |
| NEXT-C | 4 | 2030-12-07 | 443 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 120 % (2030-12-07, 71°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| NEXT-C | 4 | 2030-12-07 | 443 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 214 % (2030-12-07, 71°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| NEXT-C | 4 | 2030-12-07 | 443 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 124 % (2030-12-07, 71°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| NEXT-C | 4 | 2030-12-07 | 443 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 220 % (2030-12-07, 71°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| NEXT-C | 4 | 2030-12-07 | 443 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 103 % (2030-12-07, 71°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| NEXT-C | 4 | 2030-12-07 | 443 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 190 % (2030-12-07, 71°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| NEXT-C | 4 | 2030-12-07 | 443 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 111 % (2030-12-07, 71°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| NEXT-C | 4 | 2030-12-07 | 443 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 201 % (2030-12-07, 71°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |
| NEXT-C | 5 | 2030-11-06 | 412 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 140 % (2030-11-06, 57°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| NEXT-C | 5 | 2030-11-06 | 412 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 243 % (2030-11-06, 57°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| NEXT-C | 5 | 2030-11-06 | 412 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 145 % (2030-11-06, 57°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| NEXT-C | 5 | 2030-11-06 | 412 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 249 % (2030-11-06, 57°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| NEXT-C | 5 | 2030-11-06 | 412 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 121 % (2030-11-06, 57°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| NEXT-C | 5 | 2030-11-06 | 412 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 216 % (2030-11-06, 57°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| NEXT-C | 5 | 2030-11-06 | 412 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 130 % (2030-11-06, 57°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| NEXT-C | 5 | 2030-11-06 | 412 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 228 % (2030-11-06, 57°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |
| NEXT-C | 6 | 2030-12-05 | 441 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 121 % (2030-12-05, 70°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| NEXT-C | 6 | 2030-12-05 | 441 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 216 % (2030-12-05, 70°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| NEXT-C | 6 | 2030-12-05 | 441 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 125 % (2030-12-05, 70°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| NEXT-C | 6 | 2030-12-05 | 441 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 221 % (2030-12-05, 70°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| NEXT-C | 6 | 2030-12-05 | 441 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 104 % (2030-12-05, 70°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| NEXT-C | 6 | 2030-12-05 | 441 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 191 % (2030-12-05, 70°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| NEXT-C | 6 | 2030-12-05 | 441 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 112 % (2030-12-05, 70°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| NEXT-C | 6 | 2030-12-05 | 441 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 202 % (2030-12-05, 70°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |
| NEXT-C | 7 | 2030-12-11 | 447 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 118 % (2030-12-11, 73°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| NEXT-C | 7 | 2030-12-11 | 447 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 211 % (2030-12-11, 73°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| NEXT-C | 7 | 2030-12-11 | 447 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 122 % (2030-12-11, 73°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| NEXT-C | 7 | 2030-12-11 | 447 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 216 % (2030-12-11, 73°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| NEXT-C | 7 | 2030-12-11 | 447 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 101 % (2030-12-11, 73°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| NEXT-C | 7 | 2030-12-11 | 447 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 186 % (2030-12-11, 73°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| NEXT-C | 7 | 2030-12-11 | 447 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 109 % (2030-12-11, 73°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| NEXT-C | 7 | 2030-12-11 | 447 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 197 % (2030-12-11, 73°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |
| XIPS-25 | 4 | 2031-02-18 | 516 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 87 % (2031-02-17, 103°) | 371 % (2030-03-16, 299°) | 274 % | 69 % | 39 % / 799 % |
| XIPS-25 | 4 | 2031-02-18 | 516 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,8 | C sem RHU (alternativa, ADR 0015) | 24 | 166 % (2031-02-17, 103°) | 170 % (2030-03-16, 299°) | 114 % | 40 % | 39 % / 261 % |
| XIPS-25 | 4 | 2031-02-18 | 516 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 90 % (2031-02-17, 103°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| XIPS-25 | 4 | 2031-02-18 | 516 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 171 % (2031-02-17, 103°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| XIPS-25 | 4 | 2031-02-18 | 516 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 45 | 24 | 15,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 72 % (2031-02-17, 103°) | 208 % (2030-03-16, 299°) | 145 % | 45 % | 28 % / 489 % |
| XIPS-25 | 4 | 2031-02-18 | 516 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 45 | 24 | 15,0 | C sem RHU (alternativa, ADR 0015) | 24 | 145 % (2031-02-17, 103°) | 122 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 198 % |
| XIPS-25 | 4 | 2031-02-18 | 516 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,3 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 78 % (2031-02-17, 103°) | 268 % (2030-03-16, 299°) | 192 % | 54 % | 33 % / 603 % |
| XIPS-25 | 4 | 2031-02-18 | 516 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,3 | C sem RHU (alternativa, ADR 0015) | 24 | 155 % (2031-02-17, 103°) | 142 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 224 % |
| XIPS-25 | 5 | 2030-11-09 | 415 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 138 % (2030-11-09, 59°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| XIPS-25 | 5 | 2030-11-09 | 415 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 240 % (2030-11-09, 59°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| XIPS-25 | 5 | 2030-11-09 | 415 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 142 % (2030-11-09, 59°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| XIPS-25 | 5 | 2030-11-09 | 415 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 246 % (2030-11-09, 59°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| XIPS-25 | 5 | 2030-11-09 | 415 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 120 % (2030-11-09, 59°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| XIPS-25 | 5 | 2030-11-09 | 415 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 213 % (2030-11-09, 59°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| XIPS-25 | 5 | 2030-11-09 | 415 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 128 % (2030-11-09, 59°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| XIPS-25 | 5 | 2030-11-09 | 415 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 225 % (2030-11-09, 59°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |
| XIPS-25 | 6 | 2030-11-24 | 430 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 128 % (2030-11-24, 65°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| XIPS-25 | 6 | 2030-11-24 | 430 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 225 % (2030-11-24, 65°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| XIPS-25 | 6 | 2030-11-24 | 430 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 132 % (2030-11-24, 65°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| XIPS-25 | 6 | 2030-11-24 | 430 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 231 % (2030-11-24, 65°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| XIPS-25 | 6 | 2030-11-24 | 430 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 110 % (2030-11-24, 65°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| XIPS-25 | 6 | 2030-11-24 | 430 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 200 % (2030-11-24, 65°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| XIPS-25 | 6 | 2030-11-24 | 430 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 118 % (2030-11-24, 65°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| XIPS-25 | 6 | 2030-11-24 | 430 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 211 % (2030-11-24, 65°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |
| XIPS-25 | 7 | 2030-11-21 | 427 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 130 % (2030-11-21, 64°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| XIPS-25 | 7 | 2030-11-21 | 427 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 228 % (2030-11-21, 64°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| XIPS-25 | 7 | 2030-11-21 | 427 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 134 % (2030-11-21, 64°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| XIPS-25 | 7 | 2030-11-21 | 427 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 234 % (2030-11-21, 64°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| XIPS-25 | 7 | 2030-11-21 | 427 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 112 % (2030-11-21, 64°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| XIPS-25 | 7 | 2030-11-21 | 427 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 203 % (2030-11-21, 64°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| XIPS-25 | 7 | 2030-11-21 | 427 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 120 % (2030-11-21, 64°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| XIPS-25 | 7 | 2030-11-21 | 427 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 214 % (2030-11-21, 64°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |
| XIPS-25 | 8 | 2030-11-14 | 420 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 135 % (2030-11-14, 61°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| XIPS-25 | 8 | 2030-11-14 | 420 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 235 % (2030-11-14, 61°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| XIPS-25 | 8 | 2030-11-14 | 420 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 139 % (2030-11-14, 61°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| XIPS-25 | 8 | 2030-11-14 | 420 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 241 % (2030-11-14, 61°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| XIPS-25 | 8 | 2030-11-14 | 420 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 116 % (2030-11-14, 61°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| XIPS-25 | 8 | 2030-11-14 | 420 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 209 % (2030-11-14, 61°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| XIPS-25 | 8 | 2030-11-14 | 420 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 125 % (2030-11-14, 61°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| XIPS-25 | 8 | 2030-11-14 | 420 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 220 % (2030-11-14, 61°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |
| XIPS-25 | 9 | 2030-12-31 | 467 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 108 % (2030-12-31, 82°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| XIPS-25 | 9 | 2030-12-31 | 467 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 196 % (2030-12-31, 82°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| XIPS-25 | 9 | 2030-12-31 | 467 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 111 % (2030-12-31, 82°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| XIPS-25 | 9 | 2030-12-31 | 467 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 201 % (2030-12-31, 82°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| XIPS-25 | 9 | 2030-12-31 | 467 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 91 % (2030-12-31, 82°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| XIPS-25 | 9 | 2030-12-31 | 467 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 173 % (2030-12-31, 82°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| XIPS-25 | 9 | 2030-12-31 | 467 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 99 % (2030-12-31, 82°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| XIPS-25 | 9 | 2030-12-31 | 467 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 183 % (2030-12-31, 82°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |
| XIPS-25 | 10 | 2030-10-30 | 405 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 144 % (2030-10-30, 54°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| XIPS-25 | 10 | 2030-10-30 | 405 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 249 % (2030-10-30, 54°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| XIPS-25 | 10 | 2030-10-30 | 405 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 149 % (2030-10-30, 54°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| XIPS-25 | 10 | 2030-10-30 | 405 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 255 % (2030-10-30, 54°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| XIPS-25 | 10 | 2030-10-30 | 405 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 125 % (2030-10-30, 54°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| XIPS-25 | 10 | 2030-10-30 | 405 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 221 % (2030-10-30, 54°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| XIPS-25 | 10 | 2030-10-30 | 405 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 134 % (2030-10-30, 54°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| XIPS-25 | 10 | 2030-10-30 | 405 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 234 % (2030-10-30, 54°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |
| XIPS-25 | 11 | 2030-11-10 | 416 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 137 % (2030-11-10, 59°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| XIPS-25 | 11 | 2030-11-10 | 416 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 239 % (2030-11-10, 59°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| XIPS-25 | 11 | 2030-11-10 | 416 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 142 % (2030-11-10, 59°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| XIPS-25 | 11 | 2030-11-10 | 416 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 245 % (2030-11-10, 59°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| XIPS-25 | 11 | 2030-11-10 | 416 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 119 % (2030-11-10, 59°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| XIPS-25 | 11 | 2030-11-10 | 416 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 212 % (2030-11-10, 59°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| XIPS-25 | 11 | 2030-11-10 | 416 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 127 % (2030-11-10, 59°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| XIPS-25 | 11 | 2030-11-10 | 416 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 224 % (2030-11-10, 59°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |
| XIPS-25 | 12 | 2030-11-16 | 422 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 133 % (2030-11-16, 62°) | 376 % (2030-03-16, 299°) | 278 % | 70 % | 39 % / 809 % |
| XIPS-25 | 12 | 2030-11-16 | 422 | Sólido, lei A da P-113, com a margem da P-014 | 20,3 | 28 | 24 | 2,5 | C sem RHU (alternativa, ADR 0015) | 24 | 233 % (2030-11-16, 62°) | 171 % (2030-03-16, 299°) | 115 % | 40 % | 39 % / 262 % |
| XIPS-25 | 12 | 2030-11-16 | 422 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 138 % (2030-11-16, 62°) | 435 % (2030-03-16, 299°) | 325 % | 79 % | 41 % / 922 % |
| XIPS-25 | 12 | 2030-11-16 | 422 | Sólido, lei A da P-113, sem margem | 17,5 | 24 | 24 | 0,0 | C sem RHU (alternativa, ADR 0015) | 24 | 239 % (2030-11-16, 62°) | 183 % (2030-03-16, 299°) | 125 % | 42 % | 41 % / 279 % |
| XIPS-25 | 12 | 2030-11-16 | 422 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 115 % (2030-11-16, 62°) | 211 % (2030-03-16, 299°) | 147 % | 46 % | 28 % / 493 % |
| XIPS-25 | 12 | 2030-11-16 | 422 | Hipergólico 4 × 164:1, 380 km, com a margem da P-014 | 32,5 | 44 | 24 | 14,8 | C sem RHU (alternativa, ADR 0015) | 24 | 207 % (2030-11-16, 62°) | 123 % (2030-03-16, 299°) | 77 % | 33 % | 28 % / 199 % |
| XIPS-25 | 12 | 2030-11-16 | 422 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C + RHU (linha de base, ADR 0015) | 59 (acima do teto) | 123 % (2030-11-16, 62°) | 271 % (2030-03-16, 299°) | 195 % | 55 % | 33 % / 608 % |
| XIPS-25 | 12 | 2030-11-16 | 422 | Hipergólico 4 × 164:1, 380 km, sem margem | 26,8 | 37 | 24 | 9,0 | C sem RHU (alternativa, ADR 0015) | 24 | 219 % (2030-11-16, 62°) | 143 % (2030-03-16, 299°) | 93 % | 36 % | 33 % / 226 % |

## Limites

- Acima de τ = 6, a cobertura usa a razão medida pelo Opportunity em τ = 10,8 (P-057), que ficou em silêncio depois (ADR 0015, Consequências): a tempestade acima de τ = 6 continua sendo RISCO, não coberta pelo painel.
- O calor do MAV é o do modelo da P-027 (independente do tempo e de τ); a temperatura do ar na tempestade não entra.
- **Perdas de distribuição:** cabos e conversão entre a bateria e as cargas não entram, nem no MAV nem no lander (P-130: ficam do lado do lander; pendência registrada na premissa e na issue #86).
- A poeira depositada no painel durante e depois da tempestade, além da perda constante por sol, não entra.
- **Potência por RHU:** os do MAV têm a potência do inventário no ano do lançamento (0,73–0,74 W, [F155] p. 1); os 35 do lander C + RHU são de 1,0 W (Etapa 4.1). A coluna "RHUs da missão" soma unidades de potências diferentes. Com RHUs novos de ~1 W ([F153] p. 9), o MAV precisaria de menos unidades (a conta não está nesta ferramenta).
- **Sólido sem margem, no limite:** o calor cabe nos 24 RHUs por uma folga de 0,0029–0,2429 W; o elétrico aparece como 0,0 W.
- **Configurações fora do recorte:** só entram as que fecham a 380 km (as quatro conclusões "sim"). As duas com o MAV em 2032 (NEXT-C com 1 ativo e XIPS-25 de 87 kg com 3 ativos), de espera de mais de mil dias e duas temporadas de tempestade, ficam de fora (results/familia1/orbitador_so_eletrico.md).
- A potência dos RHUs é a do ano do lançamento do MAV (a menor da espera), como na estocagem do diagnóstico do orbitador só elétrico.
- A demanda do próprio lander é a da Etapa 4.1 (P-032 e P-056); a escala da sobrevivência usa a plataforma da Etapa 2.3, como em tools/energia.py.
