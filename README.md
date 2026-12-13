# Evaluación 3 y 4- Back End - Tienda de juegos de mesa

## Integrantes

> - Alexis Sepúlveda
> - Christopher Cortés

## Contexto

Una **tienda de juegos de mesa** quiere publicar su catálogo en línea y recibir pedidos para retiro en tienda. El personal carga
las categorías y los juegos, con la imagen de la caja, desde el panel de administración. Las personas recorren el catálogo, eligen
un juego y hacen su pedido desde el sitio, sin necesidad de crear una cuenta.

## Despliegue en producción

* **URL pública:** `https://KuroMint0.pythonanywhere.com/`
* **Panel de administración:** `https://KuroMint0.pythonanywhere.com/admin/`
* **API pública de juegos:** `https://KuroMint0.pythonanywhere.com/api/juegos/`

## Tecnologías utilizadas

* Python 3.12+ / Django
* Django REST Framework (`djangorestframework`)
* Autenticación JWT (`djangorestframework-simplejwt`)
* Pillow (`pillow`) para gestión de imágenes
* SQLite (`db.sqlite3`)

## Instalación y ejecución en local

### 1. Clonar el repositorio

```bash
git clone [https://github.com/KuroMint0/ES3_BackEnd_JuegosDeMesa.git](https://github.com/KuroMint0/ES3_BackEnd_JuegosDeMesa.git)
cd ES3_BackEnd_JuegosDeMesa
```

### 2. Crear y activar el entorno virtual

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

### 3. Instalar las dependencias y realizar las migraciones de la BD

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py cargar_datos_prueba
```

### 4. Iniciar el servidor de desarrollo

```bash
python manage.py runserver
```

Para visualizar la tienda se debe abrir <http://127.0.0.1:8000/> y <http://127.0.0.1:8000/admin/> para abrir el panel de administrador.

## Variables de entorno

El archivo `.env.example` define las variables utilizadas para separar la configuración local de producción:

* `DJANGO_SECRET_KEY`: clave criptográfica de Django.
* `DJANGO_DEBUG`: `True` en desarrollo local, `False` en producción.
* `DJANGO_ALLOWED_HOSTS`: dominios autorizados separados por coma (ej. `tu_usuario.pythonanywhere.com`).
* `DJANGO_CSRF_TRUSTED_ORIGINS`: orígenes HTTPS confiables separados por coma (ej. `https://tu_usuario.pythonanywhere.com`).

## Credenciales de prueba

| Rol | Usuario | Contraseña | Permisos |
| :--- | :--- | :--- | :--- |
| Staff / Admin | `admin` | `Inacap.2026` | Panel `/admin/` y `PATCH /api/juegos/<id>/` |
| Cliente 1 | `cliente1` | `Inacap.2026` | Tienda web, historial y API de pedidos propios |
| Cliente 2 | `cliente2` | `Inacap.2026` | Tienda web, historial y API de pedidos propios |

## Endpoints de la API REST

### 1. Endpoints públicos (`AllowAny`)

* `GET /api/categorias/` — Lista todas las categorías disponibles.
* `GET /api/juegos/` — Lista únicamente los juegos disponibles (`is_disponible=True`). Admite filtros opcionales `?categoria=<id>` y `?buscar=<texto>`.
* `GET /api/juegos/<id>/` — Devuelve el detalle de un juego disponible (`404` si no existe o no está disponible).

### 2. Autenticación JWT

* `POST /api/token/` — Entrega el par de tokens `access` (vigencia: 30 minutos) y `refresh` (vigencia: 1 día):
  ```json
  {
    "username": "cliente1",
    "password": "Inacap.2026"
  }
  ```
* `POST /api/token/refresh/` — Renueva el token `access`:
  ```json
  {
    "refresh": "<refresh_token>"
  }
  ```

### 3. Endpoints privados (`Authorization: Bearer <access_token>`)

* `GET /api/pedidos/` — Lista los pedidos pertenecientes al usuario autenticado (`401` sin token).
* `POST /api/pedidos/` — Crea un pedido asociado al usuario dueño del token, valida rango (`1` a `5` unidades), stock y disponibilidad, y descuenta stock atómicamente:
  ```json
  {
    "juego": 1,
    "telefono": "+56912345678",
    "cant_unidades": 2
  }
  ```
* `GET /api/pedidos/<id>/` — Devuelve el detalle de un pedido propio (`404` si pertenece a otro usuario).
* `PATCH /api/juegos/<id>/` — Exclusivo para usuarios `is_staff=True` (`401` sin token, `403` para clientes normales). Permite actualizar `precio`, `stock` e `is_disponible`:
  ```json
  {
    "precio": 34990,
    "stock": 10,
    "is_disponible": true
  }
  ```
