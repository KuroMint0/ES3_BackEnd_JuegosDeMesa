import uuid
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from Tienda.models import Categoria, Juego, Pedido


class Command(BaseCommand):
    help = "Crea usuarios de prueba (admin, cliente1, cliente2) y datos iniciales idempotentes."

    def handle(self, *args, **options):
        admin_user, _ = User.objects.get_or_create(
            username="admin",
            defaults={
                "first_name": "Administrador",
                "email": "admin@tienda.cl",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.set_password("Inacap.2026")
        admin_user.save()

        cliente1, _ = User.objects.get_or_create(
            username="cliente1",
            defaults={
                "first_name": "Cliente Uno",
                "email": "cliente1@tienda.cl",
            },
        )
        cliente1.set_password("Inacap.2026")
        cliente1.save()

        cliente2, _ = User.objects.get_or_create(
            username="cliente2",
            defaults={
                "first_name": "Cliente Dos",
                "email": "cliente2@tienda.cl",
            },
        )
        cliente2.set_password("Inacap.2026")
        cliente2.save()

        if Categoria.objects.count() == 0:
            for nombre in ("Estrategia", "Familiar", "Cartas", "Cooperativos"):
                Categoria.objects.get_or_create(nombre=nombre)

        juego_disponible = Juego.objects.filter(is_disponible=True, stock__gt=0).first()
        if juego_disponible and not Pedido.objects.filter(usuario=cliente1).exists():
            Pedido.objects.create(
                usuario=cliente1,
                cod_identificacion=f"P-{uuid.uuid4().hex[:8].upper()}",
                nombre_cliente=cliente1.first_name or cliente1.username,
                correo=cliente1.email,
                telefono="+56912345678",
                cant_unidades=1,
                juego=juego_disponible,
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Datos de prueba listos: admin, cliente1 y cliente2 (clave: Inacap.2026)."
            )
        )