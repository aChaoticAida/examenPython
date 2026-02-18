## Código fuente

El repositorio contiene el código completo necesario para ejecutar la API de incidencias.  
A continuación se listan los archivos principales y su propósito:

- **main.py** — Punto de entrada; define rutas y arranca FastAPI.
- **db.py** — Configuración de la conexión a MySQL (DATABASE_URL).
- **security.py** — Hashing de contraseñas y creación/validación de JWT.
- **models.py** — Modelos SQLAlchemy (tabla `incidencias`).
- **schemas.py** — Esquemas Pydantic para validación.
- **test_conn.py** — Script para comprobar la conexión a la base de datos.
- **requirements.txt** — Dependencias con versiones exactas.
- **.gitignore** — Ignorar venv, archivos temporales y credenciales.
- **README.md** — Instrucciones de instalación y uso.

**Ejecución rápida**
```powershell
.\venv\Scripts\activate
python -m pip install -r requirements.txt
.\venv\Scripts\python test_conn.py
.\venv\Scripts\python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
