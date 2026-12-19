"""Pacote pós-reunião: o que o cliente recebe em até 1 hora. O cliente paga pelo depois, não pelos 90 minutos.

`modelo` gera o esqueleto em Markdown; `conferir` dá nota 0–8 a um pacote pronto (feito por você ou pela IA).
"""
import re

SECOES = [
    ("resumo", r"^#+\s*(resumo|summary|resumen)", "Resumo em 5 linhas do que foi dito"),
    ("portao", r"(portão|portao|gate|puerta)", "O primeiro portão quebrado, com a evidência"),
    ("oportunidades", r"^#+\s*(\d\s*)?(maiores\s+)?oportunidades|^#+\s*(top\s*3|opportunities|oportunidades)", "As 3 maiores oportunidades, em ordem"),
    ("funciona", r"^#+\s*(o que já funciona|o que ja funciona|what already works|lo que ya funciona)", "O que já funciona (não mexer)"),
    ("quieto", r"^#+\s*(o que deixar quieto|deixar quieto|leave alone|what to leave|qué dejar|que dejar)", "O que deixar quieto por enquanto (e por quê)"),
    ("contas", r"(premissa|assumption|supuesto)", "Contas de tempo ou dinheiro com as premissas escritas ao lado"),
    ("plano", r"30\s*/\s*60\s*/\s*90|30,\s*60\s*(e|and|y)\s*90", "Plano de 30, 60 e 90 dias"),
    ("proximo", r"^#+\s*(próximo passo|proximo passo|next step|próximo paso)", "O próximo passo que você oferece (treino, equipe, conselho mensal)"),
]


def modelo(cliente="<cliente>"):
    return f"""# Diagnóstico de IA — {cliente}

## Resumo
<5 linhas: o que a empresa vende, o que pediu, o que descobrimos>

## Primeiro portão quebrado
<atração | conversão | entrega | retenção> — evidência: <número ou fala do cliente>

## 3 maiores oportunidades
1. <oportunidade> — como traz ou economiza dinheiro: <uma frase>
2. ...
3. ...

## O que já funciona
- <não mexer: ...>

## O que deixar quieto
- <o que pediram e fica para depois, e por quê>

## Contas
| ganho | conta | premissa |
|---|---|---|
| <horas/mês> | <x tarefas × y min> | <de onde saiu cada número> |

## Plano 30/60/90
- 30 dias: <o que fazer esta semana e este mês>
- 60 dias: <...>
- 90 dias: <...>

## Próximo passo
<treino 1 a 1 | treino da equipe | conselho mensal | indicação de construtor>
"""


def conferir(texto):
    achou, falta = [], []
    linhas = texto or ""
    for chave, rx, desc in SECOES:
        if re.search(rx, linhas, flags=re.I | re.M):
            achou.append(chave)
        else:
            falta.append((chave, desc))
    alertas = []
    if re.search(r"<[^>\n]{3,}>", linhas):
        alertas.append("ainda tem marcador <...> do modelo")
    m = re.search(r"^#+\s*(\d\s*)?(maiores\s+)?oportunidades.*?$(.*?)(^#+\s|\Z)", linhas, flags=re.I | re.M | re.S)
    if m:
        n = len(re.findall(r"^\s*\d+\.", m.group(3), flags=re.M))
        if n and n != 3:
            alertas.append(f"oportunidades: {n} itens (o pacote promete 3)")
    return {"nota": len(achou), "de": len(SECOES), "achou": achou, "falta": falta, "alertas": alertas}


def formatar(r):
    out = [f"nota {r['nota']}/{r['de']}"]
    for chave, _, desc in SECOES:
        out.append(("OK    " if chave in r["achou"] else "FALTA ") + desc)
    for a in r["alertas"]:
        out.append("ALERTA " + a)
    return "\n".join(out)


def prompt(entrada_txt, transcricao_txt):
    return f"""Você é o assistente de um consultor de IA. O cliente autorizou o uso destes materiais numa ferramenta com
treino desligado. Monte o pacote pós-reunião em Markdown, com exatamente estas seções, nesta ordem:
Resumo · Primeiro portão quebrado · 3 maiores oportunidades · O que já funciona · O que deixar quieto · Contas
(tabela ganho | conta | premissa) · Plano 30/60/90 · Próximo passo.

Regras: use só o que está no formulário e na transcrição; número sem fonte vira premissa escrita; se algo não tem
resposta, escreva "a confirmar com o cliente"; diga o que NÃO automatizar; para cada oportunidade, uma frase de como
traz ou economiza dinheiro; nada de jargão.

## Formulário de entrada
{entrada_txt}

## Transcrição da reunião
{transcricao_txt}
"""
