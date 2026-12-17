# Uso de Inteligencia Artificial

Este documento describe cómo se utilizaron herramientas de inteligencia artificial durante el desarrollo, depuración y publicación del proyecto **Sistema de gestión de solicitudes internas**.

## Herramientas utilizadas

- **Asistente de IA en el entorno de desarrollo (Antigravity / modelos de lenguaje):** utilizado como apoyo para diagnosticar errores de ejecución en Windows, revisar la estructura del proyecto Flask, documentar el código con comentarios claros y gestionar el flujo de Git/GitHub.

## Prompts y tareas principales apoyadas con IA

1. **Diagnóstico inicial de ejecución en PowerShell:**
   - *Problema:* Al ejecutar `python app.py` el comando terminaba sin mostrar errores ni mensajes.
   - *Apoyo obtenido:* Se verificó el contenido y tamaño de los archivos en el disco, identificando que los archivos no habían sido guardados aún (0 bytes).

2. **Resolución del error `jinja2.exceptions.TemplateNotFound: index.html`:**
   - *Problema:* Al iniciar el servidor y abrir `http://127.0.0.1:5000`, Flask no encontraba la plantilla `index.html`.
   - *Apoyo obtenido:* Se inspeccionó la estructura real de carpetas y la inicialización `app = Flask(__name__)` en `app.py`, detectando que `index.html` y `form.html` estaban en la carpeta raíz en lugar de dentro de `templates/`.

3. **Documentación del código y buenas prácticas de repositorio:**
   - *Tarea:* Agregar comentarios explicativos en `app.py`, plantillas HTML y CSS sin modificar el comportamiento de la aplicación, preparar `.gitignore` (excluyendo caché de Python y archivos `.db`) y publicar el proyecto en GitHub.

## Correcciones y validaciones realizadas

- Se movieron `index.html` y `form.html` a la carpeta `templates/` para respetar la convención por defecto de Flask/Jinja2.
- Se verificó mediante pruebas de rutas (`GET /` y `GET /solicitudes/nueva`) que las páginas cargan con código `HTTP 200` y sin errores de plantillas.
- Se excluyeron archivos temporales (`__pycache__/`, `*.py[cod]`) y la base de datos local (`*.db`) del control de versiones, ya que `app.py` crea `solicitudes.db` automáticamente al iniciar.
- Se añadieron comentarios en español para facilitar la lectura, el mantenimiento y la sustentación técnica del código.
