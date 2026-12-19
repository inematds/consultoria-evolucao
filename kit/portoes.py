"""Diagnóstico dos 4 portões: acha o PRIMEIRO portão quebrado do negócio antes de falar de IA.

Ordem fixa: atração → conversão → entrega → retenção. Conserta-se o primeiro que está quebrado;
o resto vai para a lista "depois". Antes de qualquer ferramenta, dois filtros.
"""

PORTOES = ("atracao", "conversao", "entrega", "retencao")

TEXTO = {
    "atracao": {
        "nome": {"pt": "Atração", "en": "Reach", "es": "Atracción"},
        "pergunta": {"pt": "Gente suficiente encontra a empresa?",
                     "en": "Do enough people find the business?",
                     "es": "¿Suficiente gente encuentra la empresa?"},
        "sinais": {"pt": "agenda pela metade, poucos contatos por semana, ninguém acha no Google ou no Instagram",
                   "en": "half-empty calendar, few inquiries a week, nobody finds them on Google or Instagram",
                   "es": "agenda a medias, pocos contactos por semana, nadie los encuentra en Google o Instagram"},
        "frente": {"pt": "conteúdo, presença local, indicação, anúncio com freio",
                   "en": "content, local presence, referrals, ads with a brake",
                   "es": "contenido, presencia local, referidos, anuncios con freno"},
    },
    "conversao": {
        "nome": {"pt": "Conversão", "en": "Conversion", "es": "Conversión"},
        "pergunta": {"pt": "Quem encontra diz sim?",
                     "en": "Do the people who find them say yes?",
                     "es": "¿Quien los encuentra dice que sí?"},
        "sinais": {"pt": "orçamento leva dias, contato sem resposta, muita consulta e pouca compra",
                   "en": "quotes take days, unanswered inquiries, many questions and few sales",
                   "es": "presupuestos que tardan días, contactos sin respuesta, muchas consultas y pocas ventas"},
        "frente": {"pt": "resposta rápida, orçamento no mesmo dia, oferta clara, acompanhamento",
                   "en": "fast replies, same-day quotes, a clear offer, follow-up",
                   "es": "respuesta rápida, presupuesto el mismo día, oferta clara, seguimiento"},
    },
    "entrega": {
        "nome": {"pt": "Entrega", "en": "Delivery", "es": "Entrega"},
        "pergunta": {"pt": "A empresa entrega sem se afogar?",
                     "en": "Can they deliver the work without drowning?",
                     "es": "¿La empresa entrega sin ahogarse?"},
        "sinais": {"pt": "dono apagando incêndio, retrabalho, tarefas repetidas comendo a semana",
                   "en": "owner putting out fires, rework, repeated tasks eating the week",
                   "es": "dueño apagando incendios, retrabajo, tareas repetidas que se comen la semana"},
        "frente": {"pt": "processo escrito, automação simples, IA nas tarefas repetidas, treino da equipe",
                   "en": "written process, simple automation, AI on repeated tasks, team training",
                   "es": "proceso escrito, automatización simple, IA en tareas repetidas, capacitación del equipo"},
    },
    "retencao": {
        "nome": {"pt": "Retenção", "en": "Return", "es": "Retención"},
        "pergunta": {"pt": "Os clientes voltam, compram de novo ou indicam?",
                     "en": "Do past clients come back, buy again or refer friends?",
                     "es": "¿Los clientes vuelven, compran de nuevo o recomiendan?"},
        "sinais": {"pt": "cliente some depois da 1ª compra, ninguém pede indicação, sem contato pós-venda",
                   "en": "clients vanish after the first purchase, nobody asks for referrals, no after-sale contact",
                   "es": "el cliente desaparece tras la 1ª compra, nadie pide referidos, sin contacto posventa"},
        "frente": {"pt": "pós-venda, lembrete de retorno, pedido de indicação, programa de recompra",
                   "en": "after-sale care, return reminders, referral asks, repeat-purchase offers",
                   "es": "posventa, recordatorio de regreso, pedido de referidos, recompra"},
    },
}

FILTROS = {
    "pt": ("Isso é mesmo problema de IA? (às vezes é oferta, preço ou simplesmente responder o contato)",
           "Como isso traz ou economiza dinheiro, numa frase? Sem a frase, não é prioridade."),
    "en": ("Is this really an AI problem? (sometimes it is the offer, the price or just replying to inquiries)",
           "How does it make or save money, in one sentence? No sentence, not a priority."),
    "es": ("¿Esto es realmente un problema de IA? (a veces es la oferta, el precio o simplemente responder)",
           "¿Cómo genera o ahorra dinero, en una frase? Sin la frase, no es prioridad."),
}

