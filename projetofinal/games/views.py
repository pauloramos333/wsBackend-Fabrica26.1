from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria, Jogo, Avaliacao
from .forms import CategoriaForm, JogoForm, AvaliacaoForm
from .services.external_api import buscar_jogos_externos

def home(request):
    return render(request, 'games/home.html')


def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'games/lista_categorias.html', {'categorias': categorias})


def criar_categoria(request):
    form = CategoriaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_categorias')
    return render(request, 'games/form.html', {'form': form, 'titulo': 'Nova Categoria'})


def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    form = CategoriaForm(request.POST or None, instance=categoria)
    if form.is_valid():
        form.save()
        return redirect('lista_categorias')
    return render(request, 'games/form.html', {'form': form, 'titulo': 'Editar Categoria'})


def excluir_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == 'POST':
        categoria.delete()
        return redirect('lista_categorias')
    return render(request, 'games/confirmar_exclusao.html', {'objeto': categoria, 'tipo': 'Categoria'})


def lista_jogos(request):
    jogos = Jogo.objects.all()
    return render(request, 'games/lista_jogos.html', {'jogos': jogos})


def criar_jogo(request):
    form = JogoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_jogos')
    return render(request, 'games/form.html', {'form': form, 'titulo': 'Novo Jogo'})


def editar_jogo(request, id):
    jogo = get_object_or_404(Jogo, id=id)
    form = JogoForm(request.POST or None, instance=jogo)
    if form.is_valid():
        form.save()
        return redirect('lista_jogos')
    return render(request, 'games/form.html', {'form': form, 'titulo': 'Editar Jogo'})


def excluir_jogo(request, id):
    jogo = get_object_or_404(Jogo, id=id)
    if request.method == 'POST':
        jogo.delete()
        return redirect('lista_jogos')
    return render(request, 'games/confirmar_exclusao.html', {'objeto': jogo, 'tipo': 'Jogo'})


def lista_avaliacoes(request):
    avaliacoes = Avaliacao.objects.all()
    return render(request, 'games/lista_avaliacoes.html', {'avaliacoes': avaliacoes})


def criar_avaliacao(request):
    form = AvaliacaoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_avaliacoes')
    return render(request, 'games/form.html', {'form': form, 'titulo': 'Nova Avaliação'})


def editar_avaliacao(request, id):
    avaliacao = get_object_or_404(Avaliacao, id=id)
    form = AvaliacaoForm(request.POST or None, instance=avaliacao)
    if form.is_valid():
        form.save()
        return redirect('lista_avaliacoes')
    return render(request, 'games/form.html', {'form': form, 'titulo': 'Editar Avaliação'})


def excluir_avaliacao(request, id):
    avaliacao = get_object_or_404(Avaliacao, id=id)
    if request.method == 'POST':
        avaliacao.delete()
        return redirect('lista_avaliacoes')
    return render(request, 'games/confirmar_exclusao.html', {'objeto': avaliacao, 'tipo': 'Avaliação'})

def explorar_jogos(request):
    jogos_externos = buscar_jogos_externos()
    return render(request, 'games/explorar_jogos.html', {'jogos_externos' : jogos_externos})

# Create your views here.