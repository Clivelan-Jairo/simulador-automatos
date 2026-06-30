from modelos.automato import Automato


class AFN(Automato):
    """Automato Finito Nao Deterministico."""

    def processar_palavra(self, palavra):
        """Retorna True se pelo menos um caminho do AFN aceitar a palavra."""
        estados_atuais = {self.estado_inicial}

        for simbolo in palavra:
            if not self.simbolo_valido(simbolo):
                return False

            estados_atuais = self._proximos_estados(estados_atuais, simbolo)

            if not estados_atuais:
                return False

        return bool(estados_atuais.intersection(self.estados_finais))

    def caminho_palavra(self, palavra):
        """Retorna os conjuntos de estados possiveis a cada simbolo."""
        estados_atuais = {self.estado_inicial}
        caminho = [set(estados_atuais)]

        for simbolo in palavra:
            if not self.simbolo_valido(simbolo):
                caminho.append((simbolo, "simbolo invalido"))
                return caminho

            estados_atuais = self._proximos_estados(estados_atuais, simbolo)
            caminho.append((simbolo, set(estados_atuais)))

            if not estados_atuais:
                break

        return caminho

    def _proximos_estados(self, estados_atuais, simbolo):
        """Calcula todos os estados alcancaveis para um simbolo."""
        proximos_estados = set()

        for estado in estados_atuais:
            chave = (estado, simbolo)
            if chave in self.transicoes:
                proximos_estados.update(self.transicoes[chave])

        return proximos_estados
