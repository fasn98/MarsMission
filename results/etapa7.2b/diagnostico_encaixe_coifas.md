# Diagnóstico do encaixe nas coifas (gerado por tools/encaixe_coifas.py)

**Fora da comparação do CI** (CLAUDE.md, regra 6): diferenças de massa e de inércia entre os corpos com 6 e com 13 algarismos, de ~1e-6 a ~1e-5 da grandeza, que amplificam o ruído entre CPUs acima da P-039 (issue #82). O resultado comparado, o sim/não contra o limite da P-129, está em results/etapa7.2b/folgas.md.

Limites da P-129 (NÃO VALIDADA): abs(Δm) ≤ 1,00e−04 · m; maior abs(ΔI_ij) ≤ 1,00e−04 · maior abs(I_ij); m e I com 13 algarismos.

| Veículo | Massa 13 menos 6 (kg) | Relativa à massa | Maior diferença na inércia (kg·m²) | Maior elemento do tensor (kg·m²) | Relativa |
| :- | -: | -: | -: | -: | -: |
| lander | 1,24e−02 | 3,88e−06 | 4,59e−02 | 4 131,295 | 1,11e−05 |
| orbitador | 6,15e−03 | 9,45e−07 | 3,40e−02 | 14 890,725 | 2,28e−06 |
| mav | −6,33e−04 | −1,82e−06 | 2,93e−03 | 252,632 | 1,16e−05 |
| lander_4_5 | −1,52e−02 | −4,83e−06 | 4,05e−02 | 3 863,487 | 1,05e−05 |
