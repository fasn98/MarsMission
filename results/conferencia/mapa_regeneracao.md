# Mapa de dependências da regeneração (gerado por tools/mapa_regeneracao.py)

Observação de ambiente (2026-11-29, x86_64): tempos desta máquina. Total em série 175 min; caminho crítico 106 min.

Caminho crítico: `tools/missoes.py` → `tools/varredura_encontro.py` → `tools/mav_propulsao.py` → `tools/redimensiona.py` → `tools/plataformas.py` → `tools/queima_finita.py` → `tools/bocais_estagio1.py` → `tools/rotas_mav.py` → `tools/missao_familia1.py` → `tools/mav_familia1.py` → `tools/ruido_subida.py` → `tools/inerte_solido.py` → `tools/orbitador_so_eletrico.py --verifica`

| # | Ferramenta | Tempo (s) | Depende de (#) |
| -: | :- | -: | :- |
| 0 | `tools/baricentro_marte.py` | 0 | — |
| 1 | `tools/porkchop.py terra_marte` | 19 | — |
| 2 | `tools/porkchop.py marte_terra` | 39 | — |
| 3 | `tools/verifica_burke2010.py` | 22 | — |
| 4 | `tools/verifica_jpl8243.py` | 143 | — |
| 5 | `tools/efeito_efemeride.py` | 0 | — |
| 6 | `tools/missoes.py` | 107 | — |
| 7 | `tools/compara_dra5.py` | 0 | 6 |
| 8 | `tools/grafico_missoes.py` | 1 | 6 |
| 9 | `tools/lista_premissas.py` | 0 | — |
| 10 | `tools/dimensionamento.py` | 14 | 6 |
| 11 | `tools/compara_msr.py` | 0 | 10 |
| 12 | `tools/superficie.py` | 1 | 6 |
| 13 | `tools/varredura_encontro.py` | 36 | 6 |
| 14 | `tools/isru.py` | 0 | 6, 13 |
| 15 | `tools/mav_propulsao.py` | 18 | 6, 13 |
| 16 | `tools/redimensiona.py` | 1158 | 6, 15 |
| 17 | `tools/plataformas.py` | 236 | 6, 15, 16 |
| 18 | `tools/lancamento.py` | 29 | 6, 15, 16, 17 |
| 19 | `tools/coleta.py` | 5 | 6, 15, 16, 17 |
| 20 | `tools/arquitetura.py` | 11 | 6, 15, 16, 17 |
| 21 | `tools/confere_2033.py` | 51 | 12, 13, 14, 15 |
| 22 | `tools/exporta_painel.py` | 40 | — |
| 23 | `tools/queima_finita.py` | 155 | 6, 15, 16, 17 |
| 24 | `tools/baixo_empuxo.py` | 32 | 17 |
| 25 | `tools/geometria_marte.py` | 0 | 6 |
| 26 | `tools/orbitador_eletrico.py` | 113 | 6, 15, 16, 17, 20 |
| 27 | `tools/energia.py` | 52 | 6, 15, 16, 17 |
| 28 | `tools/termico.py` | 0 | 6, 15, 27 |
| 29 | `tools/comunicacao.py` | 8 | 6, 15, 16, 17, 27 |
| 30 | `tools/operacao_superficie.py` | 2 | 6, 15, 16, 17, 27, 29 |
| 31 | `tools/lista_massas_lander.py` | 8 | 6, 15, 16, 17, 20, 27, 28, 29 |
| 32 | `tools/fase4.py` | 1 | 6, 15, 16, 17, 20, 27, 28, 29, 30, 31 |
| 33 | `tools/envelope_arranjo.py` | 1 | 20, 27 |
| 34 | `tools/cad_parametros.py` | 1 | 20, 33 |
| 35 | `tools/encaixe_coifas.py` | 6 | 20, 33, 34 |
| 36 | `tools/mav_arranjo.py` | 1 | 20 |
| 37 | `tools/conferencia_onshape.py` | 1 | 34 |
| 38 | `tools/cg_lateral.py` | 1 | 34 |
| 39 | `tools/portao_7_2.py` | 1 | 20, 33, 34, 36 |
| 40 | `tools/bocais_estagio1.py` | 1 | 20, 23, 36, 39 |
| 41 | `tools/comprimento_mav.py` | 55 | 6, 15, 16, 17, 20, 23, 36 |
| 42 | `tools/rotas_mav.py` | 13 | 6, 15, 16, 17, 20, 23, 26, 29, 30, 34, 36, 40 |
| 43 | `tools/isp_44_bocal.py` | 1 | — |
| 44 | `tools/rota_a_dimensiona.py` | 130 | 6, 15, 16, 17, 20, 23, 33, 34, 36, 42, 43 |
| 45 | `tools/subida_mav.py` | 1321 | 6, 15, 16, 17, 20, 33, 34, 36, 43 |
| 46 | `tools/comprimento_solido.py` | 0 | — |
| 47 | `tools/mav_solido.py` | 1 | 6, 15, 16, 17, 20, 33, 34, 36, 46 |
| 48 | `tools/missao_familia1.py` | 4 | 2, 42 |
| 49 | `tools/mav_familia1.py` | 1369 | 6, 15, 16, 17, 20, 33, 34, 36, 46, 48 |
| 50 | `tools/ruido_subida.py` | 1287 | 49 |
| 51 | `tools/familia1_465.py` | 944 | 6, 15, 16, 17, 20, 33, 34, 36, 42, 46, 49 |
| 52 | `tools/inerte_solido.py` | 1889 | 42, 46, 48, 49, 50, 51 |
| 53 | `tools/orbitador_so_eletrico.py --caso-publicado` | 1091 | — |
| 54 | `tools/orbitador_so_eletrico.py --verifica` | 70 | 6, 16, 23, 42, 48, 49, 52, 53 |
| 55 | `tools/opcoes_arquitetura.py` | 0 | 20, 35, 40, 42, 44, 45, 47, 52 |
