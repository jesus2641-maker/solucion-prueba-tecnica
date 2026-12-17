# Sistema de gestión de solicitudes internas

Aplicación web sencilla para registrar y dar seguimiento a las solicitudes internas de la empresa, que antes llegaban por mensajes y correos y era difícil centralizar.

## Funcionalidades

- Registrar solicitudes con nombre del solicitante, descripción, categoría, fecha y estado.
- Listar las solicitudes en una tabla organizada.
- Editar y eliminar solicitudes.
- Cambiar el estado de una solicitud directamente desde el listado: **Pendiente**, **En proceso** o **Finalizada**.
- Buscar solicitudes por nombre del solicitante.
- Filtrar solicitudes por estado.
- Validación de formularios: no se permiten solicitudes incompletas y se muestran mensajes de error claros.
- Persistencia de datos en una base de datos SQLite, así que la información se conserva al recargar la página o cerrar el navegador.

## Tecnologías utilizadas

- Python 3
- Flask 3.0.3
- SQLite (incluida en Python, sin instalación adicional)
- HTML y CSS con plantillas Jinja2

## Requisitos previos

- Python 3.9 o superior instalado. Para verificarlo, ejecuta en la terminal:

  ```bash
  python --version
  ```

- pip, el gestor de paquetes de Python (viene incluido con Python).
- Un navegador web moderno.

## Instalación

1. Clona o descarga el repositorio y entra a la carpeta del proyecto:

   ```bash
   cd solicitudes
   ```

2. (Opcional, recomendado) Crea y activa un entorno virtual.

   En Windows:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   En Linux o macOS:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Instala las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

## Ejecución

1. Desde la carpeta del proyecto, ejecuta:

   ```bash
   python app.py
   ```

2. Abre el navegador en:

   ```
   http://127.0.0.1:5000
   ```

3. La base de datos `solicitudes.db` se crea automáticamente la primera vez que se ejecuta la aplicación.

Para detener el servidor, presiona `Ctrl + C` en la terminal.

## Estructura del proyecto

```
solicitudes/
├── app.py              # Rutas, validaciones y conexión con la base de datos
├── requirements.txt    # Dependencias del proyecto
├── README.md
├── templates/          # Plantillas HTML (base, listado y formulario)
│   ├── base.html
│   ├── index.html
│   └── form.html
└── static/
    └── style.css       # Estilos de la aplicación
```

## Uso de inteligencia artificial

Este proyecto fue desarrollado con apoyo de herramientas de IA. El detalle de las herramientas, los prompts utilizados y las correcciones realizadas se encuentra en el archivo `USO_IA.md`.