"""Cada classe representa uma tabela do banco (a mesma usada pelo Tkinter)."""
from django.db import models

from database.database import criar_tabelas

# Cria as tabelas, caso o Django rode antes do Tkinter.
criar_tabelas()


class Movimentacao(models.Model):
    """Classe mãe de Receita e Despesa (abstrata: não vira tabela)."""

    descricao = models.CharField(max_length=200)
    valor = models.FloatField()
    data = models.CharField(max_length=10, help_text="dd/mm/aaaa")
    categoria = models.CharField(max_length=50)

    class Meta:
        abstract = True

    def __str__(self):
        return self.descricao


class Receita(Movimentacao):
    class Meta:
        db_table = "receitas"   # nome da tabela no banco
        managed = False         # a tabela já existe (criada pelo database.py)


class Despesa(Movimentacao):
    class Meta:
        db_table = "despesas"
        managed = False


class MetaFinanceira(models.Model):
    nome = models.CharField(max_length=200)
    valor_objetivo = models.FloatField()
    valor_atual = models.FloatField()

    class Meta:
        db_table = "metas"
        managed = False

    def __str__(self):
        return self.nome

    def percentual(self):
        if self.valor_objetivo <= 0:
            return 0
        return self.valor_atual / self.valor_objetivo * 100
