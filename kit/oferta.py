"""Oferta de 1 página do diagnóstico: o que é, o que a pessoa leva, para quem é, para quem não é, preço e regras.

O preço fica na página: quem acha caro se filtra sozinho, sem você precisar de uma ligação para falar de dinheiro.
O botão é um link de pagamento que, depois de pago, leva direto à agenda (exemplo: link de pagamento + página de
agendamento do seu calendário).
"""
import html

CAMPOS = ("titulo", "duracao_min", "entrega", "para_quem", "nao_para_quem", "preco", "link_pagamento", "regras")

REGRAS_PADRAO = [
    "Remarcação com pelo menos 24 horas de aviso.",
    "Não compareceu: o valor fica e você pode remarcar uma vez.",
    "A reunião é gravada e a gravação é sua.",
    "Seus dados só entram em IA com a sua autorização, em ferramenta com treino desligado.",
]


def conferir(o):
    erros, avisos = [], []
    for c in CAMPOS:
        if c == "regras":
            continue
        if not o.get(c):
            erros.append(f"falta {c}")
    if o.get("entrega") and len(o["entrega"]) < 3:
        avisos.append("entrega com menos de 3 itens: diga tudo o que a pessoa leva (pacote, plano, gravação)")
    if not o.get("nao_para_quem"):
        avisos.append("sem 'para quem não é': é ele que filtra o cliente errado")
    if str(o.get("preco", "")).strip().lower() in ("sob consulta", "a combinar", "consulte"):
        erros.append("preço 'sob consulta': ponha o número na página")
    return {"ok": not erros, "erros": erros, "avisos": avisos}


def markdown(o):
    regras = o.get("regras") or REGRAS_PADRAO
    li = lambda xs: "\n".join(f"- {x}" for x in xs)
    return f"""# {o['titulo']}

**{o['duracao_min']} minutos, online. {o.get('moeda', 'R$')} {o['preco']}.**

## O que você leva
{li(o['entrega'])}

## Para quem é
{li(o['para_quem'])}

## Para quem não é
{li(o['nao_para_quem'])}

## Regras simples
{li(regras)}

[Pagar e escolher o horário]({o['link_pagamento']})
"""


def pagina_html(o):
    e = html.escape
    regras = o.get("regras") or REGRAS_PADRAO
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    return f"""<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(o['titulo'])}</title>
<style>body{{font-family:system-ui,sans-serif;max-width:720px;margin:40px auto;padding:0 20px;line-height:1.55;color:#0c0c10}}
h1{{font-size:2rem;line-height:1.15}}.preco{{font-size:1.3rem;font-weight:700}}
a.btn{{display:inline-block;background:#FACC15;color:#0c0c10;padding:14px 26px;border-radius:12px;font-weight:700;text-decoration:none}}</style>
<h1>{e(o['titulo'])}</h1>
<p class="preco">{e(str(o['duracao_min']))} minutos, online · {e(o.get('moeda', 'R$'))} {e(str(o['preco']))}</p>
<h2>O que você leva</h2><ul>{li(o['entrega'])}</ul>
<h2>Para quem é</h2><ul>{li(o['para_quem'])}</ul>
<h2>Para quem não é</h2><ul>{li(o['nao_para_quem'])}</ul>
<h2>Regras simples</h2><ul>{li(regras)}</ul>
<p><a class="btn" href="{e(o['link_pagamento'])}">Pagar e escolher o horário</a></p>
</html>
"""
