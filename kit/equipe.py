"""Por que ensinar a equipe, e não vender software; e a trilha de 4 encontros em que quem já entende a empresa
aprende a usar IA pelo terminal e por agentes. Palavras nossas; ajuste ao seu cliente.
"""

POR_QUE = {
    "pt": [
        ("Criar software ficou fácil",
         "Com IA, um sistema que levava meses sai em dias. O que você vende hoje como produto, o cliente pede amanhã a uma IA."),
        ("Copiar ficou fácil",
         "Basta olhar uma solução pronta e pedir à IA uma igual: a engenharia reversa virou uma frase. Um SaaS feito para uma empresa não segura o preço."),
        ("O que não se copia é quem entende o negócio",
         "Quem está dentro da empresa conhece o cliente, o fluxo e as exceções. Quando essa pessoa aprende IA, ela aplica no que entende, e isso nenhum concorrente copia."),
    ],
    "en": [
        ("Building software got easy",
         "With AI, a system that used to take months ships in days. What you sell today as a product, the client asks an AI for tomorrow."),
        ("Copying got easy",
         "Look at a finished solution and ask an AI for one just like it: reverse engineering became a single sentence. A SaaS built for one company can't hold its price."),
        ("What can't be copied is who understands the business",
         "People inside the company know the customer, the workflow and the exceptions. When they learn AI, they apply it to what they understand, and no competitor can copy that."),
    ],
    "es": [
        ("Crear software se volvió fácil",
         "Con IA, un sistema que llevaba meses sale en días. Lo que hoy vendes como producto, mañana el cliente se lo pide a una IA."),
        ("Copiar se volvió fácil",
         "Basta mirar una solución lista y pedirle a la IA una igual: la ingeniería inversa se volvió una frase. Un SaaS hecho para una empresa no sostiene el precio."),
        ("Lo que no se copia es quien entiende el negocio",
         "Quien está dentro de la empresa conoce al cliente, el flujo y las excepciones. Cuando esa persona aprende IA, la aplica a lo que entiende, y eso ningún competidor lo copia."),
    ],
}

# Vender software × mentorar e treinar a equipe
COMPARA = {
    "pt": [
        ("Você entrega um sistema", "Você entrega uma equipe que sabe usar IA"),
        ("Qualquer um copia em dias", "Ninguém copia quem conhece o fluxo"),
        ("Quebrou, chamam você", "Quebrou, a equipe pede ao agente e resolve"),
        ("Cresce com mais horas suas", "Cresce com mais empresas no mesmo método"),
        ("Vale menos a cada mês", "Vale mais a cada mês, porque a IA muda e você ensina o novo"),
    ],
    "en": [
        ("You deliver a system", "You deliver a team that knows how to use AI"),
        ("Anyone copies it in days", "Nobody copies who knows the workflow"),
        ("It breaks, they call you", "It breaks, the team asks the agent and fixes it"),
        ("Grows with more of your hours", "Grows with more companies on the same method"),
        ("Worth less every month", "Worth more every month, because AI changes and you teach what's new"),
    ],
    "es": [
        ("Entregas un sistema", "Entregas un equipo que sabe usar IA"),
        ("Cualquiera lo copia en días", "Nadie copia a quien conoce el flujo"),
        ("Se rompe, te llaman", "Se rompe, el equipo le pide al agente y lo resuelve"),
        ("Crece con más horas tuyas", "Crece con más empresas en el mismo método"),
        ("Vale menos cada mes", "Vale más cada mes, porque la IA cambia y tú enseñas lo nuevo"),
    ],
}

# 4 encontros com quem faz o trabalho na empresa (não com o TI)
TRILHA = {
    "pt": [
        ("Terminal e agente",
         "Instalar um agente de terminal (Claude Code ou Codex) na máquina de quem faz o trabalho e pedir, em português, uma tarefa sobre arquivos reais da empresa."),
        ("O fluxo numa pasta",
         "A pessoa escreve como o processo anda (o que dispara, quem faz, para onde vai, as exceções) num arquivo que o agente lê antes de agir."),
        ("A primeira tarefa da equipe",
         "O agente monta, a pessoa confere com um caso real e decide se fica. Você orienta; quem faz é a casa."),
        ("Cuidar sozinho",
         "Quando algo quebra, a equipe pede ao agente para ler o erro e propor a correção. Você entra só no que combinaram no contrato."),
    ],
    "en": [
        ("Terminal and agent",
         "Install a terminal agent (Claude Code or Codex) on the computer of the person who does the work, and ask it, in plain language, for a task on the company's real files."),
        ("The workflow in a folder",
         "The person writes down how the process runs (what triggers it, who does it, where it goes, the exceptions) in a file the agent reads before acting."),
        ("The team's first task",
         "The agent builds it, the person checks it against a real case and decides whether it stays. You guide; the company does the work."),
        ("Looking after it alone",
         "When something breaks, the team asks the agent to read the error and propose the fix. You step in only for what the contract covers."),
    ],
    "es": [
        ("Terminal y agente",
         "Instalar un agente de terminal (Claude Code o Codex) en la computadora de quien hace el trabajo y pedirle, en su idioma, una tarea sobre archivos reales de la empresa."),
        ("El flujo en una carpeta",
         "La persona escribe cómo avanza el proceso (qué lo dispara, quién lo hace, adónde va, las excepciones) en un archivo que el agente lee antes de actuar."),
        ("La primera tarea del equipo",
         "El agente lo arma, la persona lo revisa con un caso real y decide si queda. Tú orientas; quien lo hace es la casa."),
        ("Cuidarlo solos",
         "Cuando algo se rompe, el equipo le pide al agente que lea el error y proponga la corrección. Tú entras solo en lo que acordaron en el contrato."),
    ],
}

TITULOS = {
    "pt": ("POR QUE NÃO VENDER SOFTWARE", "VENDER SOFTWARE × ENSINAR A EQUIPE", "TRILHA DA EQUIPE (4 encontros)"),
    "en": ("WHY NOT SELL SOFTWARE", "SELLING SOFTWARE × TEACHING THE TEAM", "THE TEAM TRACK (4 sessions)"),
    "es": ("POR QUÉ NO VENDER SOFTWARE", "VENDER SOFTWARE × ENSEÑAR AL EQUIPO", "LA RUTA DEL EQUIPO (4 encuentros)"),
}


def formatar(lingua="pt"):
    t1, t2, t3 = TITULOS[lingua]
    linhas = [t1]
    for i, (titulo, texto) in enumerate(POR_QUE[lingua], 1):
        linhas.append(f"  {i}. {titulo}: {texto}")
    linhas += ["", t2]
    for a, b in COMPARA[lingua]:
        linhas.append(f"  - {a}  →  {b}")
    linhas += ["", t3]
    for i, (titulo, texto) in enumerate(TRILHA[lingua], 1):
        linhas.append(f"  {i}. {titulo}: {texto}")
    return "\n".join(linhas)
