from rest_framework import generics, permissions
from .models import Categoria, Juego, Pedido
from .serializers import CategoriaSerializer, JuegoSerializer, PedidoSerializer, JuegoStaffPatchSerializer


class CategoriaListAPIView(generics.ListAPIView):
    queryset = Categoria.objects.all().order_by("id")
    serializer_class = CategoriaSerializer
    permission_classes = [permissions.AllowAny]


class JuegoListAPIView(generics.ListAPIView):
    serializer_class = JuegoSerializer
    permission_classes = [permissions.AllowAny]
    http_method_names = ["get", "head", "options"]

    def get_queryset(self):
        user = self.request.user
        queryset = Juego.objects.select_related("categoria").order_by("id")
        if not (user and user.is_authenticated and user.is_staff):
            queryset = queryset.filter(is_disponible=True)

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


class JuegoDetailAPIView(generics.RetrieveUpdateAPIView):
    http_method_names = ["get", "patch", "head", "options"]

    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]

    def get_serializer_class(self):
        if self.request.method == "PATCH":
            return JuegoStaffPatchSerializer
        return JuegoSerializer

    def get_queryset(self):
        user = self.request.user
        queryset = Juego.objects.select_related("categoria")
        if user and user.is_authenticated and user.is_staff:
            return queryset
        return queryset.filter(is_disponible=True)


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

