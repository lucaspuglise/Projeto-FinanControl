from django.shortcuts import render

from web.models import Despesa, MetaFinanceira, Receita


def resumo(request):
    """Página inicial: totais, saldo e metas."""
    total_receitas = sum(receita.valor for receita in Receita.objects.all())
    total_despesas = sum(despesa.valor for despesa in Despesa.objects.all())

    contexto = {
        "total_receitas": total_receitas,
        "total_despesas": total_despesas,
        "saldo": total_receitas - total_despesas,
        "metas": MetaFinanceira.objects.all(),
    }

    return render(request, "resumo.html", contexto)
