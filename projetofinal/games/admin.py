from django.contrib import admin
from .models import Categoria, Jogo, Avaliacao


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome')
    search_fields = ('nome',)


@admin.register(Jogo)
class JogoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'plataforma', 'status', 'categoria', 'criado_em')
    list_filter = ('status', 'categoria')
    search_fields = ('nome', 'plataforma')


@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = ('id', 'jogo', 'nota', 'data_avaliacao')
    list_filter = ('nota',)
    search_fields = ('jogo__nome', 'comentario')