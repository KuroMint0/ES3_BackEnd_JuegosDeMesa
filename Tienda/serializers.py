from rest_framework import serializers
from .models import Categoria, Juego

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']

class JuegoSerializer(serializers.ModelSerializer):
    categoria = serializers.CharField(source='categoria.nombre', read_only=True)
    categoria_id = serializers.IntegerField(source='categoria.id', write_only=True)
    agotado = serializers.SerializerMethodField()
    imagen = serializers.ImageField(read_only=True)

    class Meta:
        model = Juego
        fields = [
            "id",
            "nombre",
            "descripcion",
            "precio",
            "cant_jugadores",
            "edad_min",
            "stock",
            "agotado",
            "is_disponible",
            "categoria_id",
            "categoria",
            "imagen",
        ]

    def get_agotado(self, obj):
        return obj.stock == 0