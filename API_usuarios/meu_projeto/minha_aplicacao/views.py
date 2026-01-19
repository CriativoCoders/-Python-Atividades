from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import PerfilUsuario  # Corrigido de UserProfile para PerfilUsuario
from .serializers import PerfilUsuarioSerializer  # Corrigido para remover o espaço
from rest_framework.permissions import IsAuthenticated

class PerfilUsuarioViewSet(viewsets.ModelViewSet):
    queryset = PerfilUsuario.objects.all()  # Corrigido de UserProfile para PerfilUsuario
    serializer_class = PerfilUsuarioSerializer  # Corrigido para usar o nome correto do serializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)  # Corrigido de 'user' para 'usuario'