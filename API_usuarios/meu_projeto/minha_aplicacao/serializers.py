from rest_framework import serializers
from .models import PerfilUsuario
from django.contrib.auth.models import User  # Corrigido de 'Usuario' para 'User '

class PerfilUsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = PerfilUsuario
        fields = ['usuario', 'biografia', 'idade', 'telefone', 'endereco', 'escolaridade', 'quantidade_pets']  # Corrigidos os nomes dos campos
        read_only_fields = ['usuario']  # Corrigido de 'Usuario' para 'usuario'

class UsuarioSerializer(serializers.ModelSerializer):  # Corrigido de 'Modelserializer' para 'ModelSerializer'
    class Meta:
        model = User  # Corrigido de 'Usuario' para 'User '
        fields = ['id', 'username', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):  # Corrigido de 'criar' para 'create' e 'dados_validados' para 'validated_data'
        usuario = User(**validated_data)  # Corrigido de 'Usuario' para 'usuario'
        usuario.set_password(validated_data['password'])
        usuario.save()
        return usuario