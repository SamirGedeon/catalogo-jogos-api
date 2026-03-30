from django.db import models

class Jogo(models.Model):

    STATUS_CHOICES = [
        ('jogando', 'Jogando'),
        ('zerado', 'Zerado'),
        ('quero_jogar', 'Quero Jogar'),
    ]

    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    genero = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    nota = models.FloatField()
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome