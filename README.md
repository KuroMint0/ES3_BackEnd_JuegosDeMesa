# Evaluación 3 y 4- Back End - Tienda de juegos de mesa

## Integrantes

> - Alexis Sepúlveda
> - Christopher Cortés

## Contexto

Una **tienda de juegos de mesa** quiere publicar su catálogo en línea y recibir pedidos para retiro en tienda. El personal carga
las categorías y los juegos, con la imagen de la caja, desde el panel de administración. Cualquier persona puede recorrer el
catálogo, pero para hacer un pedido debe crear una cuenta e iniciar sesión.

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
git clone https://github.com/KuroMint0/ES3_BackEnd_JuegosDeMesa.git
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

| Rol | Usuario | Contraseña | Grupo | Staff | Superusuario |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Admin | `admin` | `Inacap.2026` | Ninguno | Sí | Sí |
| Bodega | `bodega` | `Inacap.2026` | Bodega | Sí | No |
| Cliente 1 | `cliente1` | `Inacap.2026` | Ninguno | No | No |
| Cliente 2 | `cliente2` | `Inacap.2026` | Ninguno | No | No |

## Endpoints de la API REST

Para los ejemplos:

```bash
BASE=https://kuromint0.pythonanywhere.com
ACCESS=<token_de_acceso>
```

| Método | Ruta | Token | Ejemplo de petición |
| :--- | :--- | :--- | :--- |
| GET | `/api/categorias/` | No | `curl $BASE/api/categorias/` |
| GET | `/api/juegos/` | No | `curl "$BASE/api/juegos/?categoria=2&buscar=catan"` |
| GET | `/api/juegos/<id>/` | No (404 si no existe o no está disponible) | `curl $BASE/api/juegos/1/` |
| POST | `/api/token/` | No | `curl -X POST $BASE/api/token/ -H "Content-Type: application/json" -d '{"username":"cliente1","password":"Inacap.2026"}'` |
| POST | `/api/token/refresh/` | No (se envía el refresh) | `curl -X POST $BASE/api/token/refresh/ -H "Content-Type: application/json" -d '{"refresh":"<refresh_token>"}'` |
| GET | `/api/pedidos/` | Sí | `curl $BASE/api/pedidos/ -H "Authorization: Bearer $ACCESS"` |
| GET | `/api/pedidos/<id>/` | Sí (404 si es de otra cuenta) | `curl $BASE/api/pedidos/1/ -H "Authorization: Bearer $ACCESS"` |
| POST | `/api/pedidos/` | Sí | `curl -X POST $BASE/api/pedidos/ -H "Authorization: Bearer $ACCESS" -H "Content-Type: application/json" -d '{"juego":1,"telefono":"+56912345678","cant_unidades":2}'` |
| PATCH | `/api/juegos/<id>/` | Sí, solo staff (403 para el resto) | `curl -X PATCH $BASE/api/juegos/1/ -H "Authorization: Bearer $ACCESS" -H "Content-Type: application/json" -d '{"precio":34990,"stock":10,"is_disponible":true}'` |

- El token de acceso dura 30 minutos y el de renovación, 1 día.
- Sin token, o con un token vencido, las rutas privadas responden 401.
- Un pedido inválido (cantidad fuera de 1 a 5, sin stock o juego no disponible) responde 400 con un mensaje.
- Ninguna ruta permite eliminar: `DELETE` responde 405.
