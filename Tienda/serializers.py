from rest_framework import serializers
from .models import Categoria, Juego, Pedido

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

class PedidoSerializer(serializers.ModelSerializer):
    juego_nombre = serializers.CharField(source='juego.nombre', read_only=True)
    total = serializers.SerializerMethodField()

    class Meta:
        model = Pedido
        fields = [
            "id",
            "cod_identificacion",
            "juego",
            "juego_nombre",
            "nombre_cliente",
            "correo",
            "telefono",
            "cant_unidades",
            "total",
            "fecha_pedido",
        ]
        read_only_fields = [
            "id",
            "cod_identificacion",
            "juego_nombre",
            "nombre_cliente",
            "correo",
            "total",
            "fecha_pedido",
        ]

    def get_total(self, obj):
        return obj.cant_unidades * obj.juego.precio