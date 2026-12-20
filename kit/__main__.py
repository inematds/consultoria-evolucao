"""python3 -m kit <comando>

  portoes    diagnóstico dos 4 portões: qual é o primeiro quebrado (atração, conversão, entrega, retenção)
  preco      piso do preço do diagnóstico a partir da sua renda, custo e horas
  entrada    o formulário de entrada (pt, en, es) ou, com --respostas, as lacunas e o prompt para a IA
  pacote     o modelo do pacote pós-reunião, o prompt para a IA ou a nota de um pacote pronto (--conferir)
  oferta     confere a oferta de 1 página (JSON) e gera a página em Markdown ou HTML
  resposta   respostas prontas ("constrói para nós?", "conversa grátis?", ...)
  evolucao   o ciclo de evolução contínua, tradicional × evolução, o contrato de apoio e a conta do reuso
  equipe     por que ensinar a equipe e não vender software, e a trilha de 4 encontros (terminal e agentes)
"""
import argparse
import json
import sys
from pathlib import Path

from . import LINGUAS, VERSAO, entrada, equipe, evolucao, oferta, pacote, portoes, preco
from .respostas import RESPOSTAS


def ler_json(caminho):
    try:
        return json.loads(Path(caminho).read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"arquivo não encontrado: {caminho}")
    except json.JSONDecodeError as e:
        sys.exit(f"JSON inválido em {caminho}: {e}")


def cmd_portoes(a):
    resp = ler_json(a.arquivo) if a.arquivo else {}
    for p in portoes.PORTOES:
        v = getattr(a, p)
        if v is not None:
            resp[p] = v
    pedido = resp.pop("pedido", None) if isinstance(resp, dict) else None
    pedido = a.pedido or pedido
    try:
        r = portoes.diagnosticar(resp, pedido=pedido)
    except ValueError as e:
        sys.exit(f"erro: {e}")
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        print(portoes.formatar(r, a.lingua, pedido))


def cmd_preco(a):
    e = preco.Entrada(renda_mes=a.renda, custo_mes=a.custo, horas_mes=a.horas,
                      horas_diagnostico=a.horas_diagnostico, moeda=a.moeda)
    try:
        r = preco.calcular(e)
    except ValueError as x:
        sys.exit(f"erro: {x}")
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else preco.formatar(r, e))


def cmd_entrada(a):
    if not a.respostas:
        print(entrada.formulario(a.lingua))
        return
    resp = ler_json(a.respostas)
    if a.prompt:
        print(entrada.prompt(resp))
        return
    r = entrada.lacunas(resp)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return
    print("JÁ SABEMOS")
    for s in r["sabe"]:
        print(f"  {s['id']:<12} {s['resposta']}")
    print("\nPERGUNTAR NA REUNIÃO")
    for f in r["falta"]:
        print(f"  {f['id']:<12} ({f['motivo']}) {f['pergunta']}")
    if not r["falta"]:
        print("  nada: o formulário está completo")


def cmd_pacote(a):
    if a.conferir:
        r = pacote.conferir(Path(a.conferir).read_text(encoding="utf-8"))
        print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else pacote.formatar(r))
        sys.exit(0 if r["nota"] == r["de"] and not r["alertas"] else 1)
    if a.prompt:
        ent = Path(a.entrada).read_text(encoding="utf-8") if a.entrada else "(cole o formulário)"
        tr = Path(a.transcricao).read_text(encoding="utf-8") if a.transcricao else "(cole a transcrição)"
        print(pacote.prompt(ent, tr))
        return
    print(pacote.modelo(a.cliente))


def cmd_oferta(a):
    o = ler_json(a.arquivo)
    r = oferta.conferir(o)
    if a.conferir or not r["ok"]:
        for x in r["erros"]:
            print("ERRO  " + x)
        for x in r["avisos"]:
            print("AVISO " + x)
        if r["ok"]:
            print("oferta ok")
        sys.exit(0 if r["ok"] else 1)
    print(oferta.pagina_html(o) if a.html else oferta.markdown(o))


def cmd_equipe(a):
    print(equipe.formatar(a.lingua))


def cmd_resposta(a):
    chaves = [a.nome] if a.nome else list(RESPOSTAS)
    for k in chaves:
        if k not in RESPOSTAS:
            sys.exit(f"resposta desconhecida: {k} (use {', '.join(RESPOSTAS)})")
        r = RESPOSTAS[k]
        print(f"[{k}] quando: {r['quando'][a.lingua]}\n  → {r['frase'][a.lingua]}\n")


