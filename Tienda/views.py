import uuid
from django.contrib.auth import login
from django.contrib.auth.views import redirect_to_login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from Tienda.forms import formularioPedidos, formularioRegistro
from .models import Categoria, Juego, Pedido

def registro(request):
    if request.user.is_authenticated:
        return redirect("catalogo")

    if request.method == "POST":
        form = formularioRegistro(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect("catalogo")
    else:
        form = formularioRegistro()

    return render(request, "Tienda/registro.html", {"form": form})

def _formatear_pesos(valor):
    return f"${valor:,}".replace(",", ".")

def catalogo(request):
    juegos = Juego.objects.select_related("categoria").filter(is_disponible=True)
    busqueda = request.GET.get("q", "")
    categoria_seleccionada = request.GET.get("categoria", "")

    if busqueda:
        juegos = juegos.filter(nombre__icontains=busqueda)
    if categoria_seleccionada.isdigit():
        juegos = juegos.filter(categoria_id=int(categoria_seleccionada))

    for juego in juegos:
        juego.precio_formateado = _formatear_pesos(juego.precio)

    return render(
        request,
        "Tienda/catalogo.html",
        {
            "juegos": juegos,
            "categorias": Categoria.objects.all(),
            "busqueda": busqueda,
            "categoria_seleccionada": categoria_seleccionada,
        },
    )

def detalle_juego(request, juego_id):
    juego = get_object_or_404(
        Juego.objects.select_related("categoria"),
        pk=juego_id,
        is_disponible=True,
    )

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        form = formularioPedidos(request.POST, juego=juego)
        if form.is_valid():
            with transaction.atomic():
                juego_bloqueado = Juego.objects.select_for_update().get(pk=juego.pk)
                cantidad = form.cleaned_data["cant_unidades"]

                if not juego_bloqueado.is_disponible or juego_bloqueado.stock <= 0:
                    form.add_error(
                        None,
                        "Lo sentimos, este juego ya no está disponible.",
                    )
                elif cantidad > juego_bloqueado.stock:
                    form.add_error(
                        "cant_unidades",
                        f"Solo hay {juego_bloqueado.stock} unidades disponibles.",
                    )
                else:
                    pedido = form.save(commit=False)
                    pedido.usuario = request.user
                    pedido.nombre_cliente = (request.user.first_name or request.user.username)
                    pedido.correo = request.user.email
                    pedido.juego = juego_bloqueado
                    pedido.cod_identificacion = f"P-{uuid.uuid4().hex[:8].upper()}"
                    pedido.save()

                    juego_bloqueado.stock -= cantidad
                    juego_bloqueado.save(update_fields=["stock"])

                    return redirect("comprobante", pedido_id=pedido.id)
    else:
        form = formularioPedidos(juego=juego)


    return render(
        request,
        "Tienda/detalle_juego.html",
        {
            "juego": juego,
            "form": form,
            "precio_formateado": _formatear_pesos(juego.precio),
        },
    )

@login_required
def comprobante(request, pedido_id):
    pedido = get_object_or_404(
        Pedido.objects.select_related("juego"),
        pk=pedido_id,
        usuario=request.user,
    )
    total = pedido.cant_unidades * pedido.juego.precio
    return render(
        request,
        "Tienda/comprobante.html",
        {
            "pedido": pedido,
            "total_formateado": _formatear_pesos(total),
        },
    )

@login_required
def mis_pedidos(request):
    pedidos = (
        Pedido.objects.filter(usuario=request.user)
        .select_related("juego")
        .order_by("-fecha_pedido", "-id")
    )

    for pedido in pedidos:
        pedido.total_formateado = _formatear_pesos(pedido.cant_unidades * pedido.juego.precio)

    return render(request, "Tienda/mis_pedidos.html", {"pedidos": pedidos},)