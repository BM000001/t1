"""Elementos da interface e telas da campanha."""
import pygame

import config as c
from dados import AMBIENTES, MISSOES, POR_ID
from funcoes import PONTOS_MAXIMOS, apoio, disponivel, missoes_da_regiao, proxima_missao

FONTES = {}
IMAGENS = {}

MAPA = [
    ("Norte", "#548d73", [(99,36),(145,45),(162,28),(193,49),(230,46),(248,20),
                         (268,40),(269,65),(298,65),(285,100),(259,128),(239,151),
                         (197,152),(159,143),(132,137),(111,161),(74,139),(62,108),
                         (40,101),(37,72),(68,65),(69,48)]),
    ("Nordeste", "#c48e58", [(298,65),(321,76),(355,80),(381,96),(398,122),
                            (378,144),(365,177),(349,196),(319,180),(292,180),
                            (270,158),(259,128),(285,100)]),
    ("Centro-Oeste", "#a4a16d", [(159,143),(197,152),(239,151),(259,128),(270,158),
                               (292,180),(277,199),(276,224),(246,244),(229,271),
                               (204,255),(196,232),(169,226),(174,196),(161,177)]),
    ("Sudeste", "#b16d61", [(292,180),(319,180),(349,196),(336,223),(314,245),
                           (289,249),(259,271),(229,271),(246,244),(276,224),(277,199)]),
    ("Sul", "#71958d", [(229,271),(259,271),(251,290),(235,301),(219,327),
                       (199,346),(184,330),(175,319),(193,297),(203,278)]),
]


def carregar_fontes():
    estilos = {"titulo": ("Bold", 40), "grande": ("Bold", 31),
               "corpo": ("Regular", 22), "botao": ("Bold", 20),
               "rotulo": ("Mono-Bold", 17), "menor": ("Regular", 18),
               "compacto": ("Regular", 15), "botao_menor": ("Bold", 17),
               "botao_compacto": ("Bold", 15)}
    for nome, (arquivo, tamanho) in estilos.items():
        inicio = "NotoSansMono-" if arquivo == "Mono-Bold" else "NotoSans-"
        arquivo = "Bold" if arquivo == "Mono-Bold" else arquivo
        FONTES[nome] = pygame.font.Font(str(c.ASSETS / "fontes" / (inicio + arquivo + ".ttf")), tamanho)


def painel(tela, area, cor=c.PAINEL, borda="#527063"):
    pygame.draw.rect(tela, "#0F2421", pygame.Rect(area).move(4, 4))
    pygame.draw.rect(tela, cor, area)
    pygame.draw.rect(tela, borda, area, 2)


def linhas_texto(texto, fonte, largura):
    linhas = []
    for paragrafo in texto.split("\n"):
        linha = ""
        for palavra in paragrafo.split():
            tentativa = (linha + " " + palavra).strip()
            if linha and fonte.size(tentativa)[0] > largura:
                linhas.append(linha)
                linha = palavra
            else:
                linha = tentativa
        linhas.append(linha)
    return linhas


def texto(tela, frase, x, y, estilo="corpo", cor=c.MARFIM, largura=870):
    fonte = FONTES[estilo]
    for linha in linhas_texto(frase, fonte, largura):
        tela.blit(fonte.render(linha, True, cor), (x, y))
        y += fonte.get_linesize()
    return y


def ajustar_texto(frase, largura, altura, estilos):
    # Experimenta fontes conhecidas até todo o texto caber no espaço.
    for estilo in estilos:
        fonte = FONTES[estilo]
        linhas = linhas_texto(frase, fonte, largura)
        if len(linhas) * fonte.get_linesize() <= altura and all(fonte.size(linha)[0] <= largura for linha in linhas):
            return fonte, linhas
    return fonte, linhas


def texto_area(tela, frase, area, estilo="corpo", cor=c.MARFIM):
    x, y, largura, altura = area
    fonte, linhas = ajustar_texto(frase, largura, altura, (estilo, "menor", "compacto"))
    for linha in linhas:
        tela.blit(fonte.render(linha, True, cor), (x, y))
        y += fonte.get_linesize()
    return y


