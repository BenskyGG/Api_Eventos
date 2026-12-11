from django.contrib.auth import password_validation
from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Categoria, Etiqueta, Evento


# ------------------------------------------------------------ usuarios
class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class RegistroSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=False, allow_blank=True)
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'password2']

    def validate_password(self, value):
        # Aplica los validadores de Django (largo, claves comunes, solo números...).
        password_validation.validate_password(value)
        return value

    def validate(self, datos):
        if datos['password'] != datos['password2']:
            raise serializers.ValidationError({'password2': ['Las contraseñas no coinciden.']})
        return datos

    def create(self, validated_data):
        validated_data.pop('password2')
        # create_user guarda la contraseña cifrada (hash), nunca en texto plano.
        return User.objects.create_user(**validated_data)


# ------------------------------------------------------------ categorías y etiquetas
class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']


class EtiquetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etiqueta
        fields = ['id', 'nombre']


# ------------------------------------------------------------ eventos
class EventoSerializer(serializers.ModelSerializer):
    titulo = serializers.CharField(min_length=3, max_length=200)
    descripcion = serializers.CharField(min_length=10)
    lugar = serializers.CharField(max_length=150)

    # Entrada y salida como ids. Un id inexistente produce un 400 automático.
    categoria = serializers.PrimaryKeyRelatedField(
        queryset=Categoria.objects.all(), allow_null=True, required=False
    )
    etiquetas = serializers.PrimaryKeyRelatedField(
        queryset=Etiqueta.objects.all(), many=True, required=False
    )

    # Solo salida: los datos completos.
    categoria_detalle = CategoriaSerializer(source='categoria', read_only=True)
    etiquetas_detalle = EtiquetaSerializer(source='etiquetas', many=True, read_only=True)

    # Solo lectura: si el cliente lo envía, se ignora. Siempre sale del token.
    organizador = serializers.CharField(source='organizador.username', read_only=True)

    class Meta:
        model = Evento
        fields = [
            'id', 'titulo', 'descripcion', 'lugar',
            'categoria', 'categoria_detalle',
            'etiquetas', 'etiquetas_detalle',
            'organizador',
        ]