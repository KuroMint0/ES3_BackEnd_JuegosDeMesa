import uuid
from django.db import transaction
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
    telefono = serializers.CharField(
        max_length=15,
        allow_blank=True,
        default="",
    )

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

    def validate_cant_unidades(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("La cantidad de unidades debe estar entre 1 y 5.")
        return value

    def validate(self, attrs):
        juego = attrs.get("juego")
        cantidad = attrs.get("cant_unidades")

        if not juego.is_disponible:
            raise serializers.ValidationError({"juego": "El juego no está disponible para la venta."})
        if juego.stock <= 0:
            raise serializers.ValidationError({"juego": "El juego está agotado."})
        if cantidad > juego.stock:
            raise serializers.ValidationError({"cant_unidades": f"Solo existen {juego.stock} unidades disponibles de este juego."})
        return attrs

    def create(self, validated_data):
        request = self.contexto["request"]
        usuario = request.user
        juego = validated_data["juego"]
        cantidad = validated_data["cant_unidades"]
        telefono = validated_data.get("telefono", "").strip()

        with transaction.atomic():
            juego_bloqueado = Juego.objects.select_for_update().get(pk=juego.pk)

            if not juego_bloqueado.is_disponible:
                raise serializers.ValidationError({"juego": "El juego no está disponible para la venta."})
            if juego_bloqueado.stock <= 0:
                raise serializers.ValidationError({"juego": "El juego está agotado."})
            if cantidad > juego_bloqueado.stock:
                raise serializers.ValidationError({"cant_unidades": f"Solo existen {juego_bloqueado.stock} unidades disponibles de este juego."})

            pedido = Pedido.objects.create(
                usuario=usuario,
                cod_identificacion=f"P-{uuid.uuid4().hex[:8].upper()}",
                nombre_cliente=usuario.first_name.strip() or usuario.username,
                correo=usuario.email,
                telefono=telefono,
                cant_unidades=cantidad,
                juego=juego_bloqueado,
            )

            juego_bloqueado.stock -= cantidad
            juego_bloqueado.save(update_fields=["stock"])

        return pedido


class JuegoStaffPatchSerializer(serializers.ModelSerializer):
    categoria = serializers.CharField(source='categoria.nombre', read_only=True)
    agotado = serializers.SerializerMethodField()

    class Meta:
        model = Juego
        fields = [
            "id",
            "nombre",
            "precio",
            "stock",
            "agotado",
            "is_disponible",
            "categoria",
        ]
        read_only_fields = ["id", "nombre", "categoria", "agotado"]

    def get_agotado(self, obj):
        return obj.stock == 0

