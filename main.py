"""Entrada desktop e Pygbag. O navegador recebe controle a cada quadro."""
import asyncio
import sys

import pygame

import config as c
import funcoes as f
import final_cena
import minigames as m
import persistencia
import reacoes
import telas

WEB = sys.platform == "emscripten"
VOLTAR = {
    "ajuda": "menu", "creditos": "menu", "prologo": "menu", "mapa": "menu",
    "regiao": "mapa", "missao": "menu", "resultado": "menu", "revisao": "resultado",
}


def abrir_proxima_missao(estado):
    missao = f.proxima_missao(estado, estado["territorio"])
    estado["missao"] = missao
    estado["selecionadas"] = []
    estado["tela"] = "missao" if missao is not None else "mapa"


def acionar(estado, acao):
    tipo, valor = acao
    if tipo == "nova":
        m.parar_audio()
        recorde, mudo = estado["recorde"], estado["mudo"]
        descricoes = estado["descricoes"]
        estado.clear()
        estado.update(f.nova_partida(recorde, mudo))
        estado["descricoes"] = descricoes
        estado["tela"] = "prologo"
    elif tipo == "tela":
        m.parar_audio()
        estado["tela"] = valor
        estado["pagina"] = 0
    elif tipo == "regiao" and estado["tela"] == "mapa":
        if f.escolher_regiao(estado, valor):
            abrir_proxima_missao(estado)
    elif tipo == "retomar":
        if estado["missao"] is not None:
            id = estado["missao"]["id"]
            estado["tela"] = "feedback" if id in estado["respostas"] else "missao"
        elif estado["resultado"]:
            estado["tela"] = "resultado"
        else:
            estado["tela"] = "mapa"
    elif tipo == "item":
        selecao = estado["selecionadas"]
        if estado["missao"]["validacao"] == "unica":
            estado["selecionadas"] = [valor]
        elif valor in selecao:
            selecao.remove(valor)
        else:
            selecao.append(valor)
        if not estado["mudo"] and not m.audio_tocando():
            m.tocar_efeito("clique")
    elif tipo == "confirmar" and estado["tela"] == "missao" and m.pode_confirmar(estado):
        resposta = estado["selecionadas"]
        registro = f.registrar_resposta(estado, estado["missao"], resposta)
        if registro is not None:
            m.parar_audio()
            estado["tela"] = "feedback"
            if not estado["mudo"]:
                nome, frase = reacoes.da_missao(estado, registro["acertou"])
                if registro["acertou"]:
                    m.tocar_reacao(nome, "acerto")
                else:
                    m.tocar_reacao(nome, "erro")
            if estado["resultado"]:
                if WEB:
                    estado["recorde"] = max(estado["recorde"], estado["pontos"])
                else:
                    f.salvar_resultado(estado)
    elif tipo == "continuar" and estado["tela"] == "feedback":
        m.parar_audio()
        if estado["resultado"]:
            estado["tela"] = "final"
            estado["pagina"] = 0
            estado["missao"] = None
            if not estado["mudo"]:
                nome, frase = reacoes.da_eleicao(estado)
                alternativa = "acerto" if estado["resultado"] == "Vitória" else "erro"
                m.tocar_reacao(nome, alternativa)
        else:
            abrir_proxima_missao(estado)
    elif tipo == "quadro_final" and estado["tela"] == "final":
        if estado["pagina"] + 1 < len(final_cena.quadros(estado)):
            estado["pagina"] += 1
        else:
            estado["tela"] = "resultado"
            estado["pagina"] = 0
    elif tipo == "pular_final" and estado["tela"] == "final":
        estado["tela"] = "resultado"
        estado["pagina"] = 0
    elif tipo == "pagina":
        estado["pagina"] += valor
    elif tipo == "descricoes":
        estado["descricoes"] = not estado["descricoes"]
    elif tipo == "som":
        estado["mudo"] = not estado["mudo"]
        if estado["mudo"]:
            m.parar_audio()
        else:
            m.tocar_efeito("clique")
    elif tipo == "audio" and not estado["mudo"]:
        m.tocar_audio(estado["missao"], valor)
    elif tipo == "parar":
        m.parar_audio()


