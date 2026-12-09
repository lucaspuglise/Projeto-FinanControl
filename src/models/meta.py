class MetaFinanceira:
    def __init__(self, nome, valor_objetivo, valor_atual):
        self.nome = nome
        self.valor_objetivo = valor_objetivo
        self.valor_atual = valor_atual

    def percentual(self):
        """Quanto da meta já foi guardado, em %. Pode passar de 100."""
        if self.valor_objetivo <= 0:
            return 0

        return self.valor_atual / self.valor_objetivo * 100

    def valor_faltante(self):
        """Quanto ainda falta guardar. Nunca é negativo."""
        return max(self.valor_objetivo - self.valor_atual, 0)
