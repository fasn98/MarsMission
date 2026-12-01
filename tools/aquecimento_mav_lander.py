"""Risco térmico do MAV na espera da família 1 (decisão do Fabio no portão da Etapa 2, 2026-11-30, opção 1).

Pergunta: o lander fornece a energia que falta para manter o MAV aquecido, inclusive durante a tempestade global, e com que
margem?

Sol a sol, do pouso do lander (results/etapa7.2/rotas_mav.yaml) ao lançamento do MAV de cada configuração do orbitador só
elétrico que fecha a 380 km (tools/orbitador_so_eletrico.familia, as soluções gravadas verificadas, sem reotimizar):
  - calor do MAV (modelo da P-027): sólido da P-113, lei nominal, com e sem a margem da P-014 (results/familia1/
    inerte_solido.yaml), e hipergólico como comparação (results/familia1/mavs.yaml);
  - RHUs até o teto da P-126, com a potência do ano do lançamento do MAV ([F155] p. 1); o resto do calor é elétrico, pelo
    lander (aquecedor resistivo: toda a potência elétrica vira calor; sem perda no cabo, P-130, aprovada em 2026-12-01);
  - fonte de energia do lander como está no estudo: solar com sobrevivência, C + RHU (linha de base, ADR 0015, nota do 2º
    portão da Etapa 4.1), e a opção C sem RHU (alternativa do mesmo ADR), com a área do painel e a bateria de
    results/etapa4.1/energia.yaml; o MAV antigo (aquecimento da Etapa 4.1) sai da demanda e entra o elétrico de cada caso;
  - produção do painel pelo mesmo modelo da Etapa 4.1 (orbital.energia: Appelbaum & Landis, calibração do InSight, poeira
    acumulada sol a sol desde o pouso);
  - operação normal com céu claro em todos os sóis; sobrevivência com o τ da tempestade global de 2018 (P-056) nos sóis
    dentro da estação de tempestades da P-124 (a tempestade pode começar em qualquer um deles); acima de τ = 6, a razão
    medida pelo Opportunity (P-057) e a sensibilidade ao modelo otimista (P-059).
Margem = produção / necessidade − 1, com a necessidade de produção = demanda × fator de recarga (P-029), como na Etapa
4.1; bateria: noite (+ picos na operação normal) contra a capacidade útil da bateria do lander.

Saída: results/familia1/aquecimento_mav_lander.yaml e .md

Uso: python tools/aquecimento_mav_lander.py
"""

from __future__ import annotations

import datetime as dt
import math
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
sys.path.insert(0, str(RAIZ / "tools"))

import orbitador_so_eletrico as ose  # noqa: E402
from energia import datas  # noqa: E402
from orbital import energia as en  # noqa: E402
from orbital.config import ler, nativo, v  # noqa: E402
from orbital.massa_plataformas import mga  # noqa: E402

SAIDA = RAIZ / "results" / "familia1"
PRINCIPAL_KM = 380.0


def br(x, n=0):
    return ose.br(x, n)


def modelo_painel():
    """Produção por m² num sol (Wh/m²) em função da geometria, de τ e dos sóis de poeira, como em tools/energia.py."""
    ecfg, pcfg, scfg = ler("config/energia.yaml"), ler("config/plataformas.yaml"), ler("config/superficie.yaml")
    e41 = ler("results/etapa4.1/energia.yaml")["lander"]
    lc, fl = ecfg["lander"], ecfg["lander"]["fluxo_liquido"]
    s1, hsol = v(ecfg["geometria"]["constante_solar_1ua_w_m2"]), v(pcfg["lander"]["energia"]["duracao_sol_h"])
    al, tau_max, zmax = v(fl["albedo"]), v(fl["tau_max"]), v(fl["z_max_graus"])
    lat, eta, perda = v(scfg["sitio_e_encontro"]["latitude_sitio_graus"]), e41["eficiencia_calibrada"], v(lc["perda_poeira_por_sol"])

    def por_m2(geo, tau, n):
        h = en.insolacao_superficie(lat, geo[1], geo[2], s1, hsol, min(tau, tau_max), al, fl["k0"], fl["k1"], zmax)
        return en.energia_painel(1.0, h, eta, perda, n)
    return por_m2, hsol


