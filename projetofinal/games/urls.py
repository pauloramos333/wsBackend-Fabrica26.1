from django.urls import path
from . import views
from . import api_views
from rest_framework.authtoken.views import obtain_auth_token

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



    path('api/token/', obtain_auth_token, name='api_token'),
    path('api/categorias/', api_views.CategoriaListCreateAPIView.as_view(), name='api_categorias'),
    path('api/categorias/<int:pk>/', api_views.CategoriaRetrieveUpdateDestroyAPIView.as_view(), name='api_categoria_detail'),

    path('api/jogos/', api_views.JogoListCreateAPIView.as_view(), name='api_jogos'),
    path('api/jogos/<int:pk>/', api_views.JogoRetrieveUpdateDestroyAPIView.as_view(), name='api_jogo_detail'),

    path('api/avaliacoes/', api_views.AvaliacaoListCreateAPIView.as_view(), name='api_avaliacoes'),
    path('api/avaliacoes/<int:pk>/', api_views.AvaliacaoRetrieveUpdateDestroyAPIView.as_view(), name='api_avaliacao_detail'),

]