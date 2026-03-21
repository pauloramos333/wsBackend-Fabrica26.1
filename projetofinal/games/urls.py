from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('categorias/', views.lista_categorias, name='lista_categorias'),
    path('categorias/nova/', views.criar_categoria, name='criar_categoria'),
    path('categorias/<int:id>/editar/', views.editar_categoria, name='editar_categoria'),
    path('categorias/<int:id>/excluir/', views.excluir_categoria, name='excluir_categoria'),

    path('jogos/', views.lista_jogos, name='lista_jogos'),
    path('jogos/novo/', views.criar_jogo, name='criar_jogo'),
    path('jogos/<int:id>/editar/', views.editar_jogo, name='editar_jogo'),
    path('jogos/<int:id>/excluir/', views.excluir_jogo, name='excluir_jogo'),


    path('avaliacoes/', views.lista_avaliacoes, name='lista_avaliacoes'),
    path('avaliacoes/nova/', views.criar_avaliacao, name='criar_avaliacao'),
    path('avaliacoes/<int:id>/editar/', views.editar_avaliacao, name='editar_avaliacao'),
    path('avaliacoes/<int:id>/excluir/', views.excluir_avaliacao, name='excluir_avaliacao'),

    path('explorar-jogos', views.explorar_jogos, name='explorar_jogos'),

]