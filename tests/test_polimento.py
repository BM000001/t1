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

    def test_limites_de_orcamento(self):
        missao = POR_ID["N2"]
        self.assertTrue(f.validar_orcamento([50, 20, 10, 20],
                         missao["requisitos"], missao["limites"]))
        self.assertFalse(f.validar_orcamento([20, 40, 20, 20],
                          missao["requisitos"], missao["limites"]))
        estado = f.nova_partida()
        f.escolher_regiao(estado, "Norte")
        registro = f.registrar_resposta(estado, missao, [20, 40, 20, 20])
        self.assertEqual(registro["delta"], -10)

    def test_exemplo_viavel_por_missao(self):
        exemplos = {"N2": [50, 20, 10, 20], "ND2": [30, 40, 10, 20],
                    "CO1": [20, 20, 20, 40]}
        for id, valores in exemplos.items():
            missao = POR_ID[id]
            self.assertTrue(f.validar_orcamento(valores, missao["requisitos"], missao["limites"]))

    def test_confirmacao_requer_orcamento_completo(self):
        estado = f.nova_partida()
        estado["missao"] = POR_ID["N2"]
        self.assertFalse(m.pode_confirmar(estado))
        estado["orcamento"] = [50, 20, 10, 20]
        self.assertTrue(m.pode_confirmar(estado))
