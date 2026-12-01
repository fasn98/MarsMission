# ADR 0013 — Propulsão do orbitador: química (elétrica e híbrida avaliadas e não adotadas)

Status: Accepted (Fabio, 2026-10-28, portão da Etapa 3.3)
Data: 2026-10-28

## Contexto
A Etapa 3.3 comparou três opções de propulsão para o orbitador (`docs/etapa3.3_orbitador.md`,
`results/etapa3.3/orbitador_eletrico.md`):
- (a) químico atual;
- (b) elétrico, no cruzeiro e na espiral;
- (c) híbrido: captura química e espiral elétrica até a órbita baixa.

O híbrido foi avaliado em duas concepções:
- **(c2):** captura em órbita circular e espiral tangencial verificada. Cabe no tempo, mas não cabe em massa.
- **(c1):** captura na elipse e descida em arcos em torno do periapse. Não cabe no tempo da estada.

A opção (b) foi estimada só em ordem de grandeza, com o rótulo "calculado, não verificado".

## Decisão
1. **Propulsão do orbitador: (A), química** (a atual: ADR 0011, órbita de encontro do ADR 0005).
2. **Conclusão registrada:** "Na missão de referência (414 dias em Marte) e com as leis de guiagem verificadas, nenhuma
   opção elétrica fecha massa e tempo. Uma missão de estada longa, como a do ERO, poderia mudar isso, mas exigiria outra
   missão de referência e uma guiagem otimizada, não estudadas."
3. **Estudo futuro (B):** missão de estada longa, como a do ERO, com outra missão de referência (ADR 0003) e uma guiagem
   otimizada da descida, verificada.
4. **Catálogo de propulsores elétricos:** só NSTAR e XIPS-25 (`config/eletrica.yaml`).
5. **Premissas P-047 a P-049:** aprovadas, NÃO VALIDADAS.
6. **Limitação registrada como está:** o tempo de encontro (22 d [F121]) não inclui a fase de RAAN de 24 d da mesma
   fonte. Ela só piora o elétrico: as folgas do c2 com 1 e com 2 NSTAR (13 e 21 d, `results/etapa3.3/orbitador_eletrico.md`)
   são menores que os 24 d.

## Consequências
- A arquitetura não muda:
  - orbitador de 7.205 kg e lander de 3.996 kg;
  - total (iii) de 34.003 kg;
  - órbita de encontro de 300 × 24.992 km.
  - Fonte: `results/etapa2.5/arquitetura.md`.
- A mitigação do risco do MAV por órbita de encontro mais baixa com orbitador elétrico **não se confirmou**. Ver a nota de
  2026-10-28 no ADR 0007.

## Nota (Etapa 4.1, 2026-10-31): carga do orbitador de 1.022 W e captura C4
A carga do orbitador passou a 1.022 W (P-028, ADR 0015), e a captura proposta passou a 10 × R-4D-11 (C4, P-055). Os
números de massa, de órbita de encontro, de perdas e de margens deste documento mudaram. **Os números vigentes estão na
errata de 2026-10-31 de `docs/fase3_relatorio.md`.**

## Adendo (2026-11-06): Trade reaberto na Etapa 7.2 (PR #52): conclusão mantida
O Fabio pediu para reabrir o trade como rota B do portão do comprimento do MAV, com encontro em órbita baixa, e o rejeitou. A
decisão deste ADR não muda. Números de [`results/etapa7.2/rotas_mav.md`](../../results/etapa7.2/rotas_mav.md); a órbita do químico atual é a de
`results/etapa2.3/plataformas.md`; o "só elétrico" é calculado, não verificado.

| Opção | Órbita (km) | Orbitador (kg) | Margem no Falcon Heavy | Linha do tempo |
| :- | -: | -: | -: | :- |
| Químico atual | 300 × 25 952 | 7 796 | +44,0 % | chega pronto |
| Híbrido c2 | 380 e 814 | 48 853 a 65 793 | −82,9 a −77,0 % | em órbita de 2030-03-26 a 2030-04-09, depois do último lançamento do MAV (2030-03-06); a subida cruza a conjunção |
| Só elétrico, XIPS-25 | 380 e 814 | 7 947 a 9 420 | +19,2 a +41,2 % | exigiria outra missão de referência |


