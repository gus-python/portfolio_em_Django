from django.shortcuts import render
from django.http import HttpResponse
from.models import Textos_SEO, Descricao, cod_python


def home(request):
    projetos = Textos_SEO.objects.all().order_by('cliente')
    projeto_python = cod_python.objects.all()
    return render(request, "seo/home.html", {"projetos": projetos, 'python': projeto_python})

def textos_por_clientes(request, nome_cliente):
    textos = Textos_SEO.objects.filter(cliente=nome_cliente)
    contexto = Descricao.objects.filter(cliente_desc=nome_cliente).first()
    return render(request, "seo/detalhe_cliente.html",{"textos": textos, "cliente":nome_cliente, "contexto":contexto})

