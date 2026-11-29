from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import config as c
import funcoes as f
from dados import MISSOES, POR_ID


def gabarito(missao):
    if missao["validacao"] == "numerica":
        valores = missao["requisitos"].copy()
        valores[0] += c.ORCAMENTO - sum(valores)
        return valores
    if missao["validacao"] == "multipla":
        return missao["correta"].copy()
    return [missao["correta"]]


def erro(missao):
    if missao["validacao"] == "numerica":
        return [100, 0, 0, 0]
    if missao["validacao"] == "multipla":
        return []
    return [(missao["correta"] + 1) % len(missao["opcoes"])]


def campanha(inicial, quantidade_acertos):
    estado = f.nova_partida()
    f.escolher_regiao(estado, inicial)
    locais = f.missoes_da_regiao(inicial)
    fila = locais + [m for m in MISSOES if m["territorio"] != inicial]
    fila = [m for m in fila if m["id"] != c.ID_FINAL] + [POR_ID[c.ID_FINAL]]
    for i, missao in enumerate(fila):
        resposta = gabarito(missao) if i < quantidade_acertos else erro(missao)
        registro = f.registrar_resposta(estado, missao, resposta)
        assert registro is not None, missao["id"]
        if i < len(fila) - 1:
            assert estado["resultado"] is None
        if i < len(fila) - 2:
            assert not f.disponivel(estado, POR_ID[c.ID_FINAL])
        elif i == len(fila) - 2:
            assert f.disponivel(estado, POR_ID[c.ID_FINAL])
    return estado


class BancoTest(unittest.TestCase):
    def test_contagens(self):
        self.assertEqual(len(MISSOES), 24)
        self.assertEqual(len(POR_ID), 24)
        self.assertEqual(Counter(m["tipo"] for m in MISSOES), {
            "captcha": 2, "imagens": 3, "social": 4, "noticias": 3,
            "debate": 4, "chat": 3, "audio": 2, "recursos": 3,
        })
        self.assertEqual(Counter(m["territorio"] for m in MISSOES), {
            "Norte": 4, "Nordeste": 4, "Sul": 5, "Sudeste": 5, "Centro-Oeste": 6,
        })
        self.assertEqual(Counter(m["dificuldade"] for m in MISSOES),
                         {"Fácil": 7, "Intermediária": 8, "Difícil": 9})

    def test_enunciados_titulos_e_feedbacks_unicos(self):
        for campo in ("contexto", "titulo", "feedback"):
            valores = [m[campo].strip().casefold() for m in MISSOES]
            self.assertEqual(len(set(valores)), 24)
            self.assertNotIn("", valores)

    def test_gabaritos_e_distribuicao(self):
        letras = Counter()
        imagens = []
        for missao in MISSOES:
            with self.subTest(id=missao["id"]):
                if missao["validacao"] == "unica":
                    n = len(missao["opcoes"])
                    correta = missao["correta"]
                    self.assertIn(correta, range(n))
                    if missao["tipo"] == "imagens":
                        self.assertEqual(n, 2)
                        imagens.append(correta)
                    else:
                        self.assertEqual(n, 4)
                        letras[correta] += 1
                    if missao["tipo"] == "social":
                        self.assertEqual(len(missao["reacoes"]), n)
                elif missao["validacao"] == "multipla":
                    correta = missao["correta"]
                    self.assertTrue(correta)
                    self.assertEqual(len(set(correta)), len(correta))
                    for indice in correta:
                        self.assertIn(indice, range(len(missao["elementos"])))
                else:
                    self.assertEqual(len(missao["requisitos"]), len(c.CATEGORIAS))
                    self.assertTrue(all(valor >= 0 for valor in missao["requisitos"]))
                    self.assertTrue(f.validar_orcamento(gabarito(missao), missao["requisitos"]))
        self.assertEqual(sorted(letras.values()), [3, 3, 3, 4])
        self.assertEqual(imagens, [0, 1, 0])

    def test_arquivos_referenciados(self):
        imagens = ["jogador.png", "apresentador.png", "assessora.png", "gabinete.png"]
        audios = []
        for missao in MISSOES:
            imagens.extend(missao.get("imagens", []))
            audios.extend(missao.get("audios", []))
            if missao["tipo"] == "captcha":
                imagens.extend(item + ".png" for item in missao["elementos"])
        for pasta, arquivos in (("imagens", imagens), ("audios", audios)):
            for arquivo in arquivos:
                self.assertTrue((c.ASSETS / pasta / arquivo).is_file(), arquivo)


