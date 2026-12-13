from rest_framework import generics, permissions
from .models import Categoria, Juego, Pedido
from .serializers import CategoriaSerializer, JuegoSerializer, PedidoSerializer


class CategoriaListAPIView(generics.ListAPIView):
    queryset = Categoria.objects.all().order_by("id")
    serializer_class = CategoriaSerializer
    permission_classes = [permissions.AllowAny]


class JuegoListAPIView(generics.ListAPIView):
    serializer_class = JuegoSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = Juego.objects.select_related("categoria").filter(is_disponible=True)
        categoria = self.request.query_params.get("categoria")
        buscar = self.request.query_params.get("buscar")

        if categoria:
            if categoria.isdigit():
                queryset = queryset.filter(categoria_id=int(categoria))
            else:
                queryset = queryset.none()

        if buscar:
            queryset = queryset.filter(nombre__icontains=buscar.strip())

        return queryset


class JuegoDetailAPIView(generics.RetrieveAPIView):
    serializer_class = JuegoSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        return Juego.objects.select_related("categoria").filter(is_disponible=True)


class PedidoListAPIView(generics.ListCreateAPIView):
    serializer_class = PedidoSerializer
    permission_classes = [permissions.IsAuthenticated]
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        return (Pedido.objects.filter(usuario=self.request.user).select_related("juego").order_by("-fecha_pedido", "-id"))


class PedidoDetailAPIView(generics.RetrieveAPIView):
    serializer_class = PedidoSerializer
    permission_classes = [permissions.IsAuthenticated]
    http_method_names = ["get", "head", "options"]

    def get_queryset(self):
        return Pedido.objects.filter(usuario=self.request.user).select_related("juego")