def cmd_evolucao(a):
    if a.reuso:
        h, n, ad = a.reuso
        try:
            r = evolucao.reuso(h, int(n), ad)
        except ValueError as e:
            sys.exit(f"erro: {e}")
        print(evolucao.formatar_reuso(r, h, int(n), ad))
        return
    if a.comparar:
        print(f"{'Tradicional':<32} Evolução contínua")
        for x, y in evolucao.COMPARA:
            print(f"{x:<32} {y}")
        return
    if a.contrato:
        print("O contrato de apoio INCLUI:")
        for x in evolucao.CONTRATO_ENTRA:
            print(f"  + {x}")
        print("NÃO INCLUI (escreva no contrato):")
        for x in evolucao.CONTRATO_NAO_ENTRA:
            print(f"  - {x}")
        return
    for i, (n, d) in enumerate(evolucao.CICLO, 1):
        print(f"{i}. {n:<36} {d}")
    print("\nem paralelo, a trilha do consultor:")
    for n, d in evolucao.TRILHA_DO_CONSULTOR:
        print(f"   · {n:<30} {d}")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m kit", description=f"consultoria-evolucao {VERSAO}")
    ap.add_argument("--versao", action="version", version=VERSAO)
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("portoes", help="primeiro portão quebrado")
    s.add_argument("arquivo", nargs="?", help="JSON {atracao, conversao, entrega, retencao, pedido}")
    for p in portoes.PORTOES:
        s.add_argument(f"--{p}", help="sim ou não")
    s.add_argument("--pedido", choices=portoes.PORTOES, help="o portão em que o cliente pediu ajuda")
    s.add_argument("--lingua", choices=LINGUAS, default="pt")
    s.add_argument("--json", action="store_true")
    s.set_defaults(f=cmd_portoes)

    s = sub.add_parser("preco", help="piso do preço")
    s.add_argument("--renda", type=float, required=True, help="renda desejada no mês")
    s.add_argument("--custo", type=float, required=True, help="custo do negócio no mês")
    s.add_argument("--horas", type=float, required=True, help="horas que você ENTREGA no mês")
    s.add_argument("--horas-diagnostico", type=float, default=4.0)
    s.add_argument("--moeda", default="R$")
    s.add_argument("--json", action="store_true")
    s.set_defaults(f=cmd_preco)

    s = sub.add_parser("entrada", help="formulário e lacunas")
    s.add_argument("--respostas", help="JSON {vende, ferramentas, horas, clientes, medo, tentou, objetivo}")
    s.add_argument("--prompt", action="store_true", help="imprime o prompt para a IA achar as lacunas")
    s.add_argument("--lingua", choices=LINGUAS, default="pt")
    s.add_argument("--json", action="store_true")
    s.set_defaults(f=cmd_entrada)

    s = sub.add_parser("pacote", help="pacote pós-reunião")
    s.add_argument("--cliente", default="<cliente>")
    s.add_argument("--conferir", metavar="PACOTE.md")
    s.add_argument("--prompt", action="store_true")
    s.add_argument("--entrada", metavar="ARQ")
    s.add_argument("--transcricao", metavar="ARQ")
    s.add_argument("--json", action="store_true")
    s.set_defaults(f=cmd_pacote)

    s = sub.add_parser("oferta", help="oferta de 1 página")
    s.add_argument("arquivo")
    s.add_argument("--conferir", action="store_true")
    s.add_argument("--html", action="store_true")
    s.set_defaults(f=cmd_oferta)

    s = sub.add_parser("resposta", help="respostas prontas")
    s.add_argument("nome", nargs="?", help=", ".join(RESPOSTAS))
    s.add_argument("--lingua", choices=LINGUAS, default="pt")
    s.set_defaults(f=cmd_resposta)

    s = sub.add_parser("evolucao", help="modelo de evolução contínua")
    s.add_argument("--comparar", action="store_true")
    s.add_argument("--contrato", action="store_true")
    s.add_argument("--reuso", nargs=3, type=float, metavar=("HORAS_ESTUDO", "EMPRESAS", "HORAS_ADAPTACAO"))
    s.set_defaults(f=cmd_evolucao)

    s = sub.add_parser("equipe", help="ensinar a equipe, não vender software")
    s.add_argument("--lingua", choices=LINGUAS, default="pt")
    s.set_defaults(f=cmd_equipe)

    a = ap.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
