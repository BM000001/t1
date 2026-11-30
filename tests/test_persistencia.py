import json
import unittest
from unittest.mock import Mock
import funcoes as f
import main
import persistencia as p
from dados import POR_ID
from test_campanha import campanha


class PersistenciaTest(unittest.TestCase):
    def setUp(self):
        self.dados = {}
        self.storage = Mock()
        self.storage.getItem.side_effect = self.dados.get
        self.storage.setItem.side_effect = self.dados.__setitem__

    def partida(self):
        estado = f.nova_partida()
        estado["tela"] = "mapa"
        main.acionar(estado, ("regiao", "Norte"))
        main.acionar(estado, ("item", 0))
        return estado

    def test_missao_e_selecao(self):
        estado = self.partida()
        main.acionar(estado, ("som", None))
        self.assertTrue(p.salvar(estado, self.storage))
        recuperado = p.carregar(self.storage)
        self.assertEqual(recuperado, estado)
        self.assertIs(recuperado["missao"], POR_ID["N1"])

    def test_feedback_sem_pontuacao_duplicada(self):
        estado = self.partida()
        main.acionar(estado, ("confirmar", None))
        self.assertTrue(p.salvar(estado, self.storage))
        estado = p.carregar(self.storage)
        self.assertEqual(estado["tela"], "feedback")
        main.acionar(estado, ("confirmar", None))
        self.assertEqual(estado["pontos"], 20)
        main.acionar(estado, ("continuar", None))
        self.assertEqual(estado["missao"]["id"], "N2")

    def test_migrar_missao_antiga_sem_apagar_pontos(self):
        estado = self.partida()
        main.acionar(estado, ("confirmar", None))
        main.acionar(estado, ("continuar", None))
        p.salvar(estado, self.storage)
        pacote = json.loads(self.dados[p.CHAVE])
        pacote["versao"] = 1
        pacote["estado"]["orcamento"] = [10, 0, 0, 0]
        self.dados[p.CHAVE] = json.dumps(pacote)
        recuperado = p.carregar(self.storage)
        self.assertEqual(recuperado["pontos"], 20)
        self.assertEqual(recuperado["missao"]["id"], "N2")
        self.assertEqual(recuperado["selecionadas"], [])
        main.acionar(recuperado, ("item", 0))
        main.acionar(recuperado, ("confirmar", None))
        p.salvar(recuperado, self.storage)
        pacote = json.loads(self.dados[p.CHAVE])
        pacote["versao"] = 1
        pacote["estado"]["respostas"]["N2"]["resposta"] = [50, 20, 10, 20]
        self.dados[p.CHAVE] = json.dumps(pacote)
        recuperado = p.carregar(self.storage)
        self.assertEqual(recuperado["pontos"], 40)
        self.assertTrue(recuperado["respostas"]["N2"]["versao_anterior"])

    def test_resultado_recorde_e_nova_partida(self):
        estado = campanha("Sul", 17)
        estado["tela"] = "resultado"
        estado["recorde"] = 270
        estado["descricoes"] = True
        p.salvar(estado, self.storage)
        estado = p.carregar(self.storage)
        self.assertEqual(estado["resultado"], "Vitória")
        self.assertEqual(len(estado["respostas"]), 24)
        main.acionar(estado, ("nova", None))
        p.salvar(estado, self.storage)
        estado = p.carregar(self.storage)
        self.assertEqual(estado["recorde"], 270)
        self.assertEqual(estado["respostas"], {})
        self.assertTrue(estado["descricoes"])

    def test_dados_invalidos_e_storage_bloqueado(self):
        self.assertIsNone(p.carregar(self.storage))
        self.dados[p.CHAVE] = "{"
        self.assertIsNone(p.carregar(self.storage))
        self.dados[p.CHAVE] = json.dumps({"versao": 99})
        self.assertIsNone(p.carregar(self.storage))
        p.salvar(f.nova_partida(), self.storage)
        pacote = json.loads(self.dados[p.CHAVE])
        pacote["estado"]["pontos"] = 999
        self.dados[p.CHAVE] = json.dumps(pacote)
        self.assertIsNone(p.carregar(self.storage))
        self.storage.getItem.side_effect = RuntimeError("bloqueado")
        self.storage.setItem.side_effect = RuntimeError("bloqueado")
        self.assertIsNone(p.carregar(self.storage))
        self.assertFalse(p.salvar(f.nova_partida(), self.storage))
