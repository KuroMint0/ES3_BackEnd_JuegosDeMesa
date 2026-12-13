from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path
from django.conf.urls.static import static
from django.conf import settings

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from Tienda import views, api_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.catalogo, name="catalogo"),
    path("juegos/<int:juego_id>/", views.detalle_juego, name="detalle_juego"),
    path("pedidos/<int:pedido_id>/", views.comprobante, name="comprobante"),
    path("registro/", views.registro, name="registro"),
    path("login/",
        auth_views.LoginView.as_view(template_name="Tienda/login.html", redirect_authenticated_user=True), name="login",),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("mis-pedidos/", views.mis_pedidos, name="mis_pedidos"),
    path("api/categorias/", api_views.CategoriaListAPIView.as_view(), name="api_categorias"),
    path("api/juegos/", api_views.JuegoListAPIView.as_view(), name="api_juegos"),
    path("api/juegos/<int:pk>/", api_views.JuegoDetailAPIView.as_view(), name="api_juego_detalle"),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