def area_logica(tamanho):
    largura, altura = tamanho
    escala = min(largura / c.TAMANHO[0], altura / c.TAMANHO[1])
    w = max(1, int(c.TAMANHO[0] * escala))
    h = max(1, int(c.TAMANHO[1] * escala))
    return pygame.Rect((largura - w) // 2, (altura - h) // 2, w, h)


def posicao_logica(posicao, area):
    x, y = posicao
    if not area.collidepoint(x, y):
        return (-1, -1)
    return ((x - area.x) * c.TAMANHO[0] // area.w,
            (y - area.y) * c.TAMANHO[1] // area.h)


def acao_do_evento(evento, janela, area, ui, estado):
    if evento.type == pygame.KEYDOWN:
        if evento.key == pygame.K_ESCAPE:
            if estado["tela"] == "final":
                return ("pular_final", None)
            if estado["tela"] in VOLTAR:
                return ("tela", VOLTAR[estado["tela"]])
        elif evento.key == pygame.K_TAB and ui["botoes"]:
            passo = -1 if evento.mod & pygame.KMOD_SHIFT else 1
            if ui["foco"] is None:
                ui["foco"] = 0 if passo == 1 else len(ui["botoes"]) - 1
            else:
                ui["foco"] = (ui["foco"] + passo) % len(ui["botoes"])
        elif evento.key == pygame.K_SPACE and ui["foco"] is not None:
            return ui["botoes"][ui["foco"]][1]
        elif evento.key == pygame.K_RETURN:
            for retangulo, acao in ui["botoes"]:
                if acao[0] in ("confirmar", "continuar", "quadro_final"):
                    return acao
    elif evento.type in (pygame.MOUSEBUTTONDOWN, pygame.FINGERDOWN):
        if evento.type == pygame.FINGERDOWN:
            posicao = (int(evento.x * janela.get_width()), int(evento.y * janela.get_height()))
        elif evento.button == 1 and not getattr(evento, "touch", False):
            posicao = evento.pos
        else:
            return None
        ponto = posicao_logica(posicao, area)
        for retangulo, acao in ui["botoes"]:
            if retangulo.collidepoint(ponto):
                return acao
    return None


async def main():
    pygame.init()
    janela = pygame.display.set_mode(c.TAMANHO, 0 if WEB else pygame.RESIZABLE)
    pygame.display.set_caption(c.TITULO)
    tela = pygame.Surface(c.TAMANHO)
    telas.carregar_fontes()
    estado = f.nova_partida(0 if WEB else f.ler_recorde())
    armazenamento = None
    if WEB:
        try:
            import platform
            armazenamento = platform.window.localStorage
        except Exception:
            pass
        recuperado = persistencia.carregar(armazenamento)
        if recuperado is not None:
            estado = recuperado
        estado["salvamento_local"] = persistencia.salvar(estado, armazenamento)
    m.atualizar_musica(estado)
    ui = {"mouse": (-1, -1), "foco": None, "botoes": []}
    relogio = pygame.time.Clock()

    rodando = True
    inicio_quadro = pygame.time.get_ticks()
    while rodando:
        area = area_logica(janela.get_size())
        ui["mouse"] = posicao_logica(pygame.mouse.get_pos(), area)
        ui["botoes"] = []
        telas.fundo(tela)
        if estado["tela"] == "missao":
            m.desenhar_missao(tela, ui, estado)
        elif estado["tela"] == "final":
            final_cena.desenhar(tela, ui, estado)
        else:
            telas.TELAS[estado["tela"]](tela, ui, estado)
        if ui["foco"] is not None and ui["foco"] >= len(ui["botoes"]):
            ui["foco"] = None

        if janela.get_size() == c.TAMANHO:
            janela.blit(tela, (0, 0))
        else:
            janela.fill("#0A1D1A")
            janela.blit(pygame.transform.scale(tela, area.size), area)
        pygame.display.flip()

        mudou = False
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif not mudou:
                acao = acao_do_evento(evento, janela, area, ui, estado)
                if acao is not None:
                    anterior = (estado["tela"], estado["pagina"])
                    acionar(estado, acao)
                    if anterior != (estado["tela"], estado["pagina"]):
                        inicio_quadro = pygame.time.get_ticks()
                    m.atualizar_musica(estado)
                    if WEB:
                        estado["salvamento_local"] = persistencia.salvar(estado, armazenamento)
                    ui["foco"] = None
                    mudou = True
        if not mudou and estado["tela"] == "final":
            if pygame.time.get_ticks() - inicio_quadro >= final_cena.DURACAO:
                acionar(estado, ("quadro_final", None))
                inicio_quadro = pygame.time.get_ticks()
                m.atualizar_musica(estado)
                if WEB:
                    estado["salvamento_local"] = persistencia.salvar(estado, armazenamento)
                ui["foco"] = None
        relogio.tick(c.FPS)
        await asyncio.sleep(0)
    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())
