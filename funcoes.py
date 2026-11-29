"""Regras da campanha e persistência, sem dependência do Pygame."""
from datetime import date

from config import (DADOS_LOCAIS, ID_FINAL, LIMIAR_REGIONAL, META_PERCENTUAL,
                    ORCAMENTO, PASSO, PONTOS_ACERTO, PONTOS_ERRO, REGIOES)
from dados import MISSOES

PONTOS_MAXIMOS = len(MISSOES) * PONTOS_ACERTO


def nova_partida(recorde=0, mudo=False):
    return {
        "tela": "menu", "inicial": None, "territorio": None, "missao": None,
        "liberadas": REGIOES.copy(), "respostas": {}, "pontos": 0,
        "pontos_regionais": dict.fromkeys(REGIOES, 0), "resultado": None,
        "selecionadas": [], "orcamento": [0, 0, 0, 0], "recorde": recorde,
        "mudo": mudo, "pagina": 0, "descricoes": False,
    }


def missoes_da_regiao(regiao):
    return [missao for missao in MISSOES if missao["territorio"] == regiao]


def apoio(estado):
    return 100 * max(0, estado["pontos"]) / PONTOS_MAXIMOS


def escolher_regiao(estado, regiao):
    if regiao not in estado["liberadas"]:
        return False
    if estado["inicial"] is None:
        estado["inicial"] = regiao
        estado["liberadas"] = [regiao]
    estado["territorio"] = regiao
    return True


def atualizar_regioes(estado):
    regiao = estado["inicial"]
    missoes = missoes_da_regiao(regiao)
    maximo = len(missoes) * PONTOS_ACERTO
    passou = 100 * estado["pontos_regionais"][regiao] >= LIMIAR_REGIONAL * maximo
    regulares = [missao for missao in missoes if missao["id"] != ID_FINAL]
    concluiu = all(missao["id"] in estado["respostas"] for missao in regulares)
    if passou or concluiu:
        estado["liberadas"] = REGIOES.copy()


def disponivel(estado, missao):
    if estado["inicial"] is None or estado["resultado"] is not None:
        return False
    if missao["territorio"] not in estado["liberadas"]:
        return False
    if missao["id"] in estado["respostas"]:
        return False
    if missao["id"] == ID_FINAL:
        return len(estado["respostas"]) == len(MISSOES) - 1
    return True


def proxima_missao(estado, regiao):
    for missao in missoes_da_regiao(regiao):
        if disponivel(estado, missao):
            return missao
    return None


def validar_unica(selecionadas, correta):
    return selecionadas == [correta]


def validar_multipla(selecionadas, correta):
    return sorted(selecionadas) == sorted(correta)


def validar_orcamento(valores, requisitos, limites=None):
    if len(valores) != len(requisitos) or sum(valores) != ORCAMENTO:
        return False
    for indice, minimo in enumerate(requisitos):
        if valores[indice] < minimo or valores[indice] % PASSO != 0:
            return False
        if limites is not None and valores[indice] > limites[indice]:
            return False
    return True


def ajustar_orcamento(valores, indice, delta):
    if valores[indice] + delta >= 0 and sum(valores) + delta <= ORCAMENTO:
        valores[indice] += delta


def registrar_resposta(estado, missao, resposta):
    if not disponivel(estado, missao):
        return None

    validacao = missao["validacao"]
    if validacao == "unica":
        acertou = validar_unica(resposta, missao["correta"])
    elif validacao == "multipla":
        acertou = validar_multipla(resposta, missao["correta"])
    else:
        acertou = validar_orcamento(resposta, missao["requisitos"], missao.get("limites"))

    delta = PONTOS_ACERTO if acertou else PONTOS_ERRO
    registro = {"acertou": acertou, "delta": delta, "resposta": resposta.copy()}
    estado["respostas"][missao["id"]] = registro
    estado["pontos"] += delta
    estado["pontos_regionais"][missao["territorio"]] += delta

    atualizar_regioes(estado)
    if missao["id"] == ID_FINAL:
        venceu = 100 * estado["pontos"] >= META_PERCENTUAL * PONTOS_MAXIMOS
        estado["resultado"] = "Vitória" if venceu else "Derrota"
    return registro


def ler_recorde(pasta=DADOS_LOCAIS):
    try:
        pontos = int((pasta / "recorde.txt").read_text(encoding="utf-8"))
        if 0 <= pontos <= PONTOS_MAXIMOS:
            return pontos
    except (OSError, ValueError):
        pass
    return 0


def salvar_resultado(estado, pasta=DADOS_LOCAIS):
    estado["recorde"] = max(estado["recorde"], estado["pontos"])
    try:
        pasta.mkdir(parents=True, exist_ok=True)
        temporario = pasta / "recorde.tmp"
        temporario.write_text(str(estado["recorde"]) + "\n", encoding="utf-8")
        temporario.replace(pasta / "recorde.txt")
        with (pasta / "historico.txt").open("a", encoding="utf-8") as arquivo:
            arquivo.write(f'{date.today()} | {estado["resultado"]} | {estado["pontos"]} pontos\n')
            for id, registro in estado["respostas"].items():
                resposta = registro["resposta"]
                arquivo.write(f'  {id} | {registro["delta"]:+} | {resposta}\n')
        return True
    except OSError:
        return False