SIM = {"sim", "s", "yes", "y", "si", "sí", "ok", "true", "1"}
NAO = {"nao", "não", "n", "no", "false", "0"}


def normalizar(v):
    if isinstance(v, bool):
        return v
    t = str(v).strip().lower()
    if t in SIM:
        return True
    if t in NAO:
        return False
    raise ValueError(f"resposta não entendida: {v!r} (use sim ou não)")


def diagnosticar(respostas, pedido=None):
    """respostas: {portao: sim/não}. Faltando um portão anterior ao quebrado, ele é tratado como desconhecido.

    Devolve {quebrado, ordem, depois, desconhecidos, conflito_com_pedido}.
    """
    resp = {}
    for p in PORTOES:
        if p in respostas and respostas[p] not in (None, ""):
            resp[p] = normalizar(respostas[p])
    desconhecidos = []
    quebrado = None
    for p in PORTOES:
        if p not in resp:
            desconhecidos.append(p)
            continue
        if resp[p] is False:
            quebrado = p
            break
    depois = []
    if quebrado:
        depois = [p for p in PORTOES[PORTOES.index(quebrado) + 1:]]
    conflito = None
    if pedido and quebrado and pedido in PORTOES and pedido != quebrado:
        if PORTOES.index(pedido) > PORTOES.index(quebrado):
            conflito = pedido
    return {"quebrado": quebrado, "respostas": resp, "depois": depois,
            "desconhecidos": desconhecidos, "conflito_com_pedido": conflito}


def formatar(r, lingua="pt", pedido=None):
    T = TEXTO
    L = lingua
    out = []
    rot = {"pt": ("sim", "não", "?"), "en": ("yes", "no", "?"), "es": ("sí", "no", "?")}[L]
    for i, p in enumerate(PORTOES, 1):
        v = r["respostas"].get(p)
        marca = rot[2] if v is None else (rot[0] if v else rot[1])
        seta = "  <-- " + {"pt": "PRIMEIRO QUEBRADO", "en": "FIRST BROKEN", "es": "PRIMERO ROTO"}[L] if p == r["quebrado"] else ""
        out.append(f"{i}. {T[p]['nome'][L]:<11} {T[p]['pergunta'][L]:<52} {marca}{seta}")
    out.append("")
    q = r["quebrado"]
    if q:
        out.append({"pt": "Comece por", "en": "Start with", "es": "Empiece por"}[L] + f": {T[q]['nome'][L]} — {T[q]['frente'][L]}.")
        if r["depois"]:
            nomes = ", ".join(T[p]["nome"][L] for p in r["depois"])
            out.append({"pt": "Lista do depois", "en": "Later list", "es": "Lista de después"}[L] + f": {nomes}.")
        if r["conflito_com_pedido"]:
            c = r["conflito_com_pedido"]
            out.append({"pt": f"O cliente pediu {T[c]['nome'][L]}, mas o portão quebrado vem antes. Diga isso com franqueza: é o que gera confiança.",
                        "en": f"The client asked for {T[c]['nome'][L]}, but the broken gate comes first. Say it plainly: that is what builds trust.",
                        "es": f"El cliente pidió {T[c]['nome'][L]}, pero la puerta rota viene antes. Dígalo con franqueza: eso genera confianza."}[L])
    elif r["desconhecidos"]:
        nomes = ", ".join(T[p]["nome"][L] for p in r["desconhecidos"])
        out.append({"pt": "Falta resposta em", "en": "Missing answer for", "es": "Falta respuesta en"}[L] + f": {nomes}. " +
                   {"pt": "Pergunte antes de recomendar.", "en": "Ask before recommending.", "es": "Pregunte antes de recomendar."}[L])
    else:
        out.append({"pt": "Os 4 portões estão abertos: o próximo passo é crescer (mais do que já funciona).",
                    "en": "All 4 gates are open: next step is growth (more of what already works).",
                    "es": "Las 4 puertas están abiertas: el siguiente paso es crecer (más de lo que ya funciona)."}[L])
    out.append("")
    out.append({"pt": "Antes de qualquer ferramenta:", "en": "Before any tool:", "es": "Antes de cualquier herramienta:"}[L])
    for f in FILTROS[L]:
        out.append(f"  - {f}")
    return "\n".join(out)
