from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome


class Jogo(models.Model):
    STATUS_CHOICES = [
        ('quero_jogar', 'Quero jogar'),
        ('jogando', 'Jogando'),
        ('zerado', 'Zerado'),
    ]

    nome = models.CharField(max_length=150)
    descricao = models.TextField()
    plataforma = models.CharField(max_length=100)
    imagem_url = models.URLField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='quero_jogar')
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='jogos')
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome


class Avaliacao(models.Model):
    jogo = models.ForeignKey(Jogo, on_delete=models.CASCADE, related_name='avaliacoes')
    nota = models.PositiveIntegerField(validators=[MinValueValidator(0), MaxValueValidator(10)])
    comentario = models.TextField()
    data_avaliacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.jogo.nome} - Nota {self.nota}'