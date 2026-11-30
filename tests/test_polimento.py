"""Regressões do polimento, sem alterar a pontuação nem a campanha."""
import unittest

import funcoes as f
import main
import minigames as m
from dados import MISSOES, POR_ID


class PolimentoTest(unittest.TestCase):
    def test_descricoes_opcionais_e_nova_partida(self):
        estado = f.nova_partida()
        self.assertFalse(estado["descricoes"])
        main.acionar(estado, ("descricoes", None))
        self.assertTrue(estado["descricoes"])
        main.acionar(estado, ("nova", None))
        self.assertTrue(estado["descricoes"])

    def test_comparacoes_sem_identificador_no_rotulo(self):
        for missao in MISSOES:
            if missao["tipo"] == "imagens":
                self.assertEqual(missao["opcoes"], ["Quadro A", "Quadro B"])
                self.assertNotIn("AM-R0", missao["contexto"])

    def test_sem_missoes_de_orcamento(self):
        for missao in MISSOES:
            self.assertIn(missao["validacao"], ("unica", "multipla"))
            self.assertNotEqual(missao["tipo"], "recursos")

    def test_novas_missoes_exigem_escolha(self):
        for id in ("N2", "ND2"):
            estado = f.nova_partida()
            estado["missao"] = POR_ID[id]
            self.assertFalse(m.pode_confirmar(estado))
            estado["selecionadas"] = [0]
            self.assertTrue(m.pode_confirmar(estado))
            self.assertEqual(len(POR_ID[id]["opcoes"]), 4)