def balanco(prod_m2, area_m2, carga_wh, fator_recarga):
    """Margem de um sol: produção do painel / (demanda × fator de recarga) − 1."""
    return area_m2 * prod_m2 / (carga_wh * fator_recarga) - 1.0


def mav_casos():
    """(rótulo, tipo, altitude, calor em W) dos MAVs avaliados: sólido da P-113 (lei nominal), com e sem margem, e os
    hipergólicos de results/familia1/mavs.yaml (comparação)."""
    ins, mv = ler("results/familia1/inerte_solido.yaml"), ler("results/familia1/mavs.yaml")
    nom = next(c for c in ins["casos"] if c["lei"] == ins["variante_nominal"])
    out = [(f"Sólido, lei {nom['lei'][0]} da P-113, {rot}", "sólido", float(ins["altitude_km"]), nom[k]["termico"]["potencia_w"])
           for rot, k in (("com a margem da P-014", "com_margem"), ("sem margem", "sem_margem"))]
    out += [(x["rotulo"], "hipergólico", float(x["altitude_km"]), x["termico"]["potencia_w"]) for x in mv["hipergolico"] if "termico" in x]
    return out


def divide_calor(p_w, rhu_w, teto):
    """RHUs até o teto (P-126) e o resto elétrico: (RHUs necessários só com RHUs, RHUs usados, elétrico em W)."""
    n_so_rhu = math.ceil(p_w / rhu_w)
    n = min(n_so_rhu, int(teto))
    return n_so_rhu, n, max(0.0, p_w - n * rhu_w)