def imagem(tela, arquivo, area, espelhar=False, conter=False):
    chave = (arquivo, area[2], area[3], espelhar, conter)
    if chave not in IMAGENS:
        original = pygame.image.load(str(c.ASSETS / "imagens" / arquivo)).convert_alpha()
        if espelhar:
            original = pygame.transform.flip(original, True, False)
        tamanho = (area[2], area[3])
        if conter:
            escala = min(area[2] / original.get_width(), area[3] / original.get_height())
            tamanho = (max(1, int(original.get_width() * escala)),
                       max(1, int(original.get_height() * escala)))
        IMAGENS[chave] = pygame.transform.smoothscale(original, tamanho) if conter else pygame.transform.scale(original, tamanho)
    figura = IMAGENS[chave]
    x = area[0] + (area[2] - figura.get_width()) // 2
    y = area[1] + (area[3] - figura.get_height()) // 2
    tela.blit(figura, (x, y))


def botao(tela, ui, area, frase, acao, ativo=True, selecionado=False, destaque=False, arte=None, espelhar=False, conter=False):
    rect = pygame.Rect(area)
    foco = ativo and ui["foco"] == len(ui["botoes"])
    hover = ativo and rect.collidepoint(ui["mouse"])
    if ativo:
        ui["botoes"].append((rect, acao))
    fundo = c.GRAFITE
    cor = c.MARFIM
    if selecionado or destaque:
        fundo, cor = c.OURO, c.FUNDO
    if not ativo:
        fundo, cor = "#263C36", c.SUAVE
    elif (foco or hover) and not selecionado:
        fundo, cor = "#F2D89D", c.FUNDO
    painel(tela, rect, fundo, c.MARFIM if foco else "#638074")
    if arte:
        imagem(tela, arte, (rect.x + 5, rect.y + 5, rect.w - 10, rect.h - 34), espelhar, conter)
    prefixo = "> " if selecionado else ""
    altura = 25 if arte else rect.h - 10
    fonte, linhas = ajustar_texto(prefixo + frase, rect.w - 20, altura,
                                  ("botao", "botao_menor", "botao_compacto"))
    y = rect.bottom - 27 if arte else rect.centery - len(linhas) * fonte.get_linesize() // 2
    for linha in linhas:
        superficie = fonte.render(linha, True, cor)
        tela.blit(superficie, (rect.centerx - superficie.get_width() // 2, y))
        y += fonte.get_linesize()


def fundo(tela):
    tela.fill(c.FUNDO)
    for x in range(0, 960, 32):
        for y in range(0, 640, 32):
            pygame.draw.rect(tela, "#254038", (x, y, 2, 2))
    pygame.draw.rect(tela, c.OURO, (0, 0, 960, 4))


def cabecalho(tela, ui, estado, secao, titulo):
    texto(tela, secao.upper(), 36, 22, "rotulo", c.OURO)
    texto(tela, titulo, 36, 44, "grande", largura=720)
    botao(tela, ui, (770, 25, 154, 45), "Som desligado" if estado["mudo"] else "Som ligado",
          ("som", None))
    pygame.draw.line(tela, "#547267", (36, 90), (924, 90), 2)


def rodape(tela, ui, volta, avanco=None, habilitado=True):
    if volta:
        botao(tela, ui, (36, 570, 218, 50), volta[0], volta[1])
    if avanco:
        botao(tela, ui, (676, 570, 248, 50), avanco[0], avanco[1], habilitado, destaque=habilitado)


def desenhar_menu(tela, ui, estado):
    cabecalho(tela, ui, estado, "Jogo educativo", "IA Responsável")
    painel(tela, (36, 117, 428, 431))
    imagem(tela, "gabinete.png", (484, 117, 440, 390))
    imagem(tela, "jogador.png", (588, 255, 182, 182))
    imagem(tela, "assessora.png", (756, 305, 104, 117))
    texto(tela, "GABINETE DE CAMPANHA", 500, 517, "rotulo", c.OURO)
    texto(tela, "Campanha\nPresidencial", 60, 144, "titulo", largura=380)
    texto(tela, "Cinco regiões e 24 decisões até o debate final.", 60, 267, largura=370)
    em_andamento = estado["inicial"] is not None and estado["resultado"] is None
    if em_andamento:
        botao(tela, ui, (60, 351, 232, 59), "Continuar campanha", ("retomar", None), destaque=True)
        botao(tela, ui, (304, 351, 136, 59), "Nova partida", ("nova", None))
    else:
        botao(tela, ui, (60, 351, 380, 59), "Iniciar campanha", ("nova", None), destaque=True)
    botao(tela, ui, (60, 424, 180, 55), "Como jogar", ("tela", "ajuda"))
    botao(tela, ui, (256, 424, 184, 55), "Créditos", ("tela", "creditos"))
    texto(tela, f'Recorde  {estado["recorde"]} pts', 60, 497, "rotulo", c.SUAVE)
    if "salvamento_local" in estado:
        aviso = "Progresso salvo neste navegador" if estado["salvamento_local"] else "Salvamento indisponível"
        texto(tela, aviso, 60, 520, "rotulo", c.VERDE if estado["salvamento_local"] else "#F1A9A0", 390)


def desenhar_info(tela, ui, estado):
    if estado["tela"] == "ajuda":
        titulo = "Como jogar"
        blocos = [
            "Escolha uma região. Responda à sequência inteira; o mapa volta ao terminar a rota. O debate final abre após 23 missões.",
            "Marque a resposta, as pistas ou as figuras solicitadas. Confirme para ver a explicação.",
            "Acertos valem +20 e erros valem −10. Complete todas as missões para disputar a eleição. A meta é 55% de apoio fictício.",
            "Use mouse ou toque. No teclado, Tab percorre os botões, Espaço aciona, Enter confirma e Esc volta.",
        ]
    else:
        titulo = "Créditos"
        blocos = [
            "Projeto Campanha Presidencial — IA Responsável. Disciplina de Introdução a Algoritmos.",
            "Código em Python com Pygame. Arte original da campanha e sprite do candidato recuperado do projeto publicado.",
            "Fontes Noto. Falas fictícias sintetizadas previamente com eSpeak. Procedência e licenças em docs/RECURSOS.md.",
            "Personagens, marcas, situações e resultados eleitorais são fictícios.",
        ]
    cabecalho(tela, ui, estado, "Campanha presidencial", titulo)
    for indice, bloco in enumerate(blocos):
        y = 112 + indice * 107
        painel(tela, (36, y, 888, 96))
        texto(tela, bloco, 57, y + 13, largura=844)
    rodape(tela, ui, ("Menu", ("tela", "menu")))


def desenhar_prologo(tela, ui, estado):
    cabecalho(tela, ui, estado, "Gabinete de campanha", "Lançamento da candidatura")
    imagem(tela, "gabinete.png", (36, 115, 400, 354))
    imagem(tela, "assessora.png", (167, 249, 144, 162))
    painel(tela, (457, 115, 467, 354))
    texto(tela, "MARA  /  ASSESSORA", 479, 144, "rotulo", c.OURO)
    texto(tela, "A candidatura está no ar. Já chegaram pedidos de escolas, alertas de enchente e boatos nas redes.", 479, 183, largura=418)
    texto(tela, "Escolha por onde começar. Vamos conferir as fontes, prestar contas e levar essas decisões ao debate nacional.", 479, 309, largura=418)
    rodape(tela, ui, ("Menu", ("tela", "menu")), ("Escolher região", ("tela", "mapa")))


def desenhar_apoio(tela, estado):
    percentual = apoio(estado)
    texto(tela, f'Apoio fictício  {percentual:.1f}%   ·   {len(estado["respostas"])}/{len(MISSOES)} missões',
          36, 103, "rotulo", c.SUAVE)
    pygame.draw.rect(tela, c.GRAFITE, (563, 113, 361, 10))
    pygame.draw.rect(tela, c.OURO, (563, 113, int(361 * percentual / 100), 10))
    meta = 563 + int(361 * c.META_PERCENTUAL / 100)
    pygame.draw.line(tela, c.MARFIM, (meta, 109), (meta, 126), 2)


def progresso(estado, regiao):
    missoes = missoes_da_regiao(regiao)
    feitas = sum(m["id"] in estado["respostas"] for m in missoes)
    return f"{feitas}/{len(missoes)}"


def desenhar_mapa(tela, ui, estado):
    cabecalho(tela, ui, estado, "Painel nacional", "Mapa da campanha")
    desenhar_apoio(tela, estado)
    painel(tela, (36, 140, 500, 412), "#1A3331")
    for regiao, cor, pontos in MAPA:
        pontos_tela = [(x + 55, y + 156) for x, y in pontos]
        if regiao not in estado["liberadas"]:
            cor = "#405751"
        pygame.draw.polygon(tela, cor, pontos_tela)
        pygame.draw.polygon(tela, c.MARFIM, pontos_tela, 2)
    posicoes = [(160,239),(354,278),(249,461),(342,374),(245,345)]
    for indice, regiao in enumerate(c.REGIOES):
        x, y = posicoes[indice]
        texto(tela, progresso(estado, regiao), x, y, "rotulo", c.FUNDO
              if regiao in estado["liberadas"] else c.MARFIM)
        livre = regiao in estado["liberadas"]
        pendente = estado["inicial"] is None or proxima_missao(estado, regiao) is not None
        estado_regiao = progresso(estado, regiao) if livre else "Bloqueada"
        if livre and not pendente:
            estado_regiao = "Rota concluída"
        botao(tela, ui, (558, 145 + 61 * indice, 366, 53), f"{regiao}  ·  {estado_regiao}",
              ("regiao", regiao), livre and pendente)
    nota = "Mara: escolha por onde começamos."
    if estado["inicial"] and len(estado["liberadas"]) == 1:
        nota = "Mara: conclua a rota inicial ou atinja 40% dos pontos da região."
    elif len(estado["respostas"]) == len(MISSOES) - 1:
        nota = "Mara: o debate final já está aberto no Centro-Oeste."
    elif estado["inicial"]:
        nota = "Mara: agenda nacional aberta. Confira as outras regiões."
        if len(estado["respostas"]) >= 11:
            nota = "Mara: boatos cruzaram as regiões. Registre as evidências para o debate."
    texto(tela, nota, 558, 463, largura=350)
    rodape(tela, ui, ("Menu", ("tela", "menu")))


def desenhar_regiao(tela, ui, estado):
    regiao = estado["territorio"]
    cabecalho(tela, ui, estado, "Agenda regional", regiao)
    desenhar_apoio(tela, estado)
    for indice, missao in enumerate(missoes_da_regiao(regiao)):
        y = 139 + indice * 68
        id = missao["id"]
        status = missao["dificuldade"]
        if id in estado["respostas"]:
            status = "Concluída"
        elif not disponivel(estado, missao):
            status = "Bloqueada · 23 missões"
        botao(tela, ui, (36, y, 620, 56), f'{id}   {missao["titulo"]}',
              ("missao", id), disponivel(estado, missao))
        texto(tela, status, 677, y + 7, "rotulo", c.OURO)
        texto(tela, AMBIENTES[missao["tipo"]], 677, y + 29, "rotulo", c.SUAVE)
    rodape(tela, ui, ("Voltar ao mapa", ("tela", "mapa")))


def formatar_resposta(missao, indices):
    partes = []
    for indice in indices:
        if missao["validacao"] == "unica":
            partes.append("ABCD"[indice] + ". " + missao["opcoes"][indice])
        else:
            partes.append(str(indice + 1) + ". " + missao["elementos"][indice])
    if not partes:
        return "Nenhum item"
    return "; ".join(partes)


def resposta_correta(missao):
    indices = missao["correta"]
    if missao["validacao"] == "unica":
        indices = [indices]
    return formatar_resposta(missao, indices)


def desenhar_feedback(tela, ui, estado):
    import reacoes
    missao = estado["missao"]
    registro = estado["respostas"][missao["id"]]
    acertou = registro["acertou"]
    cabecalho(tela, ui, estado, "Retorno da missão", missao["titulo"])
    painel(tela, (36, 115, 888, 415))
    cor = c.VERDE if acertou else "#F1A9A0"
    situacao = "Resposta correta" if acertou else "Resposta incorreta"
    texto(tela, f'{situacao}  ·  {registro["delta"]:+} pontos', 60, 142, "grande", cor)
    if not registro.get("versao_anterior"):
        nome, frase = reacoes.da_missao(estado, acertou)
        texto_area(tela, frase, (620, 148, 278, 35), "rotulo", c.OURO)
    explicacao = missao["feedback"]
    if registro.get("versao_anterior"):
        explicacao = "Esta missão foi concluída na versão anterior. Seus pontos foram mantidos; o desafio foi substituído nesta atualização."
    if not acertou and not registro.get("versao_anterior"):
        texto(tela, "VOCÊ MARCOU", 60, 191, "rotulo", "#F1A9A0")
        texto_area(tela, formatar_resposta(missao, registro["resposta"]), (60, 215, 815, 68))
        painel(tela, (52, 285, 856, 100), "#29483B", c.VERDE)
        texto(tela, "RESPOSTA CORRETA", 66, 294, "rotulo", c.VERDE)
        texto_area(tela, resposta_correta(missao), (66, 318, 826, 61))
        texto(tela, "ENTENDA O MOTIVO", 60, 397, "rotulo", c.OURO)
        texto_area(tela, explicacao, (60, 421, 815, 101))
    elif "reacoes" in missao:
        texto_area(tela, explicacao, (60, 209, 815, 109))
        pygame.draw.line(tela, "#547267", (60, 328), (894, 328), 2)
        texto(tela, "REDE FAROL  /  REAÇÃO FICTÍCIA", 60, 354, "rotulo", c.OURO)
        painel(tela, (60, 382, 825, 112), "#263C36")
        pygame.draw.circle(tela, c.VERDE, (88, 416), 15)
        texto(tela, "Comentário", 117, 396, "rotulo", c.SUAVE)
        texto(tela, missao["reacoes"][registro["resposta"][0]], 117, 426, largura=741)
    else:
        texto_area(tela, explicacao, (60, 209, 815, 109))
        pygame.draw.line(tela, "#547267", (60, 338), (894, 338), 2)
        texto(tela, "PLACAR DA CAMPANHA", 60, 358, "rotulo", c.OURO)
        texto(tela, f'{estado["pontos"]} pontos  ·  {len(estado["respostas"])}/{len(MISSOES)} missões concluídas', 60, 389, "grande")
        mensagem = "Mara: prossiga para o próximo desafio."
        if estado["resultado"]:
            mensagem = "Mara: o debate acabou. Vamos à apuração."
        elif proxima_missao(estado, missao["territorio"]) is None:
            mensagem = "Mara: rota concluída. Escolha outra região no mapa."
        texto_area(tela, mensagem, (60, 455, 814, 58))
    rotulo = "Voltar ao mapa"
    if estado["resultado"]:
        rotulo = "Ver resultado"
    elif proxima_missao(estado, estado["territorio"]) is not None:
        rotulo = "Próxima missão"
    rodape(tela, ui, None, (rotulo, ("continuar", None)))


def desenhar_resultado(tela, ui, estado):
    import reacoes
    titulo = "Vitória na eleição" if estado["resultado"] == "Vitória" else "Derrota na eleição"
    cabecalho(tela, ui, estado, "Apuração fictícia", titulo)
    acertos = sum(registro["acertou"] for registro in estado["respostas"].values())
    erros = len(estado["respostas"]) - acertos
    painel(tela, (36, 116, 448, 240))
    texto(tela, f'{estado["pontos"]} / {PONTOS_MAXIMOS} pontos', 57, 133, "grande")
    texto(tela, f'{apoio(estado):.1f}% de apoio fictício', 57, 183)
    texto(tela, f'{acertos} acertos  ·  {erros} erros', 57, 221)
    texto(tela, f'{len(estado["respostas"])}/{len(MISSOES)} missões concluídas', 57, 257)
    texto(tela, f'Recorde  {estado["recorde"]} pts', 57, 302, "rotulo", c.OURO)
    painel(tela, (504, 116, 420, 240))
    texto(tela, "DESEMPENHO POR REGIÃO", 525, 137, "rotulo", c.OURO)
    for i, regiao in enumerate(c.REGIOES):
        pontos = estado["pontos_regionais"][regiao]
        texto(tela, f'{regiao} · {progresso(estado, regiao)} · {pontos} pts', 525, 173 + 32 * i)
    painel(tela, (36, 378, 888, 133))
    nome, frase = reacoes.da_eleicao(estado)
    texto_area(tela, frase, (570, 395, 330, 30), "rotulo", c.OURO)
    texto(tela, "LIÇÕES DA CAMPANHA", 58, 396, "rotulo", c.OURO)
    texto(tela, "Verificação de fontes e mídias, correção pública, privacidade, limites de CAPTCHA e chatbot, auditoria, formação e revisão humana.", 58, 428, largura=835)
    rodape(tela, ui, ("Menu", ("tela", "menu")), ("Jogar novamente", ("nova", None)))
    botao(tela, ui, (299, 570, 330, 50), "Revisar respostas incorretas", ("tela", "revisao"))


def desenhar_revisao(tela, ui, estado):
    cabecalho(tela, ui, estado, "Apuração fictícia", "Revisão de respostas incorretas")
    erros = [id for id, resposta in estado["respostas"].items() if not resposta["acertou"]]
    if erros:
        indice = estado["pagina"]
        missao = POR_ID[erros[indice]]
        painel(tela, (36, 115, 888, 418))
        texto(tela, f'{indice + 1}/{len(erros)}  ·  {missao["id"]}', 57, 137, "rotulo", c.OURO)
        texto(tela, missao["titulo"], 57, 172, "grande")
        escolhida = estado["respostas"][missao["id"]]["resposta"]
        registro = estado["respostas"][missao["id"]]
        explicacao = missao["feedback"]
        if registro.get("versao_anterior"):
            resposta = "Missão da versão anterior"
            explicacao = "Sua pontuação original foi preservada. Esta missão foi substituída."
        elif missao["validacao"] == "unica":
            resposta = missao["opcoes"][escolhida[0]]
        else:
            resposta = "; ".join(missao["elementos"][i] for i in escolhida) or "Nenhum item"
        if not registro.get("versao_anterior"):
            resposta = formatar_resposta(missao, escolhida)
        texto(tela, "VOCÊ MARCOU", 57, 216, "rotulo", "#F1A9A0")
        texto_area(tela, resposta, (57, 241, 836, 62))
        if not registro.get("versao_anterior"):
            texto(tela, "RESPOSTA CORRETA", 57, 310, "rotulo", c.VERDE)
            texto_area(tela, resposta_correta(missao), (57, 335, 836, 62))
        texto(tela, "EXPLICAÇÃO", 57, 405, "rotulo", c.OURO)
        texto_area(tela, explicacao, (57, 430, 836, 91))
        botao(tela, ui, (438, 570, 216, 50), "Anterior", ("pagina", -1), indice > 0)
        botao(tela, ui, (676, 570, 248, 50), "Próxima", ("pagina", 1), indice < len(erros) - 1)
    else:
        texto(tela, "Você acertou todas as missões.", 36, 140)
    rodape(tela, ui, ("Voltar ao resultado", ("tela", "resultado")))


TELAS = {
    "menu": desenhar_menu, "ajuda": desenhar_info, "creditos": desenhar_info,
    "prologo": desenhar_prologo, "mapa": desenhar_mapa, "regiao": desenhar_regiao,
    "feedback": desenhar_feedback, "resultado": desenhar_resultado, "revisao": desenhar_revisao,
}
