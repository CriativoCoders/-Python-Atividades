from django.db import models
from django.contrib.auth.models import User  # Corrigido de 'Usuario' para 'User '

# Create your models here.

class PerfilUsuario(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)  # Relação de um para um; se o usuário for excluído, o perfil também será excluído
    biografia = models.TextField(blank=True)  # Corrigido de 'Bibiografia' para 'biografia'
    idade = models.PositiveIntegerField(null=True, blank=True)  # Corrigido de 'PositiveIntergerField' para 'PositiveIntegerField'
    telefone = models.CharField(max_length=15, blank=True)  # Corrigido de 'Telefone' para 'telefone'
    endereco = models.TextField(blank=True)  # Corrigido de 'Endereco' para 'endereco'
    escolaridade = models.CharField(max_length=50, blank=True)  # Corrigido de 'Escolaridade' para 'escolaridade'
    quantidade_pets = models.PositiveIntegerField(default=0)  # Corrigido de 'PositiveIntergerField' para 'PositiveIntegerField'

    def __str__(self):
        return self.usuario.username 