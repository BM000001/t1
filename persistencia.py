"""Salvamento local do navegador, sem servidor."""
import json
import config as c
import funcoes as f
from dados import POR_ID

CHAVE = "campanha_presidencial_partida_v1"
VERSAO = 2


def salvar(estado, armazenamento):
    try:
        dados = estado.copy()
        dados.pop("salvamento_local", None)
        missao = estado["missao"]
        dados["missao"] = missao["id"] if missao else None
        armazenamento.setItem(CHAVE, json.dumps({"versao": VERSAO, "estado": dados}))
        return True
    except Exception:
        return False


def carregar(armazenamento):
    try:
        bruto = armazenamento.getItem(CHAVE)
        if not bruto:
            return None
        pacote = json.loads(str(bruto))
        if pacote["versao"] not in (1, VERSAO):
            return None
        dados = pacote["estado"]
        if pacote["versao"] == 1:
            # Preserva os pontos das antigas missões de orçamento.
            for id in ("N2", "ND2"):
                registro = dados["respostas"].get(id)
                if registro is not None and len(registro["resposta"]) == 4:
                    registro["versao_anterior"] = True
            if dados["missao"] in ("N2", "ND2"):
                dados["selecionadas"] = []
                dados["orcamento"] = [0, 0, 0, 0]
        estado = f.nova_partida()
        for campo in estado:
            estado[campo] = dados[campo]
        if estado["tela"] not in ("menu", "prologo", "mapa", "missao",
                                  "feedback", "resultado", "revisao", "ajuda", "creditos"):
            return None
        for campo in ("inicial", "territorio"):
            if estado[campo] is not None and estado[campo] not in c.REGIOES:
                return None
        if not isinstance(estado["respostas"], dict):
            return None
        for id, registro in estado["respostas"].items():
            if id not in POR_ID or not isinstance(registro["resposta"], list):
                return None
            if type(registro["acertou"]) is not bool:
                return None
            delta = c.PONTOS_ACERTO if registro["acertou"] else c.PONTOS_ERRO
            if registro["delta"] != delta:
                return None
        if estado["pontos"] != sum(r["delta"] for r in estado["respostas"].values()):
            return None
        if not isinstance(estado["liberadas"], list) or any(r not in c.REGIOES for r in estado["liberadas"]):
            return None
        if not isinstance(estado["pontos_regionais"], dict) or set(estado["pontos_regionais"]) != set(c.REGIOES):
            return None
        for regiao in c.REGIOES:
            total = sum(r["delta"] for id, r in estado["respostas"].items()
                        if POR_ID[id]["territorio"] == regiao)
            if estado["pontos_regionais"][regiao] != total:
                return None
        id = estado["missao"]
        estado["missao"] = POR_ID[id] if id is not None else None
        if estado["tela"] in ("missao", "feedback") and estado["missao"] is None:
            return None
        if estado["tela"] == "feedback" and id not in estado["respostas"]:
            return None
        if estado["tela"] == "missao" and id in estado["respostas"]:
            return None
        if estado["resultado"] not in (None, "Vitória", "Derrota"):
            return None
        if bool(estado["resultado"]) != (len(estado["respostas"]) == len(POR_ID)):
            return None
        if estado["tela"] in ("resultado", "revisao") and not estado["resultado"]:
            return None
        if type(estado["recorde"]) is not int or not 0 <= estado["recorde"] <= f.PONTOS_MAXIMOS:
            return None
        if not all(type(estado[k]) is bool for k in ("mudo", "descricoes")):
            return None
        if not isinstance(estado["selecionadas"], list) or any(type(i) is not int or i < 0 for i in estado["selecionadas"]):
            return None
        valores = estado["orcamento"]
        if not isinstance(valores, list) or len(valores) != len(c.CATEGORIAS):
            return None
        if any(type(v) is not int or v < 0 or v % c.PASSO for v in valores) or sum(valores) > c.ORCAMENTO:
            return None
        if estado["missao"]:
            itens = estado["missao"].get("opcoes", estado["missao"].get("elementos", []))
            if any(i >= len(itens) for i in estado["selecionadas"]):
                return None
        if type(estado["pagina"]) is not int or estado["pagina"] < 0:
            return None
        if estado["tela"] == "revisao":
            erros = sum(not r["acertou"] for r in estado["respostas"].values())
            estado["pagina"] = min(estado["pagina"], max(0, erros - 1))
        return estado
    except Exception:
        return None
