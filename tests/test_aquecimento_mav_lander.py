"""Aquecimento do MAV pelo lander na espera da família 1 (tools/aquecimento_mav_lander.py, portão da Etapa 2, 2026-11-30)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))

import aquecimento_mav_lander as aq  # noqa: E402
from energia import datas  # noqa: E402
from orbital import energia as en  # noqa: E402
from orbital.config import ler, v  # noqa: E402


def test_divide_calor_rhus_ate_o_teto_e_o_resto_eletrico():
    # abaixo do teto: só RHUs (arredonda para cima), sem elétrico
    assert aq.divide_calor(17.5, 0.73, 24) == (24, 24, 0.0)
    # acima do teto: 24 RHUs e o resto elétrico
    n_so, n, el = aq.divide_calor(20.3, 0.73, 24)
    assert (n_so, n) == (28, 24) and el == pytest.approx(20.3 - 24 * 0.73, abs=1e-12)
    assert aq.divide_calor(0.0, 0.73, 24) == (0, 0, 0.0)


def test_balanco_reproduz_o_dimensionamento_da_etapa_4_1():
    """Com a estada, a carga e o τ da Etapa 4.1, a margem mínima da C + RHU na sobrevivência é zero: a área de
    results/etapa4.1/energia.yaml foi dimensionada nesse pior sol, e o modelo de produção é o mesmo."""
    e41 = ler("results/etapa4.1/energia.yaml")["lander"]
    por_m2, hsol = aq.modelo_painel()
    tau = v(ler("config/energia.yaml")["lander"]["cenarios_tau"]["global_2018"])
    dim = e41["variante_rhu"]["dimensionamento_sobrevivencia"]
    sois = datas(*e41["estada"], hsol / 24.0)
    margens = [aq.balanco(por_m2(en.geometria_marte(d), tau, n), dim["area_m2"], dim["demanda_wh_sol"], e41["fator_recarga"])
               for n, d in enumerate(sois)]
    i = min(range(len(margens)), key=margens.__getitem__)
    assert margens[i] == pytest.approx(0.0, abs=1e-9)
    assert i == dim["pior_sol"]


def test_resultado_coerente_com_a_p126_e_com_os_mavs():
    o = ler("results/familia1/aquecimento_mav_lander.yaml")
    teto = v(ler("config/familia1.yaml")["termico"]["rhu_teto"])
    assert teto == 24 and o["rhu_teto"] == teto
    assert o["configuracoes"] and o["casos"]
    proprios = {x["nome"]: x["rhus_proprios"] for x in o["landers"]}
    for c in o["casos"]:
        assert c["rhus_mav"] == min(c["rhus_so_com_rhu"], teto)
        assert c["eletrico_mav_w"] == pytest.approx(max(0.0, c["calor_mav_w"] - c["rhus_mav"] * c["rhu_w"]), abs=1e-12)
        assert c["rhus_missao"] == proprios[c["lander"]] + c["rhus_mav"]
        assert c["dentro_do_teto_missao"] is (c["rhus_missao"] <= teto)
        assert 405 <= c["dias_na_superficie"] <= 516   # a espera das configurações que fecham a 380 km
    # consequência registrada na P-126: o sólido com a margem da P-014 precisa de 28 só com RHUs; sem margem, cabe em 24;
    # o hipergólico (37 a 45) não cabe
    sol_m = {c["rhus_so_com_rhu"] for c in o["casos"] if c["tipo"] == "sólido" and "com a margem" in c["mav"]}
    sol_s = {c["rhus_so_com_rhu"] for c in o["casos"] if c["tipo"] == "sólido" and "sem margem" in c["mav"]}
    hip = {c["rhus_so_com_rhu"] for c in o["casos"] if c["tipo"] == "hipergólico"}
    assert sol_m == {28} and sol_s == {24} and min(hip) >= 37 and max(hip) <= 45
    md = (RAIZ / "results" / "familia1" / "aquecimento_mav_lander.md").read_text(encoding="utf-8")
    assert "Conflito com a P-126" in md and "ADR 0015" in md and "issue #86" in md


def test_bateria_util_e_cargas_de_sobrevivencia():
    """A capacidade útil é a que dimensionou a bateria na Etapa 4.1 (noite × demanda + picos), e as cargas de
    sobrevivência são as da Etapa 4.1 sem o MAV antigo."""
    o = ler("results/familia1/aquecimento_mav_lander.yaml")
    e41 = ler("results/etapa4.1/energia.yaml")["lander"]
    noite = v(ler("config/plataformas.yaml")["lander"]["energia"]["noite_fracao_sol"])
    ld = {x["nome"]: x for x in o["landers"]}
    for x in ld.values():
        assert x["bateria_util_wh"] == pytest.approx(noite * e41["demanda"]["total_wh_sol"] + e41["pico_total_wh"], rel=1e-12)
    c_rhu, c = (next(x for n, x in ld.items() if n.startswith(p)) for p in ("C + RHU", "C sem RHU"))
    for x, s in ((c_rhu, e41["variante_rhu"]["sobrevivencia"]), (c, e41["sobrevivencia"]["base"])):
        assert x["sobrevivencia_sem_mav_wh_sol"] == pytest.approx(s["total_wh_sol"] - s["mav_wh_sol"], rel=1e-12)
