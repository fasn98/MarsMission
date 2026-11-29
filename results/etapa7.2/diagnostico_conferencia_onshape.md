# Diagnóstico da conferência no Onshape (gerado por tools/conferencia_onshape.py)

**Fora da comparação do CI** (CLAUDE.md, regra 6): diferenças de massa de ~1e-6 da massa, que amplificam o ruído entre CPUs acima da P-039 (issue #82). O resultado comparado, o sim/não contra o limite da P-129, está em results/etapa7.2/conferencia_onshape.md.

Limite da P-129 (NÃO VALIDADA): abs(Δm) ≤ 1,0e−04 · m, com m a massa do modelo atual.

| Veículo | Massa do modelo atual (kg) | Modelo atual menos compilado (kg) | Relativa à massa | Concorda (P-129) |
| :- | -: | -: | -: | :- |
| Orbitador | 6506,2515 | +6,776e−03 (+6,8 g) | +1,04e−06 | sim |
| Lander | 3190,4187 | −1,503e−02 (−0,015 kg) | −4,71e−06 | sim |
| MAV | 348,1263 | −6,333e−04 (−0,6 g) | −1,82e−06 | sim |
