"""Piso de preço do diagnóstico: o menor valor que paga você direito. É chão, não teto.

piso por hora = (renda desejada no mês + custo do negócio no mês) / horas que você entrega de verdade no mês
piso do diagnóstico = piso por hora × horas que UM diagnóstico consome (preparo + reunião + pacote + conversa depois)
"""
from dataclasses import dataclass


@dataclass
class Entrada:
    renda_mes: float          # quanto você quer tirar por mês
    custo_mes: float          # ferramentas, assinaturas, impostos médios, contador, internet...
    horas_mes: float          # horas que você consegue ENTREGAR (não as que trabalha: tire venda, estudo, admin)
    horas_diagnostico: float = 4.0  # preparo 1 h + reunião 1,5 h + pacote 1 h + respostas 0,5 h
    moeda: str = "R$"


def calcular(e: Entrada):
    for nome in ("renda_mes", "custo_mes", "horas_mes", "horas_diagnostico"):
        v = getattr(e, nome)
        if v is None or v < 0:
            raise ValueError(f"{nome} não pode ser negativo")
    if e.horas_mes <= 0:
        raise ValueError("horas_mes precisa ser maior que zero")
    if e.horas_diagnostico <= 0:
        raise ValueError("horas_diagnostico precisa ser maior que zero")
    hora = (e.renda_mes + e.custo_mes) / e.horas_mes
    diag = hora * e.horas_diagnostico
    por_mes = e.horas_mes / e.horas_diagnostico
    return {"piso_hora": round(hora, 2), "piso_diagnostico": round(diag, 2),
            "diagnosticos_por_mes_no_maximo": int(por_mes), "moeda": e.moeda,
            "horas_diagnostico": e.horas_diagnostico}


def dinheiro(v, moeda="R$"):
    s = f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{moeda} {s}"


def formatar(r, e: Entrada):
    m = r["moeda"]
    return "\n".join([
        f"renda desejada {dinheiro(e.renda_mes, m)} + custo do negócio {dinheiro(e.custo_mes, m)}",
        f"÷ {e.horas_mes:g} horas entregues no mês",
        f"= piso por hora: {dinheiro(r['piso_hora'], m)}",
        f"× {r['horas_diagnostico']:g} h por diagnóstico (preparo + reunião + pacote + respostas)",
        f"= PISO DO DIAGNÓSTICO: {dinheiro(r['piso_diagnostico'], m)}",
        "",
        f"Com essas horas cabem no máximo {r['diagnosticos_por_mes_no_maximo']} diagnósticos no mês.",
        "O piso é chão, não teto: você vende o que o diagnóstico economiza ou gera para o cliente.",
        "Comece num valor um pouco desconfortável, que você diga sem pedir desculpa; entregue bem,",
        "peça o depoimento na hora e suba. Não fique barato por muito tempo.",
    ])
