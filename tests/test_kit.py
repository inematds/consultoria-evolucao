import json
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from kit import entrada, equipe, evolucao, oferta, pacote, portoes, preco  # noqa: E402
from kit.respostas import RESPOSTAS  # noqa: E402


def cli(*a):
    return subprocess.run([sys.executable, "-m", "kit", *a], cwd=RAIZ, capture_output=True, text=True)


class Portoes(unittest.TestCase):
    def test_primeiro_quebrado_vence_o_pedido(self):
        r = portoes.diagnosticar({"atracao": "não", "conversao": "sim", "entrega": "não", "retencao": "não"}, pedido="entrega")
        self.assertEqual(r["quebrado"], "atracao")
        self.assertEqual(r["conflito_com_pedido"], "entrega")
        self.assertEqual(r["depois"], ["conversao", "entrega", "retencao"])

    def test_tudo_aberto(self):
        r = portoes.diagnosticar({p: "sim" for p in portoes.PORTOES})
        self.assertIsNone(r["quebrado"])
        self.assertIn("crescer", portoes.formatar(r))

    def test_desconhecido_antes_do_quebrado(self):
        r = portoes.diagnosticar({"conversao": "não"})
        self.assertEqual(r["quebrado"], "conversao")
        self.assertEqual(r["desconhecidos"], ["atracao"])

    def test_resposta_invalida(self):
        with self.assertRaises(ValueError):
            portoes.diagnosticar({"atracao": "talvez"})

    def test_tres_linguas(self):
        r = portoes.diagnosticar({"atracao": "no"})
        for L in ("pt", "en", "es"):
            t = portoes.formatar(r, L)
            self.assertIn(portoes.TEXTO["atracao"]["nome"][L], t)
            self.assertIn(portoes.FILTROS[L][1], t)

    def test_cli_exemplo(self):
        p = cli("portoes", "exemplos/clinica/portoes.json")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("PRIMEIRO QUEBRADO", p.stdout)
        self.assertIn("Comece por: Atração", p.stdout)


class Preco(unittest.TestCase):
    def test_conta(self):
        r = preco.calcular(preco.Entrada(8000, 1500, 80, 4))
        self.assertEqual(r["piso_hora"], 118.75)
        self.assertEqual(r["piso_diagnostico"], 475.0)
        self.assertEqual(r["diagnosticos_por_mes_no_maximo"], 20)

    def test_horas_zero(self):
        with self.assertRaises(ValueError):
            preco.calcular(preco.Entrada(1, 1, 0))
        with self.assertRaises(ValueError):
            preco.calcular(preco.Entrada(1, -1, 10))

    def test_formato_brasileiro(self):
        self.assertEqual(preco.dinheiro(1234.5), "R$ 1.234,50")

    def test_exemplo_da_oferta_bate_com_o_piso(self):
        o = json.loads((RAIZ / "exemplos/clinica/oferta.json").read_text())
        r = preco.calcular(preco.Entrada(8000, 1500, 80, 4))
        self.assertEqual(float(o["preco"]), r["piso_diagnostico"])


class Entrada(unittest.TestCase):
    def test_lacunas_do_exemplo(self):
        resp = json.loads((RAIZ / "exemplos/clinica/entrada.json").read_text())
        r = entrada.lacunas(resp)
        faltam = {f["id"]: f["motivo"] for f in r["falta"]}
        self.assertEqual(faltam.get("clientes"), "curta demais")
        self.assertEqual(faltam.get("tentou"), "vazia")
        self.assertNotIn("horas", faltam)

    def test_horas_sem_numero(self):
        r = entrada.lacunas({"horas": "confirmar consultas e fechar caixa todo dia"})
        self.assertIn(("horas", "sem número"), [(f["id"], f["motivo"]) for f in r["falta"]])

    def test_formulario_tem_consentimento(self):
        for L in ("pt", "en", "es"):
            self.assertIn("IA", entrada.formulario(L).replace("AI", "IA"))
            self.assertEqual(len([x for x in entrada.formulario(L).splitlines() if x[:2].rstrip(".").isdigit()]), 7)

    def test_prompt_nao_inventa(self):
        self.assertIn("Não invente números", entrada.prompt({}))


