# Agenda de Eventos — Instrucciones para utilizar la API

1. Crear el entorno virtual

Windows (PowerShell o CMD):


```bash
python -m venv venv
venv\Scripts\activate
```

Mac / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```
Cuando está activo, verás (venv) al inicio de la línea de la terminal.

2. Instalar las dependencias

```bash
pip install -r requirements.txt
```

Instala Django, Django REST Framework, SimpleJWT y django-cors-headers.

3. Crear la base de datos

```bash
python manage.py migrate
```
Crea el archivo db.sqlite3 con todas las tablas. No hay que instalar ni configurar nada más.

4. Ejecutar la API
```bash
python manage.py runserver
```
La API queda en: http://127.0.0.1:8000/api/v1/

Para comprobar que responde, abre http://127.0.0.1:8000/api/v1/categorias/ en el navegador: debe mostrar [].

Para detener el servidor: Ctrl + C.

5. Conectar con el front

El front (Frontend_Eventos) va en otra carpeta, al lado de este proyecto, y no se modifica. En una segunda terminal:

```bash
cd Frontend_Eventos
npm install
copy env.local.example .env.local
npm run dev
```

(En Mac / Linux usa cp en lugar de copy.)

Abre en el navegador: http://localhost:3000

Usa localhost:3000 o 127.0.0.1:3000. La dirección Network que muestra la terminal no funciona, porque la API solo acepta esos dos orígenes.

La API y el front deben estar encendidos al mismo tiempo.

6. Verificar que cumple el contrato

Con la API y el front encendidos, abre http://localhost:3000/diagnostico y pulsa Ejecutar verificación.

También se puede ejecutar por consola, desde la carpeta del front:

```bash
npm run verificar -- http://127.0.0.1:8000/api/v1
```
Resultado esperado: 56/56 verificaciones y 50 / 50 puntos del bloque A.

Durante la verificación aparecen errores 400, 401, 403, 404 y 409 en la consola del navegador. Son esperados: el verificador los provoca a propósito.

Datos de prueba

No hay script de carga. Hay dos formas de tener datos:

Desde el front: crea una cuenta en /registro y luego categorías y eventos desde la aplicación.
Con el verificador: crea sus propios datos y al terminar elimina los eventos y categorías (los usuarios y las etiquetas quedan en la base).

Para tener una base limpia, borra db.sqlite3 y ejecuta de nuevo python manage.py migrate.

Estructura del proyecto
manage.py
requirements.txt
config/
├── settings.py        Configuración: DRF, JWT, CORS
└── urls.py            Ruta base /api/v1/ y 404 en JSON
eventos/
├── models.py          Categoria, Etiqueta y Evento
├── serializers.py     Conversión a JSON y validaciones
├── views.py           Lógica de cada endpoint
├── permissions.py     Solo el organizador modifica su evento
├── pagination.py      Paginación del listado de eventos
└── urls.py            Rutas de los endpoints