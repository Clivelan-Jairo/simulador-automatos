from modelos.automato import Automato


class AFD(Automato):
    """Automato Finito Deterministico."""

    def processar_palavra(self, palavra):
        """Retorna True se a palavra for aceita pelo AFD."""
        estado_atual = self.estado_inicial

        for simbolo in palavra:
            if not self.simbolo_valido(simbolo):
                return False

            chave = (estado_atual, simbolo)
            if chave not in self.transicoes:
                return False

            estado_atual = self.transicoes[chave]

        return estado_atual in self.estados_finais

    def caminho_palavra(self, palavra):
        """Retorna o caminho estado a estado percorrido pelo AFD."""
        estado_atual = self.estado_inicial
        caminho = [estado_atual]

        for simbolo in palavra:
            if not self.simbolo_valido(simbolo):
                caminho.append((simbolo, "simbolo invalido"))
                return caminho

            chave = (estado_atual, simbolo)
            if chave not in self.transicoes:
                caminho.append((simbolo, "sem transicao"))
                return caminho

            estado_atual = self.transicoes[chave]
            caminho.append((simbolo, estado_atual))

        return caminho
