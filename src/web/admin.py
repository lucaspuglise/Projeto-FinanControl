"""Painel de administração: o Django cria as telas de cadastrar, editar e excluir."""
from django.contrib import admin

from web.models import Despesa, MetaFinanceira, Receita


class MovimentacaoAdmin(admin.ModelAdmin):
    list_display = ["descricao", "valor", "data", "categoria"]
    search_fields = ["descricao"]


admin.site.register(Receita, MovimentacaoAdmin)
admin.site.register(Despesa, MovimentacaoAdmin)
admin.site.register(MetaFinanceira)