class RegrasTest(unittest.TestCase):
    def test_escolha_unica(self):
        self.assertTrue(f.validar_unica([2], 2))
        self.assertFalse(f.validar_unica([1], 2))
        self.assertFalse(f.validar_unica([], 2))

    def test_multipla_ordem_sem_mutacao(self):
        correta = [2, 0]
        self.assertTrue(f.validar_multipla([0, 2], correta))
        self.assertFalse(f.validar_multipla([0], correta))
        self.assertFalse(f.validar_multipla([0, 2, 2], correta))
        self.assertEqual(correta, [2, 0])

    def test_orcamento(self):
        minimos = [20, 20, 10, 20]
        self.assertTrue(f.validar_orcamento([50, 20, 10, 20], minimos))
        self.assertTrue(f.validar_orcamento([20, 20, 40, 20], minimos))
        self.assertFalse(f.validar_orcamento([40, 20, 10, 20], minimos))
        self.assertFalse(f.validar_orcamento([60, 10, 10, 20], minimos))
        self.assertFalse(f.validar_orcamento([45, 25, 10, 20], minimos))
        self.assertFalse(f.validar_orcamento([120, -50, 10, 20], minimos))
        valores = [90, 0, 0, 0]
        f.ajustar_orcamento(valores, 1, -10)
        f.ajustar_orcamento(valores, 3, 10)
        f.ajustar_orcamento(valores, 2, 10)
        self.assertEqual(valores, [90, 0, 0, 10])

    def test_pontuacao_e_confirmacao_duplicada(self):
        estado = f.nova_partida()
        f.escolher_regiao(estado, "Norte")
        resposta = [0]
        registro = f.registrar_resposta(estado, POR_ID["N1"], resposta)
        resposta.clear()
        self.assertEqual(registro["resposta"], [0])
        self.assertEqual(estado["pontos"], 20)
        self.assertIsNone(f.registrar_resposta(estado, POR_ID["N1"], [0]))
        self.assertEqual(estado["pontos"], 20)
        f.registrar_resposta(estado, POR_ID["N2"], erro(POR_ID["N2"]))
        self.assertEqual(estado["pontos"], 10)

    def test_liberacao_por_desempenho(self):
        estado = f.nova_partida()
        f.escolher_regiao(estado, "Norte")
        self.assertFalse(f.escolher_regiao(estado, "Nordeste"))
        f.registrar_resposta(estado, POR_ID["N1"], [0])
        self.assertEqual(estado["liberadas"], ["Norte"])
        f.registrar_resposta(estado, POR_ID["N2"], gabarito(POR_ID["N2"]))
        self.assertEqual(estado["liberadas"], c.REGIOES)

    def test_campanha_inteira_com_erros_em_qualquer_regiao_inicial(self):
        for inicial in c.REGIOES:
            with self.subTest(inicial=inicial):
                estado = campanha(inicial, 0)
                self.assertEqual(len(estado["respostas"]), 24)
                self.assertEqual(len(estado["liberadas"]), 5)
                self.assertEqual(estado["pontos"], -240)
                self.assertEqual(f.apoio(estado), 0)

    def test_debate_final_e_resultado_nunca_antecipado(self):
        estado = f.nova_partida()
        f.escolher_regiao(estado, "Centro-Oeste")
        self.assertIsNone(f.registrar_resposta(estado, POR_ID[c.ID_FINAL], [0]))
        fim = campanha("Centro-Oeste", 24)
        self.assertEqual(fim["pontos"], 480)
        self.assertEqual(f.apoio(fim), 100)

    def test_vitoria_com_17_acertos(self):
        estado = campanha("Sul", 17)
        self.assertEqual((estado["pontos"], estado["resultado"]), (270, "Vitória"))

    def test_derrota_com_16_acertos(self):
        estado = campanha("Sudeste", 16)
        self.assertEqual((estado["pontos"], estado["resultado"]), (240, "Derrota"))

    def test_nova_partida_sem_respostas_anteriores(self):
        anterior = campanha("Norte", 24)
        atual = f.nova_partida(480, True)
        self.assertEqual(atual["respostas"], {})
        self.assertEqual(atual["pontos"], 0)
        self.assertIsNone(atual["inicial"])
        self.assertIsNone(atual["resultado"])
        self.assertEqual(atual["recorde"], 480)
        self.assertTrue(atual["mudo"])
        self.assertEqual(len(anterior["respostas"]), 24)


class ArquivoTest(unittest.TestCase):
    def test_recorde_e_historico(self):
        with TemporaryDirectory() as temporario:
            pasta = Path(temporario) / "data"
            estado = campanha("Sul", 17)
            self.assertTrue(f.salvar_resultado(estado, pasta))
            self.assertEqual(f.ler_recorde(pasta), 270)
            historico = (pasta / "historico.txt").read_text(encoding="utf-8")
            self.assertIn("Vitória | 270 pontos", historico)
            self.assertIn("CO6", historico)

    def test_arquivo_inexistente_ou_invalido(self):
        with TemporaryDirectory() as temporario:
            pasta = Path(temporario)
            self.assertEqual(f.ler_recorde(pasta), 0)
            arquivo = pasta / "recorde.txt"
            for invalido in ("texto", "-12", "800"):
                arquivo.write_text(invalido, encoding="utf-8")
                self.assertEqual(f.ler_recorde(pasta), 0)
            estado = campanha("Norte", 24)
            self.assertFalse(f.salvar_resultado(estado, arquivo))
            self.assertEqual(estado["recorde"], 480)


if __name__ == "__main__":
    unittest.main()
