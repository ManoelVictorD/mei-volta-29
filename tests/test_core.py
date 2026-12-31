import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'src'))
import unittest

from mei_volta import avaliar


class TestMeiVolta(unittest.TestCase):
    def test_dentro_do_limite(self):
        r = avaliar({"receita_2026": 80000})
        self.assertTrue(r["elegivel"])
        self.assertIn("81 mil", r["leitura"])

    def test_tolerancia(self):
        self.assertIn("tolerância", avaliar({"receita_2026": 97200})["faixa"])

    def test_porta_de_volta_no_limite(self):
        r = avaliar({"receita_2026": 110000})
        self.assertTrue(r["elegivel"])
        self.assertEqual(r["prazo_pedido"], "2027-01-29")

    def test_acima_do_limite(self):
        self.assertFalse(avaliar({"receita_2026": 110000.01})["elegivel"])

    def test_proporcional(self):
        r = avaliar({"receita_2026": 50000, "meses_atividade": 6})
        self.assertEqual(r["limite_proporcional_meses"], 55000.0)

    def test_entrada_invalida(self):
        self.assertFalse(avaliar({"receita_2026": "x"})["ok"])
        self.assertFalse(avaliar({"receita_2026": -1})["ok"])
        self.assertFalse(avaliar({"receita_2026": 1, "meses_atividade": 13})["ok"])

    def test_pendencias_entram_no_checklist(self):
        r = avaliar({"receita_2026": 100000, "pendencias": True})
        self.assertTrue(any("pendências" in c for c in r["checklist"]))
        self.assertEqual(r["vencimento_das"], "2027-01-20")