## Adendo (2026-11-30): portão da Etapa 2: orbitador só elétrico da família 1 com NEXT-C
Decisão do Fabio no portão da Etapa 2 do plano (issue #68), antecipada de 04/12 para 30/11/2026. O texto acima fica como
estava; a decisão de 2026-10-28 continua valendo para a missão de referência química (ADR 0003). Este adendo vale para a
família 1 (MAV sólido, encontro a 380 km). Números de `results/familia1/orbitador_so_eletrico.md` e de
`results/familia1/diagnostico_orbitador_so_eletrico.md`. **Calculado, NÃO validado**: as margens são limites inferiores
de um otimizador local, e a vida dos propulsores é a dos testes em solo citados, aplicada pela P-121 (NÃO VALIDADA).

### Decisão
1. **Propulsor de referência do orbitador só elétrico: NEXT-C.** O orbitador só elétrico fecha a 380 km com o NEXT-C:
   - existe trajetória verificada que fecha com **3 a 7 propulsores ativos** (4 a 8 instalados, com o rodízio da P-121);
   - **margem no Falcon Heavy (descartável) de pelo menos 85 %** (7 ativos) a 216 % (3 ativos);
   - **xenônio por propulsor de 345 a 473 kg, ou 37,6 a 51,6 % da vida demonstrada de 918 kg** ([F277] p. 2, teste de
     longa duração do NEXT, propulsor de engenharia; [F276] p. 7 dá "a conservative minimum" de 700 kg para o NEXT-C).
2. **Alternativa registrada: XIPS-25, com a vida de 158 kg.** Fecha a 380 km com 4 a 12 ativos (margem de pelo menos
   45 % a 173 %), mas cada propulsor trabalha a **94,8 a 99,6 % da vida de 158 kg** (150 a 157 kg de xenônio por
   propulsor). Essa vida vem de um teste com perfil de GEO, só 44 kg dele em alta potência ([F274] p. 4, Tab. 3). Com a
   vida de 87 kg a plena potência ([F275] p. 10, avaliação por modelo, não teste), o resultado é **"indeterminado"**: só
   3 ativos têm solução verificada, e o "pronto até o último lançamento do MAV" fica na banda de ± 30 d.
3. **Catálogo:** o NEXT-C entra no catálogo de propulsores elétricos, **com a ressalva da herança de voo limitada**
   (item 4 da Decisão acima, que listava só NSTAR e XIPS-25). Os dados dele ficam em `config/orbitador_so_eletrico.yaml`;
   `config/eletrica.yaml` segue com o catálogo da Etapa 3.3, para não mudar os resultados daquela etapa (a Etapa 3.3 varre
   todos os propulsores de `config/eletrica.yaml`).

### Risco: herança de voo limitada do NEXT-C
A única operação em voo é a do DART ([F278] p. 2): o sistema foi ativado em 18/12/2021 e operou cerca de 2 h, com 21
reciclagens; um aumento de corrente na eletrônica de potência da nave, atribuído à interferência de um arco, mostrou teste
elétrico insuficiente entre o propulsor e a nave antes do lançamento e levou à suspensão das operações do NEXT-C. A vida
usada (918 kg) é a de um propulsor de engenharia do NEXT em solo, não a de um NEXT-C de voo (P-121, item ii).

### Por que o XIPS-25 ficou como alternativa
- Com 94,8 a 99,6 % da vida de 158 kg usada por propulsor, não sobra folga de vida: qualquer aumento de xenônio vira
  propulsor a mais no rodízio, cada um com a sua PPU.
- A vida a ~4,5 kW não tem teste: com os 87 kg de [F275] p. 10, o resultado é "indeterminado".
- A favor dele ficam o catálogo anterior e a herança de voo comercial ([F119] p. 1).

### Consequências
- A sensibilidade de +8 % no Δv da ida (aprovada em 2026-11-26) roda só para o NEXT-C; a do XIPS-25 com 87 kg passa a
  baixa prioridade e só roda a pedido do Fabio.
- O risco de RHUs e de energia do MAV na espera na superfície continua aberto (P-126 e a ferramenta térmica decididas no
  mesmo portão, em PR próprio).