def main():
    pcfg, tf = ler("config/plataformas.yaml"), ler("config/familia1.yaml")["termico"]
    ecfg = ler("config/energia.yaml")
    e41 = ler("results/etapa4.1/energia.yaml")["lander"]
    cfg_se = ler("config/orbitador_so_eletrico.yaml")
    ls_a, ls_b = cfg_se["estocagem_mav"]["estacao_tempestades_ls"]["valor"]
    teto = v(tf["rhu_teto"])
    tau_claro, tau_tempestade = (v(ecfg["lander"]["cenarios_tau"][k]) for k in ("claro_jezero", "global_2018"))
    por_m2, hsol = modelo_painel()
    noite = v(pcfg["lander"]["energia"]["noite_fracao_sol"])
    e = pcfg["orbitador"]["energia"]
    dod, wh_kg, m_bat = v(e["profundidade_descarga"]), v(e["energia_especifica_bateria_wh_kg"]), mga("baterias", pcfg, "e1_medio")
    fr, pico, plat = e41["fator_recarga"], e41["pico_total_wh"], e41["demanda"]["plataforma_wh_sol"]
    am = e41["acima_do_modelo"]
    f59 = e41["sensibilidade_fator_opportunity"]["fator"]
    vr = e41["variante_rhu"]
    landers = [
        {"nome": "C + RHU (linha de base, ADR 0015)", "area_m2": vr["opcao"]["area_m2"], "bateria_kg": vr["opcao"]["bateria_kg"],
         "rhus_proprios": vr["rhu_quantidade"], "rhu_proprio_w": vr["rhu_w_cada"],
         "sobrevivencia_sem_mav_wh_sol": vr["sobrevivencia"]["aquecedores_lander_wh_sol"] + vr["sobrevivencia"]["eletronica_wh_sol"]},
        {"nome": "C sem RHU (alternativa, ADR 0015)", "area_m2": e41["solar_com_sobrevivencia"]["area_m2"],
         "bateria_kg": e41["solar_com_sobrevivencia"]["bateria_kg"], "rhus_proprios": 0, "rhu_proprio_w": None,
         "sobrevivencia_sem_mav_wh_sol": e41["sobrevivencia"]["base"]["aquecedores_lander_wh_sol"] + e41["sobrevivencia"]["base"]["eletronica_wh_sol"]}]
    for ld in landers:   # capacidade útil: a bateria sem a margem de crescimento, na profundidade de descarga (como no dimensionamento)
        ld["bateria_util_wh"] = ld["bateria_kg"] / (1 + m_bat) * dod * wh_kg

    # configurações que fecham a 380 km (as quatro conclusões "sim", P-123)
    fam = [r for r in ose.familia() if "falha" not in r and r["altitude_km"] == PRINCIPAL_KM
           and ose._conclusoes(r, cfg_se) == ["sim"] * 4]
    if not fam:
        raise SystemExit("nenhuma configuração fecha a 380 km")
    pouso = dt.date.fromisoformat(ler("results/etapa7.2/rotas_mav.yaml")["missao"]["chegada"])
    ultimo = max(dt.date.fromisoformat(r["lancamento_mav"]) for r in fam)

    # sol a sol, do pouso ao lançamento mais tarde (as datas como em tools/energia.py)
    sois = []
    for n, d in enumerate(datas(pouso.isoformat(), ultimo.isoformat(), hsol / 24.0)):
        g = en.geometria_marte(d)
        sois.append({"n": n, "data": d[:10], "ls": g[0], "claro": por_m2(g, tau_claro, n), "tempestade": por_m2(g, tau_tempestade, n),
                     "referencia_opp": por_m2(g, am["tau_referencia"], n), "na_estacao": ls_a <= g[0] <= ls_b})

    def pior(sel, chave, carga, area):
        """O sol de menor margem entre os selecionados: (margem, sol)."""
        s = min(sel, key=lambda x: x[chave])
        return balanco(s[chave], area, carga, fr), s

    casos = []
    for r in sorted(fam, key=lambda r: (r["propulsor"], r["n_ativos"])):
        lanc = dt.date.fromisoformat(r["lancamento_mav"])
        janela = [s for s in sois if dt.date.fromisoformat(s["data"]) <= lanc]
        estacao = [s for s in janela if s["na_estacao"]]
        rhu_w = v(tf["rhu_w_2014"]) - v(tf["rhu_queda_w_ano"]) * (lanc.year - v(tf["rhu_ano_referencia"]))
        for rot, tipo, h, p_w in mav_casos():
            if h != r["altitude_km"]:
                continue
            n_so, n_rhu, el_w = divide_calor(p_w, rhu_w, teto)
            for ld in landers:
                a = ld["area_m2"]
                carga_norm = plat + el_w * hsol
                carga_sob = ld["sobrevivencia_sem_mav_wh_sol"] + el_w * hsol
                m_norm, s_norm = pior(janela, "claro", carga_norm, a)
                caso = {"propulsor": r["propulsor"], "n_ativos": r["n_ativos"], "lancamento_mav": r["lancamento_mav"],
                        "dias_na_superficie": (lanc - pouso).days, "sois": len(janela), "mav": rot, "tipo": tipo,
                        "calor_mav_w": p_w, "rhu_w": rhu_w, "rhus_so_com_rhu": n_so, "rhus_mav": n_rhu, "eletrico_mav_w": el_w,
                        "eletrico_mav_kwh": el_w * hsol * len(janela) / 1000, "lander": ld["nome"],
                        "rhus_missao": ld["rhus_proprios"] + n_rhu, "dentro_do_teto_missao": ld["rhus_proprios"] + n_rhu <= teto,
                        "normal": {"margem_min": m_norm, "sol": s_norm["n"], "data": s_norm["data"], "ls": s_norm["ls"],
                                   "bateria_margem": ld["bateria_util_wh"] / (noite * carga_norm + pico) - 1.0},
                        "sois_na_estacao": len(estacao)}
                if estacao:
                    m_sob, s_sob = pior(estacao, "tempestade", carga_sob, a)
                    s_opp = min(estacao, key=lambda x: x["referencia_opp"])
                    caso["tempestade"] = {"margem_min": m_sob, "sol": s_sob["n"], "data": s_sob["data"], "ls": s_sob["ls"],
                                          "margem_min_p059": balanco(s_sob["tempestade"] / f59, a, carga_sob, fr),
                                          "cobertura_tau_10_8": a * s_opp["referencia_opp"] * am["razao_medida"] / (carga_sob * fr),
                                          "bateria_margem": ld["bateria_util_wh"] / (noite * carga_sob) - 1.0}
                casos.append(caso)

    o = {"gerado_por": "tools/aquecimento_mav_lander.py",
         "natureza": "calculado, não verificado (sem caso publicado comparável); NÃO validado",
         "pouso": pouso.isoformat(), "ultimo_lancamento_mav": ultimo.isoformat(), "sois_simulados": len(sois),
         "rhu_teto": teto, "estacao_tempestades_ls": [ls_a, ls_b], "tau_claro": tau_claro, "tau_tempestade": tau_tempestade,
         "fator_recarga": fr, "fator_p059": f59, "razao_opportunity_tau_10_8": am["razao_medida"],
         "landers": [{k: ld[k] for k in ("nome", "area_m2", "bateria_kg", "bateria_util_wh", "rhus_proprios", "rhu_proprio_w", "sobrevivencia_sem_mav_wh_sol")} for ld in landers],
         "configuracoes": [{"propulsor": r["propulsor"], "n_ativos": r["n_ativos"], "lancamento_mav": r["lancamento_mav"]}
                           for r in sorted(fam, key=lambda r: (r["propulsor"], r["n_ativos"]))],
         "casos": casos}
    SAIDA.mkdir(parents=True, exist_ok=True)
    (SAIDA / "aquecimento_mav_lander.yaml").write_text(yaml.safe_dump(nativo(o), allow_unicode=True, sort_keys=False), encoding="utf-8")
    (SAIDA / "aquecimento_mav_lander.md").write_text("\n".join(relatorio(o)) + "\n", encoding="utf-8")


