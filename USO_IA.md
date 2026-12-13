# Uso de Inteligencia Artificial en el Proyecto

---

## Evaluación 3 — Catálogo, reservas y control de stock

### 1. Qué herramientas de IA se usaron

* **GitHub Copilot:** Utilizado directamente en el entorno de desarrollo (IDE) para la asistencia en la escritura de los templates y el `styles.css`.
* **Google Gemini:** Utilizado como copiloto de programación y guía técnico para el diseño lógico, auditoría de requerimientos y resolución de errores durante la implementación del backend.

### 2. Para qué se usaron

* **Generación y maquetación de interfaz (GitHub Copilot):**
  * Acelerar la creación de la estructura HTML semántica y la herencia de plantillas en Django (`{% extends %}`, `{% block %}`).
  * Sugerir reglas de diseño responsivo, variables CSS, grillas (`CSS Grid`) y estilos visuales consistentes para las tarjetas, formularios y comprobantes.

* **Copiloto de programación, guía lógica y depuración (Google Gemini):**
  * Contrastar el avance del proyecto contra la pauta de requerimientos funcionales para identificar qué flujos faltaban por construir.
  * Orientar sobre cómo estructurar las funciones, formularios y validaciones en Django (sin entregar la solución final cerrada, sino guiando el paso a paso de qué métodos sobreescribir y dónde ubicar cada lógica).
  * Explicar conceptos clave de integridad de datos, como el uso de transacciones atómicas (`transaction.atomic()`), validación personalizada en `ModelForm` y el patrón *Post/Redirect/Get* (PRG) para evitar pedidos duplicados.
  * Interpretar *tracebacks* y guiar en la depuración de excepciones (`TypeError`, `AttributeError`, `NoReverseMatch`) y configuraciones del panel administrativo.

### 3. En qué partes del proyecto se aplicaron

#### Frontend y Estilos (GitHub Copilot)
* **`templates/Tienda/base.html`:** Estructura base del sitio, barra de navegación y enlaces globales.
* **`templates/Tienda/catalogo.html`:** Grilla de productos, formulario de filtros por nombre/categoría y etiquetas de estado (*Agotado*).
* **`templates/Tienda/detalle_juego.html`:** Vista de detalle del producto, ficha técnica y estructura base del formulario de reserva.
* **`templates/Tienda/comprobante.html`:** Diseño del resumen de confirmación del pedido mediante listas de definición (`<dl>`).
* **`static/styles.css`:** Hoja de estilos completa, incluyendo variables de color, diseño adaptativo (`@media`), tarjetas de productos y estilos de botones/inputs.

#### Backend, Administración y Validaciones (Google Gemini)
* **`Tienda/forms.py`:** Orientación sobre cómo armar `formularioPedidos` (`ModelForm`), cómo inyectar dinámicamente la instancia del juego mediante `__init__` y cómo estructurar el método `clean_cant_unidades` para validar rangos y disponibilidad de stock.
* **`Tienda/views.py`:** Guía sobre la arquitectura del flujo `POST` en `detalle_juego`, los pasos para descontar el stock de forma segura dentro de una transacción, la generación de IDs únicos y el uso correcto de `redirect` hacia el comprobante.
* **`Tienda/admin.py`:** Revisión diagnóstica para detectar inconsistencias entre los nombres de campos del modelo `Pedido` y las configuraciones de búsqueda (`search_fields`) y listado (`list_display`).
* **`templates/Tienda/detalle_juego.html` y `static/styles.css`:** Orientación sobre cómo conectar los campos del `ModelForm` con las etiquetas del template existente para conservar la estética y mostrar mensajes de error de validación.


---


## Evaluación 4 — Cuentas de usuario, API REST con JWT y despliegue

### 1. Qué herramientas de IA se usaron

* **Google Gemini:** Utilizada como guía técnica, consulta de arquitectura y apoyo en depuración por los integrantes del equipo (`KuroMint0` y `crimaxi`).

### 2. Para qué y en qué partes se utilizó como apoyo

1. **Planificación del trabajo colaborativo en Git:**
   * Orientación sobre cómo dividir los requerimientos de la evaluación en commits atómicos repartidos equitativamente entre `KuroMint0` y `crimaxi`.

2. **Cuentas de usuario y pedidos en la tienda web (`Tienda/forms.py`, `Tienda/models.py`, `Tienda/views.py`, `templates/Tienda/`):**
   * Explicación del ciclo interno de validación de formularios en Django (`full_clean()` y métodos `clean_<campo>`) para implementar la verificación de correo único (`clean_email`).
   * Guía sobre cómo vincular `Pedido` con `AUTH_USER_MODEL`, proteger vistas con `@login_required` y filtrar consultas por `request.user` para devolver `404` ante comprobantes ajenos.

3. **API REST con Django REST Framework y JWT (`Tienda/serializers.py`, `Tienda/api_views.py`, `config/settings.py`, `config/urls.py`):**
   * Orientación sobre cómo estructurar serializers y vistas genéricas (`ListAPIView`, `RetrieveAPIView`, `ListCreateAPIView`, `RetrieveUpdateAPIView`) para separar los endpoints públicos de los privados.
   * Explicación de cómo configurar `djangorestframework-simplejwt` con vigencia de 30 minutos para el token `access`, cómo asegurar el descuento atómico de stock (`transaction.atomic` y `select_for_update`) y cómo aplicar permisos dinámicos (`AllowAny` en `GET` e `IsAdminUser` en `PATCH`).

4. **Depuración, pruebas de endpoints y despliegue en PythonAnywhere:**
   * Apoyo para diagnosticar errores puntuales durante el desarrollo (convención de nombres en `clean_email`, `self.context` en serializers, configuración de `MEDIA_ROOT` y permisos en `PATCH`).
   * Guía sobre cómo probar los códigos de estado HTTP (`200`, `201`, `400`, `401`, `403`, `404`, `405`) desde PowerShell usando `Invoke-RestMethod` y `curl.exe`.
   * Instrucciones paso a paso para externalizar variables de entorno (`os.environ.get`), crear el comando `cargar_datos_prueba` y configurar el entorno virtual, el archivo WSGI y los archivos estáticos/media en PythonAnywhere.
