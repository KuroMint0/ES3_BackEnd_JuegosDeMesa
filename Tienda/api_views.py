from rest_framework import generics, permissions
from .models import Categoria, Juego
from .serializers import CategoriaSerializer, JuegoSerializer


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