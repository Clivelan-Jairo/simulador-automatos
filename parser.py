import json

from modelos.afd import AFD
from modelos.afn import AFN


class ParserAutomato:
    """Le arquivos externos e cria objetos de automatos."""

    @staticmethod
    def carregar_automato(caminho_arquivo):
        """Cria um AFD ou AFN a partir de um arquivo JSON."""
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        tipo = dados["tipo"].upper()
        transicoes = ParserAutomato._converter_transicoes(dados["transicoes"], tipo)

        argumentos = (
            dados["estados"],
            dados["alfabeto"],
            transicoes,
            dados["estado_inicial"],
            dados["estados_finais"],
        )

        if tipo == "AFD":
            return AFD(*argumentos)
        if tipo == "AFN":
            return AFN(*argumentos)

        raise ValueError(f"Tipo de automato desconhecido: {dados['tipo']}")

    @staticmethod
    def carregar_palavras(caminho_arquivo):
        """Le uma palavra por linha. A linha 'epsilon' representa a palavra vazia."""
        palavras = []

        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                palavra = linha.strip()

                if not palavra or palavra.startswith("#"):
                    continue

                palavras.append("" if palavra == "epsilon" else palavra)

        return palavras

    @staticmethod
    def _converter_transicoes(transicoes_json, tipo):
        """Converte as transicoes do JSON para chaves no formato (estado, simbolo)."""
        transicoes = {}

        for transicao in transicoes_json:
            chave = (transicao["origem"], transicao["simbolo"])
            destino = transicao["destino"]
            transicoes[chave] = set(destino) if tipo == "AFN" else destino

        return transicoes
