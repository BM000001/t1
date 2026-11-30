import os
import unittest
from unittest.mock import patch

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
import pygame

import config as c
import funcoes as f
import final_cena
import main
import minigames
import telas
from dados import MISSOES, POR_ID
from test_campanha import erro


class InterfaceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pygame.init()
        pygame.display.set_mode(c.TAMANHO)
        telas.carregar_fontes()

    @classmethod
    def tearDownClass(cls):
        pygame.quit()

    def desenhar(self, estado):
        tela = pygame.display.get_surface()
        ui = {"botoes": [], "mouse": (-1, -1), "foco": None}
        telas.fundo(tela)
        if estado["tela"] == "missao":
            minigames.desenhar_missao(tela, ui, estado)
        elif estado["tela"] == "final":
            final_cena.desenhar(tela, ui, estado)
        else:
            telas.TELAS[estado["tela"]](tela, ui, estado)
        return ui

    def clicar(self, estado, esperada, toque=False):
        ui = self.desenhar(estado)
        janela = pygame.display.get_surface()
        area = main.area_logica(janela.get_size())
        for retangulo, acao in ui["botoes"]:
            if acao == esperada:
                x, y = retangulo.center
                if toque:
                    evento = pygame.event.Event(pygame.FINGERDOWN, x=x/960, y=y/640)
                else:
                    evento = pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=(x, y))
                encontrada = main.acao_do_evento(evento, janela, area, ui, estado)
                self.assertEqual(encontrada, esperada)
                main.acionar(estado, encontrada)
                return
        self.fail(f"{estado['tela']}: botão {esperada} indisponível")

    def test_campanha_completa_por_botoes(self):
        estado = f.nova_partida()
        self.clicar(estado, ("nova", None))
        self.clicar(estado, ("tela", "mapa"))
        fila = [m for m in MISSOES if m["id"] != c.ID_FINAL] + [POR_ID[c.ID_FINAL]]
        for missao in fila:
            with self.subTest(id=missao["id"]):
                if estado["tela"] == "mapa":
                    self.clicar(estado, ("regiao", missao["territorio"]), toque=True)
                self.assertEqual(estado["tela"], "missao")
                self.assertEqual(estado["missao"]["id"], missao["id"])
                resposta = erro(missao)
                if missao["tipo"] == "captcha":
                    self.clicar(estado, ("item", 0), toque=True)
                    self.clicar(estado, ("item", 0), toque=True)
                    self.assertEqual(estado["selecionadas"], [])
                else:
                    for indice in resposta:
                        self.clicar(estado, ("item", indice))
                with patch.object(main, "WEB", True):
                    self.clicar(estado, ("confirmar", None))
                self.assertEqual(estado["tela"], "feedback")
                self.clicar(estado, ("continuar", None))
                if missao["id"] != c.ID_FINAL:
                    esperada = f.proxima_missao(estado, missao["territorio"])
                    self.assertEqual(estado["tela"], "missao" if esperada else "mapa")
        self.assertEqual(estado["resultado"], "Derrota")
        self.assertEqual(len(estado["respostas"]), 24)
        self.assertEqual(estado["tela"], "final")
        self.clicar(estado, ("pular_final", None))
        self.clicar(estado, ("tela", "revisao"))
        self.clicar(estado, ("pagina", 1))
        self.assertEqual(estado["pagina"], 1)
        self.clicar(estado, ("tela", "resultado"))
        self.clicar(estado, ("nova", None))
        self.assertEqual(estado["respostas"], {})

    def test_quadros_finais_vitoria_e_derrota(self):
        for resultado, total in (("Vitória", 5), ("Derrota", 3)):
            estado = f.nova_partida()
            estado["resultado"] = resultado
            estado["tela"] = "final"
            self.assertEqual(len(final_cena.quadros(estado)), total)
            for indice in range(total):
                self.assertEqual(estado["pagina"], indice)
                self.clicar(estado, ("quadro_final", None))
            self.assertEqual(estado["tela"], "resultado")
            self.assertEqual(estado["pagina"], 0)

    def test_pausar_retomar_sem_voltar_ao_mapa(self):
        estado = f.nova_partida()
        self.clicar(estado, ("nova", None))
        self.clicar(estado, ("tela", "mapa"))
        self.clicar(estado, ("regiao", "Norte"))
        self.clicar(estado, ("item", 0))
        self.clicar(estado, ("tela", "menu"))
        self.clicar(estado, ("retomar", None))
        self.assertEqual(estado["missao"]["id"], "N1")
        self.assertEqual(estado["selecionadas"], [0])
        self.clicar(estado, ("confirmar", None))
        self.clicar(estado, ("continuar", None))
        self.assertEqual(estado["missao"]["id"], "N2")
        self.assertEqual(estado["tela"], "missao")

    def test_centro_oeste_primeiro_debate_so_no_final(self):
        estado = f.nova_partida()
        estado["tela"] = "mapa"
        main.acionar(estado, ("regiao", "Centro-Oeste"))
        for missao in f.missoes_da_regiao("Centro-Oeste")[:-1]:
            self.assertEqual(estado["missao"]["id"], missao["id"])
            estado["selecionadas"] = erro(missao)
            main.acionar(estado, ("confirmar", None))
            main.acionar(estado, ("continuar", None))
        self.assertEqual(estado["tela"], "mapa")
        self.assertIsNone(f.proxima_missao(estado, "Centro-Oeste"))
        for regiao in c.REGIOES:
            if regiao == "Centro-Oeste":
                continue
            for missao in f.missoes_da_regiao(regiao):
                f.registrar_resposta(estado, missao, erro(missao))
        self.assertEqual(f.proxima_missao(estado, "Centro-Oeste")["id"], c.ID_FINAL)
        self.clicar(estado, ("regiao", "Centro-Oeste"))
        self.assertEqual(estado["missao"]["id"], c.ID_FINAL)

    def test_textos_cabem_nos_paineis(self):
        for missao in MISSOES:
            areas = [(missao["contexto"], 856, 85, ("corpo", "menor", "compacto")),
                     (missao["feedback"], 815, 109, ("corpo", "menor", "compacto"))]
            if missao["validacao"] == "unica" and missao["tipo"] != "imagens":
                largura = 606 if missao["tipo"] in ("debate", "social") else 868
                for indice, opcao in enumerate(missao["opcoes"]):
                    areas.append(("> " + "ABCD"[indice] + ". " + opcao, largura, 45,
                                  ("botao", "botao_menor", "botao_compacto")))
            if missao["tipo"] == "chat":
                for campo in ("fonte_chat", "fala_eco"):
                    areas.append((missao[campo], 410, 42, ("corpo", "menor", "compacto")))
            for frase, largura, altura, estilos in areas:
                with self.subTest(missao=missao["id"], frase=frase):
                    fonte, linhas = telas.ajustar_texto(frase, largura, altura, estilos)
                    self.assertLessEqual(len(linhas) * fonte.get_linesize(), altura)
                    self.assertTrue(all(fonte.size(linha)[0] <= largura for linha in linhas))

    def test_gabarito_explicito_em_todas_as_missoes(self):
        for missao in MISSOES:
            correta = telas.resposta_correta(missao)
            self.assertTrue(correta)
            if missao["validacao"] == "unica":
                indice = missao["correta"]
                self.assertEqual(correta, "ABCD"[indice] + ". " + missao["opcoes"][indice])
            else:
                for indice in missao["correta"]:
                    self.assertIn(str(indice + 1) + ".", correta)
            fonte, linhas = telas.ajustar_texto(correta, 826, 61, ("corpo", "menor", "compacto"))
            self.assertLessEqual(len(linhas) * fonte.get_linesize(), 61)

    def test_trilha_repeticao_volume_e_mudo(self):
        estado = f.nova_partida()
        minigames.atualizar_musica(estado)
        self.assertTrue(pygame.mixer.music.get_busy())
        self.assertAlmostEqual(pygame.mixer.music.get_volume(), 0.18, delta=0.02)
        estado["tela"] = "missao"
        estado["missao"] = POR_ID["ND4"]
        minigames.atualizar_musica(estado)
        self.assertAlmostEqual(pygame.mixer.music.get_volume(), 0.035, delta=0.02)
        estado["mudo"] = True
        minigames.atualizar_musica(estado)
        self.assertFalse(pygame.mixer.music.get_busy())

    def test_reacoes_depois_da_confirmacao(self):
        import reacoes
        estado = f.nova_partida()
        estado["tela"] = "mapa"
        main.acionar(estado, ("regiao", "Norte"))
        with patch.object(minigames, "tocar_reacao") as efeito:
            main.acionar(estado, ("item", 1))
            efeito.assert_not_called()
            main.acionar(estado, ("confirmar", None))
            efeito.assert_called_once_with("meme_erro_1", "erro")
            main.acionar(estado, ("confirmar", None))
            self.assertEqual(efeito.call_count, 1)
        self.assertEqual(reacoes.da_missao(estado, False), reacoes.ERROS[0])
        estado["respostas"]["exemplo"] = {"acertou": False}
        self.assertEqual(reacoes.da_missao(estado, False), reacoes.ERROS[1])

    def test_efeitos_sonoros_e_mudo(self):
        for nome in ("acerto", "erro", "clique"):
            minigames.tocar_efeito(nome)
            self.assertIn(nome + ".wav", minigames.AUDIOS)
        estado = f.nova_partida()
        estado["mudo"] = True
        estado["tela"] = "mapa"
        main.acionar(estado, ("regiao", "Norte"))
        with patch.object(minigames, "tocar_efeito") as efeito:
            main.acionar(estado, ("item", 1))
            main.acionar(estado, ("confirmar", None))
            efeito.assert_not_called()

    def test_audios_abrem_e_interrompem(self):
        for id in ("ND4", "SE2"):
            for indice in range(2):
                minigames.tocar_audio(POR_ID[id], indice)
                self.assertEqual(minigames.ATIVO, indice)
                self.assertFalse(minigames.FALHA_AUDIO)
                minigames.parar_audio()
                self.assertIsNone(minigames.ATIVO)

    def test_area_redimensionada(self):
        area = main.area_logica((1200, 600))
        self.assertEqual(area.size, (900, 600))
        self.assertEqual(main.posicao_logica(area.center, area), (480, 320))
        self.assertEqual(main.posicao_logica((5, 5), area), (-1, -1))

    def test_teclado_e_mute(self):
        estado = f.nova_partida()
        ui = self.desenhar(estado)
        janela = pygame.display.get_surface()
        area = main.area_logica(janela.get_size())
        tab = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_TAB, mod=0)
        espaco = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE)
        main.acao_do_evento(tab, janela, area, ui, estado)
        acao = main.acao_do_evento(espaco, janela, area, ui, estado)
        main.acionar(estado, acao)
        self.assertTrue(estado["mudo"])
        self.clicar(estado, ("tela", "ajuda"))
        esc = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
        acao = main.acao_do_evento(esc, janela, area, self.desenhar(estado), estado)
        main.acionar(estado, acao)
        self.assertEqual(estado["tela"], "menu")
