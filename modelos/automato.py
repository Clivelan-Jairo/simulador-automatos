from abc import ABC, abstractmethod


class Automato(ABC):
    """Classe base com os componentes formais comuns a AFD e AFN."""

    def __init__(self, estados, alfabeto, transicoes, estado_inicial, estados_finais):
        # Q: conjunto de estados
        self.estados = set(estados)

        # Sigma: alfabeto de entrada
        self.alfabeto = set(alfabeto)

        # delta: funcao de transicao. O formato especifico depende do automato.
        self.transicoes = transicoes

        # q0: estado inicial
        self.estado_inicial = estado_inicial

        # F: conjunto de estados finais
        self.estados_finais = set(estados_finais)

    def definicao_formal(self):
        """Retorna os cinco componentes formais do automato."""
        return {
            "Q": self.estados,
            "Sigma": self.alfabeto,
            "delta": self.transicoes,
            "q0": self.estado_inicial,
            "F": self.estados_finais,
        }

    def simbolo_valido(self, simbolo):
        """Verifica se o simbolo pertence ao alfabeto."""
        return simbolo in self.alfabeto

    @abstractmethod
    def processar_palavra(self, palavra):
        """Retorna True quando a palavra e aceita pelo automato."""

    @abstractmethod
    def caminho_palavra(self, palavra):
        """Retorna o caminho percorrido durante o processamento."""
