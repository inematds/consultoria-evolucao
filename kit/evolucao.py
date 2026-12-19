"""Modelo de evolução contínua: depois do diagnóstico, a relação não é manutenção, é evolução.

`ciclo` lista as etapas; `comparar` mostra tradicional × evolução; `reuso` faz a conta de quanto o mesmo estudo
rende quando serve a vários clientes (exemplo hipotético: troque pelos seus números).
"""

CICLO = [
    ("Diagnóstico empresarial", "pago; os 4 portões e o pacote em até 1 hora"),
    ("Mapeamento de processos", "o que dispara cada rotina e para onde vai o resultado"),
    ("Objetivos definidos junto", "um número que o dono quer ver mudar em 90 dias"),
    ("Plano de transformação", "30/60/90, com o que deixar quieto"),
    ("Capacitação da equipe", "a equipe aprende a montar e cuidar"),
    ("Implementação pela equipe interna", "você orienta; quem faz é a casa"),
    ("Contrato de apoio contínuo", "com limite escrito do atendimento operacional"),
    ("Avaliação dos resultados", "o número de 90 dias mudou?"),
    ("Novas oportunidades", "a próxima descoberta entra no plano"),
]

TRILHA_DO_CONSULTOR = [
    ("Pesquisa e atualização", "você acompanha o que mudou na IA"),
    ("Testes e validação", "testa em ambiente real antes de levar ao cliente"),
    ("Padronização do conhecimento", "vira roteiro, receita, skill ou treino reaproveitável"),
]

COMPARA = [
    ("Vende desenvolvimento", "Vende transformação"),
    ("Centraliza o conhecimento", "Compartilha o conhecimento"),
    ("Executa pelo cliente", "Capacita o cliente"),
    ("Cria dependência técnica", "Desenvolve autonomia"),
    ("Recebe pela manutenção", "Recebe pela evolução"),
    ("Cresce contratando pessoas", "Cresce reaproveitando conhecimento"),
    ("Atualiza sistemas", "Atualiza pessoas e processos"),
    ("Resolve problemas", "Antecipa oportunidades"),
]

CONTRATO_ENTRA = [
    "uma reunião mensal de evolução (o que mudou na IA e o que vale para vocês)",
    "revisão do plano 30/60/90 e do número combinado",
    "treino curto quando uma ferramenta nova entra",
    "respostas por escrito em até 2 dias úteis",
]
CONTRATO_NAO_ENTRA = [
    "suporte técnico de plantão (noite, fim de semana)",
    "consertar automação que a equipe montou sem passar pelo treino",
    "construção pesada (vai para um construtor indicado, contratado à parte)",
    "acesso às senhas e contas do cliente",
]


def reuso(horas_estudo, empresas, horas_adaptacao):
    """Quantas horas cada empresa gastaria sozinha × quanto o estudo custa por empresa quando é compartilhado."""
    if horas_estudo < 0 or horas_adaptacao < 0:
        raise ValueError("horas não podem ser negativas")
    if empresas < 1:
        raise ValueError("empresas precisa ser 1 ou mais")
    total = horas_estudo + horas_adaptacao * empresas
    por_empresa = total / empresas
    sozinha = horas_estudo + horas_adaptacao
    return {"horas_total": round(total, 1), "horas_por_empresa": round(por_empresa, 1),
            "horas_se_fosse_sozinha": round(sozinha, 1),
            "fator": round(sozinha / por_empresa, 1) if por_empresa else None}


def formatar_reuso(r, horas_estudo, empresas, horas_adaptacao):
    return "\n".join([
        f"estudo: {horas_estudo:g} h (pesquisar, testar, validar, padronizar), uma vez",
        f"adaptação: {horas_adaptacao:g} h por empresa × {empresas} empresas",
        f"= {r['horas_total']:g} h no total, {r['horas_por_empresa']:g} h por empresa",
        f"cada empresa sozinha gastaria {r['horas_se_fosse_sozinha']:g} h → o conhecimento compartilhado rende {str(r['fator']).replace('.', ',')}× mais",
        "exemplo hipotético: troque pelos seus números. Cada cliente devolve experiência para o próximo,",
        "sem expor o dado confidencial de ninguém.",
    ])
