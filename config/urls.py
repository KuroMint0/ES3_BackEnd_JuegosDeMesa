from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path
from django.conf.urls.static import static
from django.conf import settings

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from Tienda import views, api_views

urlpatterns = [
    #Ruta Admin
    path('admin/', admin.site.urls),

    #Rutas de la app Tienda
    path("", views.catalogo, name="catalogo"),
    path("juegos/<int:juego_id>/", views.detalle_juego, name="detalle_juego"),
    path("pedidos/<int:pedido_id>/", views.comprobante, name="comprobante"),
    path("registro/", views.registro, name="registro"),
    path("login/",
        auth_views.LoginView.as_view(template_name="Tienda/login.html", redirect_authenticated_user=True), name="login",),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("mis-pedidos/", views.mis_pedidos, name="mis_pedidos"),

    #Rutas API
    path("api/categorias/", api_views.CategoriaListAPIView.as_view(), name="api_categorias"),
    path("api/juegos/", api_views.JuegoListAPIView.as_view(), name="api_juegos"),
    path("api/juegos/<int:pk>/", api_views.JuegoDetailAPIView.as_view(), name="api_juego_detalle"),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/pedidos/", api_views.PedidoListAPIView.as_view(), name="api_pedidos"),
    path("api/pedidos/<int:pk>/", api_views.PedidoDetailAPIView.as_view(), name="api_pedido_detalle"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