class Pacote(unittest.TestCase):
    def test_exemplo_nota_maxima(self):
        r = pacote.conferir((RAIZ / "exemplos/clinica/pacote.md").read_text())
        self.assertEqual(r["nota"], r["de"], r["falta"])
        self.assertEqual(r["alertas"], [])

    def test_modelo_vazio_alerta(self):
        r = pacote.conferir(pacote.modelo("X"))
        self.assertIn("ainda tem marcador <...> do modelo", r["alertas"])

    def test_pacote_fraco(self):
        r = pacote.conferir("# Resumo\nfoi bom\n")
        self.assertEqual(r["nota"], 1)

    def test_quatro_oportunidades_alerta(self):
        t = (RAIZ / "exemplos/clinica/pacote.md").read_text().replace("## O que já funciona", "4. extra\n\n## O que já funciona")
        self.assertTrue(any("4 itens" in a for a in pacote.conferir(t)["alertas"]))

    def test_cli_conferir_codigo_saida(self):
        self.assertEqual(cli("pacote", "--conferir", "exemplos/clinica/pacote.md").returncode, 0)


class Oferta(unittest.TestCase):
    def test_exemplo_ok(self):
        o = json.loads((RAIZ / "exemplos/clinica/oferta.json").read_text())
        self.assertTrue(oferta.conferir(o)["ok"])
        self.assertIn("Para quem não é", oferta.markdown(o))
        self.assertIn("<a class=\"btn\"", oferta.pagina_html(o))

    def test_sob_consulta_reprova(self):
        o = json.loads((RAIZ / "exemplos/clinica/oferta.json").read_text())
        o["preco"] = "sob consulta"
        self.assertFalse(oferta.conferir(o)["ok"])

    def test_html_escapa(self):
        o = json.loads((RAIZ / "exemplos/clinica/oferta.json").read_text())
        o["titulo"] = "<script>x</script>"
        self.assertNotIn("<script>x", oferta.pagina_html(o))


class Respostas(unittest.TestCase):
    def test_tres_linguas(self):
        for k, r in RESPOSTAS.items():
            for L in ("pt", "en", "es"):
                self.assertTrue(r["frase"][L] and r["quando"][L], (k, L))

    def test_cli(self):
        p = cli("resposta", "constroi", "--lingua", "es")
        self.assertIn("depender de mí", p.stdout)


class Evolucao(unittest.TestCase):
    def test_reuso_exemplo(self):
        r = evolucao.reuso(40, 20, 4)
        self.assertEqual(r["horas_total"], 120)
        self.assertEqual(r["horas_por_empresa"], 6)
        self.assertEqual(r["horas_se_fosse_sozinha"], 44)
        self.assertAlmostEqual(r["fator"], 7.3)

    def test_reuso_invalido(self):
        with self.assertRaises(ValueError):
            evolucao.reuso(40, 0, 4)

    def test_ciclo_e_contrato(self):
        self.assertEqual(len(evolucao.CICLO), 9)
        self.assertEqual(len(evolucao.COMPARA), 8)
        self.assertTrue(any("plantão" in x for x in evolucao.CONTRATO_NAO_ENTRA))

    def test_cli_reuso(self):
        p = cli("evolucao", "--reuso", "40", "20", "4")
        self.assertIn("7,3×", p.stdout)


class Equipe(unittest.TestCase):
    def test_tres_linguas_mesmo_tamanho(self):
        for d in (equipe.POR_QUE, equipe.COMPARA, equipe.TRILHA):
            self.assertEqual({len(d[L]) for L in ("pt", "en", "es")}, {len(d["pt"])})
        self.assertEqual(len(equipe.TRILHA["pt"]), 4)

    def test_trilha_fala_de_terminal_e_agente(self):
        t = equipe.formatar("pt")
        self.assertIn("Claude Code ou Codex", t)
        self.assertIn("engenharia reversa", t)

    def test_cli(self):
        p = cli("equipe", "--lingua", "en")
        self.assertEqual(p.returncode, 0)
        self.assertIn("THE TEAM TRACK", p.stdout)

    def test_resposta_vende_software(self):
        p = cli("resposta", "vende_software")
        self.assertIn("ninguém copia", p.stdout)


class SemFonte(unittest.TestCase):
    def test_sem_marcas_nem_numeros_da_referencia(self):
        proib = ["money leak", "wright", "stack to scale", "3.000", "3,000", "350 mulheres", "stripe", "cal.com",
                 "youtube.com/watch", "qyFhekdCHfQ"]
        for f in RAIZ.rglob("*"):
            if f.is_file() and f.suffix in (".py", ".md", ".json", ".html") and "tests" not in f.parts and ".git" not in f.parts:
                t = f.read_text(encoding="utf-8", errors="ignore").lower()
                for p in proib:
                    self.assertNotIn(p.lower(), t, f"{p} em {f}")


if __name__ == "__main__":
    unittest.main()
