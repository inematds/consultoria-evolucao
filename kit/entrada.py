"""Formulário de entrada (o cliente responde antes da reunião) e o achador de lacunas.

`lacunas` olha as respostas e aponta o que está vazio ou vago, com a pergunta para fazer na reunião.
`prompt` monta o pedido para o Claude (ou outra IA com treino desligado) fazer o mesmo com mais nuance.
"""
import re

PERGUNTAS = [
    {"id": "vende", "pt": "O que a empresa vende e para quem?",
     "en": "What does the business sell, and to whom?", "es": "¿Qué vende la empresa y a quién?",
     "lacuna": "Qual é o produto que mais traz dinheiro hoje e quem compra?"},
    {"id": "ferramentas", "pt": "Quais ferramentas a equipe já paga (e-mail, planilha, CRM, ChatGPT, Claude...)?",
     "en": "Which tools does the team already pay for (email, spreadsheets, CRM, ChatGPT, Claude...)?",
     "es": "¿Qué herramientas ya paga el equipo (correo, hojas de cálculo, CRM, ChatGPT, Claude...)?",
     "lacuna": "Me mostra a lista das assinaturas pagas: o que cada uma faz e quem usa?"},
    {"id": "horas", "pt": "Quais tarefas comem mais horas por semana? Quanto tempo cada uma?",
     "en": "Which tasks eat the most hours each week? How long each?",
     "es": "¿Qué tareas se comen más horas por semana? ¿Cuánto tiempo cada una?",
     "lacuna": "Das tarefas da semana, quais são as 3 que mais tomam tempo, em horas?"},
    {"id": "clientes", "pt": "Quantos contatos novos chegam por semana e quantos viram venda?",
     "en": "How many new inquiries arrive per week, and how many become sales?",
     "es": "¿Cuántos contactos nuevos llegan por semana y cuántos se vuelven venta?",
     "lacuna": "Na última semana: quantos contatos, quantos orçamentos e quantas vendas?"},
    {"id": "medo", "pt": "O que preocupa você na IA (dados, erro, custo, equipe)?",
     "en": "What worries you about AI (data, mistakes, cost, team)?",
     "es": "¿Qué le preocupa de la IA (datos, errores, costo, equipo)?",
     "lacuna": "Se a IA errar, qual erro seria o pior para vocês?"},
    {"id": "tentou", "pt": "O que vocês já tentaram com IA ou automação? O que deu certo e o que não deu?",
     "en": "What have you already tried with AI or automation? What worked and what didn't?",
     "es": "¿Qué ya probaron con IA o automatización? ¿Qué funcionó y qué no?",
     "lacuna": "Me conta uma tentativa que não deu certo: o que vocês esperavam e o que aconteceu?"},
    {"id": "objetivo", "pt": "Se desse certo em 90 dias, o que teria mudado?",
     "en": "If this worked in 90 days, what would have changed?",
     "es": "Si funcionara en 90 días, ¿qué habría cambiado?",
     "lacuna": "Em 90 dias, qual número você quer ver diferente (horas, vendas, clientes)?"},
]

VAGAS = ("não sei", "nao sei", "depende", "tudo", "várias", "varias", "muitas", "marketing em geral", "?", "-",
         "n/a", "nada", "qualquer", "talvez")


def vaga(texto):
    t = (texto or "").strip().lower()
    if not t:
        return "vazia"
    palavras = re.findall(r"\w+", t)
    if len(palavras) < 4:
        return "curta demais"
    if any(t == v or t.startswith(v + " ") or t.startswith(v + ",") for v in VAGAS):
        return "vaga"
    return None


def lacunas(respostas):
    """respostas: {id: texto}. Devolve lista de {id, motivo, pergunta} e a lista do que já se sabe."""
    falta, sabe = [], []
    for p in PERGUNTAS:
        m = vaga(respostas.get(p["id"]))
        if p["id"] in ("horas", "clientes") and not m and not re.search(r"\d", respostas.get(p["id"], "")):
            m = "sem número"
        if m:
            falta.append({"id": p["id"], "motivo": m, "pergunta": p["lacuna"]})
        else:
            sabe.append({"id": p["id"], "resposta": respostas[p["id"]].strip()})
    return {"falta": falta, "sabe": sabe}


def formulario(lingua="pt"):
    linhas = [{"pt": "# Antes da nossa reunião", "en": "# Before our session", "es": "# Antes de nuestra reunión"}[lingua], ""]
    for i, p in enumerate(PERGUNTAS, 1):
        linhas.append(f"{i}. {p[lingua]}")
    linhas += ["", {"pt": "Autorizo o uso destas respostas e da gravação da reunião numa ferramenta de IA com treino desligado, só para preparar o meu diagnóstico.  [ ] sim  [ ] não",
                    "en": "I authorize the use of these answers and the session recording in an AI tool with training turned off, only to prepare my diagnosis.  [ ] yes  [ ] no",
                    "es": "Autorizo el uso de estas respuestas y de la grabación de la reunión en una herramienta de IA con entrenamiento desactivado, solo para preparar mi diagnóstico.  [ ] sí  [ ] no"}[lingua]]
    return "\n".join(linhas)


def prompt(respostas):
    corpo = "\n".join(f"- {p['pt']}\n  {respostas.get(p['id'], '').strip() or '(sem resposta)'}" for p in PERGUNTAS)
    return f"""Você vai me ajudar a preparar uma reunião de diagnóstico de IA com um cliente.
Abaixo estão as respostas do formulário de entrada (o cliente autorizou o uso; a ferramenta está com treino desligado).

{corpo}

Devolva três blocos curtos:
1. O que já sabemos (fatos, com números quando houver).
2. O que está vago ou faltando (cite a resposta e diga por quê).
3. Perguntas de lacuna para fazer na reunião, no máximo 8, começando pelas que decidem o primeiro portão quebrado
   (atração, conversão, entrega, retenção).
Não proponha ferramenta nem solução ainda. Não invente números."""