def _pct(x):
    return f"{br(x * 100)} %"


def _faixa(xs, f=str):
    a, b = min(xs), max(xs)
    return f(a) if f(a) == f(b) else f"{f(a)}–{f(b)}"


def relatorio(o):
    cs = o["casos"]
    md = ["# Aquecimento do MAV pelo lander na espera da família 1 (gerado por tools/aquecimento_mav_lander.py)", "",
          "Decisão do Fabio no portão da Etapa 2 (2026-11-30), risco térmico, opção 1. **Calculado, não verificado; NÃO validado.**", "",
          "## Pergunta", "",
          "O lander fornece a energia que falta para manter o MAV aquecido, inclusive durante a tempestade global, e com que margem?", "",
          "## Entradas", "",
          f"- **Espera:** do pouso ({o['pouso']}, results/etapa7.2/rotas_mav.yaml) ao lançamento do MAV de cada configuração do "
          f"orbitador só elétrico que fecha a 380 km (as soluções gravadas verificadas de tools/orbitador_so_eletrico.py); "
          f"{o['sois_simulados']} sóis simulados, até {o['ultimo_lancamento_mav']}.",
          f"- **RHUs do MAV:** até o teto da P-126 ({br(o['rhu_teto'])}, NÃO VALIDADA), com a potência do ano do lançamento do MAV "
          "([F155] p. 1); o resto do calor (modelo da P-027) é elétrico, pelo lander (P-130, NÃO VALIDADA, aprovada pelo Fabio em "
          "2026-12-01: toda a energia entregue ao MAV vira calor nele; as perdas de distribuição ficam do lado do lander e não "
          "entram na conta, pendência registrada na P-130).",
          "- **Fonte de energia do lander, como está no estudo:** solar com sobrevivência, opção C + RHU, a linha de base do ADR 0015 "
          "(nota do 2º portão da Etapa 4.1, 2026-10-31; números vigentes desde a nota da Etapa 4.2); a opção C sem RHU (alternativa "
          "do mesmo ADR) ao lado. Área do painel e bateria de results/etapa4.1/energia.yaml; a demanda troca o aquecimento do MAV "
          "antigo da Etapa 4.1 pelo elétrico de cada caso.",
          f"- **Céu:** operação normal com τ = {br(o['tau_claro'], 1)} em todos os sóis; sobrevivência (P-056) com τ = "
          f"{br(o['tau_tempestade'], 1)} (usado até 6, o limite do modelo) nos sóis com Ls de {o['estacao_tempestades_ls'][0]}° a "
          f"{o['estacao_tempestades_ls'][1]}° (P-124): a tempestade pode começar em qualquer um deles. Poeira acumulada sol a sol desde o pouso.",
          f"- **Margem:** produção / (demanda × {br(o['fator_recarga'], 3)}) − 1 no pior sol (P-029, como na Etapa 4.1).", "",
          "| Lander | Área (m²) | Bateria (kg) | Bateria útil (Wh) | RHUs do próprio lander | Sobrevivência sem o MAV (Wh/sol) |",
          "| :- | -: | -: | -: | -: | -: |"]
    md += [f"| {x['nome']} | {br(x['area_m2'], 1)} | {br(x['bateria_kg'])} | {br(x['bateria_util_wh'])} | {x['rhus_proprios']} | "
           f"{br(x['sobrevivencia_sem_mav_wh_sol'])} |" for x in o["landers"]]
    base = [c for c in cs if c["lander"] == o["landers"][0]["nome"]]
    md += ["", "## Resposta", "",
           "Todas as configurações que fecham a 380 km; o pior caso de cada MAV e lander (a margem mínima entre as configurações). "
           "Margem na tempestade com τ ≤ 6 (o limite do modelo); acima disso, ver a coluna da P-057 e os Limites.", "",
           "| MAV | Lander | RHUs só com RHU | RHUs do MAV | Elétrico (W) | RHUs da missão | Margem normal | Margem na tempestade | Com a P-059 | Cobertura com τ = 10,8 | O lander fornece (τ ≤ 6)? |",
           "| :- | :- | :- | :- | :- | :- | -: | -: | -: | -: | :- |"]
    for mav in dict.fromkeys(c["mav"] for c in cs):
        for ld in o["landers"]:
            s = [c for c in cs if c["mav"] == mav and c["lander"] == ld["nome"]]
            tn = [c["tempestade"] for c in s if "tempestade" in c]
            mn, mt = min(c["normal"]["margem_min"] for c in s), min((t["margem_min"] for t in tn), default=None)
            md.append(f"| {mav} | {ld['nome']} | {_faixa([c['rhus_so_com_rhu'] for c in s])} | {_faixa([c['rhus_mav'] for c in s])} | "
                      f"{_faixa([c['eletrico_mav_w'] for c in s], lambda x: br(x, 1))} | {_faixa([c['rhus_missao'] for c in s])} | {_pct(mn)} | "
                      + (f"{_pct(mt)} | {_pct(min(t['margem_min_p059'] for t in tn))} | {_pct(min(t['cobertura_tau_10_8'] for t in tn))} | "
                         if tn else "— | — | — | ")
                      + f"{'sim' if mn >= 0 and (mt is None or mt >= 0) else 'não'} |")
    tot = sorted({c["rhus_missao"] for c in base})
    md += ["", f"**Conflito com a P-126:** a linha de base C + RHU já tem {o['landers'][0]['rhus_proprios']} RHUs no próprio "
           f"lander, acima do teto de {br(o['rhu_teto'])}. Com os RHUs do MAV, a missão chega a {_faixa(tot)} RHUs. Só com o lander C "
           "sem RHU a missão fica dentro do teto. Se o teto vale para a missão inteira, a fonte do lander deixa de ser a C + RHU "
           "(decisão do Fabio).", "",
           "**Decisão do Fabio (2026-12-01):** o teto da P-126 vale para a missão inteira. As linhas com o lander C + RHU ficam "
           "acima do teto; dentro dele ficam as do lander C sem RHU, cuja sobrevivência já inclui os aquecedores elétricos do "
           "próprio lander. O ADR 0015 não mudou; o que mudaria no lander está na issue #86.", "",
           "## Por configuração", "",
           "| Propulsor | Ativos | Lançamento do MAV | Dias | MAV | Calor (W) | RHUs só com RHU | RHUs do MAV | Elétrico (W) | Lander | RHUs da missão | Margem normal (pior sol, Ls) | Margem na tempestade, τ ≤ 6 (pior sol, Ls) | Com a P-059 | Cobertura com τ = 10,8 (P-057) | Bateria: normal / tempestade |",
           "| :- | -: | :- | -: | :- | -: | -: | -: | -: | :- | -: | :- | :- | -: | -: | :- |"]
    for c in cs:
        t = c.get("tempestade")
        md.append(f"| {c['propulsor']} | {c['n_ativos']} | {c['lancamento_mav']} | {c['dias_na_superficie']} | {c['mav']} | {br(c['calor_mav_w'], 1)} | "
                  f"{c['rhus_so_com_rhu']} | {c['rhus_mav']} | {br(c['eletrico_mav_w'], 1)} | {c['lander']} | {c['rhus_missao']}"
                  f"{'' if c['dentro_do_teto_missao'] else ' (acima do teto)'} | "
                  f"{_pct(c['normal']['margem_min'])} ({c['normal']['data']}, {br(c['normal']['ls'])}°) | "
                  + (f"{_pct(t['margem_min'])} ({t['data']}, {br(t['ls'])}°) | {_pct(t['margem_min_p059'])} | {_pct(t['cobertura_tau_10_8'])} | "
                     f"{_pct(c['normal']['bateria_margem'])} / {_pct(t['bateria_margem'])} |" if t else f"— | — | — | {_pct(c['normal']['bateria_margem'])} / — |"))
    md += ["", "## Limites", "",
           "- Acima de τ = 6, a cobertura usa a razão medida pelo Opportunity em τ = 10,8 (P-057), que ficou em silêncio depois "
           "(ADR 0015, Consequências): a tempestade acima de τ = 6 continua sendo RISCO, não coberta pelo painel.",
           "- O calor do MAV é o do modelo da P-027 (independente do tempo e de τ); a temperatura do ar na tempestade não entra.",
           "- **Perdas de distribuição:** cabos e conversão entre a bateria e as cargas não entram, nem no MAV nem no lander "
           "(P-130: ficam do lado do lander; pendência registrada na premissa e na issue #86).",
           "- A poeira depositada no painel durante e depois da tempestade, além da perda constante por sol, não entra.",
           f"- **Potência por RHU:** os do MAV têm a potência do inventário no ano do lançamento ({_faixa([c['rhu_w'] for c in cs], lambda x: br(x, 2))} W, [F155] p. 1); "
           f"os {o['landers'][0]['rhus_proprios']} do lander C + RHU são de {br(o['landers'][0]['rhu_proprio_w'], 1)} W (Etapa 4.1). A coluna \"RHUs da missão\" "
           "soma unidades de potências diferentes. Com RHUs novos de ~1 W ([F153] p. 9), o MAV precisaria de menos unidades (a conta não "
           "está nesta ferramenta).",
           "- **Sólido sem margem, no limite:** o calor cabe nos 24 RHUs por uma folga de "
           + _faixa([c["rhus_mav"] * c["rhu_w"] - c["calor_mav_w"] for c in cs if c["tipo"] == "sólido" and c["eletrico_mav_w"] == 0.0], lambda x: br(x, 4))
           + " W; o elétrico aparece como 0,0 W.",
           "- **Configurações fora do recorte:** só entram as que fecham a 380 km (as quatro conclusões \"sim\"). As duas com o MAV "
           "em 2032 (NEXT-C com 1 ativo e XIPS-25 de 87 kg com 3 ativos), de espera de mais de mil dias e duas temporadas de "
           "tempestade, ficam de fora (results/familia1/orbitador_so_eletrico.md).",
           "- A potência dos RHUs é a do ano do lançamento do MAV (a menor da espera), como na estocagem do diagnóstico do orbitador só elétrico.",
           "- A demanda do próprio lander é a da Etapa 4.1 (P-032 e P-056); a escala da sobrevivência usa a plataforma da Etapa 2.3, "
           "como em tools/energia.py."]
    return md


if __name__ == "__main__":
    main()
